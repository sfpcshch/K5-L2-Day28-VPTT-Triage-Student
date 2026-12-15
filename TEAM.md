# Thành viên và phân công · Day 28

- Tên nhóm: **VPTT**
- Mã nhóm dùng cho `evalkit` và giao diện: `VPTT`
- Repo nhóm: `K5-L2-Day28-VPTT-Triage-Student`

| Họ và tên | MSSV | GitHub | Vai trò | Phần việc |
| --- | --- | --- | --- | --- |
| Đinh Thành Vinh | 2A202603044 | `@vdprogramm` | P1 · Trưởng đánh giá | Dẫn T2–T3 (10–45′): chạy `evalkit`, giữ `ket-qua/metrics_repro.md` và `ket-qua/slices.md` (mọi số có tử số/mẫu số); T4 phân loại 10 episode (`#11–20`) + phản biện chéo ≥ 5 episode của P2 (`#21–30`). |
| Võ Tiến Phát | 2A202603130 | `@phattiendo` | P2 · Trưởng phân loại | Dẫn T4 (45–90′): xuất `ket-qua/sample40.json` theo mã `VPTT`, hợp nhất & rà trùng `ket-qua/triage.json` (40/40 có bằng chứng số); T4 phân loại 10 episode (`#21–30`) + phản biện chéo ≥ 5 episode của P3 (`#01–10`). |
| Nguyễn Khánh Tùng | 2A202603144 | `@sfpcshch` | P3 · Trưởng sửa nhãn kiêm Điều phối (P3 + P5) | Dẫn T1 & T5 (90–110′) và điều phối cả buổi: giữ `TEAM.md`, giữ giờ, kiểm mốc nộp & push tag (`fixes-d28`, `nop-d28`), giữ quy tắc bảo mật dữ liệu VinFast; giữ `ket-qua/fixes.csv` (≤ 30 thao tác có bằng chứng LiDAR); T4 phân loại 10 episode (`#01–10`) + phản biện chéo ≥ 5 episode của P4 (`#31–40`). |
| Phạm Đức Thọ | 2A202603182 | `@thophamxt-bit` | P4 · Trưởng báo cáo | Dẫn T6 (110–135′): giữ `report/team/group_report.md` (gồm Recall có trọng số theo class), `ket-qua/decision.md`, `ket-qua/present.pdf` (5 slide chính + slide 6 nếu làm nâng cao); T4 phân loại 10 episode (`#31–40`) + phản biện chéo ≥ 5 episode của P1 (`#11–20`). |

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `metrics_repro.md` và `slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `triage.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `decision.md`, `present.pdf` |
| P5 | Điều phối | cả buổi | Giữ giờ, kiểm mốc nộp và tag, giữ quy tắc bảo mật dữ liệu |

Trưởng đánh giá dẫn cả T2 và T3. Nhóm 5 người có Điều phối riêng. Nhóm 4 người giao Trưởng sửa nhãn kiêm Điều phối. Ở T4, chia 40 episode cho cả nhóm và phản biện chéo ít nhất 5 episode của người khác mỗi người.

Điền tệp này trước phút 10. Dùng mã nhóm 2–24 ký tự gồm chữ in hoa không dấu, số, dấu `-` hoặc `_`. Giữ nguyên mã đến lúc nộp. Từng thành viên ghi phần đóng góp và điều đã học vào [mẫu báo cáo cá nhân](templates/individual_report.md).

## Báo cáo cá nhân (`report/team/`)

- `report/team/2A202603044_DinhThanhVinh.md`
- `report/team/2A202603130_VoTienPhat.md`
- `report/team/2A202603144_NguyenKhanhTung.md`
- `report/team/2A202603182_PhamDucTho.md`

## Mốc nộp và người giữ tệp (T1–T7, 0–180′)

| Chặng | Mốc | Tệp / đầu ra | Người giữ | Lưu ý |
| --- | --- | --- | --- | --- |
| T1 | Phút 10 | `TEAM.md` | P3+P5 (Nguyễn Khánh Tùng) | Chốt mã `VPTT`, chạy `python check_setup.py` |
| T2 | Phút 30 | `ket-qua/metrics_repro.md` | P1 (Đinh Thành Vinh) | Tái lập v1/v2 gộp và từng sequence |
| T3 | Phút 45 | `ket-qua/slices.md` | P1 (Đinh Thành Vinh) | ≥ 4 lát, mỗi ô có `a/b` |
| T4 | Phút 90 | `ket-qua/triage.json`, `ket-qua/sample40.json` | P2 (Võ Tiến Phát) | 40/40 có bằng chứng số, rà trùng trước khi nộp |
| T5 | Phút 110 | `ket-qua/fixes.csv` | P3+P5 (Nguyễn Khánh Tùng) | ≤ 30 thao tác; commit + push tag cứng `fixes-d28` |
| T6 | Phút 135 | `report/team/group_report.md`, `report/team/*.md`, `ket-qua/decision.md`, `ket-qua/present.pdf` | P4 (Phạm Đức Thọ) & cả nhóm | Commit + push tag cứng `nop-d28` |
| T7 | Phút 135–180 | Trình bày `present.pdf` + 4 exit ticket | Cả nhóm | 6′ trình bày + 2′ chất vấn + 5′ exit ticket |
