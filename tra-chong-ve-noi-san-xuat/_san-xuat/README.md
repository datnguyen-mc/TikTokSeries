# Trả Chồng Về Nơi Sản Xuất

Phim hài – tâm lý gia đình, 16:9 YouTube. 30 cảnh, 329 shot, dựng xong khoảng 28 phút. Gemini Omni 1.2 Flash.

Đọc theo thứ tự:
1. [CAU_CHUYEN.md](CAU_CHUYEN.md): câu chuyện, nhân vật, gài – trả, trục thời gian, dàn ý 30 cảnh, nhật ký rà soát.
2. [NHAN_VAT_FLOW.md](NHAN_VAT_FLOW.md): tạo 21 bộ đồ, 13 đạo cụ và 12 bối cảnh trên Flow trước khi quay.
3. [film/v1/CON_LAI.md](film/v1/CON_LAI.md): thứ tự tạo shot. **Đợt 0 trước:** 5 shot rủi ro để thử xem Flow có chặn chữ "đánh" không.
4. `film/v1/cNN/NN-SS.txt`: prompt từng shot, dán thẳng vào Flow. `NN-SS_b.txt`: thoại dự phòng nếu bị chặn.
5. [kich-ban/README.md](kich-ban/README.md): bảng shot từng cảnh. [film/v1/SHOTS.md](film/v1/SHOTS.md): toàn bộ shot, số giây, ảnh cần đính.
6. [DUNG_PHIM.md](DUNG_PHIM.md): tua trước, tiêu đề, thẻ chữ, câu chèn khi dựng, âm thanh, 11 shorts.

Thiết lập Flow, cách soát và các bài học cũ dùng chung với `bat-com-cho-me/_san-xuat/QUY_TAC_SAN_XUAT.md`. Tên trên Flow: `TC-<shot> · <tên>`.

Sửa kịch bản trong `_tools/` rồi chạy từ thư mục `TikTokSeries`:
`python3 tra-chong-ve-noi-san-xuat/_san-xuat/_tools/build_phim.py`
Script có cổng kiểm tra (người nói phải trong khung, tối đa 2 người nói, tối đa 7 ảnh, không động tay, thoại ≤ 10 giây). Kết quả ở `film/v1/KIEM_TRA.md`.

Sau mỗi đợt: ghép bản thử, chạy skill `review-phim`, ghi vào `film/v1/REVIEW.md`.

`_to_delete/` chứa 2 file prompt cũ của lần chạy đầu; xóa được.
