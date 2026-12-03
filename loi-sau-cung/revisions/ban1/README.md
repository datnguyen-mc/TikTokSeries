# Dự án phim: LỜI SAU CÙNG — bản 1

*Phim chính kịch hư cấu · 31 cảnh · ~416 shot · 38 phút 10 giây (≈ 38:50 khi có thẻ mở, thẻ kết) · 100% thoại trên hình, giọng Bắc, không lời dẫn.*

**Tagline:** *Mẹ đặt tên tôi là Tín.*

> Được mẹ, một bà bán xôi đầu ngõ, đặt tên là Tín để nhớ rằng "mất chữ tín là mất hết", chàng trai xây cả một đế chế thanh toán từ niềm tin của người khác, rồi đem chính cái tên ấy ra bán. Hai mươi bảy năm sau, trước vành móng ngựa, anh có một lần để nói lời sau cùng.

**⚠ Phim hoàn toàn hư cấu.** Đọc mục đầu của `CAU_CHUYEN.md` trước khi làm tiêu đề, thumbnail, mô tả, hashtag: không gắn tên, ảnh, công ty, chương trình hay vụ án ngoài đời vào phim.

## Đọc theo thứ tự này

| File | Nội dung |
|---|---|
| `CAU_CHUYEN.md` | Lưu ý hư cấu, logline, vì sao phim sẽ lan, nhân vật, thế giới trong phim, đồng hồ 27 năm, dàn ý 31 cảnh, gài – trả, đạo cụ xuyên phim, quy tắc sản xuất, chi phí |
| `KICH_BAN.md` | **Kịch bản đủ 31 cảnh:** thời lượng, thời điểm, bối cảnh, nhân vật + mã bộ đồ, liên tục, cảnh báo Flow, hành động, thoại, câu treo |
| `NHAN_VAT_GOC.md` | Hồ sơ 9 nhân vật chính và vai phụ: muốn – cần – sợ – bí mật, cách nói, xưng hô, câu dấu ấn; bảng 36 bộ đồ |
| `_check.py` | `python3 _check.py .` — kiểm tổng thời lượng, tải thoại từng cảnh, câu thoại quá dài, tuổi nhân vật (≥ 18), mã bộ đồ, tên và thương hiệu có thật |

## Sau khi duyệt kịch bản sẽ làm

| File | Nội dung |
|---|---|
| `KICH_BAN_CHI_TIET.md` | Phân cảnh từng shot (~416): cỡ cảnh, hành động, thoại, sắc thái |
| `_tools/data.py`, `_tools/build.py` | Nguồn duy nhất; sinh prompt `film/cNN/NN-SS.txt`, `film/shots.json`, `SHOTS.md` và tự kiểm lỗi |
| `NHAN_VAT_FLOW.md` | Prompt 36 bộ đồ nhân vật và 21 bối cảnh |
| `DAO_DIEN.md` | Ống kính, màu, âm thanh, lịch nhạc, khớp hình, mẹo Flow |
| `TRAILER_SHORTS.md` | Teaser, trailer, shorts, caption, lịch đăng |

**Ước tính:** ≈ 2.700 giây cần tạo × 3 credit/giây ≈ 8.100 credit; cộng 15% làm lại ≈ 9.300 credit. Nên render 5 cảnh tòa và Hồi 1 trước.
