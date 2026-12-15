# Cắt lát — Nhóm VPTT

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số (`a/b`), dùng cùng tập 6.816 hộp nhãn và giao thức BEV IoU ≥ 0,3 cho cả v1 và v2. Một hộp nhãn tính vào tử số khi `lab_match >= 0`.

## 1. Bảng cắt lát tổng hợp (gộp 5 sequence)

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh lệch (v2 − v1) | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Khoảng cách `0–10 m` | khoảng cách BEV từ tâm hộp nhãn tới xe ego (`< 10 m`) | 92,3% (492/533) | 91,2% (486/533) | -1,1 điểm % | Cao ở cả hai bản; mất 6 TP |
| Khoảng cách `10–20 m` | `[10, 20) m` trong `support.csv` (`src=label`) | 89,2% (1044/1171) | 80,8% (946/1171) | -8,4 điểm % | Giảm mạnh nhất theo khoảng cách (-98 TP) |
| Khoảng cách `20–30 m` | `[20, 30) m` | 84,8% (1077/1270) | 79,1% (1004/1270) | -5,7 điểm % | Giảm -73 TP |
| Khoảng cách `30–40 m` | `[30, 40) m` | 83,2% (1156/1389) | 78,9% (1096/1389) | -4,3 điểm % | Giảm -60 TP |
| Khoảng cách `40–50 m` | `[40, 50) m` | 83,1% (829/997) | 82,5% (823/997) | -0,6 điểm % | Gần như đi ngang (-6 TP) |
| Khoảng cách `≥ 50 m` | `≥ 50 m` | 74,5% (1085/1456) | 74,4% (1083/1456) | -0,1 điểm % | Thấp ở cả hai bản do điểm LiDAR thưa |
| `Class 1` | Nhãn `cls = 1` (ô tô con) | 82,8% (3808/4597) | 82,4% (3787/4597) | -0,5 điểm % | Gần như không đổi (-21 TP) |
| `Class 2` | Nhãn `cls = 2` (xe van / SUV cỡ lớn) | 91,0% (202/222) | 91,0% (202/222) | 0,0 điểm % | Không đổi |
| `Class 3` | Nhãn `cls = 3` (xe buýt / xe tải dài) | 80,6% (125/155) | 80,6% (125/155) | 0,0 điểm % | Recall khớp nhưng v2 co chiều dài `l` còn `0,62×` v1 |
| `Class 4` | Nhãn `cls = 4` (xe máy / xe đạp) | 83,9% (1107/1320) | 82,8% (1093/1320) | -1,1 điểm % | Giảm nhẹ (-14 TP) |
| **`Class 5`** | **Nhãn `cls = 5` (người đi bộ)** | **84,5% (441/522)** | **44,3% (231/522)** | **-40,2 điểm %** | **Sụp đổ ở v2 (-210/245 TP mất = 85,7% tổng suy giảm)** |
| `0 điểm LiDAR` | `n_points = 0` (`src=label`) | 7,1% (46/649) | 6,9% (45/649) | -0,2 điểm % | Rất thấp ở cả hai bản (mất cung góc SNS + hộp ảo LBL) |
| `1–7 điểm LiDAR` | `1 ≤ n_points < 8` | 11,3% (27/239) | 10,9% (26/239) | -0,4 điểm % | Thưa điểm ở cả hai bản |
| `< 8 điểm LiDAR` (gộp) | `n_points < 8` (`src=label`) | 8,2% (73/888) | 8,0% (71/888) | -0,2 điểm % | Không giải thích chênh lệch v1→v2 (-2 TP) |
| `8–19 điểm LiDAR` | `8 ≤ n_points < 20` | 93,8% (1010/1077) | 91,5% (985/1077) | -2,3 điểm % | Giảm -25 TP |
| `20–49 điểm LiDAR` | `20 ≤ n_points < 50` | 91,5% (1353/1479) | 85,3% (1262/1479) | -6,2 điểm % | Giảm -91 TP |
| `≥ 50 điểm LiDAR` | `n_points ≥ 50` | 96,3% (3247/3372) | 92,5% (3120/3372) | -3,8 điểm % | Hộp rất rõ vẫn giảm -127 TP |
| `≥ 8 điểm LiDAR` (gộp) | `n_points ≥ 8` (`src=label`) | 94,6% (5610/5928) | 90,5% (5367/5928) | -4,1 điểm % | Chiếm 243/245 (99,2%) lượng TP mất đi của v2 |
| Đầu sequence | `frame 0–19` | 88,0% (2427/2758) | 83,8% (2310/2758) | -4,2 điểm % | Suy giảm mạnh ở đoạn đầu |
| Giữa sequence | `frame 20–39` | 83,2% (1808/2174) | 79,2% (1722/2174) | -4,0 điểm % | Chứa cụm lệch frame PRC (`sequence_03`) |
| Cuối sequence | `frame 40–59` | 76,9% (1448/1884) | 74,6% (1406/1884) | -2,2 điểm % | Thấp ở cả hai bản do các đoạn mất cung góc LiDAR |
| Gần khoảng đứt dữ liệu | trong vòng ±1 frame quanh `g` hoặc `g-1` (`ego.json = null`) | 89,9% (968/1077) | 85,7% (923/1077) | -4,2 điểm % | Ảnh hưởng ngang hoặc mạnh hơn về IDSW tại gap |
| Ngoài khoảng đứt | ngoài ±1 frame quanh khoảng đứt | 82,2% (4715/5739) | 78,7% (4515/5739) | -3,5 điểm % | Phần lớn suy giảm recall vẫn nằm ngoài vùng gap |

