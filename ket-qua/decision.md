# Memo Quyết định Nghiệm thu Lô · Phiếu QC 5 · Nhóm 16 (Day 24)

> **[KHUNG SẴN CHO T7 — ĐIỀN SỐ LIỆU THẬT SAU KHI KHÓA BỘ SNAPSHOT `r2_L<n>_K2.csv`]**
> Đối chiếu bằng `docs/qc5.html` và đảm bảo mọi số liệu khớp tuyệt đối với `ket-qua/qc5.csv` và `ket-qua/qc5-frames.csv`.

## 1. Thông tin lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Mã lô và nhóm | `DAY24-Nhom16` |
| Task / job & nguồn manifest | `[CHỜ ĐIỀN: danh sách task ID và nguồn frames.txt]` |
| Bộ snapshot v1 đã khóa (`r2_L<n>_K2.csv`) | `[CHỜ ĐIỀN: commit hash hoặc SHA256 bộ snapshot v1]` |
| Phiên bản guideline áp dụng | `guideline_v1.md` |
| Tổng số frame trong lô | `[CHỜ ĐIỀN: 6 × N frame]` |
| Seed rút mẫu ngẫu nhiên | `[CHỜ ĐIỀN: seed]` |
| Đã đối chiếu đúng phiên bản & phạm vi? | `[CHỜ ĐIỀN: Đã đối chiếu / Chưa]` |
| Người ký (TV1 / QA lead) & thời điểm | `[CHỜ ĐIỀN: Bí danh · HH:MM dd/mm/yyyy]` |

## 2. Kết quả kiểm mẫu cuboid (`ket-qua/qc5.csv`)

| Chỉ số | Kết quả | Yêu cầu hạn ngạch | Đạt / Chưa |
| --- | --- | --- | --- |
| Số cuboid duy nhất đã kiểm (`n`) | `[CHỜ ĐIỀN]` | `≥ 60` hộp trong phạm vi | `[ ]` |
| Số cuboid ở phần việc ít mẫu nhất | `[CHỜ ĐIỀN]` | `≥ 10` hộp / phần việc | `[ ]` |
| Số cuboid trong frame bẫy | `[CHỜ ĐIỀN]` | `≥ 6` hộp | `[ ]` |
| Có lấy mẫu Truck/Bus & dải `> 30–50 m` (nếu có)? | `[CHỜ ĐIỀN]` | Đủ hoặc không áp dụng | `[ ]` |
| Số cuboid lỗi **nặng** | `[CHỜ ĐIỀN]` | `= 0` | `[ ]` |
| Số cuboid lỗi **chính** (`k`) | `[CHỜ ĐIỀN]` | `≤ 5%` (`k / n ≤ 0,05`) | `[ ]` |
| Số cuboid lỗi **nhẹ** | `[CHỜ ĐIỀN]` | Ghi nhận theo dõi | — |
| Số cuboid chờ phân xử (`ambiguous_pending=yes`) | `[CHỜ ĐIỀN]` | `= 0` | `[ ]` |
| Tỷ lệ lỗi chính (`k / n`) & khoảng tin cậy Wilson 95% | `[CHỜ ĐIỀN: k/n (x,x%), CI 95%: a,a–b,b%]` | `≤ 5%` (với `n=60`: `≤ 3/60`) | `[ ]` |

## 3. Kết quả quét frame tìm thiếu vật E5 (`ket-qua/qc5-frames.csv`)

| Chỉ số | Kết quả | Yêu cầu | Đạt / Chưa |
| --- | --- | --- | --- |
| Số frame trong danh sách quét dự kiến | `[CHỜ ĐIỀN]` | `≥ 1` frame / phần việc | `[ ]` |
| Số frame đã quét thực tế | `[CHỜ ĐIỀN]` | Đủ 100% danh sách | `[ ]` |
| Số frame có E5 đã xác minh / số frame đã quét | `[CHỜ ĐIỀN: x/y]` | Báo riêng theo quy định | — |
| Phát hiện **E5 nặng** (`≤ 30 m`) đã xác minh | `[CHỜ ĐIỀN]` | `= 0` (≥ 1 → **Rework**) | `[ ]` |
| Phát hiện **E5 chính** (`> 30–50 m`) | `[CHỜ ĐIỀN]` | Ghi nhận & giao xử lý | — |
| Phát hiện chờ phân xử | `[CHỜ ĐIỀN]` | `= 0` | `[ ]` |
| Hai CSV khớp phạm vi, không trùng, đủ bằng chứng? | `[CHỜ ĐIỀN: Có / Chưa]` | Có | `[ ]` |

## 4. Áp dụng cây quyết định QC 5 (theo đúng thứ tự)

1. Phạm vi & phiên bản đã xác minh? → `[CHỜ ĐIỀN]` (Nếu chưa → **Hold**)
2. Lỗi nặng trong mẫu cuboid (`> 0`) **hoặc** E5 nặng đã xác minh ở lượt quét (`> 0`)? → `[CHỜ ĐIỀN]` (Nếu có → **Rework**)
3. Số liệu mâu thuẫn, dòng ngoài phạm vi hoặc thiếu thông tin bắt buộc? → `[CHỜ ĐIỀN]` (Nếu có → **Hold**)
4. Còn thiếu hạn ngạch mẫu cuboid (`< 60`, `< 10`/phần, `< 6` frame bẫy, thiếu Truck/Bus hoặc 30–50 m)? → `[CHỜ ĐIỀN]` (Nếu thiếu → **Hold**)
5. Tỷ lệ lỗi chính trong mẫu cuboid `> 5%`? → `[CHỜ ĐIỀN]` (Nếu có → **Rework**)
6. Quét chưa đủ danh sách frame hoặc còn ca chờ phân xử ở 1 trong 2 CSV? → `[CHỜ ĐIỀN]` (Nếu có → **Hold**)
7. Không vướng các bước 1–6 → **Release**.

## 5. Quyết định cuối cùng & Căn cứ

- **Quyết định lô:** `[CHỜ ĐIỀN: Release / Hold / Rework]`
- **Căn cứ số liệu:** `[CHỜ ĐIỀN: ghi rõ tử số/mẫu số lỗi nặng, lỗi chính, khoảng tin cậy Wilson 95%, số frame có E5/tổng frame quét, trích kết quả từ docs/qc5.html]`
- **Phân bổ mẫu & cách chọn frame:** `[CHỜ ĐIỀN: nêu số mẫu từng phần việc L1..LN và danh sách frame quét]`
- **Hành động tiếp theo:** `[CHỜ ĐIỀN: nếu Release -> bàn giao; nếu Hold -> bổ sung mẫu/phân xử ca chờ; nếu Rework -> sửa các lỗi nặng/chính đã liệt kê rồi kiểm lại]`
- **Người ký:** `[CHỜ ĐIỀN: TV1 / QA lead]`
