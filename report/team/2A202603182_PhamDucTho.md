# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603182
- **Họ và tên:** Phạm Đức Thọ
- **Mã nhóm và vai trò:** `VPTT` · P4 (Trưởng báo cáo, dẫn T6)

## Việc đã thực hiện

- **Chặng T4 (45–90′):** Phân loại 10 episode (`#31–40` trong mẫu `VPTT`) và phản biện chéo `#11–20` của P1, đối chiếu trực tiếp hai bản v1 và v2 cùng góc phương vị LiDAR để tách rõ nhóm `PRC` tại `sequence_03` (`f=22–30`) và nhóm `SNS` mất cung góc.
- **Chặng T6 (110–135′):** Biên soạn báo cáo một trang [group_report.md](group_report.md), tính chỉ số **Recall có trọng số theo class** (`Class 5 = 3`, `Class 3–4 = 2`, `Class 1–2 = 1`), chốt bảng quyết định [decision.md](../../ket-qua/decision.md), tài liệu đề xuất tính năng [cvat_features.md](../../ket-qua/cvat_features.md) và bộ slide thuyết trình [present.pdf](../../ket-qua/present.pdf).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Recall có trọng số giảm từ `83,5% (7797/9335)` ở v1 xuống `76,3% (7118/9335)` ở v2 (`-7,3 điểm %`, sâu gấp đôi mức `-3,6 điểm %` của recall thường); đồng thời bảo đảm báo cáo và slide chỉ sử dụng số liệu tổng hợp theo đúng quy định bảo mật.
- **Điều đã học:** Không được lấy tỉ lệ nguyên nhân trong mẫu 40 episode (`19 MDL, 8 LBL, 8 SNS, 5 PRC`) để quy thẳng phần chia cho mức giảm `-3,6 điểm %` của toàn tập, vì mẫu 40 ưu tiên episode cấu trúc và chọn trên riêng v2; muốn quy phần chênh lệch phải đối chiếu cùng hộp–cùng frame giữa v1 và v2.
