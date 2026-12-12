# Session · Day 24 · Nhóm 16

- Mã nhóm: Nhom16
- Lớp: K5-L2
- SEED: <coach cấp>
- SHA256 danh sách frame (vòng 1): d7b67582bf1ab8288d49578fcbc84f7c06250493098bedf1cd51b2627cde1022
- Gói frame: 30 frame s01f00–s01f29 (local/frames.txt)
- Ngày: <dd/mm/yyyy>

## Thành viên và vai phụ trách

Dùng mã vai trong mọi tệp (lịch, nhật ký, báo cáo).

| Mã | Vai phụ trách | Phần việc làm tác giả |
| --- | --- | --- |
| TV1 | Guideline owner, ký quyết định QC5 | L1 |
| TV2 | Script lead | L2 |
| TV3 | Lead: điều phối, gom audit, mẫu QC5, ghi số Gold | L3 |
| TV4 | Báo cáo script và member_report_v1 (sau buổi) | L4 |
| TV5 | gold_report, present.pdf, nộp bài (sau buổi) | L5 |

## Vòng 1 · Lịch chuyền (từ schedule.csv)

| Phần việc | Frame | T | K1 | K2 | Task ID CVAT |
| --- | --- | --- | --- | --- | --- |
| L1 | s01f00 s01f01 s01f02 s01f03 s01f04 s01f05 | TV1 | TV2 | TV3 | 46 |
| L2 | s01f06 s01f07 s01f08 s01f09 s01f10 s01f11 | TV2 | TV3 | TV4 | 38 |
| L3 | s01f12 s01f13 s01f14 s01f15 s01f16 s01f17 | TV3 | TV4 | TV5 | 32 |
| L4 | s01f18 s01f19 s01f20 s01f21 s01f22 s01f23 | TV4 | TV5 | TV1 | 61 |
| L5 | s01f24 s01f25 s01f26 s01f27 s01f28 s01f29 | TV5 | TV1 | TV2 | 48 |

- best_config.json dùng chung: score_thr 0.5, min_points 0 (PointPillars, Day 14)

## Vòng 2 · Lịch chuyền (từ schedule_r2.csv)

Giữ tác giả và frame, đổi chỗ K1/K2.

| Phần việc | T | K1 | K2 |
| --- | --- | --- | --- |
| L1 | TV1 | TV3 | TV2 |
| L2 | TV2 | TV4 | TV3 |
| L3 | TV3 | TV5 | TV4 |
| L4 | TV4 | TV1 | TV5 |
| L5 | TV5 | TV2 | TV1 |

## Thay đổi trong buổi

- Đơn đổi yêu cầu của coach (phút 145): Đơn A (phạm vi ≤ 30 m; sai số kích thước ±5% với Car/Truck/Bus và ±10% với Pedestrian/Cyclist)
- Đề xuất đã duyệt áp vào guideline v1: ĐX-01 (R-N16-05), ĐX-02 (R-N16-06), ĐX-03 (R-N16-02), ĐX-04 (Đơn A · R-N16-07)

## Chỉ số cá nhân chốt trước vòng 2

| Mã | Chỉ số (định nghĩa, đơn vị) | Vòng 1 | Mục tiêu vòng 2 | Vòng 2 |
| --- | --- | --- | --- | --- |
| TV1 | Số hộp xóa nhầm khi làm K1 (K2 phải thêm lại, nguồn K1) | 2 (L5) | 0 | |
| TV2 | Lỗi người kiểm ghi cho bản T của L2, trên 10 hộp | 0.24 (2/84) | 0 | |
| TV3 | | | | |
| TV4 | | | | |
| TV5 | Số hộp còn cờ `checks.py` trong bản T của L5 khi chuyền, trên 10 hộp | 0.95 (10/105) | 0.48 | |