## 2. Phân tích theo thời gian và cụm lỗi nhiều track đồng thời

1. **Cụm lỗi lệch 1 frame sau khoảng đứt `g=21` tại `sequence_03` (`frame 22–30`, lỗi PRC):**
   - Trong đoạn `frame 22–30` của `sequence_03`, cả v1 và v2 đều chỉ khớp `9/118` hộp (`7,6%`), để sót `109/118` hộp nhãn và sinh đồng thời `134` (v2) – `138` (v1) hộp FP.
   - Khi đối chiếu dịch 1 frame (`labels[f]` với `preds_v2[f+1]`), số cặp khớp IoU ≥ 0,3 nhảy vọt lên `30/35` tại `frame 22`, `20/24` tại `frame 23`, và đạt **100%** ở toàn bộ `frame 24–30` (`16/16`, `10/10`, `6/6`, `5/5`, `5/5`, `6/6`, `11/11`). Điều này chứng minh `labels.csv` tại `sequence_03` bị trễ đúng 1 frame trong đoạn `f=22–30`.
   - Tại khoảng đứt `frame 5` của `sequence_03`, cả `3/3` track nhãn đi qua gap (`L1108`, `L1111`, `L1112`) đều bị đổi `pred_id` đồng thời ở cả v1 và v2.
2. **Cụm mất cung góc LiDAR 120° trên 4/5 sequence (lỗi SNS theo thời gian ở cuối/giữa sequence):**
   - Kiểm tra `bev_points.json` cho thấy 4 sequence bị mất toàn bộ điểm LiDAR trong một cung phương vị rộng ~120° suốt 13–15 frame liên tiếp: `sequence_01` (`f=40–54`, góc `+60°..+180°`), `sequence_03` (`f=38–50`, góc `-180°..-60°`), `sequence_04` (`f=10–24`, góc `0°..+120°`) và `sequence_05` (`f=38–52`, góc `+60°..+180°`).
   - Toàn bộ các track đang được nhận diện ổn định (kể cả xe buýt/tải gần 6–20 m với 2.700–7.994 điểm) rơi về `0` điểm ngay khi đi vào cung góc này và bị cả v1 lẫn v2 bỏ sót đồng thời.

## 3. Lát nào suy giảm nhiều nhất từ v1 sang v2?

- **`Class 5` (người đi bộ) suy giảm nghiêm trọng nhất: `-40,2 điểm %` (`84,5% → 44,3%`, mất `210 TP`)**, một mình chiếm **85,7%** (`210/245`) tổng số TP bị mất của bản v2.
- Theo khoảng cách và mật độ điểm, mức giảm tập trung ngay ở dải trung bình – rõ ràng: **`10–20 m` (`-8,4 điểm %`)** và hộp có **`≥ 8 điểm LiDAR` (`-4,1 điểm %`, mất `243/245` TP)**. Nếu chỉ nhìn recall gộp `-3,6 điểm %`, đội mô hình đã bỏ qua sự sụp đổ đặc hiệu trên người đi bộ của v2; đồng thời giao thức `IoU ≥ 0,3` cũng che khuất việc v2 co chiều dài hộp `Class 3` xuống còn `0,62×` v1.

## 4. Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- **`< 8 điểm LiDAR` (`8,2%` ở v1 và `8,0%` ở v2, mẫu số `888` hộp)** — đặc biệt là nhóm **`0 điểm LiDAR` (`7,1%` vs `6,9%`, mẫu số `649`)**: đây là hỗn hợp của mất cung góc LiDAR 120° (**SNS**) và các hộp nhãn ảo 0 điểm ở gần xe (**LBL**), không phân biệt v1 hay v2.
- **Khoảng cách `≥ 50 m` (`74,5%` vs `74,4%`, chênh `-0,1 điểm %`)** và **đoạn lệch frame `f=22–30` của `sequence_03`** (recall ~`7,6%` ở cả v1 và v2 do lỗi quy trình **PRC**).
