# Bát Cơm Chờ Mẹ — Quy tắc sản xuất

Tài liệu này ghi rõ phim áp dụng những skill nào trong `flowkit/skills`, những bài học nào rút từ "Hợp Đồng Làm Cháu" (`hop-dong-lam-chau/film/v3/REVIEW_V3_1.md`), và mỗi quy tắc nằm ở đâu trong hồ sơ.

## Cấu trúc thư mục

| File | Nội dung | Sửa ở đâu |
|---|---|---|
| `CAU_CHUYEN.md` | Logline, nhân vật, gài – trả, trục thời gian, dàn ý 18 cảnh | Sửa tay |
| `_tools/build_phim.py` | **Nguồn duy nhất** cho nhân vật, bộ đồ, đạo cụ, bối cảnh, shot, thoại | Sửa ở đây rồi chạy lại |
| `NHAN_VAT_FLOW.md` | Khóa mặt và giọng, 18 bộ đồ, 10 đạo cụ, prompt tạo ảnh | Do script sinh ra |
| `kich-ban/README.md`, `kich-ban/canh-NN.md` | Bảng shot từng cảnh | Do script sinh ra |
| `film/v1/cNN/NN-SS.txt` | Prompt của từng shot, copy dán thẳng vào Flow | Do script sinh ra |
| `film/v1/SHOTS.md`, `film/v1/shots.json` | Tổng hợp shot, dùng cho runner FlowKit và khi dựng | Do script sinh ra |
| `film/v1/KIEM_TRA.md` | Kết quả cổng kiểm tra tự động | Do script sinh ra |

Lệnh chạy, đứng ở thư mục `TikTokSeries`: `python3 bat-com-cho-me/_tools/build_phim.py`. Thêm số cảnh nếu chỉ muốn sinh lại prompt của vài cảnh, ví dụ `... build_phim.py 13 14`.

## Thiết lập Flow (bắt buộc)

- **Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash.** Flow gỡ Omni 1.1 (và Veo 3.1) từ 8/12/2026, nên cả phim làm bằng 1.2 cho đồng nhất.
- Tỉ lệ 16:9, độ phân giải 720p, x2 (tạo 2 bản để chọn).
- Độ dài lấy đúng số giây ghi ở dòng đầu prompt. Script chỉ dùng 4, 6, 8 hoặc 10 giây và tự chọn độ dài đủ cho thoại.
- Đính **đúng** các ảnh ghi ở cột "Đính trên Flow", không thêm ảnh khác. Ấn Cmd+A trong ô prompt sẽ đính cả lưới ảnh; nếu lỡ thì bấm X để gỡ.
- Đặt tên kết quả trên Flow theo mẫu `B1-<shot> · <tên>`. Khi tải về, giữ mã shot trong tên file.
- Phim 16:9 **không** nối khung cuối của clip trước sang clip sau. Mỗi shot là một lần tạo mới bằng Ingredients (theo `FLOW_GUIDE.md`).
- Tín dụng: 169 shot × 2 bản ≈ 28,5 phút video. Nên làm theo đợt từng hồi, soát xong đợt trước mới làm đợt sau.

## Skill đã áp dụng

