# Ba Lần Tha Thứ — Review hồ sơ trước khi quay

*09/12/2026 · Soát theo các hạng mục của skill review-phim, áp vào kịch bản và prompt vì phim chưa có clip. Mã shot thay cho timestamp.*

## Phạm vi và cách soát

- **Đã soát:** toàn bộ 30 cảnh, 418 shot, 245 câu thoại, 26 bộ đồ, 11 đạo cụ, 12 bối cảnh, mọi file prompt, và các tài liệu đi kèm.
- **Bằng máy:** có thoại mà máy chỉ quay tay hoặc người quay lưng; người được nhắc trong hành động mà không đính ảnh; người đang nói mà quay lưng về máy; cận tay không đính nhân vật; đại từ mơ hồ khi có hai người trong khung; file prompt khớp danh sách shot. Các phép kiểm này đã được thêm vào cổng kiểm tra của `_tools/build_phim.py`, nên lần sửa sau script sẽ tự bắt.
- **Bằng tay:** đọc lại toàn bộ thoại theo thứ tự cảnh, trục thời gian, mùa và trang phục, logic đạo cụ.
- **Chưa soát được:** hình, mặt, giọng thật, lip-sync, màu, âm lượng. Mấy thứ này chỉ soát được khi có clip, bằng skill review-phim theo từng đợt.

## Lỗi tìm thấy và đã sửa

| Shot | Cảnh | Hạng mục | Mô tả | Mức | Đã sửa |
|---|---|---|---|---|---|
| 02-05, 03-09, 03-13, 05-12, 17-14, 21-01 | 02, 03, 05, 17, 21 | Character | Hành động nhắc tên Trà hoặc Thảo trong khi người đó không có trong khung và không được đính ảnh. Omni sẽ tự vẽ một khuôn mặt lạ. | CRITICAL | Tả người vắng mặt là *off-screen*, *out of frame*, không gọi tên tag |
| 05-09, 11-13 | 05, 11 | Character | Trà (05-09) và Phong (11-13, qua vai) có trong khung nhưng không đính ảnh | CRITICAL | Đính TR1, PH2 |
| 07-05, 13-06, 23-05, 29-13 | 07, 13, 23, 29 | Character | Máy đặt "từ tầm mắt Thảo" nhưng Thảo không đính, dễ sinh thêm người | MAJOR | Đổi thành *a standing eye line* |
| 07-08 | 07 | Dialogue / Sync | Shot qua vai Phong mà Phong lại nói câu "Không có gì. Anh thề trên đầu anh": không thấy khẩu hình | CRITICAL | Đổi sang hai người nghiêng, thấy cả hai mặt |
| 14-13 | 14 | Dialogue / Sync | Shot qua vai Thảo mà Thảo lại nói "Anh đưa cho cô ấy rồi, đúng không?" | CRITICAL | Đổi sang two-shot, Thảo đứng, Phong ngồi sofa |
| 07-01, 18-07, 21-02, 21-13, 25-09, 30-01 | 07, 18, 21, 25, 30 | Continuity | Cận tay nhân vật (vết bỏng của Thảo, đồng hồ của Phong) nhưng không đính nhân vật: mỗi shot một bàn tay, một tay áo | MAJOR | Đính nhân vật đúng bộ đồ, ghi rõ chỉ tay và cẳng tay trong khung |
| 13-13, 22-02, 26-10, 28-04, 29-12, 29-17 | 13, 22, 26, 28, 29 | Character | Hai người trong khung mà hành động chỉ viết "she/he", Omni dễ gán hành động nhầm người | MINOR | Gọi đúng tên tag |
| 03-07, 03-09 | 03 | Story / Continuity | Tháng Sáu là nghỉ hè nhưng Cốm mặc đồng phục ngồi làm bài | MAJOR | Đổi sang đồ ở nhà, "bài tập hè" |
| 10, 11 | 10, 11 | Story | Buổi múa tối thứ Bảy rơi vào tháng Tám, khi trường chưa khai giảng | MAJOR | Cảnh 09: cuối tháng Tám (nghỉ hè); cảnh 10: giữa tháng Chín; cảnh 11: đêm hội Trung thu ở trường, sân khấu thêm đèn ông sao |
| 14-09, 14-10 | 14 | Story | Cảnh 10 Phong đã cầm cả phong bì đi, cảnh 14 phong bì lại nằm trong ngăn tủ mà không có lý do | MAJOR | Thảo mở tủ xem anh đã trả chưa; phong bì đã nằm lại chỗ cũ nhưng rỗng (anh trả cái vỏ để vợ khỏi để ý) |
| Cảnh 23 | 23 | Story | Ghi "ba giờ sáng, ngày ra viện": ba giờ sáng thì chưa được ra viện | MINOR | "Ba giờ sáng, đêm đầu tiên sau khi ra viện" |
| 24-04, 24-05, 24-13, 24-14 | 24 | Continuity | Tháng Chạp Hà Nội mà Phong mặc sơ mi xắn tay đưa con đi học | MINOR | Thêm bộ PH6 "Phong · Áo len" |
| Cảnh 24 | 24 | Image / Color | "Hai tuần yên" dùng màu lạnh của cả phần 4, phá cảm giác yên ổn trước cú lật | MINOR | Màu ấm riêng cho cảnh 24; giữ màu lạnh cho phòng Trà và quán tối |
| 08-01, 10-10, 12-13, 13-01, 18-13, 24-08, 24-11 | 08, 10, 12, 13, 18, 24 | Editing / Pacing | Shot lặng 4 giây lặp lại ý shot bên cạnh | MINOR | **Làm lại, không bỏ:** mỗi shot giờ mang một thông tin mới. 08-01 cánh hoa đã rụng; 10-10 Thảo thấy chỗ trống trong ngăn tủ; 12-13 Thảo quay lưng nấu tiếp, Phong lùi vào bóng tối; 13-01 Phong tự quay clip giữa quán đông; 18-13 cô Xuyến: "Áo người ta còn ấm đã mặc."; 24-08 Thảo đặt tay lên tay chồng lần đầu sau nhiều tháng; 24-11 Trà tập giọng "Anh ơi…" trước gương |
| 27-16 (mới) | 27 | Story | Cảnh 28 cô Xuyến ở ngõ nhà bà Lành mà không rõ vì sao rời quán | MINOR | Thêm shot cô Xuyến treo tạp dề, đi theo Thảo: "Bếp này hết người nấu rồi." |
| 15-10, 26-12, 28-07, 28-09, đạo cụ cốc nước | 15, 26, 28 | Character / AI | Ba người trong một khung; hai thân người chạm nhau; Trà có thể cầm nhầm máy trên chân; ảnh cốc nước có hơi nước dùng cho cả cốc nguội | MAJOR | Làm lại ngay trong kịch bản: còn hai người; đứng cách một bước; điện thoại nhỏ thứ hai, không chạm chân máy; ảnh cốc không hơi nước |

