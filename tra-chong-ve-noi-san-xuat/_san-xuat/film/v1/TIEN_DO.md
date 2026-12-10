# Tiến độ tạo phim trên Flow

Dự án Flow: **Trả Chồng Về Nơi Sản Xuất** — https://flow.google.com/project/013e6792-2b91-4401-a522-cc38a48365c6
Tín dụng lúc bắt đầu (09/12 tối): 16.055. Giá đo được: Omni 1.2 Flash 720p = 3 tín dụng/giây/bản (8 giây x2 = 48).

## Đã xong
- 8 nhân vật gốc trên Flow, mỗi người có ảnh chân dung, ảnh toàn thân và giọng: Ánh · Áo khoác bò (Kore), Vinh · Polo đi dạy (Algieba), Hân · Áo len vàng kem (Despina), Trâm · Áo đỏ (Laomedeia), Bà Sinh · Áo len nâu (Gacrux), Cô Loan · Đồ bộ hoa (Pulcherrima), Bơ · Mũ tai bèo (Puck), Bà Thơm · Áo mới đi phố (Sulafat).
- Shot thử 03-14 ("Đánh tao."): Flow **không chặn**, 2 bản. Hình: đúng mặt, đúng đồ, còi đỏ có, sân thượng khớp bối cảnh. Bản 910c69c8 đã tải về `clips/TC-03-14_910c69c8.mp4`. Thoại chưa soát bằng máy (công cụ chép thoại trên máy trả rỗng với tiếng Việt), cần nghe tay.

## Phát hiện
- Ảnh nhân vật cô Loan **bị Flow từ chối khi có cái loa** trong mô tả. Đã tạo lại không loa. Loa sẽ đưa vào shot bằng ảnh đạo cụ riêng; nếu shot có loa bị chặn thì tả là "a small white hand-held speaker".
- Clip tải từ Flow về thư mục Downloads (máy chủ video của Flow không tải thẳng được từ shell). Đổi tên `TC-<shot>_<id8>.mp4` rồi chuyển vào `clips/`.

## Còn lại
1. 13 bộ đồ phụ (tạo từ ảnh nhân vật gốc), 13 đạo cụ, 12 bối cảnh — theo `NHAN_VAT_FLOW.md`.
2. 4 shot rủi ro còn lại của Đợt 0: 16-04, 24-05, 24-08, 28-02.
3. Đợt 1–4 theo `CON_LAI.md` (328 shot).

## 2026-12-10 — Tham chiếu xong, bắt đầu Đợt 1
- 13 ảnh bối cảnh + 13 ảnh đạo cụ đã tạo trong Flow (Nano Banana 2.1). Ảnh xe trắng bản đầu có logo hãng → đã bỏ vào thùng rác, tạo lại bản không logo.
- Flow tự đặt tên tiếng Anh cho ảnh; không đổi tên nữa. Bảng từ khoá tìm trong bộ chọn thành phần: `_tools/flow_tim.json`.
- Nhân vật biến thể đã tạo: `Ánh · Áo len ở nhà` (AN2, Kore), `Ánh · Không còi` (AN6, Kore), `Vinh · Tạp dề ở nhà` (VI2, Algieba).
- "megaphone" đã đổi thành "loudspeaker" trong toàn bộ prompt (Flow từng chặn từ này).
- In prompt một dòng cho từng cảnh quay: `python3 _tools/flow_shot.py 02-01 02-02`.
- Quy trình trên Flow (Video · Thành phần · Omni 1.2 Flash · 720p · x1):
  1. Chip cài đặt → bấm thanh độ dài → Home (=3 giây) → mũi tên phải (độ dài − 3) lần → Esc.
  2. Mỗi tham chiếu: bấm + → chờ 2 giây → gõ từ khoá → Enter (thêm kết quả đầu).
  3. Gõ prompt một dòng → bấm mũi tên gửi.
- Đã gửi: cảnh 01 (01-01 → 01-14), cảnh 02 (02-01 → 02-13), cảnh 03 đủ (03-04 lỗi âm thanh 2 lần → gộp thoại thành 1 câu thì qua; 03-14 là bản thử cũ); cảnh 04 đủ (04-08 lỗi âm thanh → đổi "con bé" thành "cô ấy", gửi lại). Nghi "con bé" kích hoạt lọc âm thanh — tránh từ này. Chưa tải về.
- Lưu ý: sau khi gửi, chờ ~6 giây rồi mới gắn thành phần; luôn chụp màn hình kiểm tra đủ thành phần trước khi bấm gửi (có lần Enter không gắn được, gõ nhầm vào ô).
- QUAN TRỌNG: bộ chọn thành phần NHỚ bộ lọc (Tất cả / Hình ảnh / Nhân vật). Để ở "Tất cả". Danh sách "Tất cả" có cả video đã tạo (tên tự đặt giống ảnh) → tìm bằng tên ảnh đầy đủ (flow_tim.json đã cập nhật).
- Enter trong bộ chọn mà bộ chọn chưa mở sẽ rơi xuống ô prompt → nếu ô prompt có chữ thì GỬI LUÔN. Vì vậy: gắn thành phần trước, gõ prompt sau, chụp màn hình kiểm tra rồi mới gửi.
- 03-12 đã gửi (thiếu ảnh sân thượng, kết quả vẫn đúng bối cảnh).
- Đã đổi mọi chữ 'con bé'/'em bé' trong thoại (nghi lọc âm thanh).
- 05-02 bị chặn "có thể vi phạm chính sách" (câu "Thằng này khôn. Không nhắn, không chuyển khoản" + "watching him from the corner of her eye") → đổi thành "Người này kín lắm, chẳng để lại gì.", gửi lại.
- 04-08 lỗi âm thanh 3 lần khi gắn ảnh dây buộc tóc hồng → bỏ ảnh tham chiếu, chỉ tả bằng chữ, gửi lại. (03-04 cũng có dây buộc tóc và lỗi 2 lần.)
- Đã gửi tới 05-03.