| Skill | Áp dụng thế nào | Nằm ở đâu |
|---|---|---|
| **fk-scriptwriter** | Đủ 10 kiểu cảnh: thiết lập không gian (03-01, 10-01, 18-01), đối thoại hai người, phản ứng, chèn cận đạo cụ (01-07, 04-07, 09-04), montage (cảnh 12), rình qua vật cản (06-08 qua ô kính, 07-01 ống kính tele), chuyển cảnh không khí (13-01), lặng thinh (01-11, 07-10). Mỗi shot có cung cảm xúc A → B. Cảm xúc tả bằng biểu hiện cơ thể, không dùng tính từ trừu tượng (14-08: *lips part without a sound*; 15-06: *pupils freeze*). Mỗi shot chỉ một hành động chính. Mỗi cảnh kết bằng một câu treo. | `build_phim.py` → `SCENES` |
| **fk-character-bible** | Ngoại hình khóa trong ảnh tham chiếu, prompt chỉ tả hành động. Có ma trận bộ đồ theo diễn biến: Huệ đi từ áo dạ đỏ, son đỏ (HU1) sang mặt mộc (HU4) rồi đồng phục công nhân (HU3). Mỗi bộ đồ là một nhân vật riêng trên Flow. Có dấu hiệu nhận dạng cố định: nốt ruồi trên môi Huệ, răng cửa sún của Bin, vệt vôi trên tay Thật. Tên nhân vật đều hư cấu. | `PEOPLE`, `LOOK`, `NHAN_VAT_FLOW.md` |
| **fk-camera-guide** | Mỗi shot ghi tiêu cự (35/50/65/85 mm, macro, tele) và chuyển động máy thành một câu riêng. Dùng shot – đáp shot cùng một phía trục 180°. Ánh sáng khóa theo bối cảnh. Màu chia theo hồi: hồi 1 thu ấm, hồi 2 lạnh nhạt, hồi 3 xanh xám đêm, phần kết ấm mùa xuân. | `PLACES`, `GRADE`, cột "Máy" |
| **fk-cinematic-transitions** | Cắt khớp hình bát cơm (01-11 → 06-06 → 12-05 → 18-08). Cắt khớp âm điện thoại rung (01-07 → 13-04). Khi dựng dùng thẻ chữ thời gian và nơi chốn đầu mỗi cảnh. | `CAU_CHUYEN.md` (trục thời gian), mục *Dựng* bên dưới |
| **fk-sound-design** | Clip không có nhạc, chỉ có tiếng môi trường riêng của từng bối cảnh và tiếng động đúng thời điểm. Nhạc nền Flow Music lót khi dựng, tự hạ nhỏ khi có thoại. | `PLACES` (cột âm), mục *Dựng* |
| **fk-gen-refs** | Ảnh nhân vật dọc, toàn thân, nền xám; ảnh đạo cụ ngang 16:9. Ảnh cưới tạo từ ảnh ★ của hai vợ chồng để khớp mặt. | `NHAN_VAT_FLOW.md` |
| **fk-review-video** | Soát theo đợt: 4–8 khung mỗi shot, soi bốn góc tìm logo, nghe lại thoại bằng máy so với kịch bản. | Mục *Soát* bên dưới |
| **fk-thumbnail-guide / fk-youtube-seo** | Đề xuất ảnh thu nhỏ và hướng đặt tiêu đề có sẵn ở cuối file này. Bộ mô tả đầy đủ sẽ viết khi có bản dựng. | Cuối file |
| **flowkit/docs/OMNI_FLASH.md** (soát lại 10/12) | Omni 1.2 Flash tạo 3–15 giây, bước 1 giây: shot thoại chỉ tạo dài hơn phần dùng khoảng 0,5 s (trừ shot chừa rộng có chủ ý và 14-04, 14-11 khóc nói chậm). Prompt tả chuyển động, máy, mốc giây và âm thanh; ảnh tham chiếu giữ mặt. Thêm dòng `[TIMING]` chia ba nhịp theo giây (fk-scriptwriter C2), phần cuối giữ yên, không thêm hành động hay lời. Thoại viết đúng cú pháp `@Tên says: "…" (no subtitles) — giọng` (fk-scriptwriter E, fk-camera-guide). Hai cặp cùng cỡ cảnh liền nhau được đổi (07-07 sang cận sát, 17-03 sang qua vai) theo luật xen cỡ cảnh (C7). Không dùng phần tạo video tự động của FlowKit. | `timing()`, `timing_line()`, `prompt()` |
| **OMNI_FLASH.md** | Omni 1.2: 4/6/8/10 giây, Ingredients, 720p. Prompt chỉ tả chuyển động, máy quay và thoại; ảnh tham chiếu lo phần ngoại hình. | `OMNI_DURS`, dòng đầu mỗi prompt |