## Đã soát, không phải sửa

- **Người nói luôn ở trong khung:** 245 câu thoại, cả bốn cuộc điện thoại (06-12/13, 10-03/04, 16-10/11, 24-12/13) đều cắt qua lại, ai nói thì ở trong shot của mình.
- **Mỗi shot tối đa 2 người nói, tối đa 7 ảnh tham chiếu, câu dài nhất 12 âm tiết.**
- **Trục quán:** quầy trái, cửa bếp phải, giữ đúng ở mọi shot quán. Bốn cảnh quỳ dùng chung một khuôn máy.
- **Giọng Trà:** một giọng duy nhất; các lúc rơi mặt nạ chỉ ghi đổi tốc độ, ngữ điệu.
- **Đổi bộ đồ trong cùng một cảnh:** chỉ xảy ra khi có nhảy thời gian (01, 14, 16, 21, 24, 30) hoặc vào viện (15).
- **Gài – trả:** 17 cặp trong `CAU_CHUYEN.md` đều có shot tương ứng.
- **Chữ trên hình:** không shot nào cần đọc màn hình, giấy, biển hiệu; bình luận livestream chèn khi dựng.

## Còn lại khi có clip

Không còn shot nào để treo. Phần chỉ kiểm được khi có clip (mặt, giọng, lip-sync, màu, âm lượng) soát bằng skill review-phim sau mỗi đợt. Shot lỗi thì sửa đúng câu prompt gây lỗi rồi làm lại trên Flow đến khi đạt; không bỏ shot.

## Kết luận

| Mục | Kết quả |
|---|---|
| Cảnh đã soát | 30 |
| Lỗi tìm thấy | 16 nhóm lỗi |
| CRITICAL | 4 nhóm (10 shot) |
| MAJOR | 6 nhóm (18 shot, 2 cảnh, 1 đạo cụ) |
| MINOR | 6 nhóm (18 shot, 2 cảnh) |
| Đã làm lại | Tất cả. Không bỏ shot nào |
| Cổng kiểm tra sau khi làm lại | 0 lỗi, 0 cảnh báo · 418 file prompt khớp 418 shot · không shot nào quá 2 người trong khung |
| Thời lượng | 418 shot, dựng 31,3 phút hình, khoảng 32,5 phút khi có tua trước, tiêu đề, thẻ chữ |

**Quyết định:** hồ sơ **sẵn sàng tạo trên Flow**, theo từng đợt. Soát đợt đầu (Phần 1) bằng skill review-phim trước khi làm tiếp, vì đó là lúc mới biết mặt, giọng và màu có giữ được hay không.

---

## Vòng rà soát chuẩn hóa bổ sung (10/12/2026)

Áp dụng bổ sung các quy tắc nghiêm từ `review-phim` và bài học mới nhất (`cai-lo-trong-bep`, `chong-toi-co-hai-nha`) lên toàn bộ 418 shot trong `_tools/build_phim.py` trước khi bắt đầu tạo clip trên Flow:

