# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603144
- **Họ và tên:** Nguyễn Khánh Tùng
- **Mã nhóm và vai trò:** `VPTT` · P3 + P5 (Trưởng sửa nhãn kiêm Điều phối, dẫn T1 & T5)

## Việc đã thực hiện

- **Chặng T1 & Điều phối cả buổi:** Thiết lập repo nhóm, cài môi trường kiểm thử `.venv`, hoàn thiện phân công tại [TEAM.md](../../TEAM.md), kiểm soát hai mốc tag cứng `fixes-d28` và `nop-d28`, bảo đảm tuân thủ quy định bảo mật dữ liệu VinFast (không commit `student_pack/`, không đưa ảnh BEV hay dữ liệu từng hộp vào báo cáo/slide).
- **Chặng T4–T5 (45–110′):** Phân loại 10 episode (`#01–10`), phản biện chéo `#31–40`, tổng hợp toàn bộ bằng chứng LiDAR để lập đúng 30 thao tác sửa nhãn trung thực trong [fixes.csv](../../ket-qua/fixes.csv) (gồm xóa 9 track ảo 0 điểm ngoài cung góc mất LiDAR, sửa 6 track phình kích thước `1,35×`, sửa 3 track sai class, gộp 1 track tách đôi, xóa 2 hộp trùng `IoU 0,95–1,00`, sửa 9 frame lật yaw 180°).
- **Phần nâng cao:** Viết và kiểm thử công cụ kiểm tra sức khỏe track & dữ liệu trước khi đóng job [track_health_qc.py](../../src/tinh-nang/track_health_qc.py).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Toàn bộ `30/30` dòng trong `fixes.csv` vượt qua bộ kiểm tra hợp lệ theo thứ tự áp dụng (`0` lỗi), `check_setup.py` báo `Sẵn sàng.`, `pytest` đạt `9/9 passed`.
- **Điều đã học:** Nguyên tắc cốt lõi khi sửa nhãn là chỉ sửa theo chứng cứ LiDAR và hình học quỹ đạo, không bao giờ chỉnh nhãn cho khớp mô hình (ví dụ: không thu ngắn chiều dài hộp `Class 3` hay xóa nhãn người đi bộ `Class 5` chỉ vì v2 co hộp hoặc bỏ sót).