## Công thức viral (áp vào dựng và đăng)

Tra cứu ngày 08/12/2026, nguồn ở cuối mục. Chuyện "cắm sổ đỏ vì cờ bạc" là đề tài người Việt đang quan tâm thật, có trên VnExpress và trong video "làm lại cuộc đời".

1. **Mở bằng cảnh tua trước 8 giây, không mở bằng chữ.** Ghép 3 shot của cảnh 13, không tốn tín dụng tạo thêm:
   - 13-03: Na áp điện thoại "Mẹ ơi, nghe máy đi mẹ…"
   - 13-04: điện thoại úp mặt rung trên bàn karaoke
   - 13-09: Na đạp xe chở em trong mưa

   Màn đen, thẻ chữ "Hai tháng trước", rồi vào 01-01. Khung hình đầu tiên phải là **mặt người** hoặc **cao trào**, vì các phân tích về giữ chân người xem đều cho thấy 3 giây đầu quyết định phần lớn lượt xem.
   Phim trước bỏ cảnh mở đầu vì nó trùng cả một cảnh. Lần này đoạn mở chỉ 8 giây, không lộ kết, chỉ đặt câu hỏi: *mẹ ở đâu?*
2. **Mỗi cảnh kết bằng một câu treo**, đã có trong dàn ý. Khi cắt shorts, mỗi phần kết ở 5 giây cuối bằng câu treo của cảnh đó.
3. **Đăng shorts thành chuỗi "Phần 1…6"**, không đăng lẻ. Mỗi phần 60–90 giây, mở bằng câu móc, kết bằng câu hỏi. Ghim bình luận: *"Bạn có tha thứ không?"*
4. **Chữ móc trên khung đầu: 3–7 chữ**, ví dụ "MẸ ƠI, NGHE MÁY ĐI…", "BÁT CƠM KHÔNG AI ĂN", "CHỒNG TRẢ NỢ THAY VỢ".
5. **Âm thanh là một nửa cảm xúc.** Tiếng mưa, tiếng xích xe tuột, tiếng điện thoại rung đã ghi trong từng prompt. Nhạc nền chỉ vào ở các nhịp cảm xúc lớn.
6. **Cú lật ở khoảng 75% thời lượng phim** (cảnh 15, "Tháng nào chồng chị cũng trả"), kết mở để người xem tranh luận trong bình luận.

