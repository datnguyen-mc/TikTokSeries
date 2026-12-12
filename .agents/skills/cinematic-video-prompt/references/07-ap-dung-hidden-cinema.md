# Áp dụng cho phim kênh Hidden Cinema (repo TikTokSeries · Google Flow)

_File bổ sung riêng cho kênh, không có trong bản gốc trên GitHub. Khi cập nhật skill từ GitHub, giữ lại file này và dòng trỏ tới nó ở đầu `SKILL.md`._

Phim của kênh là phim ngắn gia đình người thật Việt Nam, dựng trên Google Flow (Omni), 16:9 full frame, diễn tiết chế, ánh sáng có nguồn thật, "never CGI, never a video game, never an advertisement". Mỗi phim đã có khuôn prompt nhiều khối riêng: do `_tools` của phim sinh ra (`[LOOK] [PLACE] [CHARACTERS] [CAMERA] [ACTION] [DIALOGUE] [SOUND] [AVOID]`, bản EXTEND thêm `[CUT] [CONTINUITY] [BLOCKING] [END]`), hoặc khuôn 8 khối của skill `flow-lam-phim`. Skill này **không thay** khuôn đó: nó cấp từ vựng máy quay / ánh sáng / màu đúng nghĩa và các bài học lỗi model ở mục 8, đặt vào đúng khối.

## 1. Thứ tự ưu tiên khi hai bên nói khác nhau

1. Khuôn prompt và `[AVOID]` của chính phim đang làm.
2. Skill `flow-lam-phim` (khóa giọng theo tuổi, luật thoại/âm tiết, nối khung, realism gate, continuity).
3. Skill này (từ vựng + checklist).

Không dùng công thức một dòng phẩy ở mục 2, không trả kiểu "code block + 1 dòng giải thích" ở mục 7 khi đang ghi file clip. Hai mục đó chỉ dùng khi người dùng hỏi một prompt lẻ trong chat.

## 2. Đặt từ vựng vào khối nào

| Phần của skill | Khối trong prompt phim |
|---|---|
| Shot size, góc máy (3.1), ống kính (3.5) | `[CAMERA]`, hoặc từng dòng `Shot k` trong `[SHOT LIST]` |
| Chuyển động máy (3.2) | `[CAMERA]`: mỗi shot đúng 1 chuyển động (hoặc `locked off`) |
| Ánh sáng (3.3), thời tiết (3.9) | Khóa chung ở `[LOOK]`/`[STYLE]`; ánh sáng riêng của cảnh ở `Light:` trong `[PLACE]`/`[LIGHTING]` |
| Màu, chất phim, máy quay (3.5–3.7) | `[LOOK]`/`[STYLE]`, giữ y nguyên suốt một phim |
| Tư thế (3.11), cảm xúc (8.6), sự kiện (8.10) | `[ACTION]` / `[BLOCKING]` / `[TIMELINE]` |
| Chữ trên hình (8.9) | `[AVOID]` (khuôn đã có sẵn, giữ nguyên) |

## 3. Nên dùng (khớp chất phim kênh)

- **Cỡ cảnh / góc:** medium two-shot, medium close-up, close-up / reaction shot, over-the-shoulder reverse, three-quarter view, side profile, wide establishing shot (mở một cảnh mới), extreme close-up cho đạo cụ cốt truyện (phong bì, nhẫn, điện thoại úp, bàn tay).
- **Máy:** locked-off tripod (mặc định cho thoại), slow dolly in / slow push in (khoảnh khắc nhận ra), slow pull back to reveal (kết cảnh, cô đơn), gentle handheld drift (cãi vã, hoảng loạn), slow pan theo ánh mắt, rack focus (chuyển chú ý giữa hai người hoặc sang đạo cụ).
- **Ống kính:** 35mm (two-shot, thấy bối cảnh), 50mm (trung tính), 85mm (cận cảm xúc), shallow depth of field, khung qua vật tiền cảnh mềm (soft foreground framing).
- **Ánh sáng có nguồn thật:** window light, overcast daylight, practical lighting (đèn bàn, bóng sợi đốt tungsten 2700K, đèn tuýp), fluorescent hơi lạnh (bệnh viện, văn phòng), screen light on face, street lamp glare, golden hour / blue hour khi ngoài trời, dappled light.
- **Màu / chất phim:** true-to-life Vietnamese skin tones, muted hoặc desaturated warm, earth tones, fine 35mm film grain, gentle halation / Black Pro Mist. Hồi tưởng thêm faded film colors + lifted blacks.

## 4. Tránh (lệch chất phim kênh hoặc trái `[AVOID]` sẵn có)

