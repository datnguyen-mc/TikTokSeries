# Tổng Tài Vì Gái Mất Trắng (25 Cảnh, 59 Clips × 15s = 14 Phút)

- **Không có người dẫn chuyện:** 100% lời thoại do nhân vật nói trên hình — cả 59 clip là thoại khớp khẩu hình. Giọng gốc của mỗi nhân vật (tuổi, chất giọng, giọng Sài Gòn) giữ nguyên văn ở mọi clip để Omni không đổi người nói.
- **Nhịp giọng theo cảnh:** mỗi lượt thoại có nhịp riêng nối sau giọng gốc — **nhanh** (cãi vã, hoảng hốt, rượt đuổi, khoe khoang; tốc độ ×1.2), **vừa** (trò chuyện thường), **chậm** (xúc động, thú nhận, câu chốt lặng người; tốc độ ×0.9). Khung thoại tính theo nhịp nên câu chậm ít chữ hơn. Cả phim: 46 lượt nhanh, 67 lượt vừa, 59 lượt chậm.
- **Thoại nhân vật (Lip-Sync):** clip thoại chỉ mô tả giọng của người nói, không có người dẫn chuyện; mặt và môi người nói luôn thấy rõ.
- **Mật độ:** 59 clips × 15s, tất cả là clip thoại (1 clip có hai lượt thoại); lời nói nằm trong khung riêng bắt đầu từ 0.4s (xem cột *Khung thoại*).
- **Cách tạo trên Flow (runner tự chọn):** 5 clip nối khung cuối (Frames — cùng bối cảnh, không có nhân vật mới), 54 clip ảnh nhân vật (Ingredients), 0 clip chỉ text. Tắt nối khung: `FLOWKIT_CHAIN_LAST_FRAME=0`.
- **Hậu kỳ runner:** không có clip VO nên runner không tăng tốc giọng clip nào; tốc độ nói nằm trong prompt (nhịp từng lượt) để khớp khẩu hình.
- **Màu phim & ánh sáng:** Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.
- **Nguồn dữ liệu:** `PHAN_CANH_OMNI.json` → `python3 flowkit/scripts/build_omni_horror_prompts.py tong-tai-vi-gai-mat-trang` sinh lại toàn bộ clip, README, kịch bản.

## Danh Sách 25 Cảnh (59 Clips × 15s)

| Cảnh | Tiêu Đề | Thời Gian | Đường Dẫn |
|---|---|---|---|
| **Cảnh 01** | Ngày Bị Đuổi Khỏi Nhà | Chiều mưa, trước biệt thự Thảo Điền (00:00–01:00) | [`canh-01/`](canh-01/README.md) |
| **Cảnh 02** | Phiên Livestream Năm Trăm Triệu | Sáu tháng trước, văn phòng tổng giám đốc (01:00–02:00) | [`canh-02/`](canh-02/README.md) |
| **Cảnh 03** | Kỷ Niệm Mười Lăm Năm | Tối, phòng ăn biệt thự (02:00–03:00) | [`canh-03/`](canh-03/README.md) |
| **Cảnh 04** | Căn Penthouse Đứng Tên Em | Đêm, penthouse nhìn ra sông Sài Gòn (03:00–04:00) | [`canh-04/`](canh-04/README.md) |
| **Cảnh 05** | Mẹ Chồng Đứng Về Phía Con Trai | Chiều, phòng ăn biệt thự (04:00–05:00) | [`canh-05/`](canh-05/README.md) |
| **Cảnh 06** | Đơn Ly Hôn Trên Bàn Ăn | Tối, phòng ăn biệt thự (05:00–06:00) | [`canh-06/`](canh-06/README.md) |
| **Cảnh 07** | Chú Tư Bị Đuổi | Sáng, văn phòng tổng giám đốc (06:00–07:00) | [`canh-07/`](canh-07/README.md) |
| **Cảnh 08** | Linh Gặp Tiểu Tam | Chiều, trung tâm thương mại (07:00–08:00) | [`canh-08/`](canh-08/README.md) |
| **Cảnh 09** | Thẩm Mỹ Viện Của Em | Tuần sau, penthouse (08:00–09:00) | [`canh-09/`](canh-09/README.md) |
| **Cảnh 10** | Phú Quốc Đúng Ngày Ký Hợp Đồng | Hoàng hôn, du thuyền Phú Quốc và phòng họp công ty (09:00–10:00) | [`canh-10/`](canh-10/README.md) |
| **Cảnh 11** | Hợp Đồng Đổ Vỡ | Hôm sau, văn phòng tổng giám đốc (10:00–11:00) | [`canh-11/`](canh-11/README.md) |
| **Cảnh 12** | Tiền Đứng Tên Em | Tối, penthouse (11:00–12:00) | [`canh-12/`](canh-12/README.md) |
| **Cảnh 13** | Hành Lang Toà Án | Tháng sau, hành lang toà án (12:00–13:00) | [`canh-13/`](canh-13/README.md) |
| **Cảnh 14** | Niêm Phong | Chiều mưa, trước biệt thự Thảo Điền (quay lại cảnh mở đầu) (13:00–14:00) | [`canh-14/`](canh-14/README.md) |
| **Cảnh 15** | Phòng Trọ Mười Hai Mét | Đêm, phòng trọ trong hẻm và tiệm cầm đồ (14:00–15:00) | [`canh-15/`](canh-15/README.md) |
| **Cảnh 16** | Tiểu Tam Đá Tổng Tài | Tối mưa, hành lang trước penthouse (15:00–16:00) | [`canh-16/`](canh-16/README.md) |
| **Cảnh 17** | Mẹ Chồng Gõ Cửa Phòng Trọ | Đêm mưa, dãy phòng trọ (16:00–17:00) | [`canh-17/`](canh-17/README.md) |
| **Cảnh 18** | Gánh Cơm Đầu Hẻm | Sáng sớm, đầu hẻm (17:00–18:00) | [`canh-18/`](canh-18/README.md) |
| **Cảnh 19** | Livestream Thật | Chiều và sáng hôm sau, gánh cơm đầu hẻm (18:00–19:00) | [`canh-19/`](canh-19/README.md) |
| **Cảnh 20** | Chính Thất Của Người Khác | Sáng, penthouse (19:00–20:00) | [`canh-20/`](canh-20/README.md) |
| **Cảnh 21** | Tổng Tài Đi Giao Hàng | Trưa, đường phố và quán cơm của Diệp (20:00–21:00) | [`canh-21/`](canh-21/README.md) |
| **Cảnh 22** | Xin Về | Chiều tàn, quán cơm vắng khách (21:00–22:00) | [`canh-22/`](canh-22/README.md) |
| **Cảnh 23** | Livestream Ba Người Xem | Nửa đêm, phòng trọ rẻ tiền của Tuyết (22:00–23:00) | [`canh-23/`](canh-23/README.md) |
| **Cảnh 24** | Sinh Nhật Bống | Chủ nhật, tối, căn nhà nhỏ thuê mới (23:00–24:00) | [`canh-24/`](canh-24/README.md) |
| **Cảnh 25** | Nhà Nhỏ Đủ Người Ăn Cơm | Một năm sau, quán cơm thứ ba và căn nhà nhỏ (24:00–25:00) | [`canh-25/`](canh-25/README.md) |