Nguồn: [Hook Engineering 2026](https://dev.to/bulkdl/hook-engineering-the-science-of-the-first-3-seconds-in-short-form-video-2026-2jp9) · [vidIQ: Viral Hooks for Shorts 2026](https://vidiq.com/fr/blog/post/viral-video-hooks-youtube-shorts/) · [invideo: AI micro-drama hooks & cliffhangers](https://invideo.io/blog/ai-micro-drama-hooks-cliffhangers/) · [Why AI drama series beat single videos](https://dev.to/cartney/why-ai-drama-series-for-reels-crush-single-videos-1pcf) · [VnExpress: Vợ thua bạc online 3 tỷ](https://vnexpress.net/vo-thua-bac-online-3-ty-dong-4380181.html)

## Tài sản trên Flow (dự án "Bát Cơm Chờ Mẹ")

- **18 nhân vật** (mục Nhân vật), mỗi bộ đồ là một nhân vật. Cùng một người thì dùng cùng một giọng: Thật dùng Algieba, Huệ dùng Autonoe, Na dùng Leda, Bin dùng Fenrir, bà Sáu dùng Gacrux, Long dùng Algenib, bà Tư Liên dùng Kore.
- **12 bối cảnh** (ảnh 16:9, tên "Bối cảnh · …"), tự đính vào mọi shot quay ở bối cảnh đó.
- **11 đạo cụ** (tên "Đạo cụ · …").
- Cột "Đính trên Flow" của mỗi shot đã gồm nhân vật, đạo cụ và bối cảnh, tối đa 7 ảnh.

## Bài học từ "Hợp Đồng Làm Cháu" (đã khóa vào script)

| # | Lỗi đã gặp | Cách chặn ở phim này |
|---|---|---|
| 1 | Người đang nói không có trong hình | Cổng kiểm tra **báo lỗi** nếu người nói không có trong khung. Người qua đường có thoại (cô giáo, y tá) được tả là đứng trong khung, thấy rõ mặt. Hai đầu cuộc gọi điện thoại cắt qua lại, mỗi người nói trong shot của mình (11-02/11-03, 13-05/13-06). |
| 2 | Omni tự nhảy góc máy giữa clip (01-01 cũ) | Dòng đầu luôn là *A single continuous N-second shot, one camera angle, no cuts*; `[AVOID]` chặn *any cut or second camera angle* |
| 3 | Người qua đường che nhân vật (01-03 cũ) | *Background people stay distant, blurred*; cảnh đông người (16-03) không có nhân vật chính |
| 4 | Logo kênh truyền hình ở góc hình | `[AVOID]` chặn *TV channel logos or broadcaster bugs in any corner*. Không bao giờ dùng logo hay chữ trên hình. |
| 5 | Đạo cụ mỗi shot một kiểu (di ảnh bố Minh) | 10 đạo cụ có ảnh tham chiếu riêng và khối `[PROPS]`. Bàn thờ nhà bà Sáu cố ý **không có di ảnh**. |
| 6 | Sai tư thế, sai vật lý (cõng ngược, ghế cỡ người lớn, ba người một xe máy) | Không có cảnh cõng. Đèo em bằng xe đạp: buộc khăn, em ngồi sau. Ôm thì tả theo tư thế: Na nắm áo mưa của bố, bố giữ vai (14-03). `[AVOID]` chặn *bodies merging*. |
| 7 | Bà Thoa cầm gậy selfie trông như máy quay | Điện thoại luôn cầm tay, úp mặt hoặc màn hình không đọc được |
| 8 | Thoại bị cụt, lặp hoặc nói vội | Tốc độ 3,6 âm tiết/giây. Im lặng 0,5 giây trước câu đầu và 0,9 giây sau câu cuối. Mỗi shot tối đa 2 người nói. Câu dài nhất 12 âm tiết. Có dòng *each line spoken exactly once*. |
| 9 | Clip ngắn hơn kế hoạch nên lệch hình và tiếng khi ghép | `shots.json` có cả `duration_s` (độ dài tạo) và `cut_s` (độ dài dùng). Khi ghép, đo độ dài theo **luồng hình**. Dựng hình bằng `pipe_enc.sh`, tiếng cắt chính xác theo số khung (bộ `_tools` của phim cũ). |
| 10 | Viền đen hoặc khung bo góc | Prompt đã ghi *without letterbox bars*. Khi ghép, dùng `ghep_tung_phan.py` tự đo viền rồi phóng to, với `CROP` / `MANUAL_CROP` |
| 11 | Trục thời gian ngược, thay đồ vô lý | Bảng trục thời gian và phần kiểm tra logic trong `CAU_CHUYEN.md`. Đổi bộ đồ đều có lý do: Thật thay áo cho tối kỷ niệm (06-02); Huệ bỏ son phấn sau đêm ở trạm xá. |
| 12 | Flow từ chối một số câu thoại | Thoại tránh từ nhạy cảm (không có "cờ bạc", "đánh bạc", "lô đề", "vay nặng lãi"). Chiếu bài tả là *an evening card game among neighbours* (chỉ vài tờ tiền nhỏ, không có cọc tiền, không có khói thuốc). Cảnh 01-06 bị chặn cả 2 bản khi có "cigarette smoke" + "sweeps a pile of notes" + "Chung tiền"; bỏ ba thứ đó thì qua. Cảnh 02-05 (Long đếm cọc tiền đẩy qua quầy) cũng bị chặn cả 2 bản; đổi thành *một phong bì dày* thì qua. Tiền mặt trong khung luôn tả bằng phong bì hoặc túi buộc kín. Lần thử lại 02-05 (phong bì + "Em đưa chị gấp ba") và 02-08 ("eyes go cold and calculating") vẫn bị chặn: bỏ chữ "gấp ba", bỏ tả ánh mắt hiểm, thoại cho vay nói nhẹ đi. Lần thứ ba 02-08 có Huệ trong khung và câu "Lần sau cần thêm, chị cứ mang giấy tờ nhà sang" vẫn bị chặn; đổi thành "Chị cần gì cứ qua em nhé" thì qua. Kết luận: **ở tiệm, mọi câu nói về vay, lãi, chuộc, sổ đỏ, giấy tờ nhà đều bị chặn**. Đã nói giảm sẵn 09-01, 09-03, 11-03, 15-05, 16-07; script cảnh báo nếu thêm câu kiểu này ở tiệm. Ở nơi khác (nhà bà Sáu, công trình, cổng nhà) giữ nguyên văn, bị chặn mới sửa. **Không đổi chữ "pawnshop" trong [PLACE]**: bản 02-08 tả là "gold and jewellery shop" thì Flow vẽ ra một tiệm khác hẳn (tường be, kệ vàng), lệch với các shot còn lại của cảnh 02. Thứ bị chặn là câu thoại, không phải chữ "pawnshop". Nếu vẫn bị từ chối, lần lượt thử các bước dưới đây. |
| 13 | Không nhắc METACREW | Không có ở bất kỳ đâu trong phim |
| 14 | Chỉ dùng một model cho cả phim (Omni 1.2, vì 1.1 đã bị gỡ) | Đã khóa trong script và ghi trong thiết lập Flow ở trên |
| 15 | Ngày 08/12, sau khoảng 50 lượt gửi bằng script trong một buổi, Flow trả lỗi "Chúng tôi nhận thấy có hoạt động bất thường" cho cả loạt (đã hoàn credit) | Không điều khiển Flow bằng script nữa. Tạo tay từng shot theo `film/v1/CON_LAI.md`; prompt nằm sẵn trong `film/v1/cXX/`. Ngày 09/12 thử gửi lại một shot thì bị từ chối quyền, nên tạo video là việc làm tay; tải về, duyệt và ghép vẫn tự động |

**Khi Flow từ chối một shot** (theo fk-scriptwriter, mục L2), thử lần lượt:
1. Đổi góc máy sang sau lưng hoặc ba phần tư.
2. Đổi từ trong `[ACTION]`: *card game → evening game of cards with friends*; *money → a white envelope or a tied bag*. Giữ nguyên chữ *pawnshop* trong `[PLACE]` (đổi sang "gold/jewellery shop" thì Flow vẽ tiệm khác, xem bài học 12).
3. Rút ngắn câu thoại hoặc nói giảm.
4. Với shot có trẻ em: bỏ cận cảnh, chuyển sang cỡ trung.

## Cảnh báo còn lại (đã biết)

- **18-06 và 18-12** có cả bốn người trong một khung (mâm cơm cả nhà). Omni dễ lẫn mặt khi có bốn ảnh tham chiếu, nên tạo 2–4 bản. Nếu không bản nào đạt, dựng lại 18-06 thành hai shot hai người.
- Thoại nói chậm vì khóc (14-04, 14-11) có thể kéo dài hơn mốc giờ trong prompt. Độ dài tạo đã chừa đủ.

## Soát sau mỗi đợt render

1. Tải clip về, đặt tên theo mẫu `B1-<shot>_<id8>.mp4`, rồi gom vào `film/v1/clips/` (dùng `gom_clip.py` / `gom_tam.py` của phim cũ, đổi tiền tố từ V3 sang B1).
2. Xem 4–8 khung mỗi shot. Soi phóng bốn góc tìm logo. Kiểm tra mặt và bộ đồ có khớp ảnh tham chiếu, đạo cụ có khớp ảnh đạo cụ.
3. Nghe lại thoại bằng máy (whisper turbo), so với cột Thoại. Shot nào sai câu, lặp câu hoặc mất câu thì làm lại.
4. Kiểm tra logic từng shot: ai đang nói thì phải thấy mặt; tư thế và cỡ đồ vật phải hợp lý.
5. Ghi kết quả vào `film/v1/REVIEW.md`. Shot làm lại giữ bản cũ trong `clips/_cu/`; khi phim đã xong thì xóa.

## Dựng

- Ghép bằng `_tools/ghep_phim.py` (đọc `film/v1/picks.json`): tự cắt viền đen, nới điểm cắt khi còn tiếng, cân mức thoại −19 LUFS và cân âm nền shot không thoại theo nền của cảnh, nối 0,3 s đuôi tiếng qua điểm cắt, tên phim và thẻ thời gian chồng lên hình (không dùng thẻ đen), mờ qua đen giữa các cảnh, mờ cuối phim, chuẩn hoá −16 LUFS / −1,5 dBTP.

- **Cảnh tua trước 8 giây** (xem mục Công thức viral), sau đó phim chạy đúng thứ tự thời gian.
- **Tiêu đề** "BÁT CƠM CHỜ MẸ" đặt sau shot 01-04, ngay câu "Mẹ đi họp hội phụ nữ", rồi cắt sang 01-05 (tiếng quân bài đập).
- **Thẻ chữ** đầu mỗi cảnh lấy từ cột "Thời điểm" trong `kich-ban/README.md`. **Tên nhân vật** hiện ở lần xuất hiện đầu tiên: Na (01-02), Bin (01-04), Huệ (01-06), Long (01-09), Thật (03-01), bà Sáu (04-01).
- **Nhạc:** Flow Music, piano và đàn bầu thật nhẹ, chỉ lót dưới thẻ chữ, montage cảnh 12, đoạn đạp xe 13-09 → 13-10 và đoạn kết 18-12. Nhạc tự hạ nhỏ khi có thoại. Toàn phim chuẩn −16 LUFS, shorts −14 LUFS.
- Kết phim: giữ khung 18-12, lặng 2 giây rồi hiện thẻ "Có những bát cơm, đợi bao lâu cũng vẫn đợi."
- Khi đăng YouTube nhớ bật **"Nội dung bị thay đổi hoặc tổng hợp: Có"**.

## Gợi ý shorts (mỗi cảnh mở bằng câu móc, kết bằng câu hỏi)

1. **"Phần mẹ"** (01): Na úp bát cơm cho mẹ, cắt sang Huệ đang ở chiếu bài.
2. **"Con heo đất"** (05): "Mẹ mượn. Mai mẹ trả gấp đôi." "Vâng."
3. **"Em ăn cơm chưa?"** (07): người chồng bắt gặp vợ mà câu đầu tiên vẫn là hỏi vợ ăn cơm chưa.
4. **"Mười một cuộc gọi"** (13 + 14): Na đạp xe đưa em đi trạm xá trong mưa.
5. **"Tháng nào chồng chị cũng trả"** (15): cú lật.
6. **"Bát cơm nóng"** (18): đoạn kết.

## Ảnh thu nhỏ và tiêu đề (bản nháp)

- **Ảnh thu nhỏ:** 13-09 (Na đạp xe trong mưa, em buộc sau lưng), chữ to "MẸ ƠI, NGHE MÁY ĐI…". Hoặc 18-08 (Na hai tay đưa bát cơm), chữ "BÁT CƠM THỨ TƯ".
- **Tiêu đề:** *BÁT CƠM CHỜ MẸ | Vợ mải chơi bỏ bê con, chồng âm thầm làm một việc khiến cả xóm lặng người*