- `8K`, `hyperdetailed`, `Unreal Engine 5 render`, `IMAX quality`, `photorealistic CGI`: kéo hình về CGI / game / quảng cáo.
- `studio lighting`, `softbox`, `strobe`, `beauty dish`, `high-key` kiểu quảng cáo.
- `teal and orange` đậm, `hyper-saturated`, `neon palette` (trừ khi trong khung có neon thật).
- Khung chính diện ngang mắt, máy đứng im nhìn thẳng mặt kiểu phỏng vấn. Combo "Video đào tạo / talking head" ở mục 4 SKILL.md **không** dùng cho phim kênh.
- Cú máy "khoe": crash zoom, whip pan, FPV drone, bullet time, barrel roll, 360 orbit, hyperlapse. `Dolly zoom` và `Dutch tilt` chỉ dành cho một nhịp sốc hoặc ác mộng, không dùng cho cảnh thoại.
- Lens flare mạnh, anamorphic flare: chỉ khi trong khung có nguồn sáng gắt thật (đèn pha xe, nắng ngược).

## 5. Combo theo loại cảnh hay gặp của kênh

| Cảnh | Cỡ / góc | Ánh sáng | Máy | Màu |
|---|---|---|---|---|
| Thoại gia đình căng (vợ–chồng, mẹ chồng–nàng dâu) | OTS reverses + MCU, giữ trục 180° | practical / window light trong nhà | locked-off; slow push in ở câu then chốt | muted warm, da thật |
| Phát hiện bí mật (tin nhắn, phong bì, nhẫn) | ECU đạo cụ → close-up phản ứng | nguồn gần có thật (màn hình, đèn bàn) | rack focus hoặc slow dolly in | trung tính, hơi lạnh |
| Sau cú sốc, cô đơn | wide, chủ thể nhỏ, negative space | overcast / blue hour | slow pull back | cool, desaturated |
| Hồi tưởng | MCU, soft focus nhẹ | golden hour / window light | static hoặc slow pan | faded film, lifted blacks, ấm |
| Cãi vã, đổ vỡ | medium → close-up | practical gắt, tương phản cao | gentle handheld drift | desaturated |
| Bệnh viện | MCU, side profile | fluorescent hơi lạnh + trời xám qua cửa sổ | locked-off | cool, clinical nhẹ |
| Đêm phố / xe buýt | MCU qua kính hoặc vật tiền cảnh | street lamp glare, practical ấm trên nền đêm xanh | slow dolly / handheld nhẹ | ấm–lạnh tách bạch, haze |
| Hòa giải, kết phim | medium two-shot → wide | golden hour / practical ấm | slow pull back to reveal | warm, soft |

Đây là điểm xuất phát, không phải luật: góc, ánh sáng, máy cuối cùng vẫn phải khớp ảnh bối cảnh và khung nối của clip trước.

## 6. Mục 8 áp vào khuôn phim

- **8.2 Cắt cảnh:** dòng đầu luôn nói rõ số shot + mốc cắt (`N shots, hard cuts only at X, Y`) hoặc `single continuous shot, no cuts`. Khuôn hiện tại đã làm đúng, giữ nguyên.
- **8.3 Đừng nhồi:** mỗi shot 1 hành động chính; clip 15 giây tối đa 3–5 nhịp; clip 5 giây 1 hành động.
- **8.4 Giờ cụ thể:** ghi giờ trong ngày (`around 4 PM, low warm sun`) giống nhau cho mọi clip của cùng cảnh để ánh sáng không nhảy.
- **8.5 Mặt trôi:** mỗi clip một bối cảnh; chép nguyên khối `[CHARACTERS]` vào mọi clip; luôn đính ảnh nhân vật và ảnh bối cảnh.
- **8.6 Cảm xúc:** viết thành chuỗi nhịp theo thứ tự (khựng nửa nhịp → tránh ánh mắt → nuốt khan → nói khẽ) kèm câu cấm cụ thể (`tears stay in her eyes and never fall, no smiling`). Khớp luật diễn tiết chế của kênh.
- **8.7 Đạo cụ, con vật, vật lạ:** tả hình dạng, màu, chất liệu từng phần thay vì chỉ gọi tên (giống bài học hộp bánh quy trong `flow-lam-phim`).
- **8.10 Sự kiện:** ghi VỊ TRÍ + GIÂY + KẾT QUẢ nhìn thấy (`at 4s the bedroom door on frame-right swings fully open`); viết điều muốn thấy, đừng chỉ ghi điều cấm.
- **Bản quyền:** không gọi tên phim, diễn viên, nhân vật có thật hay có bản quyền; tả thiết kế riêng.

## 7. Checklist bổ sung trước khi ghi file clip

- [ ] Mỗi shot: 1 cỡ cảnh + 1 góc + 1 chuyển động (hoặc locked-off); hai shot liền nhau khác cỡ cảnh.
- [ ] Ánh sáng có nguồn thật, khớp giờ và thời tiết với clip trước cùng cảnh.
- [ ] Không còn từ khóa nào ở mục 4.
- [ ] Cảm xúc là chuỗi nhịp + câu cấm; sự kiện có vị trí + giây + kết quả.
- [ ] Xong thì chạy bước kiểm tra của chính phim (vd `check_v2_prompt.py` của `flow-lam-phim` nếu clip dùng khuôn 8 khối).

Kênh khác trong repo (dọc 9:16, hoạt hình, cổ trang): dùng combo tương ứng ở mục 4 SKILL.md, khóa một phong cách cho cả series và nhắc lại phong cách ở từng khối quan trọng (8.8).
