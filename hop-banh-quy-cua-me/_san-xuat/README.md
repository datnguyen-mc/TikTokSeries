# Hộp Bánh Quy Của Mẹ

Phim tâm lý gia đình, làng ven sông ngoại thành Hà Nội, 16:9 YouTube. 30 cảnh, khoảng 30 phút. Gemini Omni 1.2 Flash. Làm theo bốn đợt đúng bốn phần.

Đọc theo thứ tự sau:
1. [CAU_CHUYEN.md](CAU_CHUYEN.md): câu chuyện, nhân vật, gài – trả, trục thời gian, dàn ý 30 cảnh.
2. [NHAN_VAT_FLOW.md](NHAN_VAT_FLOW.md): tạo 17 bộ đồ, 16 đạo cụ và 11 ảnh bối cảnh trên Flow trước khi quay.
3. [kich-ban/README.md](kich-ban/README.md): bảng shot từng cảnh.
4. `film/v1/cNN/NN-SS.txt`: prompt từng shot, copy dán thẳng vào Flow. Đặt tên kết quả trên Flow `H1-<shot> · <tên>`.
5. `film/v1/KIEM_TRA.md`: kết quả cổng kiểm tra tự động.

Sửa kịch bản trong `_tools/build_phim.py`, rồi chạy `python3 hop-banh-quy-cua-me/_san-xuat/_tools/build_phim.py` từ thư mục `TikTokSeries` (thêm số cảnh nếu chỉ sinh lại vài cảnh). Thiết lập Flow, cách soát và dựng giống hệt [Bát Cơm Chờ Mẹ](../../bat-com-cho-me/_san-xuat/QUY_TAC_SAN_XUAT.md); mọi bài học ở đó áp dụng nguyên cho phim này.

**Khóa riêng của phim này (cổng kiểm tra tự báo lỗi):**
- Bà Hậu: tay phải yếu từ cảnh 02, chỉ dùng tay trái. Cảnh 02–13 chỉ phát ra tiếng "ư…". Từ cảnh 14 nói chậm, ngắt quãng (tốc độ thoại riêng 2,2 âm tiết/giây, prompt ghi rõ là chủ ý).
- Đôi khuyên vàng: có ở 01–14 và 30, mất ở 15–29 (bộ đồ BH4, BH3).
- Xe máy của Nghĩa bán ở cảnh 02, từ đó chỉ có xe đạp.

**Tiến độ:**
- **Luồng chính `v2.5 Set-Lock` (Google Flow `Omni 1.2 Flash · 15s đa góc máy`, chuẩn phát hành 25–30 phút):** **Đã hoàn thiện 100% 30/30 cảnh · 112 clip × 15 giây = 28 phút 00 giây thô (~27 phút 12 giây dựng không title)** tại [`film/v2/INDEX_FULL_PHIM.md`](film/v2/INDEX_FULL_PHIM.md) — đạt **112/112 `PASS` (`0` lỗi, `0` cảnh báo)** trên cả `check_v2_prompt.py` lẫn [`_tools/audit_set_lock.py`](_tools/audit_set_lock.py), kèm đủ **32 tệp ảnh tham chiếu sạch 0 chữ** (bao gồm **8 ảnh bối cảnh đa góc `Plate B/C`**) gom sẵn trong [`refs/UPLOAD_TO_FLOW/`](refs/UPLOAD_TO_FLOW/) và script dựng [`_tools/ghep_v2_full.py`](_tools/ghep_v2_full.py). Hiện đã gen `P1-01` → `P1-04`, còn `108` clip để gen cuốn chiếu trên Flow.
- **Luồng cũ `v1` (`build_phim.py`, shot ngắn 4–10s):** dừng lưu trữ ở Phần 1 (cảnh 01–06, 80 shot, ~5,5 phút).

Khi đăng YouTube nhớ bật "Nội dung bị thay đổi hoặc tổng hợp: Có".
