# Bát Cơm Chờ Mẹ

Phim tâm lý gia đình vùng quê Bắc Bộ, 16:9 YouTube. 18 cảnh, 169 shot, dựng xong khoảng 12–13 phút. Gemini Omni 1.2 Flash.

Đọc theo thứ tự sau:
1. [CAU_CHUYEN.md](CAU_CHUYEN.md): câu chuyện, nhân vật, gài – trả, trục thời gian, dàn ý.
2. [NHAN_VAT_FLOW.md](NHAN_VAT_FLOW.md): tạo 18 bộ đồ và 10 đạo cụ trên Flow trước khi quay.
3. [kich-ban/README.md](kich-ban/README.md): bảng shot từng cảnh.
4. `film/v1/cNN/NN-SS.txt`: prompt từng shot, copy dán thẳng vào Flow.
5. [QUY_TAC_SAN_XUAT.md](QUY_TAC_SAN_XUAT.md): thiết lập Flow, các skill đã áp dụng, bài học cũ, cách soát và dựng.

Sửa kịch bản trong `_tools/build_phim.py`, rồi chạy `python3 bat-com-cho-me/_san-xuat/_tools/build_phim.py` từ thư mục `TikTokSeries`.

Thư mục này là phần sản xuất. Thành phẩm để đăng nằm ở `../phim/full` và `../phim/shorts`. Shot còn phải tạo: [film/v1/CON_LAI.md](film/v1/CON_LAI.md).

**Ghép phim:** chạy `python3 bat-com-cho-me/_san-xuat/_tools/ghep_phim.py norm` (lặp tới khi báo "còn 0") rồi `... concat`. Bản chọn nằm ở `film/v1/picks.json`. Đủ shot thì ra `phim/full/Bat_Com_Cho_Me_FULL.mp4`, chưa đủ thì ra bản dựng thử `film/v1/dung-thu/BCM_dungthu.mp4`.
