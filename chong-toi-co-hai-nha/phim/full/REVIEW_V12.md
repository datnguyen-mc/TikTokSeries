# Rà FULL V11 và bản xuất V12 · Chồng Tôi Có Hai Nhà

Giải mã đủ 41.289 khung của V11 (24 fps). Rà 30 phần theo từng cú máy trên bảng khung hình, phóng to các điểm nghi ngờ, dò tự động khung chớp (một khung lạ chen giữa hai cú) và đối chiếu lời thoại với hình. Mốc ghi theo đồng hồ phát của file full (phút:giây.mili-giây), kèm số khung đếm từ 0: khung N bắt đầu ở giây N/24. V12 giữ nguyên số khung và mốc của V11, nên mốc dùng chung cho hai bản.

## Đã sửa trong V12

| Mốc · khung | Lỗi ở V11 | Sửa trong V12 |
|---|---|---|
| **02:03.333–02:07.875** · khung 2960–3068 · P03 | Góc nhìn từ xe Hạnh. SUV tối màu của Đức chạy trước, khoảng 02:05.3 hiện ra một xe trắng, 02:06.7 xe tối biến mất, xe trắng quay đầu bật đèn pha về phía máy. Xe đổi hình, đổi màu. | Tạo lại trên Flow: SUV tối chạy thẳng rồi rẽ phải, không còn xe trắng. [Take Flow](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/09c3f569-f7eb-44a4-9974-ed5bee4aef0f) |
| **04:52.250–05:07.250** · khung 7014–7373 · P06 | Bím tóc Na nằm vai trái ở hai cận Na **04:55.208–05:00.208** (khung 7085–7204) và **05:03.167–05:07.250** (khung 7276–7373). Cú **04:41.917–04:45.875** (khung 6766–6860) và cảnh bếp P05 bím nằm vai phải. Cụm 4 cú này còn qua trục: Hạnh nhìn sang phải, Na nhìn sang trái, ngược cú trước và cú sau. | Đã thử tạo lại trên Flow hai cách. Omni sửa video ([take](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/2db8d328-74e4-470a-8a43-f4753770a055)) trả về bím không đổi. Nano Banana sửa khung hình thì Flow từ chối vì là ảnh trẻ em. Vì vậy lật gương cả cụm Hạnh – Na – Hạnh – Na (15,000 s): bím về vai phải, hai người nhìn đúng trục với cú trước và sau. Khung không có chữ, lời thoại giữ nguyên. Nốt ruồi của Hạnh vốn đã đổi chỗ giữa các cú nên lật không tạo lỗi mới. |
| **08:09.083–08:13.125** · khung 11738–11834 · P09 | Khủng long trên thảm màu xanh lá tươi. Sang **08:13.125** trong tay Hạnh lại là T-rex xám ô liu. | Tạo lại trên Flow, Omni sửa từ [take 7e4f86a4](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/7e4f86a4-43e8-48ed-88a3-fb8b491e0136): khủng long xám kaki khớp cú sau, tay Hạnh nhặt trọn lên. File Flow `Hand_picks_up_dinosaur_toy_c7c29944.mp4`. |
| **18:22.917** · khung 26470 · P20 | Một khung chớp Phong chen giữa cú chân bước và cú hành lang. | Thay bằng khung 26469 của cú chân bước. |
| **18:44.500** · khung 26988 · P20 | Một khung chớp Đức áo khoác xanh cầm thú bông chen giữa cận Phong và cú Đức ở hành lang. | Thay bằng khung 26987 của cận Phong. |
| **19:49.583–19:53.542** · khung 28550–28644 · P21 | Cận tay Đức ký trên bìa kẹp giấy nâu đặt trên gờ bê tông, trong khi **19:34.583–19:44.583** (khung 28190–28429) tập hồ sơ da đen mở trên nắp xe. | Tạo lại trên Flow: tay áo sơ mi xanh nhạt, đồng hồ thép mặt xanh, ký vào tập hồ sơ da đen trên nắp xe. Bỏ hai bản thử trước: [bản 1](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/c9d16c4f-1b32-4fa2-a819-86726543ed2b) vẫn ký trên gờ bê tông, [bản 2](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/d08b130e-e14d-49af-a0bb-955310bd6d03) có vòng vàng của Phong và logo VTV ở giây 3,6. Bản dùng đã soi từng khung, không chữ, không logo. [Take Flow](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/918804f3-8b6f-4bea-9151-88cf9f1f55b6) |
| **20:57.667–21:02.375** · khung 30184–30296 · P22 | Hạnh đứng cài cúc áo, phía sau có một người đàn ông lạ ngồi bàn luật sư cạnh búa gỗ. Người ở tiền cảnh tóc đen, trong khi Quyên tóc bạc. | Tạo lại trên Flow: bỏ người đàn ông, tiền cảnh là Quyên tóc bạc. Tính lại hoà hình **21:02.375–21:02.875** (khung 30297–30308) sang cú phong bì đỏ để không còn bóng người lạ. [Take Flow](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/a9ad34c7-5366-4dd4-af05-5d0a07b1e200) |
| **21:44.167** · khung 31300 · P23 | Một khung chớp hộp đỏ chen giữa cú Hạnh và Na trên sofa với cận tay đặt hộp. | Thay bằng khung 31299. |
| **21:48.708–21:59.250** · khung 31409–31661 · P23 | Cận Na nói **21:48.708–21:53.208** (khung 31409–31516) bím vai trái, trong khi **21:39.167–21:44.167** (khung 31180–31299) bím vai phải. | Omni trên Flow không đổi được bím ([take](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630/edit/d315a8d1-c894-4644-b8fb-8aac53880417)). Lật gương cận Na cùng cận Hạnh buộc nơ **21:53.208–21:58.750** (khung 31517–31649) để hai người vẫn đối mắt. Tính lại hoà hình **21:58.750–21:59.250** (khung 31650–31661) sang cú ly cà phê mở đầu P24. |
| caption.md · chương 5 (3:42) | Tên chương «Bữa tối bồi dưỡng» nhưng hình là bữa sáng: trứng, bánh sừng bò, nước cam, nắng sớm. Lời thoại không nhắc bữa tối. | Đổi thành «Bữa sáng bồi dưỡng» và trỏ file sang V12. |

