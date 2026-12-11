# Bát Cơm Chờ Mẹ — Báo Cáo QC & Kiểm Duyệt Bản FULL (27 cảnh · 262 shot · 25p51s)

*Hoàn thành: **11/12/2026***

## 1. Thông số kỹ thuật file xuất cuối cùng
- **File thành phẩm:** `bat-com-cho-me/phim/full/Bat_Com_Cho_Me_FULL.mp4`
- **Dung lượng:** `442,6 MB` (`+faststart`, phát trực tuyến ngay)
- **Thời lượng thực tế:** **`25 phút 51,62 giây`** (`1.551,62 s` · `321` đoạn gồm Tua trước 8s, Thẻ tựa phim `BÁT CƠM CHỜ MẸ`, thẻ `Hai tháng trước`, `27` thẻ mốc thời gian/bối cảnh, `26` nhịp đen chuyển cảnh `0,5s`, và đủ **`262/262` shot**)
- **Hình ảnh:** `H.264 (libx264 CRF 18)` · `1280×720 (16:9)` · `24 fps` · `yuv420p` · `0` viền đen sót (đã tự đo và crop đều)
- **Âm thanh:** `AAC 48 kHz stereo · 239 kbps` · chuẩn hoá hai lượt **`-16,1 LUFS` · `True Peak -0,9 dBFS` · `LRA 10,9 LU`** · độ lệch hình–tiếng **`0,000 s`** (khớp chính xác từng mẫu)

---

## 2. Tổng kết QC & chọn bản (`picks.json`: 262 / 262)

### Giai đoạn 1 (`01-01` → `14-01`, `112` shot — chi tiết trong `REVIEW_QC_canh01-14.md`)
- Đã kiểm tra `209` clip qua `11` bảng liên hệ, loại bỏ các bản lỗi (`06-09` lỗi chữ trên khung đầu, `10-06` sai cổng trường có chữ tiếng Việt, `03-09` sai áo sơ mi `AT2`, `06-10` sai hướng đi, `04-06` đầu thừa, `08-08` thiếu khăn xanh, `11-05`/`11-06` hành động chưa trọn).

### Giai đoạn 2 (`150` shot mới · `166` clip mới — `12` bảng liên hệ `review/qc_new/sheet_01..12.jpg`)
- **Độ phân giải & khung hình:** `166/166` đạt chuẩn `1280×720 (16:9)`, `0` lỗi mất tiếng, `0` khung hình đen/đứng hình, `0` watermark hay chữ hỏng trên biển hiệu.
- **Lựa chọn trực quan các shot có 2 bản (`x2`):**
  - `11b-07` → chọn `de5c31fc` (thoại kết thúc gọn tại `7,9s ≤ 8,6s`, hai khuôn mặt sắc nét).
  - `11b-10` → chọn `152f046f` (thoại gọn `7,5s ≤ 8,0s`, đúng gương mặt Anh Thật + Long trong tiệm).
  - `14-03` → chọn `ed6b9ce7` (khoảnh khắc cha con ôm nhau trong trạm xá ấm và gần cảm xúc hơn).
  - `14-04` → chọn `b0201c35` (thoại Na rõ và tròn câu `1,4–3,9s` trong khung cắt `4,2s`).
  - `14-11` → chọn `dedb826b` (biểu cảm Huệ khép mắt rơi nước mắt khi đọc sổ rõ và xúc động hơn).
  - `14b-02` → chọn `168605f4` (nhịp Huệ đang ngồi rồi đứng bật dậy khi bà Sáu tới khớp mạch diễn).
  - `14b-05` → chọn `979be4eb` (cả hai đối diện đứng thẳng đầy kịch tính trên hành lang).
  - `14b-07` → chọn `61eca670` (Anh Thật và bà Sáu đứng nói chuyện tự nhiên, giữ đúng cây gậy).
  - `14b-09` → chọn `89d4c1e3` (bà Sáu quay lưng bước đi dọc hành lang sạch nhịp kết cảnh).
  - `15-02` → chọn `863508b5` (hậu cảnh đèn neon phía sau sạch hơn, không vệt chữ nhiễu).
  - `15-05` → chọn `b3cb46a4` (ánh mắt cười khẩy của Long sắc lạnh và rõ thoại hơn).
  - `15b-02` → chọn `619bc9c9` (gương mặt chủ chợ xe khác hẳn Anh Thật, không bị giống mặt).
  - `17b-09` → chọn `70ebcd71` (Anh Thật đứng cười nhìn bé Bin cầm điện thoại chúc Tết sinh động hơn).
  - `17c-02` → chọn `a503653b` (bé Na ngồi bên phải khung đặt bát cơm cạnh lồng bàn xanh, khớp 100% trục nhìn sang `17c-03`).
  - `18-06` → chọn `3520e010` (mâm cơm 4 người rõ mặt cả 4 nhân vật, vị trí ghế khớp xuyên suốt `18-08`→`18-12`).
  - `18-12` → chọn `4b4da03f` (cú máy lùi chậm ra ngoài khung cửa gỗ mở rộng thành ô cửa vàng ấm giữa đêm làng cực đẹp).

---

## 3. Các tinh chỉnh dựng đã áp trực tiếp trong `_tools/ghep_phim.py`
1. **3 tinh chỉnh khung hình phát hiện qua soi bảng liên hệ (`spotcheck_3.jpg`):**
   - `07b-05`: bắt đầu từ `2,0s` (`cut=5,8s`) để loại bỏ hoàn toàn 1,5 giây đầu bị lặp bóng người ở tiền cảnh.
   - `11b-11`: cắt gọn tại `6,0s` (`nosmart`) để giữ 1 cú máy liền mạch ngoài phố chạng vạng, loại bỏ cú nhảy góc sang đêm ở cuối clip.
   - `15b-05`: lấy đoạn `5,6s–9,8s` (`cut=4,2s`) giữ cú máy rộng giàu cảm xúc khi Anh Thật đi bộ ra khỏi chợ xe cũ vào phố xám (còn thoáng đầu xe đỏ tiền cảnh).
2. **Nới điểm cắt chống hụt thoại (35 shot giai đoạn 2 + 5 shot giai đoạn 1):**
   - Toàn bộ các shot có thoại kéo quá điểm cắt gốc (như `11b-03` → `6,2s`, `14-11` → `6,8s`, `15-05` → `7,0s`, `16b-03` → `7,9s`, `17b-07` → `7,8s`, `17c-07` → `7,0s`…) đã được khóa `EDIT` trong `ghep_phim.py` để bảo toàn 100% từng âm tiết thoại tiếng Việt.
3. **Tua trước 8 giây (`COLD_OPEN`):** chỉnh điểm vào `13-03` từ `0,5s` sang `1,2s` (`1,2s–4,2s`) để giữ trọn câu gọi mẹ của bé Na ngay mở đầu phim.

---

## 4. Điểm kiểm duyệt khung hình toàn phim (`FULL_verify_16frames.jpg`)
- Đã trích xuất và đối chiếu trực tiếp 16 khung hình phân bố đều từ `00:01` đến `25:49` trên bản xuất cuối `Bat_Com_Cho_Me_FULL.mp4`: Tua trước, Thẻ tựa phim, Thẻ mốc thời gian, chuyển biến trang phục & ánh sáng xuyên suốt 4 hồi từ thu sang đông rồi mùa hoa gạo xuân đều sắc nét, không lỗi font tiếng Việt, không viền đen, không lệch khung.
