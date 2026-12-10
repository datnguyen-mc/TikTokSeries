# Trả Chồng Về Nơi Sản Xuất — Kế hoạch dựng

*Sinh bởi `_tools/build_phim.py`.*

## Thứ tự

1. **Tua trước (≈8 giây):** 28-02 → 03-10 → 26-11 (cắt ngắn mỗi shot còn 2–3 giây), màn đen, thẻ chữ *Bảy ngày trước*.
2. Cảnh 01–30 đúng thứ tự. Tiêu đề **TRẢ CHỒNG VỀ NƠI SẢN XUẤT** đặt sau 01-03 (câu loa phường), màn đen 2 giây.
   Mỗi shot có thoại: giữ thêm 0.8 giây phản ứng sau câu cuối (đã tính trong cột *Dùng*).
3. Thẻ chữ đầu cảnh theo cột *Thẻ chữ* dưới đây (chỉ hiện khi đổi ngày). Thẻ *Còn năm ngày* sau 06-09.
4. Thẻ kết sau 30-17: *Ví mới bị giật. Chồng thì tự đi.*

## Thẻ chữ

| Trước shot | Thẻ |
|---|---|
| 03-01 | NGÀY 1 |
| 06-01 | NGÀY 2 |
| 08-01 | NGÀY 3 |
| 11-01 | NGÀY 4 |
| 16-01 | NGÀY 5 |
| 20-01 | NGÀY 6 |
| 24-01 | NGÀY 7 |
| 30-01 | MỘT THÁNG SAU |

## Chèn tiếng khi dựng

| Sau shot | Người | Câu | Cách làm |
|---|---|---|---|
| 10-07 | Trâm (giọng Flow Laomedeia) | Anh ơi, cái nhà anh hứa sang tên, bao giờ xong? | Lấy từ một clip của Trâm có câu này hoặc tạo bằng cùng giọng; lọc băng hẹp như loa điện thoại, đặt dưới tiếng nước chảy |

## Âm thanh

- Giọng loa: thêm méo nhẹ (lọc băng 300–3.400 Hz, bão hòa nhẹ, vang ngắn) cho các câu nói vào loa: 01-03, 23-01, 28-02, 28-03, 30-12, 30-17.
- Nhạc: lót nhẹ dưới thẻ chữ và các nhịp lớn (03-08, 12-06, 16-12, 20-12, 24-09, 28-10, 30-17). Nhạc và tiếng môi trường hạ 12–15 dB khi có thoại (fk-sound-design §3).
- Master: −14 LUFS, đỉnh −1 dBTP, LRA 7–10 (fk-sound-design §5): `loudnorm=I=-14:LRA=7:TP=-1.0`.
- Thẻ NGÀY 1–7 và MỘT THÁNG SAU làm như bumper 3,5 giây (fk-cinematic-transitions §2): nền đen #08080A, chữ serif vàng #E6C280, zoom chậm 1.0→1.04, vào/ra từ đen 0,8 giây, lót tiếng trầm 40–60 Hz.
- Còi: 01-02, 23-09, 24-07 giữ tiếng gốc; nếu clip không có tiếng còi thì chèn.

## Soát

Sau mỗi đợt: ghép bản dựng thử của đợt đó, chạy skill `review-phim`, ghi kết quả vào `film/v1/REVIEW.md` theo bảng của skill. Sửa xong mới sang đợt sau.

## Shorts (cắt từ bản dựng)

1. **Hội có ba không** · 01-02 → 01-12
2. **Anh ấy đẹp trai chị nhỉ?** · 03-07 → 03-14
3. **Chồng dạy vợ cách bắt chính mình** · 05-02 → 05-11
4. **Chỗ này phòng em bé** · 07-02 → 07-07
5. **Vì chị là vợ. Không có chữ cũ** · 12-04 → 13-08
6. **Em có bệnh rồi, Ánh ạ** · 15-01 → 15-08
7. **Chồng ngồi trong xe xem** · 16-02 → 16-13
8. **Riêng. Cho ba đứa** · 19-04 → 20-17
9. **Em cũng không nhận!** · 24-05 → 26-17
10. **Tôi đẻ ra, tôi nhận** · 28-02 → 29-05
11. **Nơi sản xuất nghe** · 30-13 → 30-17
