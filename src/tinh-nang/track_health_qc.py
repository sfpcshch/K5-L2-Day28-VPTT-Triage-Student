#!/usr/bin/env python3
"""Công cụ kiểm tra sức khỏe track, đồng bộ frame và cảnh báo hồi quy mô hình trước khi đóng job CVAT (Day 28 · Nhóm VPTT)."""

from __future__ import annotations

import argparse
import base64
import collections
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evalkit.core import SEQS, _track_rows, find_pack, iou_bev, load_seq, match_all, match_boxes, wrap


def detect_sector_dropouts(pack: Path, seq: str, min_empty_sectors: int = 2) -> dict[int, list[tuple[int, int]]]:
    """Phát hiện frame bị mất điểm LiDAR theo cung 30° trong bev_points.json."""
    bev = json.loads((pack / seq / "bev_points.json").read_text(encoding="utf-8"))
    drops: dict[int, list[tuple[int, int]]] = {}
    bins_edges = np.linspace(-180.0, 180.0, 13)
    for f, encoded in enumerate(bev["frames"]):
        if not encoded:
            drops[f] = [(-180, 180)]
            continue
        arr = np.frombuffer(base64.b64decode(encoded), dtype=np.int16).reshape(-1, 2).astype(float)
        ang = np.degrees(np.arctan2(arr[:, 1], arr[:, 0]))
        counts = np.histogram(ang, bins=bins_edges)[0]
        empty = [(-180 + 30 * i, -150 + 30 * i) for i, c in enumerate(counts) if c < 5]
        if len(empty) >= min_empty_sectors:
            drops[f] = empty
    return drops


def in_dead_sector(drops: dict[int, list[tuple[int, int]]], f: int, x: float, y: float) -> bool:
    if f not in drops:
        return False
    ang = math.degrees(math.atan2(y, x))
    return any(lo - 5.0 <= ang <= hi + 5.0 for lo, hi in drops[f])


