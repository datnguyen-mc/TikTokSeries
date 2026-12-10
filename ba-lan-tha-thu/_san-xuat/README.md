# Ba Lần Tha Thứ

Phim tâm lý gia đình, Hà Nội hôm nay, 16:9 YouTube. 30 cảnh, 418 shot, dựng xong khoảng 32 phút (31,3 phút hình, cộng tua trước, tiêu đề, thẻ chữ). Gemini Omni 1.2 Flash.

*Ba lần tha thứ để giữ. Lần thứ tư, tha thứ để đi.*

Đọc theo thứ tự sau:
1. [CAU_CHUYEN.md](CAU_CHUYEN.md): câu chuyện, nhân vật, bộ mặt nạ của Trà, gài – trả, trục thời gian, dàn ý 30 cảnh.
2. [NHAN_VAT_FLOW.md](NHAN_VAT_FLOW.md): tạo 8 người (26 bộ đồ), 11 đạo cụ và 12 bối cảnh trên Flow trước khi quay.
3. [kich-ban/README.md](kich-ban/README.md): bảng shot từng cảnh, có máy quay, hành động và thoại.
4. `film/v1/cNN/NN-SS.txt`: prompt từng shot, copy dán thẳng vào Flow.
5. [film/v1/CON_LAI.md](film/v1/CON_LAI.md): bảng theo dõi tạo tay, điền cột Trạng thái.
6. [QUY_TAC_SAN_XUAT.md](QUY_TAC_SAN_XUAT.md): thiết lập Flow, quy tắc riêng của phim này, cách soát và dựng.
7. [REVIEW_KICH_BAN.md](REVIEW_KICH_BAN.md): kết quả review toàn bộ hồ sơ trước khi quay (09/12), những gì đã làm lại.

Sửa kịch bản trong `_tools/build_phim.py`, rồi chạy `python3 ba-lan-tha-thu/_san-xuat/_tools/build_phim.py` từ thư mục `TikTokSeries`. Thêm số cảnh nếu chỉ muốn sinh lại prompt của vài cảnh, ví dụ `... build_phim.py 13 28`.

Thư mục này là phần sản xuất. Thành phẩm để đăng sẽ nằm ở `../phim/full` và `../phim/shorts`.