## Còn lại, chưa tạo lại được

Tín dụng Flow chỉ còn 4 nên các cú dưới đây chưa tạo lại. Nhẹ là khó thấy khi xem liền mạch. Vừa là người xem kỹ sẽ để ý.

| Mốc · khung | Lỗi | Mức |
|---|---|---|
| **02:13.333–02:17.375** · khung 3200–3296 · P03 | Cận Đức tháo nhẫn: mặt đồng hồ tay trái đổi kiểu ngay trong cú, từ bạc sang đen viền xanh rồi lại bạc. | Nhẹ |
| **02:46.042–02:49.542** · khung 3985–4068 và **02:54.083–02:57.625** · khung 4178–4262 · P04 | Máy đặt phía cửa tài xế, Hạnh quay sang trái. Hai cú **03:01.625–03:06.583** (khung 4359–4477) và **03:09.542–03:12.667** (khung 4549–4623) máy đặt từ ghế phụ, Hạnh quay sang phải. Giá điện thoại ở **02:42.542–02:46.042** (khung 3901–3984) gắn giữa taplo, ở **02:57.625–03:01.625** (khung 4263–4358) là giá đen thấp. | Nhẹ |
| **05:57.875–06:02.292** · khung 8589–8694 · P07 | Bàn tròn: Hạnh ở bên trái khung, cạnh Đức. Cú **06:29.792–06:32.333** (khung 9355–9415) bà Liên cũng ở đúng chỗ đó, cùng bàn thờ phía sau. Ba người không thể ngồi chung một chỗ. | Vừa |
| **06:52.292–06:57.250** · khung 9895–10013 · P08 | Hậu cảnh sau lưng là tường nội thất. Cú **07:17.333–07:22.333** (khung 10496–10615) lại là cửa sổ. | Nhẹ |
| **09:38.208–09:45.667** · khung 13877–14055 · P11 | Túi zip đựng tất màu xanh bạc hà. P01 (00:25.5–00:56.4) và P29 **27:30.833–27:34.833** (khung 39620–39715) là tất xanh dương có hình khủng long. | Vừa |
| **11:05.250–11:07.000** · khung 15966–16007 · P12 | Hạnh ở bên phải Đức, ngược ba cú **11:07.000–11:10.958**, **11:12.542–11:13.833** và **11:28.583–11:35.458**, nơi Hạnh ở bên trái. | Nhẹ |
| **12:02.500–12:12.333** · khung 17340–17575 · P13 | Hạnh đang ngồi thì đứng. **12:17.500–12:21.667** (khung 17700–17799) lại ngồi, rồi **12:21.667** đứng dậy lần nữa. | Nhẹ |
| **13:10.125–13:12.667** · khung 18963–19023 · P14 | Xe tối màu vẫn đỗ trong ngõ dù **12:55.125–12:59.750** (khung 18603–18713) Phong đã lái xe tối đi. Có thể hiểu là xe hàng xóm. | Nhẹ |
| **14:23.958–14:29.958** · khung 20735–20878 · P16 | Phong bên trái, Thảo quay lưng bên phải, ngược các cú **14:34.958–14:41.875** (khung 20999–21164) và **14:51.875–14:56.000** (khung 21405–21503). | Nhẹ |
| **15:07.875–15:12.917** · khung 21789–21909 · P16 | Bàn nhỏ mặt trắng, Thảo ngồi bên phải. Các cú trước là bàn gỗ tròn, Thảo bên trái. | Vừa |
| **17:43.083–17:43.625** · khung 25514–25526 · P19 | Cú chèn tay chỉ khoảng nửa giây nên giật. | Nhẹ |
| **18:07.875–18:11.917** · khung 26109–26205 và **18:15.875–18:19.917** · khung 26301–26397 · P20 | Ghế nhựa xanh dương trong hành lang. Cùng hành lang ở **18:22.958–18:32.208** (khung 26471–26692) và **18:50.083–18:54.042** (khung 27122–27216) lại là ghế kim loại xám xanh. | Vừa |
| **20:12.750–20:15.375** · khung 29106–29168 · P22 | Cận Hạnh nói, hậu cảnh là văn phòng kính hiện đại, khác phòng gỗ của Quyên. | Nhẹ |
| **22:31.750–22:35.750** · khung 32442–32537 · P24 | Cận Hạnh nhìn sang phải, ngược **22:08.708–22:13.708** (khung 31889–32008) và **22:19.167–22:23.208** (khung 32140–32236). | Nhẹ |

