# Báo cáo gửi đội mô hình — Nhóm VPTT

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Nhóm bác bỏ kết luận của đội mô hình rằng suy giảm ở v2 chủ yếu do lỗi nhãn: trên cùng 6.816 hộp nhãn và giao thức BEV IoU ≥ 0,3, recall gộp giảm 3,6 điểm % (83,4% → 79,8%, mất 245 TP) và IDSW tăng từ 49 lên 94 chủ yếu xuất phát từ hồi quy của chính mô hình v2, đặc biệt trên `class 5` (tụt 40,2 điểm %, chiếm 85,7% lượng TP mất) và lỗi co chiều dài hộp `class 3` xuống 0,62× bản v1. Nhóm kiến nghị **Rework** bản v2 trước khi phát hành, đồng thời tách xử lý lỗi quy trình lệch frame tại `sequence_03`, sự cố mất cung góc LiDAR 120° trên 4 sequence và làm sạch các lỗi nhãn tồn đọng.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = **83,4% (5683/6816)**, v2 = **79,8% (5438/6816)**. Chênh lệch = **-3,6 điểm phần trăm** (mất 245 TP; precision giảm từ 96,8% xuống 95,9%, IDSW tăng từ 49 lên 94, Frag tăng từ 207 lên 225).

| Nguyên nhân | Số episode trong mẫu v2 | Tỉ lệ trên mẫu 40 |
| --- | ---: | ---: |
| **MDL** (Mô hình) | 19 | 47,5% (19/40) |
| **LBL** (Nhãn) | 8 | 20,0% (8/40) |
| **SNS** (Cảm biến) | 8 | 20,0% (8/40) |
| **PRC** (Quy trình) | 5 | 12,5% (5/40) |
| **Tổng mẫu số** | **40** | **100,0% (40/40)** |

**Giới hạn suy luận và giả định:** Mẫu 40 episode cố định theo mã nhóm `VPTT` ưu tiên tối đa 24 episode cấu trúc (`id/cls/yaw/size`) rồi `miss/fp ≥ 3 frame` trên riêng v2, nên không dùng tỉ lệ của mẫu 40 để quy thẳng phần chia cho chênh lệch `-3,6 điểm %` trên toàn bộ 6.816 hộp. Để tách phần đóng góp, nhóm so trực tiếp **cùng hộp và cùng frame giữa v1 và v2** với giả định các lỗi nền `SNS`/`PRC`/`LBL` tác động đối xứng lên cả hai bản do dùng chung bộ nhãn và dữ liệu LiDAR: toàn bộ suy giảm v1→v2 tập trung ở hộp đủ điểm LiDAR `≥ 8 điểm` (mất `243/245 TP`, `99,2%`) và riêng `class 5` (mất `210/245 TP`, `85,7%`). Ngược lại, `SNS` (`< 8 điểm` thấp đều `8,2%` vs `8,0%`) và `PRC` (`sequence_03` đoạn lệch 1 frame đều `7,6%`) ảnh hưởng ngang nhau lên cả hai bản. Riêng hiện tượng mất cung LiDAR 120° (`58/300` frame) hiện **chưa đủ chứng cứ** để phân biệt lỗi phần cứng/driver với vật cản gần xe — cần phép đo tiếp theo là kiểm log packet drop LiDAR và đối chiếu camera cùng timestamp.

## Căn cứ sửa nhãn

30 thao tác trong `ket-qua/fixes.csv` đều dựa hoàn toàn trên bằng chứng LiDAR, tính liên tục quỹ đạo và giao hình học giữa các hộp nhãn (tuyệt đối không sửa nhãn theo dự đoán v2):

