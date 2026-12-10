# Cái Lò Trong Bếp — Rà soát hồ sơ quay (09/12/2026)

**Phạm vi:** đây là bản rà soát **trước khi quay**. Phim chưa có clip nào, nên chưa có gì để xem hay nghe: mọi hạng mục về hình ảnh thật, khuôn mặt, giọng, khẩu hình, âm lượng đều ghi **chưa kiểm**. Bảng lỗi dùng **mã shot** thay cho timestamp, vì chưa có bản dựng để lấy timestamp thật.

**Đã kiểm bằng gì:**
- So từng chữ 118 lượt thoại của kịch bản gốc với thoại trong 263 shot, và so người nói của từng câu (script, tự động).
- Đi lại từng dòng tả hành động của 11 cảnh trong kịch bản gốc, đối chiếu với shot tương ứng.
- Cổng kiểm tra của `build_phim.py` (người nói phải trong khung, tối đa 2 người nói, không ngoặc kép, không quá 7 ảnh đính, tên nhắc trong hành động phải được đính, hai người phải ghi trái/phải).
- Mở dự án "Cái Lò Trong Bếp" trên Flow xem các nhân vật đã tạo.

## Bảng lỗi

| Shot | Cảnh | Hạng mục | Mô tả | Mức | Cách sửa | Trạng thái |
|---|---|---|---|---|---|---|
| Mọi shot bếp nhà bà Thu | 01–06, 08, 10 | Bối cảnh | Thoại cảnh 06 nói Liên đã "đem cái bàn làm bánh ra sát cửa sổ để mẹ có chỗ ngồi ăn dưới bếp", nhưng khóa bối cảnh chỉ có một cái bàn giữa bếp và không có cửa sổ; 06-11 lại tả bàn "sát tường" | MAJOR | Khóa lại bếp: bàn làm bánh dưới cửa sổ, bàn ăn nhỏ giữa bếp; mọi shot ghi rõ bàn nào | Đã sửa |
| 02-01 → 06-31 | 02–06 | Continuity | Khóa bối cảnh ghi cái thau luôn nằm ở góc tường, trong khi 01-19 bà Thu đã nhấc nó đi và 01-22 cần nền gạch trống | MAJOR | Bỏ thau khỏi khóa bối cảnh; chỉ tả ở 01-05, 01-06, 01-19, 01-20 | Đã sửa |
| 04-03, 04-19 | 04 | Máy quay (trục 180°) | Liên đứng trái, Tấn đứng phải; nhưng 04-10 (lấy theo prompt mẫu của kịch bản) Liên ngước nhìn chồng "ngoài khung bên phải". Hai shot nối nhau sẽ đảo trục | MAJOR | Đổi vị trí: Tấn trái, Liên phải cạnh cửa lưới, Minh sau cửa ở ngoài cùng bên phải | Đã sửa |
| Các shot hai người | 02–11 | Máy quay | Nhiều shot hai người không ghi ai bên trái, ai bên phải, Omni tự xếp nên dễ đảo chỗ giữa các shot | MAJOR | Ghi rõ trái/phải ở mọi shot hai người; cổng kiểm tra báo nếu thiếu | Đã sửa |
| 68 cận một người có thoại | 01–11 | Máy quay | Không có hướng nhìn, shot và đáp shot dễ nhìn cùng một phía | MAJOR | Thêm dòng `Eyeline` theo vị trí cố định từng cảnh | Đã sửa |
| 08-15 | 08 | Kể chuyện | Tả "hai hộp xôi ăn dở", trong khi ở 08-21 Minh trả lời mẹ là "Chưa" ăn | MAJOR | Một hộp ăn dở (bà Thu), một hộp mở chưa đụng (Minh), một hộp còn kín (Liên) | Đã sửa |
| 10-09 → 10-26 | 10 | Continuity | Lò đang nằm trên kệ bếp rồi shot sau đã ở trên xe đẩy; thiếu hành động chất lò lên xe | MAJOR | Thêm 10-25 "Khiêng từ dưới đáy" (8 giây), đánh số lại ba shot cuối | Đã sửa |
| 06-03 | 06 | Prompt | Hành động nhắc "Lien" nhưng không đính Liên, Omni có thể vẽ ra một người lạ | MAJOR | Đổi cách tả; thêm cổng kiểm tra chặn lỗi này | Đã sửa |
| 04-02 → 07-07 | 04–07 | Đạo cụ | Liên để găng lò trên bậu cửa, sang cảnh 07 lại "bóc găng khỏi cổ tay" | MINOR | 06-29: Liên đeo lại một chiếc trước khi bê khay | Đã sửa |
| 10-11, 10-13, 10-16 | 10 | Đạo cụ | Liên "đặt cuộn dây điện xuống" nhưng chưa có shot nào cô cầm nó lên | MINOR | 10-11 nhấc cuộn dây khỏi nóc lò; 10-13 đang cầm trên tay | Đã sửa |
| 05-13, 05-14, 05-15 | 05 | Dựng | Ba cận liên tiếp cùng cỡ, cùng góc, cắt sẽ giật hình | MINOR | 05-14 đổi sang cận nghiêng 65mm | Đã sửa |
| 08-01 → 08-24 | 08 | Hình ảnh | Cảnh gần trưa, có vệt nắng, nhưng dùng tông "sáng sớm ẩm lạnh" | MINOR | Tông màu riêng cho cảnh 08 | Đã sửa |
| 04-A1, 05-A1, 11-A1 | 04, 05, 11 | Âm thanh | Clip chỉ lấy tiếng đặt trong phòng ngủ có tiếng quạt, khó lọc sạch giọng | MINOR | Bối cảnh riêng: phòng trống, chỉ có tiếng nền | Đã sửa |
| Găng lò, sổ ghi chép | 01–11 | Đạo cụ | Không khóa màu nên mỗi shot một kiểu | MINOR | Găng xanh đậm chần bông; sổ bìa xanh lá (khác "quyển sổ màu nâu" Liên dặn Minh mang qua) | Đã sửa |
| 08-03, 08-18 | 08 | Bối cảnh | "Bàn nhỏ cạnh cửa" không có trong khóa bối cảnh | MINOR | Thêm bàn thấp cạnh cửa vào khóa bối cảnh | Đã sửa |
| 08-21 | 08 | Máy quay | Tả bà Thu "sâu trong phòng" trong khi máy đặt trong bếp nhìn ra cửa | MINOR | Bà Thu ở tiền cảnh bên phải, Minh ở cửa bên trái | Đã sửa |
| 09-09 | 09 | Đạo cụ | Hương "nhìn đồng hồ" nhưng bộ đồ không có đồng hồ | MINOR | Thêm đồng hồ đeo tay vào bộ HU1 | Đã sửa |
| 09-24 | 09 | Continuity | Liên đang ngồi gấp hộp nhưng shot tả cô "đã đứng sẵn" | MINOR | Sửa: Liên đứng dậy sau Minh | Đã sửa |
| 11-22 | 11 | Âm thanh | Kịch bản yêu cầu chuông lò "đúng âm thanh ở đầu phim" | MINOR | Khi dựng dùng lại tiếng chuông của 03-19; đã ghi vào `shots.json` | Đã sửa |
| 02-19 | 02 | Rủi ro Flow | Tả "cho hai viên thuốc vào miệng" dễ bị bộ lọc chặn | MINOR | Đổi cách tả | Đã sửa |
| Flow · Bà Thu | — | Nhân vật | Nhân vật tạo dở lúc bị ngắt: chưa có tên, giọng Gacrux gốc chưa có mô tả giọng Nam, chưa có ghi chú | MAJOR | Đặt tên "Bà Thu · Áo hoa tím sẫm", lưu giọng "Bà Thu (giọng Nam)", điền ghi chú | Đã sửa |