## Rà theo 30 phần

| Phần | Kết quả |
|---|---|
| P01 · 00:00.021 | Không lỗi. Tất xanh dương có hình khủng long nhất quán từ túi áo tới tay Hạnh. |
| P02 · 00:56.438 | Không lỗi. |
| P03 · 01:52.855 | Đã tạo lại xe ở 02:03.333. Còn mặt đồng hồ ở 02:13.333 (nhẹ). Xe Hạnh màu trắng ở 02:33.667 khớp 12:48.625. |
| P04 · 02:42.562 | Trục máy và giá điện thoại trong xe (nhẹ). Nhẫn và bờ sông khớp. |
| P05 · 03:42.187 | Hình là bữa sáng, đã đổi tên chương. Bàn ăn phòng khách sang bếp là góc ngược, chấp nhận. |
| P06 · 04:38.937 | Bím Na và trục nhìn: đã lật gương 04:52.250–05:07.250. |
| P07 · 05:36.812 | Chỗ ngồi quanh bàn tròn ở 05:57.875 và 06:29.792 (vừa). |
| P08 · 06:32.353 | Tóc mái Thảo nhất quán. Hậu cảnh đổi giữa hai góc (nhẹ). |
| P09 · 07:28.145 | Miện giấy khớp. Đã tạo lại khủng long ở 08:09.083. |
| P10 · 08:42.646 | Không lỗi. |
| P11 · 09:40.687 | Màu tất trong túi zip (vừa). |
| P12 · 10:40.229 | Trục ở 11:05.250 (nhẹ). |
| P13 · 11:32.438 | Ngồi, đứng, ngồi (nhẹ). |
| P14 · 12:30.146 | Xe tối trong ngõ ở 13:10.125 (nhẹ). |
| P15 · 13:21.646 | Không lỗi. |
| P16 · 14:19.938 | Trục ở 14:23.958 (nhẹ), bàn trắng ở 15:07.875 (vừa). |
| P17 · 15:17.396 | Không lỗi. |
| P18 · 16:09.521 | Không lỗi. Bím Na vai phải nhất quán. |
| P19 · 17:07.396 | Cú chèn ngắn ở 17:43.083 (nhẹ). |
| P20 · 18:06.354 | Đã sửa hai khung chớp 18:22.917 và 18:44.500. Ghế đổi màu (vừa). |
| P21 · 19:04.604 | Đã tạo lại cú ký ở 19:49.583. |
| P22 · 20:02.687 | Đã tạo lại cú có người lạ ở 20:57.667. Hậu cảnh ở 20:12.750 (nhẹ). |
| P23 · 21:02.313 | Đã sửa khung chớp 21:44.167 và bím Na từ 21:48.708. |
| P24 · 21:58.688 | Trục ở 22:31.750 (nhẹ). |
| P25 · 22:52.688 | Không lỗi. Bin nhất quán. |
| P26 · 24:00.605 | Không lỗi. |
| P27 · 25:01.646 | Không lỗi. |
| P28 · 26:00.688 | Không lỗi. |
| P29 · 26:49.771 | Tất trong túi zip khớp P01. Nhãn «Thỏa thuận ly hôn» kéo qua cú Quyên đọc (26:50.1–26:59.8) là chủ ý. |
| P30 · 27:43.313 | Không lỗi. |

