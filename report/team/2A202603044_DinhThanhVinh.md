# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603044
- **Họ và tên:** Đinh Thành Vinh
- **Mã nhóm và vai trò:** `VPTT` · P1 (Trưởng đánh giá, dẫn chặng T2–T3)

## Việc đã thực hiện

- **Chặng T2 (10–30′):** Chạy `evalkit` cho cả v1 và v2 theo ngưỡng `IoU 0,3`, kiểm nhạy ở `--iou 0,5` và `--consecutive-idsw`, lập đầy đủ bảng gộp và bảng từng sequence trong [metrics_repro.md](../../ket-qua/metrics_repro.md).
- **Chặng T3 (30–45′):** Thực hiện cắt lát đa chiều theo khoảng cách, `class 1–5`, số điểm LiDAR (`src=label`), vị trí đầu/giữa/cuối sequence và vùng quanh khoảng đứt dữ liệu (`ego.json = null`) trong [slices.md](../../ket-qua/slices.md). Phát hiện cụm lệch 1 frame tại `sequence_03` (`f=22–30`) và hiện tượng mất cung góc LiDAR 120° trên 4/5 sequence.
- **Chặng T4 (45–90′):** Phân loại 10 episode phụ trách (`#11–20` trong mẫu `VPTT`) và phản biện chéo các episode `#21–30` của P2 trước khi hợp nhất vào [triage.json](../../ket-qua/triage.json).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Toàn bộ chỉ số tái lập khớp hoàn toàn công bố của đội mô hình (`v1` Recall `83,4% = 5683/6816`, `v2` Recall `79,8% = 5438/6816`, IDSW `49 → 94`), kiểm tra ở `IoU 0,5` vẫn giữ nguyên mức tụt `-3,5 điểm %` (`82,1% → 78,6%`).
- **Điều đã học:** Một con số recall gộp giảm nhẹ `-3,6 điểm %` có thể che giấu hai rủi ro lớn hơn nhiều: khi cắt lát theo class, riêng `Class 5` tụt `-40,2 điểm %` (`84,5% → 44,3%`, chiếm `210/245` TP bị mất), và giao thức BEV `IoU ≥ 0,3` không xét class đã bỏ lọt lỗi v2 co chiều dài `Class 3` xuống còn `0,62×`.