def analyze_pack(pack: Path) -> dict:
    """Chạy 6 kiểm định tự động trên toàn bộ 5 sequence."""
    t0 = time.perf_counter()
    summary = {
        "n_sequences": len(SEQS),
        "n_frames_total": 0,
        "n_gt_total": 0,
        "sector_dropout_frames": {},
        "sync_shift_frames": {},
        "ghost_tracks": 0,
        "ghost_boxes": 0,
        "duplicate_box_pairs": 0,
        "size_inflation_tracks": 0,
        "yaw_flip_tracks": 0,
        "class_recall_v1": {},
        "class_recall_v2": {},
        "class3_len_ratio_v2_vs_gt": None,
    }

    cls_tp1 = collections.Counter()
    cls_tp2 = collections.Counter()
    cls_tot = collections.Counter()
    c3_ratios: list[float] = []

    for s in SEQS:
        v1 = load_seq(s, pack, v1=True)
        v2 = load_seq(s, pack, v1=False)
        m1 = match_all(v1, 0.3)
        m2 = match_all(v2, 0.3)
        L = v2["labels"]
        P2 = v2["preds"]
        n_frames = v2["n_frames"]
        summary["n_frames_total"] += n_frames
        summary["n_gt_total"] += int(len(L["id"]))

        # 1. Mất cung góc LiDAR
        drops = detect_sector_dropouts(pack, s)
        if drops:
            summary["sector_dropout_frames"][s] = len(drops)

        # 2. Lệch đồng bộ 1 frame (labels[f] khớp tốt hơn hẳn với preds[f+1] hoặc preds[f-1])
        shifted = []
        for f in range(n_frames):
            li = np.flatnonzero(L["frame"] == f)
            if len(li) < 3:
                continue
            same_hits = int((m2["lab_match"][li] >= 0).sum())
            p1_hits = len(match_boxes(L["box"][li], P2["box"][P2["frame"] == f + 1], 0.3)) if f + 1 < n_frames else 0
            m1_hits = len(match_boxes(L["box"][li], P2["box"][P2["frame"] == f - 1], 0.3)) if f > 0 else 0
            if max(p1_hits, m1_hits) >= max(same_hits + 3, same_hits * 2):
                shifted.append(f)
        if shifted:
            summary["sync_shift_frames"][s] = (min(shifted), max(shifted), len(shifted))

        # 3. Hộp ảo 0-1 điểm ngoài vùng mất LiDAR
        tr = _track_rows(L)
        for tid, rows in tr.items():
            pts = [v2["support"].get(("label", int(L["frame"][r]), tid), (-1, 999.0))[0] for r in rows]
            dists = [v2["support"].get(("label", int(L["frame"][r]), tid), (-1, 999.0))[1] for r in rows]
            dead = [in_dead_sector(drops, int(L["frame"][r]), L["box"][r][0], L["box"][r][1]) for r in rows]
            if len(rows) >= 3 and max(pts) <= 1 and not any(dead) and float(np.median(dists)) < 45.0:
                summary["ghost_tracks"] += 1
                summary["ghost_boxes"] += len(rows)

        # 4. Cặp hộp nhãn chồng đè trong cùng frame (IoU > 0.3)
        dup_pairs = set()
        for f in range(n_frames):
            li = np.flatnonzero(L["frame"] == f)
            for a in range(len(li)):
                for b in range(a + 1, len(li)):
                    if iou_bev(L["box"][li[a]], L["box"][li[b]]) > 0.3:
                        dup_pairs.add(tuple(sorted((int(L["id"][li[a]]), int(L["id"][li[b]])))))
        summary["duplicate_box_pairs"] += len(dup_pairs)

        # 5. Phình kích thước (>1.3x trên class 1) & lật yaw (>120 deg)
        for tid, rows in tr.items():
            if len(rows) >= 2:
                if int(L["cls"][rows[0]]) == 1:
                    ls = L["box"][rows, 3]
                    ws = L["box"][rows, 4]
                    if float(ls.max() / ls.min()) >= 1.3 or float(ws.max() / ws.min()) >= 1.3:
                        summary["size_inflation_tracks"] += 1
                yaws = [float(L["box"][r][6]) for r in rows]
                if any(abs(math.degrees(float(wrap(yaws[k] - yaws[k - 1])))) > 120.0 for k in range(1, len(yaws))):
                    summary["yaw_flip_tracks"] += 1

        # 6. Recall theo class & tỉ lệ chiều dài Class 3
        for i in range(len(L["id"])):
            c = int(L["cls"][i])
            cls_tot[c] += 1
            if m1["lab_match"][i] >= 0:
                cls_tp1[c] += 1
            j2 = int(m2["lab_match"][i])
            if j2 >= 0:
                cls_tp2[c] += 1
                if c == 3:
                    c3_ratios.append(float(P2["box"][j2, 3] / L["box"][i, 3]))

    for c in sorted(cls_tot):
        summary["class_recall_v1"][c] = (cls_tp1[c], cls_tot[c])
        summary["class_recall_v2"][c] = (cls_tp2[c], cls_tot[c])
    if c3_ratios:
        summary["class3_len_ratio_v2_vs_gt"] = float(np.median(c3_ratios))
    summary["elapsed_sec"] = round(time.perf_counter() - t0, 3)
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", type=Path, default=None, help="Đường dẫn student_pack/")
    args = parser.parse_args()
    pack = find_pack(args.pack)
    res = analyze_pack(pack)

    print(f"=== Track Health & Pre-Close QC (VPTT) | {res['n_sequences']} seq, {res['n_frames_total']} frame, {res['n_gt_total']} hộp nhãn ===")
    print(f"[1] Mất cung góc LiDAR (>=60 deg trống): {sum(res['sector_dropout_frames'].values())} frame tại {res['sector_dropout_frames']}")
    print(f"[2] Lệch đồng bộ frame (t±1): {res['sync_shift_frames']}")
    print(f"[3] Track ảo 0–1 điểm ngoài vùng mất LiDAR: {res['ghost_tracks']} track ({res['ghost_boxes']} hộp)")
    print(f"[4] Cặp hộp nhãn chồng đè (IoU > 0.3): {res['duplicate_box_pairs']} cặp")
    print(f"[5] Bất thường nội tại track nhãn: {res['size_inflation_tracks']} track class 1 biến dạng kích thước, {res['yaw_flip_tracks']} track có lật yaw >120°")
    print("[6] Cảnh báo hồi quy mô hình theo class (v1 -> v2):")
    for c in sorted(res["class_recall_v1"]):
        a1, b = res["class_recall_v1"][c]
        a2, _ = res["class_recall_v2"][c]
        diff = (a2 / b - a1 / b) * 100.0
        flag = "  <-- CANH BAO REGRESSION" if diff <= -5.0 else ""
        print(f"    Class {c}: {a1}/{b} ({a1/b:.1%}) -> {a2}/{b} ({a2/b:.1%}) [{diff:+.1f} điểm %]{flag}")
    if res["class3_len_ratio_v2_vs_gt"] is not None:
        print(f"    Trung vị tỉ lệ chiều dài l_v2 / l_nhãn (Class 3): {res['class3_len_ratio_v2_vs_gt']:.2f}x")
    print(f"Thời gian chạy thực tế: {res['elapsed_sec']:.3f} giây")


if __name__ == "__main__":
    main()
