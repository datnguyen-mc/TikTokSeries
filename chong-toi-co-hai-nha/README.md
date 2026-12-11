# Chồng Tôi Có Hai Nhà — phim drama gia đình ~30 phút

- **Thể loại:** drama gia đình gay cấn, ngoại tình, nhiều lớp lật · 30 phần × 60 giây (122 clip × 15 giây) · 16:9 · Omni 1.2 Flash · thoại 100% nhân vật nói trên hình, giọng Bắc · không nêu tên địa danh.
- **Tài khoản Flow:** Td0704 (ULTRA). Ước tính 5.490 tín dụng cho 1 lượt render, chưa tính làm lại.
- **Logline:** Hạnh — kiểm toán viên — tìm thấy bức vẽ bút sáp "bố, mẹ và con trai" dưới ghế xe chồng. Lần theo 72 lần chuyển khoản, cô phát hiện chồng có ngôi nhà thứ hai với chính bạn thân của mình và một bé trai 5 tuổi. Cô không khóc, không làm ầm: cô kiểm toán cả gia đình. Và kết quả xét nghiệm cho thấy đứa bé không phải con chồng cô.

## Nhân vật
| Nhân vật | Vai |
|---|---|
| Hạnh, 34 | Vợ, kiểm toán viên. Điềm tĩnh, lạnh, chơi cờ chứ không cãi. |
| Đức, 38 | Chồng, giám đốc công ty xây dựng. Có "nhà thứ hai" sáu năm. |
| Thảo, 33 | Bạn thân của Hạnh, mẹ của Bin. Ngoài ngọt trong toan tính. |
| Phong, 40 | Đối tác của Đức — bố thật của Bin, rút ruột công ty qua công ty ma đứng tên Thảo. |
| Bà Liên, 63 | Mẹ chồng, trọng cháu đích tôn, biết và bao che nhà thứ hai. |
| Na, 8 | Con gái Hạnh — biết bí mật của bố từ một năm trước. |
| Bin, 5 | Con trai Thảo — đứa trẻ vô tội giữa ván cờ. |
| Quyên, 45 | Luật sư, bạn của Hạnh. |

## Ba hồi
1. **P1–P10 Phát hiện:** bức vẽ, chiếc tất khủng long, 72 lần chuyển khoản, bám đuôi trong mưa, Thảo mở cổng, Na biết từ trước, mẹ chồng bao che, sinh nhật Na — Bin gọi "Bố!", lấy mẫu ADN.
2. **P11–P20 Ván cờ:** căn nhà đứng tên mẹ chồng, đơn ly hôn, kết quả 0%, Phong ra từ cổng vàng lúc bình minh, công ty ma của Thảo, kế hoạch bỏ trốn, mẹ chồng ra mặt, Na bỏ đi trong mưa, lời thú nhận, phòng cấp cứu.
3. **P21–P30 Lật bàn:** Đức ký chuyển nhượng, Hạnh gom bằng chứng, lễ nhận cháu đích tôn, hộp quà đỏ, lật mặt Phong, người ở lại, chữ ký cuối cùng, một nhà.

## File
- `_v2/looks.py` — khuôn mặt, giọng, 27 bộ trang phục, 27 bối cảnh. `_v2/parts1-3.py` — 30 phần, 393 shot.
- `python3 _v2/build_v2.py` → `KICH_BAN_V2.md`, `SHOT_LIST_V2.md`, `NHAN_VAT_FLOW.md`.
- `python3 _v2/build_15s.py` → `flow_15s/pNN/NN-C.txt` (prompt dán Flow) + `flow_15s/manifest.json`.
