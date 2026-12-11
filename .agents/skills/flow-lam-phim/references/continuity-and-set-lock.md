# Continuity, Multi-Angle Set Plates & Anti-AI-Bug Protocol (Google Flow)

Tài liệu tham chiếu bắt buộc cho skill `flow-lam-phim` — đúc rút trực tiếp từ kiểm duyệt thực tế bằng mắt người xem trên phim dài tập dựng bằng Google Flow (`Omni 1.2 Flash`).

## 1. Quy tắc Bộ Ảnh Bối Cảnh Đa Góc (`Multi-Angle Set Plates`)
**Tuyệt đối không dùng 1 ảnh bối cảnh rộng duy nhất cho mọi góc máy trong cùng một phòng.** Trước khi tạo clip đầu tiên, mỗi không gian có cắt góc đảo chiều bắt buộc có tối thiểu **2–3 ảnh nền tham chiếu riêng (không chữ, không logo)**:
- **Plate A (`WIDE / FRONT`):** Góc thiết lập không gian và chiều chính (ví dụ: khán phòng nhìn lên sân khấu có phông nền sau lưng).
- **Plate B (`REVERSE`):** Góc đảo ngược 180° (ví dụ: từ sân khấu nhìn xuống khán phòng với tường, đèn và hàng ghế khách — **0% sân khấu hay phông sân khấu trong ảnh này**).
- **Plate C (`SEATED / GROUP ANCHOR` cho cảnh bàn đông người 3–6 người):** 1 ảnh chuẩn hóa vị trí cố định từng ghế ngồi quanh bàn cùng đúng số bộ bát đĩa cố định.

> **Lý do:** Nếu đính ảnh Plate A (có sân khấu/bàn trống) vào một clip quay ngược chiều, AI gần như chắc chắn sẽ nhét sân khấu trống ra sau lưng khán giả hoặc xóa sạch những người ngồi quanh bàn thành bàn đôi/bàn trống.

## 2. Quy tắc Bản Đồ 2D & Khóa Trục 180° (`Floor Plan + Axis Lock`)
Mỗi bối cảnh trong kịch bản phải ghi rõ 1 sơ đồ cố định trước khi viết prompt clip:
- **Đồ vật neo hướng bất biến:** Cửa ra vào bên nào, cửa sổ tường trái hay phải, đầu giường/đèn ngủ bên nào, ngăn kéo tủ quay hướng nào.
- **Vị trí màn hình cố định suốt cảnh:** Ai luôn ở **SCREEN-LEFT** (nhìn sang phải), ai luôn ở **SCREEN-RIGHT** (nhìn sang trái). Không đổi bên giữa cảnh trừ khi có một cú máy di chuyển (`blocking move`) thấy rõ nhân vật bước qua trước mặt máy quay.

## 3. Quy tắc Chống "Nhân Vật Bốc Hơi" Trong Cảnh Đông Người (`Cast Presence Lock`)
Khi cảnh đang có 3–5 nhân vật cùng ngồi một bàn hoặc đứng cùng phòng nhưng clip chỉ tập trung đối thoại 1–2 người:
1. **Cấm dùng cỡ cảnh trung rộng (`medium wide`)** làm lộ các ghế trống xung quanh.
2. **Bắt buộc dùng cận/trung cận hoặc OTS (`Tight MCU` / `Over-The-Shoulder`)** mô tả rõ bờ vai mờ / mép tay / mép đĩa của người ngồi kế bên ở viền khung hình.
3. Trong cảnh chuyển nhóm (nhân vật rời đi), bắt buộc thấy họ đứng dậy bước ra khỏi mép cửa thực ở cuối clip `N` trước khi vắng mặt ở clip `N+1`.

## 4. Máy Trạng Thái Đạo Cụ (`Prop State Machine`)
Mọi đạo cụ cốt truyện (đồng hồ đeo **đúng cổ tay trái/phải**, phong bì nguyên ↔ đã xé ↔ giấy bên trong, hộp quà, số lượng đĩa/ly trên bàn, túi xách) phải được ghi tường minh 2 mốc trong từng clip:
- **`PROP_START (0.0s)`:** Đạo cụ đang nằm ở tay nào, tình trạng nguyên vẹn hay đã mở/xé, đúng khớp giây cuối clip trước.
- **`PROP_END (cuối clip)`:** Trạng thái bàn giao chính xác sang clip sau. Tuyệt đối không để đạo cụ biến mất giữa chừng rồi tự tái sinh nguyên vẹn ở clip tiếp theo.

## 5. Khung 4 Dòng Khóa Cứng Bắt Buộc Trong Mọi Prompt Google Flow
```text
[CAMERA & AXIS LOCK]: 16:9 full-bleed, locked tripod, eye-level, [CAM-A / CAM-B], 180-degree rule: [A] strictly SCREEN-LEFT facing right, [B] strictly SCREEN-RIGHT facing left.
[SET & BACKGROUND LOCK]: Exact match to [SET PLATE NAME]. Background behind subject MUST show ONLY [đúng hậu cảnh theo chiều máy quay]. Strictly NO [vật cấm lọt vào hậu cảnh].
[CAST PRESENCE & WARDROBE LOCK]: [Danh sách nhân vật + đúng mã trang phục, màu áo, phụ kiện, cổ tay đeo đồng hồ + bờ vai người ngồi cạnh nếu là cảnh đông người].
[PROP & MOTION HANDOFF]: Start at 0.0s with [trạng thái đạo cụ & tư thế khớp cuối clip trước]. Action: [1 hành động tự nhiên]. End holding clean pose for next clip.
```

## 6. Cổng Kiểm Duyệt Bằng Mắt Khán Giả (Viewer-Eyes Gate)
Trước khi ghép bản master, bắt buộc xuất **contact sheet 6 khung/clip cho từng cảnh nguyên vẹn** và kiểm tra liên tục từ đầu đến cuối cảnh theo 5 câu hỏi:
1. **Không gian:** Cắt từ clip `N` sang `N+1` có bị dịch chuyển nhân vật (đang đứng trên sân khấu -> nhảy xuống sàn; đang đứng bếp -> ngồi sofa) hay lật gương căn phòng 180° không?
2. **Dàn diễn viên:** Có ai đang ngồi cùng bàn/phòng bỗng bốc hơi để lại bàn trống không?
3. **Phục trang & phụ kiện:** Màu vest/đầm, kiểu tóc, vòng cổ, kính, túi xách, đồng hồ trái/phải có đổi màu hoặc biến mất giữa chừng không?
4. **Đạo cụ:** Phong bì, giấy tờ, hộp quà, số lượng bát đĩa có tự nhân bản, biến mất hoặc tự lành lại không?
5. **Nhịp phim & âm thanh:** Có clip im lặng nào nhân vật đứng đơ quá lâu (>5–6s) hay giọng bị nhảy vùng miền / dính nhạc nền AI không?
