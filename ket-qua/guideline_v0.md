# Guideline Gán Nhãn Cuboid 3D · v0 · Nhóm 16 (Day 24)

**Phạm vi & Hệ tọa độ VF:** 5 lớp cố định (`Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`), gán **Shape** theo từng frame trong bán kính ngang **≤ 50 m** tính từ tâm hộp (`hypot(x, y) ≤ 50`). Hệ trục LiDAR VF: `+x` sang trái, `+y` ra sau, `+z` hướng lên; `(l, w, h)` theo mét; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).

## 1. Quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Tiêu chí bắt buộc (đo được) |
| --- | --- | --- |
| `[R-N16-01]` | Che khuất (`occluded`) | Gán `occluded=1` khi **≥ 15–20%** thân vật bị che trên camera/LiDAR; gán `occluded=0` khi **< 15%**. Hộp vẫn bao kích thước thực ước lượng của vật, không co hộp theo phần lộ ra. |
| `[R-N16-02]` | Thưa điểm & hộp ma | Vật trong **≤ 50 m** có **≥ 5 điểm LiDAR cao hơn mặt đường 0,3 m** (hoặc nhìn rõ trên camera) bắt buộc gán hộp (bỏ sót là `E5`). Hộp có **< 5 điểm cao hơn mặt đường 0,3 m** và không thấy vật thật trên camera (điểm nền, tường, cây) phải xóa (`E6`). |
| `[R-N16-03]` | Hướng đầu xe (`yaw`) | Đối chiếu camera (đèn pha/đèn hậu, kính lái) và góc **Top** để xoay mũi tên `yaw` chỉ đúng đầu vật (xe đỗ hướng theo mũi xe). Sai số cho phép **≤ 30°**; lệch **30°–90°** = `E1` (chính); lệch **> 90°** = `E1` (nặng). |
| `[R-N16-04]` | Đáy chạm mặt đường | Đáy hộp (`z − h/2`) chạm hàng điểm mặt đường, lệch **≤ 0,3 m** (lệch **> 0,3 m** = `E2`; mục tiêu tinh chỉnh ≤ 0,20 m). Khi chỉnh ở góc **Side/Front**, kéo trong lòng hộp để dịch nguyên khung, không kéo riêng cạnh đáy. |
| `[R-N16-05]` | Phân lớp & Bảng 4.3 | Kích thước `(l, w, h)` lệch **≤ 15%** vật thật theo Bảng 4.3 (`E3`): **Car** `l: 3,8–5,3; w: 1,7–2,1; h: 1,4–2,1 m`; **Truck** `l: 2,0–16,0; w: 1,5–2,6; h: 0,8–4,1 m`; **Bus** `l: 10,0–18,5; w: 2,5–3,1; h: 3,0–3,5 m`; **Cyclist** `l: 1,6–3,5; w: 0,5–1,5; h: 1,4–2,0 m` (1 hộp bao người + xe); **Pedestrian** `l: 0,3–0,9; w: 0,3–0,9; h: 0,9–1,95 m`. **Ngưỡng ranh giới lớp (`E4`):** `Car` không dài **> 5,6 m** hoặc cao **> 2,4 m** (kiểm Truck/Bus); `Bus` dài **≥ 9,0 m** (< 9,0 m kiểm Truck/Car); `Pedestrian` dài **< 1,5 m** (≥ 1,5 m kiểm Cyclist/tách người); `Cyclist` dài **≥ 1,0 m** (< 1,0 m kiểm Pedestrian). |
| `[R-N16-06]` | Tâm hộp & chồng lặp | Tâm hộp khớp cụm điểm vật, lệch tâm bằng mắt **≤ 0,3 m** (`BEV-IoU ≥ 0,70` khi so Gold; `[0,50; 0,70)` = `E7`). Không để hai hộp chồng nhau có **BEV-IoU > 0,3** (`E6`). |

## 2. Bảng mã lỗi chuẩn (E1–E8)

| Mã | Tên lỗi | Cách nhận ra | Mức mặc định | Rule ID |
| --- | --- | --- | --- | --- |
| `E1` | Sai hướng | `yaw` lệch **> 90°** (ngược đầu) = **nặng**; lệch **30°–90°** = **chính**. | nặng / chính | `[R-N16-03]` |
| `E2` | Sai đáy z | Đáy hộp lệch mặt đường **> 0,3 m** (lơ lửng hoặc chìm). | chính | `[R-N16-04]` |
| `E3` | Sai kích thước | Dài, rộng hoặc cao lệch **> 15%** so với vật hoặc ngoài khoảng Bảng 4.3. | chính | `[R-N16-05]` |
| `E4` | Sai lớp | Nhầm lớp (Car `l > 5,6 m` hoặc `h > 2,4 m`; Bus `l < 9,0 m`; Pedestrian `l ≥ 1,5 m`; Cyclist `l < 1,0 m`). Pedestrian ↔ Cyclist là **nặng**. | nặng / chính | `[R-N16-05]` |
| `E5` | Thiếu vật | Vật đủ điểm (hoặc thấy rõ trên camera) trong ≤ 50 m mà chưa có hộp (**nặng** nếu ≤ 30 m; **chính** nếu > 30–50 m). | nặng / chính | `[R-N16-02]` |
| `E6` | Hộp ma / trùng | Hai hộp chồng nhau **BEV-IoU > 0,3**, hoặc hộp có **< 5 điểm cao hơn mặt đường 0,3 m** và không có vật thật. | chính | `[R-N16-02]`, `[R-N16-06]` |
| `E7` | Lệch tâm | Bằng mắt: lệch tâm **> 0,30 m** so với cụm điểm; so Gold: `BEV-IoU ∈ [0,50; 0,70)`. | chính | `[R-N16-06]` |
| `E8` | Sai che khuất | Bật/tắt `occluded` trái ngưỡng 15–20%. | nhẹ | `[R-N16-01]` |

## 3. Ghi nhật ký & Đổi quy tắc

- **Ghi nhật ký (`audit_log_r1.csv`, `audit_log_r2.csv`):** Mỗi dòng ghi đủ `ma_loi`, `muc` (`nang`/`chinh`/`nhe`), `nguon_loi` (`T`/`K1`/`PL`); cột `ghi_chu` bắt buộc kèm Rule ID hoặc số đo cụ thể (ví dụ: `"R-N16-04: đáy cao hơn mặt đường 0,45 m ở view Side"`).
- **Đổi quy tắc:** Không sửa guideline bằng miệng. Mọi đề xuất thay đổi nộp qua `ket-qua/cr_form.csv` kèm bằng chứng từ nhật ký và chỉ có hiệu lực ở `guideline_v1.md` sau khi được Coach duyệt (`da_duyet`).
