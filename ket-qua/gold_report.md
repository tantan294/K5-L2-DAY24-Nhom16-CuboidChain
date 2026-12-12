# Báo cáo đối chiếu Gold · Nhóm 16

Người viết: TV5. Bộ nhãn được chấm: `r2_L1..L5_K2.csv` (bản v1), commit `<hash>`. Số liệu ghi lại từ bảng coach chiếu lúc 17:20. Không lưu Gold, không chụp ảnh bảng Gold.

## 1. F1 theo lớp (cặp đúng lớp, BEV-IoU ≥ 0,50)

F1 = 2·TP / (2·TP + FP + FN).

| Lớp | Số hộp Gold | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| Car | | | | | |
| Truck | | | | | |
| Bus | | | | | |
| Pedestrian | | | | | |
| Cyclist | | | | | |
| **Trung bình theo số hộp Gold** | | | | | |

Trung bình theo số hộp Gold = Σ (F1 lớp × số hộp Gold lớp) / tổng số hộp Gold.

## 2. Hình học

| Chỉ số | Giá trị |
|---|---|
| Số ca ngược đầu (lệch > 90°) | |
| Sai số đáy trung bình (m) | |
| Sai số kích thước trung bình (%) | |
| Số cặp E7 (BEV-IoU 0,50–0,70) | |

## 3. Chuyển tiếp giữa các lượt

| Cặp | Bắt thật (sai→đúng) | Gây thêm (đúng→sai) | Bỏ lọt (sai→sai) |
|---|---|---|---|
| T → K1 | | | |
| K1 → K2 | | | |

## 4. Ba nhận xét có số

1. Lỗi còn sót sau v1: <n> hộp còn sai so với Gold, nhiều nhất là <mã lỗi> (<a>/<n>), tập trung ở <lớp / dải khoảng cách>.
2. Thao tác kiểm gây thêm lỗi và cách phòng: <n> hộp đúng ở T bị sửa thành sai ở K1/K2, chủ yếu <thao tác>. Cách phòng: <quy tắc trong guideline>.
3. Pre-label sai mà cả nhóm không sửa (đồng thuận không phải đúng): <n> hộp pre-label sai giữ nguyên qua cả T, K1, K2, ví dụ <frame> #<id> (<mã lỗi>).

## 5. Tự ước điểm Gold theo rubric

| Mục | Số đo | Điểm |
|---|---|---|
| F1 (15) | F1 = | 15 × (F1 − 0,50) / 0,35, giới hạn 0–15 = |
| Ngược đầu (4) | ca | 0 ca: 4 · 1 ca: 3 · 2 ca: 1 · ≥3 ca: 0 → |
| Đáy và kích thước (4) | đáy m, kích thước % | tối đa khi đáy ≤ 0,20 m và kích thước ≤ 15% → |
| **Tổng (23)** | | |