## Rủi ro chỉ kiểm được khi có clip

| Shot | Rủi ro | Cách xử lý khi tạo |
|---|---|---|
| 04-08, 04-14 | Minh nói sau lưới cửa, khẩu hình dễ mờ | Tạo 2 bản; nếu hỏng thì cho cửa lưới hé một phần |
| 02-12, 04-05, 06-11, 10-18 | Câu dài 18–21 âm tiết, dễ nuốt chữ | Nghe bằng máy; hỏng thì tách làm hai shot ở dấu phẩy |
| 01-19, 06-19 | Ba nhân vật cùng khung, dễ lẫn mặt | Tạo 2 bản |
| 11-24 | Shot cuối 15 giây, hai người và hai đạo cụ | Tạo 2–3 bản, chọn bản có cử chỉ đẩy nửa trái cam rõ nhất |
| Mọi shot | Prompt dài 2.300–4.400 ký tự | Kiểm ở đợt clip thử xem Flow có cắt bớt không |

## Thời lượng

| Cảnh | Dùng (giây) | Mốc kịch bản (giây) | Ghi chú |
|---|---|---|---|
| 01 | 114 + tựa 6 | 125 | |
| 02 | 134 | 150 | |
| 03 | 132 | 140 | |
| 04 | 135 | 145 | |
| 05 | 121 | 145 | Ngắn hơn mốc 24 giây |
| 06 | 200 | 180 | Dài hơn mốc 20 giây |
| 07 | 120 | 130 | |
| 08 | 144 | 165 | Ngắn hơn mốc 21 giây |
| 09 | 161 | 145 | Dài hơn mốc 16 giây |
| 10 | 175 | 165 | Có thêm shot 10-25 |
| 11 | 160 | 160 | |

