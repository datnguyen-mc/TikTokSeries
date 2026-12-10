# Duyệt clip · Bát Cơm Chờ Mẹ

File gốc nằm trong `film/v1/clips/`, đặt tên `BCM_<shot>_<mã>.mp4` (mã = 8 ký tự cuối tên file Flow tải về). Bản bị loại chuyển vào `clips/_bo/`. Ảnh 5 khung mỗi clip ở `review/sheets/`, âm thanh tách riêng ở `review/audio/`.

## Đã soát (08/12/2026)

| Hạng mục | Cách soát | Kết quả |
|---|---|---|
| Độ dài | ffprobe từng file | Tất cả đúng số giây đặt (4 / 6 / 8 s) |
| Cắt cảnh lạ | ffmpeg phát hiện chuyển cảnh | 0 clip có cú cắt: shot nào cũng là một cảnh liền |
| Hình, mặt, đồ, bối cảnh | 5 khung mỗi clip | Xem ghi chú từng shot dưới đây |
| Âm lượng | volumedetect | Shot thoại −15 đến −23 dB, shot không thoại −30 đến −46 dB. Vài clip chạm 0 dBFS (tiếng đập bài, điện thoại): khi dựng phải chuẩn hoá và chặn đỉnh |
| Thời điểm có tiếng người | VAD (webrtc) so với mốc thoại trong kịch bản | Shot thoại đều có tiếng nói trong khoảng kịch bản. VAD bắt cả tiếng nồi sôi, tiếng bài và tiếng xì xào ở chiếu bài, nên không dùng để kết luận "có thoại thừa" |
| **Đúng chữ, đúng giọng, khớp khẩu hình** | Cần chép lời bằng VoiceStudio | **Chưa làm được**: VoiceStudio chỉ đọc file trong thư mục gốc của nó (OMNIVOICE_MCP_BASE_PATH), mình chưa biết thư mục đó ở đâu |

## Cảnh 01 · bản chọn

| Shot | Chọn | Bản còn lại | Ghi chú |
|---|---|---|---|
| 01-01 | fd2d4a2b | 9ea62f5f | Hơi nước rõ hơn |
| 01-02 | e0cc988f | 7d9bb3a3 | Cả hai đạt |
| 01-03 | ba97c252 | (bản 2 Flow không tạo xong) | Lồng bàn xanh. VAD: có tiếng nói tới 3,7 s dù câu "Phần mẹ." hết ở 1,3 s → **cần nghe lại** |
| 01-04 | 7fe3271c | 427fd346 | Bếp đúng ảnh bối cảnh; bản kia bố cục bếp khác |
| 01-05 | 8c7a9144 | 6f50e5f1 | Thấy mặt Huệ từ trên, cánh quạt lướt qua |
| 01-06 | e0929fca | 36ddcb72 | Có người chơi xung quanh |
| 01-07 | 1611e184 | 3e2c9a67 | Thấy màn hình cuộc gọi rồi úp xuống |
| 01-08 | c2a8a94c | 52ea3c24 | Cả hai đạt; bản chọn có khoảng nghỉ giữa hai câu rõ hơn |
| 01-09 | d725f179 | 636fe23f | Đúng góc qua vai Long như kịch bản. VAD: tiếng nói từ 0,1 s → **cần nghe lại**, nếu Long nói sớm/thừa thì dùng 636fe23f |
| 01-10 | 095d5398 | e140a698 | Đẩy máy vào mặt, nụ cười đúng ý |
| 01-11 | 8c130939 | 8a13e760 | Lồng bàn màu xanh (bản kia màu be, lệch với 01-03) |

## Cảnh 02 · bản chọn

| Shot | Chọn | Bản còn lại | Ghi chú |
|---|---|---|---|
| 02-01 | 1ed55877 | dbbb9f53 | Cả hai đạt |
| 02-02 | 6ce2b6d4 | aa8eb44c | Nhẫn rõ trong khung |
| 02-03 | db2b941c | a210075f | Bản kia Long đứng cùng phía quầy với Huệ |
| 02-04 | 109ed423 | d69b0c51 | Cả hai đạt |
| 02-05 | 17bcfad8 | — | Phong bì thay cọc tiền (5 lần bị chặn trước đó) |
| 02-06 | c58bb005 | 9ea33968 | **Tạo lại**: hai bản đầu là tiệm khác hẳn (tường be, ban ngày, mưa). Bản mới cận tay trên quầy, nền neon hồng. Bản 9ea33968 tay áo Huệ màu đen (sai áo đỏ) và chữ neon đọc được, loại |
| 02-07 | 645d5a80 | 8861ca75 | Cả hai đạt |
| 02-08 | c49770bb | a91065b9 | **Tạo lại**: bản trước tả là "tiệm vàng" nên Flow vẽ tiệm khác (tường be, kệ vàng). Bản mới trả về chữ "pawnshop", đúng tiệm của cả cảnh. Bản a91065b9 tường be, loại |

