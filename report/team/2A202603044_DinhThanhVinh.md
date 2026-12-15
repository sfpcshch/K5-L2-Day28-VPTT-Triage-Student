# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603044
- **Họ và tên:** Đinh Thành Vinh
- **Mã nhóm và vai trò:** `VPTT` · P1 (Trưởng đánh giá, dẫn chặng T2–T3)

## Việc đã thực hiện

- **Chặng T2 (10–30′) — Tái lập số liệu:** Chạy `evalkit` cho cả v1 và v2 theo giao thức BEV `IoU ≥ 0,3` (tham lam, không xét class), kiểm độ nhạy ở `--iou 0.5` và `--consecutive-idsw`, lập bảng gộp và bảng từng sequence kèm tử số/mẫu số trong [metrics_repro.md](../../ket-qua/metrics_repro.md). Phát hiện sớm tín hiệu bất thường ở `sequence_03` khi Precision tụt còn `86,4%` (v1) và `85,1%` (v2), thấp hơn `11–14 điểm %` so với 4 sequence còn lại (`97,5%–100,0%`).
- **Chặng T3 (30–45′) — Cắt lát đa chiều & theo thời gian:** Thực hiện cắt lát đủ 5 chiều (dải khoảng cách, `class 1–5`, số điểm LiDAR `src=label`, vị trí đầu/giữa/cuối sequence và vùng `±1 frame` quanh khoảng đứt `ego.json = null`) trong [slices.md](../../ket-qua/slices.md). Chỉ ra `Class 5` (người đi bộ) tụt `-40,2 điểm %` (`441/522 → 231/522`, chiếm `210/245 = 85,7%` tổng TP bị mất) và nhóm hộp rõ `≥ 8 điểm` chiếm `243/245 = 99,2%` tổng TP mất; đồng thời tách rõ cụm lỗi lệch 1 frame tại `sequence_03` (`f=22–30`, recall `7,6% = 9/118`, `PRC`) và sự cố mất cung góc LiDAR 120° trên 4/5 sequence (`58/300` frame, `SNS`).
- **Chặng T4 (45–90′) — Phân loại & phản biện chéo:** Trực tiếp phân loại 10 episode phụ trách `#11–20` trong [sample40.json](../../ket-qua/sample40.json) (`6 MDL, 3 LBL, 1 SNS`) và phản biện chéo 10 episode `#21–30` của P2 (`4 MDL, 1 LBL, 5 SNS`), đối chiếu nhất quán với số liệu cắt lát và kiểm đủ số đo định lượng trước khi hợp nhất vào [triage.json](../../ket-qua/triage.json).
- **Phối hợp T6:** Đối chiếu bảng cắt lát để tính và kiểm tra chỉ số Recall có trọng số theo class (`Class 5 = 3`, `Class 3–4 = 2`, `Class 1–2 = 1`) trong [group_report.md](./group_report.md) và lập luận giữ quyết định `Rework` ở [decision.md](../../ket-qua/decision.md).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Toàn bộ chỉ số tái lập khớp công bố của đội mô hình (`v1` Recall `83,4% = 5683/6816`, Precision `96,8% = 5683/5869`, IDSW `49`, Frag `207`; `v2` Recall `79,8% = 5438/6816`, Precision `95,9% = 5438/5673`, IDSW `94`, Frag `225`). Kiểm định lại toàn bộ 5 chiều cắt lát đều cộng khít `5683/6816` (v1) và `5438/6816` (v2); ở `--iou 0.5`, mức tụt recall vẫn là `-3,5 điểm %` (`82,1% → 78,6%`); theo `--consecutive-idsw`, IDSW vẫn tăng `+88,9%` (`27 → 51`); theo recall có trọng số, mức tụt tăng gấp đôi lên `-7,27 điểm %` (`83,52% = 7797/9335 → 76,25% = 7118/9335`); và `40/40` mục trong `triage.json` khớp `sample40.json` với đầy đủ số đo.
- **Điều đã học:** Một con số recall gộp giảm nhẹ `-3,6 điểm %` dưới giao thức BEV `IoU ≥ 0,3` không xét class có thể che khuất đồng thời hai hồi quy nghiêm trọng của mô hình (`Class 5` tụt `-40,2 điểm %` và `Class 3` bị co chiều dài còn `0,62×` v1) và dễ bị nhầm lẫn với các nền lỗi xuất hiện ngang nhau ở cả v1 lẫn v2 (nhóm `< 8 điểm LiDAR` chỉ đạt `8,2%` vs `8,0%`, hay đoạn lệch frame `sequence_03`). Cắt lát đa chiều với cùng mẫu số và kiểm độ nhạy giao thức là bước bắt buộc trước khi kết luận nguyên nhân.
