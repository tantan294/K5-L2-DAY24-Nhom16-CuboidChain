# Guideline Gán Nhãn Cuboid 3D · v1 · Nhóm 16 (Day 24)

> **[KHUNG SẴN CHO T5 — CHƯA CẬP NHẬT QUY TẮC]**
> Chỉ cập nhật quy tắc sau khi có đề xuất ở trạng thái `da_duyet` trong `ket-qua/cr_form.csv` và đơn đổi yêu cầu lúc phút 145 của Coach. Không tự ý sửa quy tắc ngoài quy trình.

## Changelog (v0 → v1)

| Mã đề xuất (`cr_form.csv`) | Rule ID | Nội dung thay đổi từ v0 → v1 | Trạng thái & Người duyệt |
| --- | --- | --- | --- |
| `[CHỜ ĐIỀN: ĐX-01]` | `[R-N16-xx]` | `[Mô tả thay đổi từ đề xuất đã duyệt ở T5]` | `da_duyet` · `[Người duyệt]` |
| `[CHỜ ĐIỀN: ĐX-0x / Đơn đổi yêu cầu 145']` | `[R-N16-xx]` | `[Cập nhật theo Đơn A hoặc Đơn B do Coach công bố]` | `da_duyet` · `Coach` |

---

## 1. Phạm vi & Quy tắc áp dụng cho Vòng 2

*(Giữ nguyên toàn bộ các Rule ID chưa thay đổi từ `guideline_v0.md`; chỉ cập nhật các dòng có mã đề xuất `da_duyet` trong bảng Changelog trên.)*

- **`[R-N16-01]` Che khuất (`occluded`):** Gán `occluded=1` khi ≥ 15–20% thân vật bị che; `occluded=0` khi < 15%. Hộp bao kích thước thực ước lượng.
- **`[R-N16-02]` Thưa điểm & hộp ma:** Phạm vi `≤ 50 m` *(cập nhật thành `≤ 30 m` nếu Coach công bố Đơn A)*; vật có ≥ 5 điểm cao hơn mặt đường 0,3 m (hoặc rõ trên camera) bắt buộc gán hộp; hộp < 5 điểm cao hơn mặt đường 0,3 m và không có vật thật thì xóa (`E6`).
- **`[R-N16-03]` Hướng đầu xe (`yaw`):** Sai số ≤ 30° theo camera và Top view; lệch 30°–90° = `E1` (chính); > 90° = `E1` (nặng).
- **`[R-N16-04]` Đáy chạm mặt đường:** `|bottom − ground| ≤ 0,3 m` (lệch > 0,3 m = `E2`; mục tiêu ≤ 0,20 m), hạ nguyên khối ở Side/Front view.
- **`[R-N16-05]` Phân lớp & Kích thước Bảng 4.3:** Lệch ≤ 15% vật thật theo Bảng 4.3 (`E3`); ranh giới lớp (`E4`): Car `l ≤ 5,6 m, h ≤ 2,4 m`, Bus `l ≥ 9,0 m`, Pedestrian `l < 1,5 m`, Cyclist `l ≥ 1,0 m` *(cập nhật dung sai ±5% xe / ±10% người nếu áp dụng Đơn A, hoặc tách Cyclist nếu áp dụng Đơn B)*.
- **`[R-N16-06]` Tâm hộp & chồng lặp:** Lệch tâm ≤ 0,3 m (`BEV-IoU ≥ 0,70` so Gold); không chồng 2 hộp có `BEV-IoU > 0,3` (`E6`).

## 2. Bảng mã lỗi áp dụng (E1–E8)

Giữ nguyên định nghĩa `E1–E8` trong `guideline_v0.md` *(ghi chú điều chỉnh nếu có trong Changelog)*.

## 3. Cổng QC vòng 2

Trước khi chuyền phần việc (`T → K1`, `K1 → K2`), chạy `python ket-qua/checks.py` trên bản vừa lưu; xử lý hết cờ hoặc ghi rõ lý do giữ lại trong `audit_log_r2.csv` (`co_bi_script_co`).