## Kiểm file xuất

- V12 có 41.289 khung, 24 fps, H.264 1280 × 720 (x264 CRF 17), dài **28:40.478**. Âm thanh chép nguyên từ V11, không dịch.
- Giải mã toàn bộ V12. 40.247 khung không sửa trùng V11 từng khung (lệch trung bình 0,14–0,16 trên 255, lớn nhất 0,69). 1.042 khung đã sửa nằm đúng vị trí, take Flow đúng thứ tự khung.
- Lúc kiểm phát hiện đoạn lật P06 sớm 1 khung (một khung máy tính bảng bị lật ở 04:52.250). Đã dựng lại đoạn đó rồi kiểm lại cả phim.
- Soi từng khung các take Flow mới: không chữ, không logo.
- Take Flow dùng (trong Downloads): `Edit_reference_video_final_shot_e2c595a3.mp4` khung 251–359, `Hand_picks_up_dinosaur_toy_c7c29944.mp4`, `Editing_reference_video_hands_si…_5b445139.mp4` khung 0–94, `Editing_reference_video_shot_c538504b.mp4` khung 236–348.

## Tín dụng Flow

- Đã dùng khoảng 432 tín dụng: một lần Omni 4 s (12) và bảy lần Omni 15 s (60 mỗi lần) cho xe 02:03, người lạ 20:57, cú ký 19:49 (ba lần), bím Na ở P06 và P23.
- Flow còn 4 tín dụng, làm mới lúc 10:53 ngày 11/1.
- Lúc mở dự án, tài khoản hiện 7.151 tín dụng. Mức giảm lớn hơn nhiều so với phần đã dùng ở đây, nên xem lại các dự án khác dùng chung tài khoản.

[Bản FULL V12](Chong_toi_co_hai_nha_FULL_V12.mp4) · [Caption](caption.md) · [Dự án Flow](https://flow.google.com/project/59f19c85-6455-4011-9466-6b9f89147630)