- **Dòng 1–9 (`delete_label`, 9 track = 45 hộp):** Xóa 9 track `class 1` ảo tồn tại 5 frame liên tiếp (`seq01`: `L1174, L1291, L1414`; `seq04`: `L1201, L1347, L1365`; `seq05`: `L1215, L1223, L1582`) ở cự ly gần–trung bình (`17,4–40,2 m`) nhưng có `0 điểm` LiDAR (1 hộp có 1 điểm nhiễu ngẫu nhiên) và đều nằm **ngoài** vùng mất cung góc LiDAR.
- **Dòng 10–15 (`set_size`, 6 track):** Khôi phục kích thước 6 track `class 1` (`seq01`: `L1111, L1294`; `seq04`: `L1348, L1351`; `seq05`: `L1305, L1420`) bị phình đột ngột `~1,35×` ở giữa track về kích thước hộp 3D chuẩn đầu track (`l = 4,19–4,50 m`, `w = 1,67–2,06 m`, `h = 1,51–1,77 m`), tương thích biên cụm điểm LiDAR nhìn thấy thực tế (`~3,5–4,2 m × 1,5–1,7 m`).
- **Dòng 16–18 (`set_class`, 3 track):** Sửa 3 track (`seq01`: `L1116, L1196`; `seq05`: `L1199`) gán nhầm `class 2` về `class 1` vì kích thước hình học ổn định là sedan/hatchback tiêu chuẩn (`l = 4,2–4,4 m`, `h = 1,41–1,58 m`).
- **Dòng 19–21 (`merge` + `delete_label`, 3 thao tác):** Gộp cặp track `seq01` `L1225`/`L1233` bị tách đôi giữa hai frame liên tiếp cùng quỹ đạo; xóa 2 hộp trùng 1 frame đè lên track đang chạy: `seq03 L1144` (`f=7`, `IoU = 0,95`) và `seq05 L1459` (`f=33`, `IoU = 1,00`).
- **Dòng 22–30 (`set_yaw`, 9 frame):** Chỉnh hướng yaw bị lật 180° trên `seq01 L1121` (`f=0–4`, đặt về `1,57 rad`) và `seq04 L1378` (`f=45–48`, đặt về `1,41–1,69 rad`) theo đúng vector dịch chuyển quỹ đạo LiDAR.

**Lỗi nhãn ngoài quỹ 30 thao tác (khuyến nghị sửa bổ sung):** các track bị lật yaw ở đoạn cuối/giữa như `L1244` (`sequence_01`), `L1424`/`L1426` (`sequence_05`), `L1132 f=21` (`sequence_02`); cặp tráo ID song song `L1423`/`L1427` (`sequence_05`); các hộp chồng đè nhiều frame tại `sequence_01` (`L1385/L1404/L1434`, `L1339/L1350`); và 8 track đối tượng có thật (`38–2.952` điểm LiDAR ở cả v1 và v2) bị thiếu nhãn. Kết quả chất lượng nhãn khôi phục sẽ cập nhật sau khi coach trả điểm tổng hợp.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị (kèm đơn vị phụ trách) | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | **MDL** (Hồi quy v2) | `Class 5` tụt `-40,2 điểm %` (`84,5%→44,3%`, mất `210/245 TP = 85,7%`); `class 3` bị v2 co dài còn `0,62×` v1 trên `5/5` episode `size`; IDSW tăng `+91,8%` (`49→94`); sinh FP 0 điểm (`02-fp-P20264-11`) | **Đội mô hình:** chặn release v2; huấn luyện lại head `class 5`, sửa hồi quy kích thước `class 3`, tinh chỉnh tracker và đánh giá thêm ở chế độ có xét class | **P0** |
| 2 | **PRC** (Lệch đồng bộ & gap) | `sequence_03` đoạn `f=22–30` sau gap `f=21` trễ 1 frame (recall `7,6% = 9/118`, Precision tụt còn `85,1%`; dịch `+1` frame khớp `100%` ở `f=24–30`); `3/3` track qua gap `f=5` đổi ID | **Đội dữ liệu / quy trình:** sửa pipeline đồng bộ timestamp–frame quanh khoảng đứt và bổ sung bù ego-motion qua `ego = null` | **P0** |
| 3 | **SNS** (Mất cung góc LiDAR) | 4/5 sequence mất trắng cung 120° trong 13–15 frame (`58/300` frame); nhóm `< 8 điểm` (`888` hộp) chỉ đạt `8,2%` (v1) và `8,0%` (v2) | **Đội hạ tầng cảm biến:** kiểm log packet drop/driver LiDAR và đối chiếu camera tại 58 frame mất cung; loại trừ vùng mất cung khi chấm KPI nếu là lỗi cứng | **P1** |
| 4 | **LBL** (Lỗi nhãn cục bộ) | 9 track ảo `0 điểm` (45 hộp), 6 track phình kích thước `1,35×`, 20 cặp hộp chồng đè `IoU > 0,3`, 3 track sai class và 8 track thiếu nhãn ổn định | **Đội gán nhãn / QC:** nạp 30 thao tác `fixes.csv`, dọn nốt danh sách tồn đọng và bật kiểm tra tự động trước khi đóng job CVAT | **P1** |

