# Báo cáo script · Vòng 1 · Nhóm 16

Luật ở `checks.py`, số đo ở `script_eval_r1.json`, toàn bộ cờ ở `flags_r1.csv`. Đo trên 10 snapshot trước lượt kiểm (`r1_L<n>_T`, `r1_L<n>_K1`).

## Kết quả chung

- **Recall: 2/9 = 0.222**
- **Precision (cận dưới): 2/228 = 0.009**
- 4 dòng E5 (thiếu hộp) nằm ngoài mẫu đo: luật chỉ xét hộp đã có.
- Cờ đếm theo (snapshot, frame, hộp, mã); một hộp xuất hiện ở cả bản T và K1 có thể bị cờ hai lần.

## Theo mã lỗi

| Mã | Lỗi trong audit | Số cờ | Khớp | Recall | Precision |
| --- | --- | --- | --- | --- | --- |
| E1 | 0 | 32 | 0 | null | 0.0 |
| E2 | 0 | 91 | 0 | null | 0.0 |
| E3 | 5 | 21 | 1 | 0.2 | 0.048 |
| E4 | 0 | 6 | 0 | null | 0.0 |
| E6 | 1 | 6 | 0 | 0.0 | 0.0 |
| E7 | 3 | 72 | 1 | 0.333 | 0.014 |

`null`: audit không có lỗi mã này (mẫu số bằng 0).

## Theo luật

| Luật | Số cờ | Khớp | Precision |
| --- | --- | --- | --- |
| R_CLASS | 6 | 0 | 0.0 |
| R_DAY | 91 | 0 | 0.0 |
| R_GROUND_ONLY | 4 | 0 | 0.0 |
| R_HEADING | 32 | 0 | 0.0 |
| R_OFFSET | 72 | 1 | 0.014 |
| R_OVERLAP | 2 | 0 | 0.0 |
| R_SIZE | 21 | 1 | 0.048 |

## Cờ đúng

1. `R_SIZE`, L2 s01f07 #4282 (bản K1): kích thước 3,08 × 1,50 × 1,00 m, ngoài khoảng Car. Audit E3.
2. `R_OFFSET`, cùng hộp: nhiều điểm của xe nằm ngoài hộp. Audit E7.
3. `R_OFFSET`, L1 s01f00 #4497 và #4502 (bản K1): Top view cho thấy điểm xe vượt quá đầu hộp (l ≈ 3,65 m). K2 đã kéo dài thành 4,46 và 4,34 m, audit ghi E3. Luật bắt đúng hộp nhưng khác mã nên **không** được tính khớp.

## Cờ nghi nhầm (mới xem point cloud, chưa đối chiếu camera)

1. `R_DAY`, L1 s01f00 #4510 (xe cách 31,8 m, 44 điểm, bị che): đáy cao hơn mặt đường ước lượng 0,73 m, nhưng điểm mặt đường quanh hộp rất ít và nằm lệch một phía nên ước lượng có thể sai.
2. `R_HEADING`, L1 s01f00 #4499: luật so với xe lân cận cùng làn; xe đỗ có thể quay ngược hướng hợp lệ. LiDAR không đủ để kết luận.

## Nhận xét

- `R_DAY` cờ nhiều nhất (91) mà audit không có dòng E2 nào. Chưa thể kết luận là nhầm cả: ví dụ #4513 ở s01f00 (cách 16,8 m) có đáy hộp cao hơn mặt đường 0,35 m, thấy rõ ở Side view.
- `R_OFFSET` (72 cờ) và `R_HEADING` (32 cờ) cần mở lại bằng Top view và camera trước khi sửa.
- Vòng 2 dùng cờ làm danh sách cần xem, không tự động sửa theo cờ.

## Cách kiểm lại luật do AI gợi ý

Năm luật của nhóm được viết với hỗ trợ của AI. `python ket-qua/rule_demo.py` chạy mỗi luật trên một ca tự tạo; các ví dụ trên được xem lại trên point cloud.
