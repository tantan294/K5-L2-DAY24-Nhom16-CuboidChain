# Báo cáo điểm yếu v0 · Nhóm 16

Nguồn: `audit_log_r1.csv` (13 dòng, 9 lỗi tìm thấy sau lượt 3). Các dòng được lập từ độ lệch giữa các snapshot (có dùng AI) rồi nhóm xác nhận. Cột người kiểm theo `schedule.csv`.

## Bảng 1 · Mã lỗi × tác giả (chỉ lỗi do tác giả gây ra, `nguon_loi=T`)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TV1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TV2 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |
| TV3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TV4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TV5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Còn lại 9 dòng có nguồn là pre-label (PL).

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TV1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 2 |
| TV2 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| TV3 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 | 0 |
| TV4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| TV5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Mỗi người một điểm yếu, một hành động

Đây là **đề xuất**; mỗi thành viên tự xác nhận hoặc đổi trước vòng 2.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra |
| --- | --- | --- | --- |
| TV1 | K1 L5: xóa 2 hộp mà K2 phải thêm lại | Đối chiếu camera trước khi xóa bất kỳ hộp nào | Số hộp xóa nhầm: 2 → 0 |
| TV2 | Bản T L2: 2 lỗi (E3, E7) trên 84 hộp, cùng hộp #4282 | Xem Top và Side mọi hộp đã sửa trước khi lưu | Lỗi trên 10 hộp: 0.24 → 0 |
| TV3 | K1 L2: bỏ lọt 2 lỗi (E3, E7) | Kiểm kích thước và tâm ở Top view cho mọi hộp tác giả đã sửa | Lỗi bỏ lọt: 2 → 0 |
| TV4 | K1 L3: bỏ lọt 1 E5 (người đi bộ, 22,9 m) | Quét riêng người đi bộ trên camera ở cả 6 frame | E5 bỏ lọt: 1 → 0 |
| TV5 | Chưa có lỗi nào được ghi; bản T L5 có 10/105 hộp bị script cờ | Mở và xử lý từng cờ `checks.py` trước khi chuyền | Hộp còn cờ trên 10 hộp: 0.95 → 0.48 |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
| --- | --- | --- | --- |
| E3 | 5 | R-N16-05 | ĐX-01 |
| E7 | 3 | R-N16-06 | ĐX-02 |
| E5 | 4 | R-N16-02 | ĐX-03 |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