## Cảnh 03 · bản chọn (09/12: đã tải đủ, trừ 03-09 hỏng)

| Shot | Chọn | Bản còn lại | Ghi chú |
|---|---|---|---|
| 03-01 | eb578db3 | 328cbab7 | Xe máy trên đê lúc bình minh, túi cam ở ghi đông. Cả hai đạt |
| 03-02 | 514df0e8 | 090f5833 | Na ký giấy ở sân (sân nhà vữa bong, sương). Bản kia VAD có tiếng suốt clip |
| 03-03 | 0ceadd70 | d1afe70e | Thật dắt xe vào sân đúng tả "wheels"; bản kia ngồi trên xe |
| 03-04 | db0b5269 | c3a5d1c7 | Bản chọn còn sương, gần với sân ở 03-02/03-03. Bản kia sân nắng, cổng gạch khác |
| 03-05 | 4fa374c5 | 188079b1 | Bản kia viền đen suốt shot. Bản chọn VAD có tiếng nền (−35 LUFS) → **nghe lại** |
| 03-06 | 96e6ed0d | e0c31153 | Cả hai bản đều là sân nắng, cổng gạch (lệch sân 03-02/03-08) → chỉnh màu cho dịu, sương hơn khi dựng. Bản kia vượt đỉnh +1,2 dBTP, câu thoại kéo qua điểm cắt |
| 03-07 | b41d2461 | 65498a38 | Huệ đi về qua cổng. Ban ngày là đúng trục thời gian (sáng thứ Bảy) |
| 03-08 | 84aa9a84 | 58da0824 | Tiếng nói đúng mốc câu thoại |
| 03-09 | — | — | **Chưa có**: lần tạo bị Flow chặn, cần tạo lại |
| 03-10 | b758902a | 4b9347de | **Đổi sau review QC 09/12**: bản 4b9347de có bà cụ áo xám lạ đi ngang hậu cảnh và có tiếng suốt clip |

**Review QC đầy đủ cảnh 01–03 (09/12):** xem `REVIEW_QC_canh01-03.md`. **Review tổng thể vòng 2 (09/12 tối):** `REVIEW_QC_tong-the.md`.

## Cảnh 04 · bản chọn (04-01 → 04-03; 04-04 trở đi chưa có)

| Shot | Chọn | Bản còn lại | Ghi chú |
|---|---|---|---|
| 04-01 | 2c97741b | dcc940e2 | Bà Sáu gọi qua rào tre. Cắt nới lên 3,6 s để không cụt câu (tiếng ở 1,8–2,7 s và 3,2–3,5 s) → **nghe lại** |
| 04-02 | ecfe4b0b | aca978e5 | Thật đứng bên phải nhìn sang trái, khớp hướng nhìn với cận 04-03 |
| 04-03 | 51760602 | 654274b2 | Bản kia viền đen suốt shot |

Bản chọn máy đọc: `picks.json` (script ghép `_tools/ghep_phim.py` dùng file này).

## Đã sửa trong kịch bản sau lần soát này

- 09-05: "Một trăm hai mươi triệu. Chị đếm lại đi." → "Đủ cả đây. Chị đếm lại đi." (Long nói về tiền ở tiệm, kiểu thoại Flow chặn).
- 12-02: "Cho em vay thêm ván nữa." → "Cho em thêm một ván nữa thôi." / "Thôi Huệ ơi. Mày nợ cả làng rồi."
- Phòng karaoke (06-08, 13-04) và ngoài tiệm (11-05, 11-06): trước đây prompt vừa tả "nhạc karaoke" vừa ghi "No music". Nay chỉ còn tiếng bass đục qua tường, "No melody, no singing, no recognisable song"; 06-08 đổi "cười" thành "cười không thành tiếng" cho khớp lệnh không có giọng.
- Tả tiệm luôn giữ "pawnshop" (xem QUY_TAC bài học 12).
