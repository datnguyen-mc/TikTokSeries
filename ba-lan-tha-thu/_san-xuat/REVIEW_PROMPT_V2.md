# Ba Lần Tha Thứ — Rà soát & Chuẩn hóa Prompt V2 (Step 5–15s · Tham chiếu clip trước · Giọng Bắc Hà Nội)

## 1. Tóm tắt chuẩn V2 sau khi nâng cấp

- **Quy mô:** 30 cảnh, **241 step** (giảm cắt vụn từ 418 shot 4s → **241 step liền mạch 5–15 giây**, giữ nguyên 100% lời thoại & toàn bộ tình tiết kịch bản).
- **Tham chiếu clip trước (`prev_clip_ref`):** **110/241 step** đính trực tiếp clip Video trước vào mục `Thành phần (Ingredients)` của Google Flow (`+` / `Thêm vào câu lệnh`) chung với Nhân vật + Đạo cụ + Bối cảnh (tổng luôn ≤ 7 thành phần).
- **Giọng Bắc Hà Nội 100%:** khóa đồng thời ở 2 lớp — (1) `Tuỳ chỉnh đặc điểm giọng nói` trong hồ sơ từng Nhân vật trên Google Flow và (2) tiêu đề + từng dòng `[DIALOGUE]` trong prompt.
- **Flow-only cảnh quay:** 100% khung hình sinh qua Google Flow; máy local (`_tools/ghep_phim.py`) chỉ ghép clip, chuẩn hóa `-14 LUFS` và chạy chuyển cảnh (`cut + l_cut`, `dissolve`, `dip_to_black`) theo `steps.json`.
- **Cổng kiểm tra tự động:** **0 lỗi, 25 cảnh báo** · Prompt dài nhất `02-S08` (5514 ký tự).
- **Quỹ tín dụng Flow (`x1`, `720p`):** toàn bộ 30 cảnh hết **~4,950 tín dụng** (3 tín dụng/s cho 5–10s, +6 tín dụng/s cho 11–15s), nằm gọn trong quỹ ~11.500 tín dụng.

## 2. Phân bổ theo 5 phần phim

| Phần | Số step (5–15s) | Tổng giây | Tín dụng Flow (x1) |
|---|---:|---:|---:|
| Phần 1 · Lần thứ nhất | 65 | 456s (7.6 phút) | 1,404 |
| Phần 2 · Lần thứ hai | 64 | 433s (7.2 phút) | 1,305 |
| Phần 3 · Lần thứ ba | 54 | 347s (5.8 phút) | 1,041 |
| Phần 4 · Lần thứ tư | 47 | 320s (5.3 phút) | 960 |
| Kết | 11 | 80s (1.3 phút) | 240 |

## 3. Lộ trình 11 step Mở đầu (Tua trước 3 step + Cảnh 01 · 8 step)

| Thứ tự | Step | Tên | Giây | Tín dụng | Tham chiếu clip trước | Chuyển ra (FFmpeg) |
|---:|---|---|---:|---:|---|---|
| 1 | `13-S03` | Chị mắng em đi | 6s | 18 | — | cut 0.0s / l_cut_bridge 0.25s |
| 2 | `13-S04` | Thảo đứng yên | 5s | 15 | BL2-13-S03 | cut 0.0s / l_cut_bridge 0.25s |
| 3 | `08-S06` | Mặt thật | 6s | 18 | — | dip_to_black 0.80s (Tua trước → 6 tháng trước) |
| 4 | `01-S01` | Nồi nước dùng, hớt bọt & rót nước ấm | 12s | 42 | — | dissolve 0.4s / crossfade 0.4s |
| 5 | `01-S02` | Đặt cốc nước đầu giường | 7s | 21 | BL2-01-S01 | dip_to_black 0.8s / fade 0.6s |
| 6 | `01-S03` | Quán kín bàn & Phong dẻo miệng | 11s | 36 | — | dissolve 0.35s / crossfade 0.35s |
| 7 | `01-S04` | Phở anh nấu ngon thế | 7s | 21 | BL2-01-S03 | cut 0.0s / l_cut 0.35s |
| 8 | `01-S05` | Thảo nghe hết · Gia truyền nhà ai · Kệ anh ấy | 8s | 24 | BL2-01-S01 | dissolve 0.4s / crossfade 0.4s |
| 9 | `01-S06` | Cô gái váy trắng & Dựng chân máy | 11s | 36 | BL2-01-S04 | cut 0.0s / l_cut_bridge 0.25s |
| 10 | `01-S07` | Cả nhà ơi · Quán siêu xinh | 8s | 24 | BL2-01-S06 | cut 0.0s / l_cut_bridge 0.25s |
| 11 | `01-S08` | Phong nhìn | 6s | 18 | BL2-01-S03 | dip_to_black 0.6s / fade 0.5s |

**Tổng đợt Mở đầu + Cảnh 01:** **11 step · 87 giây · 273 tín dụng Flow (x1)**.