Tổng dựng khoảng 26:52 so với mục tiêu 27:30. Không thêm shot độn: số "dùng" là độ dài thoại tính sát, clip thật có nhịp thở và khoảng lặng dài hơn nên bản dựng sẽ nhích về phía 27:30.

## Kết luận

1. Số cảnh đã rà: 11 cảnh, 263 shot hình và 3 clip tiếng (trên giấy).
2. Tổng số lỗi: 21.
3. CRITICAL: 0.
4. MAJOR: 9.
5. MINOR: 12.
6. Cảnh có lỗi MAJOR: 01–06, 08, 10 (bối cảnh bếp và cái thau), 04 (trục máy), 06 (shot 06-03), 08 (hộp xôi), 10 (chất lò lên xe). Tất cả đã sửa trong `build_phim.py` và sinh lại prompt.
7. Cảnh chỉ có lỗi MINOR hoặc sửa chung (trái/phải, hướng nhìn): 07, 09, 11.
8. Thoại: 118/118 lượt khớp nguyên văn kịch bản, đúng người nói.
9. Nhất quán nhân vật, chất lượng hình, giọng và khẩu hình, chất lượng dựng: **chưa kiểm**, vì chưa có clip.
10. Chưa chấm điểm 0–100 cho phim: chưa có phim để chấm.

**Trạng thái hồ sơ quay:** đạt để tạo ảnh tham chiếu và clip thử. Cổng kiểm tra tự động: 0 lỗi, 4 cảnh báo (bốn câu thoại dài, nguyên văn kịch bản).

## Dự án Flow sau khi rà

Dự án "Cái Lò Trong Bếp" hiện có 3 nhân vật, mỗi người một ảnh toàn thân nền xám, một giọng riêng có mô tả giọng Nam và ghi chú tính cách: **Liên · Áo kem tạp dề nâu** (giọng gốc Despina), **Minh · Sơ mi xanh nhạt** (Algieba), **Bà Thu · Áo hoa tím sẫm** (Gacrux). Chưa có clip nào, chưa tốn tín dụng. Không có nhân vật hay ảnh thừa.

**Việc còn lại trước khi có phim:** tạo nốt 6 bộ đồ, 3 đạo cụ, 6 bối cảnh trên Flow; tạo clip thử để nghe giọng Nam và xem khẩu hình; sau đó mới chạy 266 clip (khoảng 4.900 tín dụng một lượt).
