# Guideline Gán Nhãn Cuboid 3D · v1 · Nhóm 16 (Day 24)

**Phạm vi & Hệ tọa độ VF (cập nhật Đơn A — `ĐX-04`):** 5 lớp cố định (`Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`), gán **Shape** theo từng frame trong bán kính ngang **≤ 30 m** tính từ tâm hộp (`hypot(x, y) ≤ 30`). Hệ trục LiDAR VF: `+x` sang trái, `+y` ra sau, `+z` hướng lên; `(l, w, h)` theo mét; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).

## 1. Quy tắc đo được áp dụng cho Vòng 2 (Rule ID)

| Rule ID | Chủ đề | Tiêu chí bắt buộc (đo được) | Trạng thái so với v0 |
| --- | --- | --- | --- |
| `[R-N16-01]` | Che khuất (`occluded`) | Gán `occluded=1` khi **≥ 15–20%** thân vật bị che trên camera/LiDAR; `occluded=0` khi **< 15%**. Hộp bao kích thước thực ước lượng, không co theo phần lộ ra. | Giữ nguyên v0 |
| `[R-N16-02]` | Thưa điểm & xóa hộp | Vật trong **≤ 30 m** có **≥ 5 điểm LiDAR cao hơn mặt đường 0,3 m** (hoặc nhìn rõ trên camera) bắt buộc gán hộp (bỏ sót là `E5`). **Khi muốn xóa một hộp:** bắt buộc đối chiếu camera **và** đếm điểm cao hơn mặt đường 0,3 m; chỉ xóa khi cả hai điều kiện đúng (`< 5` điểm và không thấy vật thật) và ghi rõ vào nhật ký. | Cập nhật (`ĐX-03`, `ĐX-04`) |
| `[R-N16-03]` | Hướng đầu xe (`yaw`) | Đối chiếu camera (đèn pha/đèn hậu, kính lái) và góc **Top** để xoay mũi tên `yaw` chỉ đúng đầu vật (xe đỗ hướng theo mũi xe). Sai số **≤ 30°**; lệch **30°–90°** = `E1` (chính); lệch **> 90°** = `E1` (nặng). | Giữ nguyên v0 |
| `[R-N16-04]` | Đáy chạm mặt đường | Đáy hộp (`z − h/2`) chạm hàng điểm mặt đường, lệch **≤ 0,3 m** (`> 0,3 m` = `E2`; mục tiêu tinh chỉnh ≤ 0,20 m). Kéo trong lòng hộp ở góc **Side/Front** để dịch nguyên khối. | Giữ nguyên v0 |
| `[R-N16-05]` | Phân lớp & Bảng 4.3 | Khi giữ hộp pre-label lớp `Car`, bắt buộc đo lại `(l, w, h)` ở **Top** và **Side view**; hộp `Car` có `l < 3,8 m` phải chỉnh lại hoặc ghi lý do giữ. Sai số kích thước theo Bảng 4.3 siết theo Đơn A (**±5%** cho `Car`, `Truck`, `Bus`; **±10%** cho `Pedestrian`, `Cyclist`). **Ngưỡng ranh giới lớp (`E4`):** `Car` `l ≤ 5,6 m, h ≤ 2,4 m`; `Bus` `l ≥ 9,0 m`; `Pedestrian` `l < 1,5 m`; `Cyclist` `l ≥ 1,0 m`. | Cập nhật (`ĐX-01`, `ĐX-04`) |
| `[R-N16-06]` | Tâm hộp & chồng lặp | Khi nhận hộp pre-label hoặc hộp người trước đã sửa, bắt buộc **kiểm tâm ở Top view cho từng hộp**, đạt lệch tâm bằng mắt **≤ 0,3 m** (`BEV-IoU ≥ 0,70` so Gold; `[0,50; 0,70)` = `E7`). Không chồng 2 hộp có **BEV-IoU > 0,3** (`E6`). | Cập nhật (`ĐX-02`) |
| `[R-N16-07]` | Đơn A · Phạm vi & dung sai | Phạm vi đánh giá vòng 2 và cổng QC là **≤ 30 m**. Sai số kích thước cho phép: **±5%** đối với `Car`, `Truck`, `Bus`; **±10%** đối với `Pedestrian`, `Cyclist` (cập nhật đồng bộ trong `ket-qua/checks.py`). | Thêm mới (`ĐX-04`) |

## 2. Bảng mã lỗi áp dụng (E1–E8)

Giữ nguyên định nghĩa `E1–E8` trong `guideline_v0.md`, cập nhật phạm vi kiểm về **≤ 30 m** và ngưỡng `E3` theo Đơn A (**> 5%** cho `Car/Truck/Bus`; **> 10%** cho `Pedestrian/Cyclist`).

## 3. Cổng QC vòng 2 (`ket-qua/checks.py`)

- Trước khi chuyền phần việc (`T → K1`, `K1 → K2`), mỗi người chạy `python ket-qua/checks.py` trên bản vừa lưu.
- Phải xử lý hết cờ thật hoặc ghi rõ lý do giữ lại vào cột `co_bi_script_co` và `ghi_chu` trong `ket-qua/audit_log_r2.csv`. Không tự động sửa mù theo cờ — luôn kiểm lại trên Top/Side view và ảnh camera.

## 4. Changelog (v0 → v1)

| Mã đề xuất (`cr_form.csv`) | Rule ID | Thay đổi từ v0 → v1 | Trạng thái & Người duyệt |
| --- | --- | --- | --- |
| `ĐX-01` | `R-N16-05` | Bắt buộc đo lại `(l, w, h)` ở Top & Side view khi giữ hộp pre-label lớp `Car`; hộp `l < 3,8 m` phải chỉnh hoặc ghi lý do giữ (giảm lỗi E3 lặp lại 5 lần ở vòng 1). | `da_duyet` · `Coach` |
| `ĐX-02` | `R-N16-06` | Bắt buộc kiểm tâm ở Top view cho từng hộp pre-label hoặc hộp người trước đã sửa, đạt lệch `≤ 0,3 m` (giảm lỗi E7 lặp lại 3 lần ở vòng 1). | `da_duyet` · `Coach` |
| `ĐX-03` | `R-N16-02` | Khi muốn xóa hộp, bắt buộc đối chiếu đồng thời camera và số điểm cao hơn mặt đường `0,3 m` (`< 5` điểm), chỉ xóa khi cả hai điều kiện đúng và ghi vào nhật ký (tránh xóa nhầm 2 hộp ở L5). | `da_duyet` · `Coach` |
| `ĐX-04` (Đơn A) | `R-N16-07` (và `R-N16-02`, `R-N16-05`) | Siết phạm vi từ `≤ 50 m` xuống `≤ 30 m`; siết dung sai kích thước từ `±15%` xuống `±5%` (`Car`, `Truck`, `Bus`) và `±10%` (`Pedestrian`, `Cyclist`); yêu cầu TV2 cập nhật đồng bộ trong `ket-qua/checks.py`. | `da_duyet` · `Coach` |
