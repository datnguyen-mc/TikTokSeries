# Cái Lò Trong Bếp

Phim tâm lý gia đình, một căn nhà trong hẻm Sài Gòn, 16:9, thoại tiếng Việt giọng Nam. 11 cảnh, 263 shot hình + 3 clip tiếng, dựng xong khoảng 26:50 (mục tiêu kịch bản 27:30). Omni 1.2 Flash trên Google Flow.

Đọc theo thứ tự:
1. [KICH_BAN_GOC.md](KICH_BAN_GOC.md): kịch bản gốc, chép nguyên văn.
2. [CAU_CHUYEN.md](CAU_CHUYEN.md): tóm tắt, nhân vật, gài – trả, trục thời gian, các quyết định chuyển thể.
3. [NHAN_VAT_FLOW.md](NHAN_VAT_FLOW.md): 9 bộ đồ, 3 đạo cụ, 6 bối cảnh cần tạo trên Flow trước khi quay.
4. [kich-ban/README.md](kich-ban/README.md): bảng shot từng cảnh.
5. `film/v1/cNN/NN-SS.txt`: prompt từng shot, dán thẳng vào Flow.
6. [QUY_TAC_SAN_XUAT.md](QUY_TAC_SAN_XUAT.md): thiết lập Flow, cách soát, cách dựng, shorts.
7. [film/v1/REVIEW_HO_SO.md](film/v1/REVIEW_HO_SO.md): bản rà soát hồ sơ quay ngày 09/12 và các chỗ đã sửa.

Sửa kịch bản quay trong `_tools/build_phim.py`, rồi chạy từ thư mục `TikTokSeries`:

```bash
python3 cai-lo-trong-bep/_san-xuat/_tools/build_phim.py
```

Thư mục này là phần sản xuất. Thành phẩm để đăng nằm ở `../phim/full` và `../phim/shorts`.

Dự án Flow: "Cái Lò Trong Bếp" — https://flow.google.com/project/caca4780-251e-411a-8226-fe03a26f0929 (tài khoản Td0704).