## Recall có trọng số theo class

Chọn bộ trọng số dương theo mức độ rủi ro an toàn giao thông: **`Class 5 (người đi bộ) = 3`** (nhóm dễ tổn thương nhất), **`Class 4 (xe hai bánh) = 2`**, **`Class 3 (xe buýt/tải lớn) = 2`** (động năng va chạm lớn), **`Class 1–2 (ô tô/van) = 1`**. Dùng cùng bộ trọng số và giao thức BEV `IoU ≥ 0,3` cho cả v1 và v2 (`Mẫu số = 4597×1 + 222×1 + 155×2 + 1320×2 + 522×3 = 9335`; `Tử số v1 = 3808×1 + 202×1 + 125×2 + 1107×2 + 441×3 = 7797`; `Tử số v2 = 3787×1 + 202×1 + 125×2 + 1093×2 + 231×3 = 7118`).

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số | Recall thường (đối chiếu) |
| --- | ---: | ---: | ---: | ---: |
| v1 | 7797 | 9335 | **83,5% (83,52%)** | 83,4% (5683/6816) |
| v2 | 7118 | 9335 | **76,3% (76,25%)** | 79,8% (5438/6816) |
| Chênh lệch (v2 − v1) | **-679** | 9335 | **-7,3 điểm % (-7,27 điểm %)** | -3,6 điểm % (-245 TP) |

- **So với recall thường & kiểm nhạy trọng số:** Mức suy giảm từ v1 sang v2 tăng gấp đôi từ **`-3,6 điểm %`** (recall thường) lên **`-7,3 điểm %`** (recall có trọng số), phản ánh đúng rủi ro an toàn khi v2 làm rơi 210 hộp người đi bộ (`Class 5`). Ngay cả khi thử bộ trọng số nhẹ hơn (`Class 4–5 = 2`, còn lại `= 1`), recall có trọng số vẫn giảm mạnh **`-5,4 điểm %`** (`83,5% = 7231/8658 → 78,1% = 6762/8658`), khẳng định kết luận không phụ thuộc vào một bộ trọng số duy nhất.
- **Báo cáo IDSW riêng:** Tổng IDSW tăng từ **49** (v1) lên **94** (v2, `+45` lần đổi ID, `+91,8%`); ngay cả khi chỉ đếm chuyển đổi ở frame liền kề (`--consecutive-idsw`), IDSW vẫn tăng từ **27** lên **51** (`+24`, `+88,9%`).
- **Kiểm chứng độc lập:** Toàn bộ số liệu tổng hợp, phép tính trọng số và phân loại `triage.json` đều được kiểm chứng lại trực tiếp từ `evalkit` và phản biện chéo giữa 4 thành viên (mỗi thành viên phản biện chéo 10 episode).

## Quyết định: Rework — điều kiện: đạt recall `Class 5` ≥ 84%, hết co chiều dài `Class 3`, IDSW ≤ 49 và sửa đồng bộ `sequence_03`

Chi tiết trong `ket-qua/decision.md`.