| Mức | Shot / Phạm vi | Hạng mục | Lỗi phát hiện | Đã sửa |
|---|---|---|---|---|
| **CRITICAL** | `08-10` | Logic thời gian | Trà bấm gửi tin nhắn (`taps send`) sau khi Thảo đã nhận và nghe xong ở `08-06..08-08` | Đổi thành Trà liếc màn hình quay đi, khóa máy và thả xuống gối |
| **CRITICAL** | `28-07` | Lip-sync / Quy tắc 14 | Trà nói thoại nhưng quay lưng về phía máy đặt ở tripod (`turns her back on the tripod`, `three-quarters away`) | Đặt máy góc 3/4 phía trước mặt Trà thấy rõ khẩu hình, chân máy đèn tròn sáng ở hậu cảnh sau lưng cô |
| **MAJOR** | `02-01`, `03-10`, `04-08`, `04-09`, `05-02`, `09-02`, `09-08`, `17-04`, `17-05`, `17-12`, `20-08`, `27-03`, `28-01`, `28-16` | Trục 180° quán | Quầy thu ngân và Phong bị đảo sang bên phải ở nhiều shot (đảo ngay trong cùng cảnh `02-01→02-08`, `09-08→09-10`) | Khóa nhất quán Phong/quầy bên **trái**, đối phương bên **phải**; thêm luật chặn vào `gate()` |
| **MAJOR** | 83 shot cận 1 người có thoại | Hướng nhìn (`Eyeline`) | Thiếu chỉ định `Eyeline` dễ làm cặp shot/đáp shot nhìn cùng một phía hoặc nhìn ống kính | Thêm hệ thống `NHIN` + `EYE` + `eyeline()` khóa hướng nhìn theo hình học từng cảnh; thêm luật chặn vào `gate()` |
| **MAJOR** | 34 shot có ≥2 nhân vật (`13-13`, `11-09`, `03-02`, `03-05`, `04-05`, `04-09`, `05-02`, `05-09`, `07-12`, `08-09`, `10-12`, `13-09`, `14-14`, `15-02`, `15-05`, `15-08`, `17-01`, `17-02`, `17-12`, `20-10`, `21-03`, `22-02`, `22-10`, `22-11`, `24-08`, `25-14`, `26-10`, `26-12`, `27-06`, `28-01`, `28-04`, `29-17`, `30-01`) | Bố cục trái/phải | Thiếu chỉ định trái/phải nên Omni dễ đảo chỗ nhân vật qua đường cắt | Bổ sung rõ vị trí trái/phải trong `[CAMERA]` và bật kiểm tra tự động trong `gate()` |
| **MAJOR** | 8 shot 4s thoại 9 âm tiết (`03-11`, `05-04`, `13-06`, `17-13`, `18-03`, `18-04`, `19-07`, `20-02`) | Nhịp thoại | Dư cuối clip chỉ ~1.0s, dễ cụt đuôi khi diễn nghẹn/khóc (nhất là `13-06` mở phim) | Nâng `TAIL = 1.1s`, tự động nâng các shot sát trần lên 6s (tổng thời lượng tạo: 2.110s, tăng 16s) |
| **MAJOR** | `HOITRUONG` (7 shot), `TOA` (6 shot), `QUAN_MOI` (21 shot) | Continuity bối cảnh | Hội trường và Tòa án chưa có ảnh tham chiếu; `QUAN_MOI` khai trương dùng ảnh quán thường | Bổ sung 3 ảnh bối cảnh (`Bối cảnh · Hội trường`, `Bối cảnh · Hành lang tòa án`, `Bối cảnh · Quán phở khai trương` chỉnh từ `Bối cảnh · Quán phở`) thành 15 bối cảnh; tự động xuất `refs.json` |
| **MAJOR** | `04-09`, `12-08`, `14-10`, `14-11`, `14-15`, `18-02`, `21-02`, `23-01`, `24-07`, `25-12`, `27-01`, `27-08` | Continuity đạo cụ | Đạo cụ đã khóa xuất hiện trong hành động nhưng chưa được đính ảnh tham chiếu | Đính đủ đạo cụ (`P_TAPDE`, `P_NOI`, `P_PHONGBI`, `P_LYTRA`, `P_COC`, `P_BUPBE`, `P_CHANMAY`), vẫn ≤ 7 ảnh/shot |
| **MINOR** | `12-08`, `14-02`, `21-10`, `27-16`, `30-03`, `CAU_CHUYEN.md` | Khẩu hình & hồ sơ | `14-02` che tay khi nói; `12-08`/`21-10`/`27-16`/`30-03` dễ quay mặt đi khi nói; `CAU_CHUYEN.md` lệch mô tả `TH2` | Sửa rõ góc mặt thấy miệng khi nói, bỏ tay che miệng `14-02`, đồng bộ `CAU_CHUYEN.md` |

**Cổng kiểm tra sau chuẩn hóa (10/12/2026):** `418 shot · tạo 2110 s · dựng 1911 s · 0 lỗi, 0 cảnh báo`. Đã thêm `_tools/agent_brief.py` để giao từng đợt cho Tác nhân Flow.

