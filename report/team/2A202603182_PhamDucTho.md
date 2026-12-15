# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603182
- **Họ và tên:** Phạm Đức Thọ
- **Mã nhóm và vai trò:** `VPTT` · P4 (Trưởng báo cáo, dẫn chặng T6)

## Việc đã thực hiện

- **Chặng T4 (45–90′) — Phân loại & phản biện chéo:** Trực tiếp phân loại 10 episode phụ trách `#31–40` trong [sample40.json](../../ket-qua/sample40.json) (`4 MDL, 4 PRC, 2 SNS`) và phản biện chéo 10 episode `#11–20` của P1 (`6 MDL, 3 LBL, 1 SNS`). Đối chiếu trực tiếp hai bản v1 và v2 cùng góc phương vị LiDAR để tách rõ cụm lỗi quy trình lệch 1 frame tại `sequence_03` (`f=22–30`: `03-miss-L1262-27`, `03-fp-P20133-23`, `03-miss-L1259-22`, `03-fp-P20132-22`), nhóm lỗi cảm biến mất cung góc LiDAR / che khuất (`01-miss-L1434-53`, `05-miss-L1502-42`) và nhóm hồi quy mô hình trên `Class 5` cùng hộp ảo 0 điểm (`02-fp-P20264-11`) trước khi hợp nhất vào [triage.json](../../ket-qua/triage.json).
- **Chặng T6 (110–135′) — Báo cáo nhóm, quyết định & thuyết trình:** Biên soạn và rà soát báo cáo một trang [group_report.md](group_report.md), tính và đối chiếu chỉ số **Recall có trọng số theo class** (`Class 5 = 3`, `Class 3–4 = 2`, `Class 1–2 = 1`), hoàn thiện bảng quyết định 5 đối tượng (`Rework / Hold / Release`) trong [decision.md](../../ket-qua/decision.md), tài liệu đề xuất tính năng CVAT nâng cao [cvat_features.md](../../ket-qua/cvat_features.md) và bộ 6 slide thuyết trình [present.pdf](../../ket-qua/present.pdf).
- **Kiểm soát quy định bảo mật:** Rà soát toàn bộ báo cáo nhóm, báo cáo cá nhân và slide để bảo đảm chỉ sử dụng số liệu tổng hợp, không đưa ảnh chụp, nhãn hay số liệu từng hộp của dữ liệu VinFast vào tệp nộp.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Đối chiếu khớp hoàn toàn giữa [metrics_repro.md](../../ket-qua/metrics_repro.md), [slices.md](../../ket-qua/slices.md), [triage.json](../../ket-qua/triage.json) và [group_report.md](group_report.md): Recall thường giảm `-3,6 điểm %` (`83,4% = 5683/6816 → 79,8% = 5438/6816`, mất `245 TP`), IDSW tăng `+91,8%` (`49 → 94`, hoặc `27 → 51` theo `--consecutive-idsw`); Recall có trọng số giảm từ `83,5% (7797/9335)` ở v1 xuống `76,3% (7118/9335)` ở v2 (`-7,27 điểm %`, sâu gấp đôi mức giảm recall thường); `40/40` episode trong `triage.json` (`19 MDL, 8 LBL, 8 SNS, 5 PRC`) đều có bằng chứng định lượng rõ ràng.
- **Điều đã học:** Không được lấy tỉ lệ nguyên nhân trong mẫu 40 episode (`19 MDL, 8 LBL, 8 SNS, 5 PRC`) để quy thẳng phần chia cho mức giảm `-3,6 điểm %` của toàn tập, vì mẫu 40 ưu tiên tối đa 24 episode cấu trúc (`id/cls/yaw/size`) và chọn trên riêng v2; muốn quy phần chênh lệch phải đối chiếu cùng hộp–cùng frame giữa v1 và v2 (nhóm đủ điểm `≥ 8 điểm` chiếm `243/245 = 99,2%` TP mất và `Class 5` chiếm `210/245 = 85,7%`). Ngoài ra, việc gán trọng số an toàn theo class giúp phơi bày rủi ro thực tế trên người đi bộ (`Class 5`) vốn dễ bị làm mờ bởi recall gộp không trọng số.
