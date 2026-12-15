# Tái lập số liệu — Nhóm VPTT

Lệnh đã chạy (dán nguyên văn):

```sh
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% (83,38%) | 0,0 điểm % | 5683 / 6816 | Khớp hoàn toàn theo làm tròn 1 chữ số thập phân |
| Recall | v2 | 79,8% | 79,8% (79,78%) | 0,0 điểm % | 5438 / 6816 | Khớp hoàn toàn; giảm 3,6 điểm % (mất 245 TP) so với v1 |
| Precision | v1 | 96,8% | 96,8% (96,83%) | 0,0 điểm % | 5683 / 5869 | Khớp hoàn toàn theo làm tròn 1 chữ số thập phân |
| Precision | v2 | 95,9% | 95,9% (95,86%) | 0,0 điểm % | 5438 / 5673 | Khớp hoàn toàn; giảm 1,0 điểm % so với v1 |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện | Đếm mọi lần đổi pred ID giữa hai lần khớp liên tiếp trên cùng track nhãn |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện | Khớp hoàn toàn; tăng +45 (+91,8%) so với v1 |
| Frag | v1 | 207 | 207 | 0 | 207 sự kiện | Cộng `(số đoạn khớp liên tiếp − 1)` trên từng track nhãn có ≥ 1 lần khớp |
| Frag | v2 | 225 | 225 | 0 | 225 sự kiện | Khớp hoàn toàn; tăng +18 (+8,7%) so với v1 |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện tích lũy trên cả 5 sequence.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% | 98,7% | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% | 100,0% | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% | 86,4% | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% | 98,7% | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% | 98,8% | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% | 98,0% | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% | 98,9% | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% | 85,1% | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% | 97,5% | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% | 98,1% | 16 | 43 |

## Giao thức đã kiểm và độ nhạy

- **Ngưỡng IoU:** BEV `IoU ≥ 0,3` (bỏ qua `z` và `h`).
- **Cách khớp:** Khớp tham lam (greedy) theo cặp có IoU cao nhất giảm dần trong từng frame.
- **Có xét class không:** Không (`class-agnostic = true`). Vì không xét class và IoU ≥ 0,3 khá lỏng, các lỗi lệch class hay co kích thước vẫn có thể được tính là TP.
- **Cách gộp sequence:** Cộng tổng tử số và tổng mẫu số qua 5 sequence rồi mới chia.
- **Kiểm độ nhạy theo `--iou 0.5`:**
  - `v1`: Recall `82,1% (5598/6816)`, Precision `95,4% (5598/5869)`, IDSW `48`, Frag `221`.
  - `v2`: Recall `78,6% (5359/6816)`, Precision `94,5% (5359/5673)`, IDSW `92`, Frag `233`.
  - Mức giảm recall từ v1 sang v2 ở IoU 0,5 là `-3,5 điểm %` (gần như không đổi so với `-3,6 điểm %` ở IoU 0,3), khẳng định suy giảm không phải nhiễu biên ngưỡng IoU.
- **Kiểm độ nhạy với `--consecutive-idsw`:**
  - Chỉ tính đổi ID khi lần khớp trước ở frame liền kề: `v1` IDSW = `27`, `v2` IDSW = `51` (`+24`, tăng `+88,9%`). Ngay cả khi loại bỏ các lần đứt track qua frame trống, v2 vẫn tăng gần gấp đôi IDSW.
- **Tín hiệu bất thường theo sequence:** `sequence_03` có Precision tụt hẳn xuống `86,4%` (v1) và `85,1%` (v2), thấp hơn 11–14 điểm % so với 4 sequence còn lại (`97,5%–100,0%`), gợi ý vấn đề hệ thống (quy trình/đồng bộ) tồn tại chung ở cả hai bản chứ không riêng v2.
