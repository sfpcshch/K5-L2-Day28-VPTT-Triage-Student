# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603130
- **Họ và tên:** Võ Tiến Phát
- **Mã nhóm và vai trò:** `VPTT` · P2 (Trưởng phân loại, dẫn chặng T4)

## Việc đã thực hiện

- **Chặng T4 (45–90′):** Xuất mẫu 40 episode cố định cho mã `VPTT` tại [sample40.json](../../ket-qua/sample40.json) (trên tổng 1.009 episode v2), phân loại phần việc `#21–30`, tổ chức phản biện chéo giữa 4 thành viên (`≥ 5` episode/người) và hợp nhất bản cuối [triage.json](../../ket-qua/triage.json) đảm bảo đủ `40/40` episode không trùng lặp và mọi `evidence` đều có số đo cụ thể.
- **Phối hợp T5 & T6:** Chuyển danh sách bằng chứng lỗi nhãn đã xác thực (`LBL`) sang P3 để lập [fixes.csv](../../ket-qua/fixes.csv) và cung cấp bảng đếm nguyên nhân (`19 MDL, 8 LBL, 8 SNS, 5 PRC`) cho báo cáo nhóm.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Đối chiếu tự động cho thấy `triage.json` khớp 100% thứ tự và mã với `sample40.json` (`40/40`), `40/40` mục đều có số liệu định lượng (số điểm LiDAR, cự ly, IoU, tỉ lệ kích thước hoặc góc phương vị).
- **Điều đã học:** Tuyệt đối không gán nguyên nhân gốc hàng loạt theo loại episode: cùng là loại `id` (`17` episode trong mẫu) nhưng có ca do mô hình `MDL` (`05-id-L1186-16`), có ca do nhãn chồng đè/tách track `LBL` (`03-id-P20032-7`, `01-id-P20116-20`), có ca do mất cung góc cảm biến `SNS` (`03-id-L1261-49`) và có ca do đứt đồng bộ tại khoảng đứt `PRC` (`03-id-L1108-5`).
