# Quy trình lồng tiếng Anh theo nhân vật

## MakeMyClip và StudioVoice thực sự làm được gì?

### Takeaway
MakeMyClip Editor đã có trong workspace nhưng là công cụ dựng, phụ đề và chuyển dự án; chưa có bằng chứng đây là bộ lồng tiếng phim tự động. Tên StudioVoice chưa đủ để xác định sản phẩm, nên không hứa ghép hai công cụ sẽ tự dịch, giữ giọng và khớp môi.

### Cited Findings
- MakeMyClip Editor xử lý dựng theo transcript, cắt khoảng lặng/take lặp, phụ đề và xuất sang Final Cut Pro, Resolve, Premiere. README phân biệt rõ công cụ này với bộ tạo giọng và bộ dựng/trộn âm thanh nhiều track; phim dài nhiều trăm clip không phải trường hợp phù hợp nhất. — [MakeMyClip Editor, tài liệu chính thức](https://github.com/MakeMyClip/editor)
- Tài liệu dành cho agent mô tả giới hạn single video + audio track của v1, chưa phải NLE nhiều track. Không nên dùng MakeMyClip làm nơi mix toàn bộ giọng nhân vật, nhạc và hiệu ứng của phim hành động. — [MakeMyClip llms.txt](https://github.com/MakeMyClip/editor/blob/main/llms.txt)
- Kiểm tra read-only manifest trong bundle local cho thấy tên MakeMyClip Editor, phiên bản 0.4.2, có timeline_edit, timeline_transcript, timeline_export và doctor; không có công cụ TTS/dubbing. Đây là phiên bản bundle lưu trong thư mục, không chứng minh đã cài hay đang chạy. — [Bundle local](/Users/iseul-a/Documents/TikTokSeries/stickman/_tools/makemyclip-editor.mcpb)
- NVIDIA Studio Voice là speech enhancement: giảm ảnh hưởng micro, nhiễu và vang để nâng chất lượng lời nói. Model card không mô tả đây là engine dịch hoặc tạo giọng theo nhân vật. Đây là một sản phẩm trùng tên, chưa xác định là công cụ người dùng nói tới. — [NVIDIA Studio Voice model card](https://build.nvidia.com/nvidia/studiovoice/modelcard)
- Một sản phẩm khác tên Decosa Studio/Voice xuất hiện trong kết quả tìm kiếm chính thức, mô tả dubbing tiếng Tây Ban Nha bằng giọng được đồng ý và audio drama; trang đánh dấu chức năng đang tắt. Open trực tiếp lỗi, nên thông tin này chỉ để nhận diện ứng viên, không dùng làm khuyến nghị triển khai. — [Decosa Studio/Voice](https://decosa.ai/studio/voice)
- Ví dụ engine dubbing đã có tài liệu kiểm chứng: ElevenLabs cho nhập transcript với speaker_id để giữ giọng từng người và các đoạn có thời gian bắt đầu/kết thúc. Đây là phương án đối chiếu khả năng, chưa phải lựa chọn của người dùng. — [Bring your own transcript](https://elevenlabs.io/docs/eleven-api/guides/how-to/dubbing/bring-your-own-transcript)
- Giao diện Dubbing Studio v1 của ElevenLabs hiện ghi maintenance mode, chỉ nhận sửa lỗi quan trọng; không nên giới thiệu như tính năng mới đang phát triển. Nó có sửa lời, phân vai, tạo lại từng câu, audio nền và Manual Dub. — [Dubbing Studio](https://elevenlabs.io/docs/eleven-creative/products/dubbing/dubbing-studio)

### Inferences
- Phân công công cụ đề xuất: MakeMyClip dựng teaser, chọn/cắt cảnh và phụ đề; engine voice/dubbing đảm nhiệm từng câu thoại; Resolve hoặc DAW xử lý mix nhiều track và xuất master.
- Với MakeMyClip, giữ nguyên các khoảng ngừng diễn xuất của phim. Tính năng xóa im lặng phù hợp hội thoại/podcast không đồng nghĩa nên áp dụng hàng loạt lên phim truyện.
- Nếu StudioVoice người dùng nói đến là NVIDIA thì nó chỉ là khâu làm sạch âm thanh, cần thêm engine TTS/dubbing.

### Gaps
- Chờ link chính xác của StudioVoice và xác nhận MakeMyClip Editor hay website khác; hiện không đủ bằng chứng xác nhận khả năng speaker diarization, voice lock, clone giọng xuyên ngôn ngữ, lip sync, xuất stems hay chi phí của StudioVoice.
- Chưa test bundle local, chưa cài/cập nhật hoặc dựng video nào trong task này.
- Tìm kiếm có phạm vi trong stickman, flowkit và .agents không thấy nhắc StudioVoice/Qwen-TTS trong các file văn bản được quét; không suy ra máy không có ứng dụng.

## Làm tiếng Anh theo vai thế nào để vẫn có chất điện ảnh?

### Takeaway
“Đúng chất từng nhân vật” nên là một diễn viên lồng tiếng hoặc một voice ID cố định cho từng vai, có chỉ đạo diễn xuất theo cảnh. Tái tạo chính xác giọng diễn viên gốc là phạm vi khác, cần quyền/đồng ý phù hợp và tuân thủ chính sách của engine sử dụng.

### Cited Findings
- Chính sách ElevenLabs cấm tái tạo giọng/danh tính người đang sống khi không có sự đồng ý rõ ràng và có hiểu biết hoặc ủy quyền hợp lệ khác. Không coi việc lấy được file phim là đã có quyền clone giọng. — [ElevenLabs Prohibited Use Policy, cập nhật 09/10/2026](https://elevenlabs.io/use-policy)
- Instant Voice Cloning yêu cầu xác nhận quyền và consent; từng loại clone có quy trình khác nhau. — [Instant Voice Cloning](https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning)
- Netflix xem dubbing là một quá trình sản xuất; hướng dẫn nhấn mạnh diễn xuất, ý đồ gốc, lip-sync dựa vào hình, và ghi lại thay đổi kịch bản. Đây là chuẩn tham khảo nghề nghiệp, không phải điều kiện bắt buộc riêng của kênh YouTube này. — [Dubbing Guiding Principles](https://partnerhelp.netflixstudios.com/hc/en-us/articles/10258052221459-Dubbing-Guiding-Principles)
- Hướng dẫn mix yêu cầu đặt thoại vào không gian và phối cảnh của cảnh quay, cân cùng M&E, giữ treatment nhất quán cho bộ đàm/điện thoại/mũ phi hành gia; tránh time-stretch gây giả âm và cắt mất đầu/cuối lời. — [Netflix Mixing Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360017944573-Netflix-Mixing-Style-Guide-For-Dubbed-Content)
- Tài liệu lưu trữ dubbing phân biệt M&E đầy đủ và dialogue track bản dub đã căn chỉnh; không chỉ có một file mix tổng. — [Dubbing archival asset specifications](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360002110287-Dubbing-and-Audio-Description-Archival-Asset-Specifications)
- Manual Dub minh họa dữ liệu tối thiểu theo câu: speaker, start_time, end_time, transcription, translation, kèm video và audio foreground/background. — [ElevenLabs Manual Dub](https://elevenlabs.io/docs/eleven-creative/products/dubbing/dubbing-studio)

### Inferences
Quy trình đề xuất, chưa thực thi:
1. Nhận bản master từ bên cấp phép, transcript/subtitle có timecode, M&E (nhạc + hiệu ứng không có thoại), dialogue stem và các optional tracks. Khóa picture edit và frame rate trước khi căn thoại.
2. Chép lời/diarize rồi người hiểu tiếng Trung kiểm tra tên nhân vật, người nói ngoài hình và câu chồng lên nhau. Gắn speaker_id theo nhân vật, không theo số cảnh.
3. Viết lời thoại tiếng Anh tự nhiên theo tình huống, ý đồ và thời gian nhân vật mở miệng. Lập bảng thống nhất cách đọc tên riêng, công nghệ, địa danh; không tự đổi tên nhân vật giữa các tập.
4. Chốt cast: mỗi vai một voice ID và mô tả ổn định về tuổi giọng, âm vực, chất giọng, accent, cách nói. Ví dụ đội trưởng: nam trung trầm ngắn gọn; kỹ sư: nữ trung rõ và nhanh khi khẩn cấp; phản diện: nam trầm tiết chế. Không làm mọi vai cùng một giọng kể.
5. Sinh/thu từng cue với chỉ đạo ngắn về mục đích câu và cảm xúc; lưu các take. Đánh giá câu thì thầm, hét, thở gấp riêng. Câu quá dài thì sửa lời/take, không kéo tốc độ quá mức để nhét vào.
6. Căn thoại theo hình; tạo hiệu ứng radio/helmet đúng bối cảnh; mix với M&E trong Resolve/Fairlight hoặc DAW. Nếu chỉ có mix tổng và phải tách giọng AI, đánh giá tổn thất tiếng súng, gió, nhạc trước khi chốt phim.
7. Lip-sync sửa hình chỉ là bước tùy chọn khi có quyền chỉnh hình và công cụ đã kiểm chứng; ưu tiên timing thoại tốt, không hứa tự động khớp 100%.
8. Xuất bản tiếng Anh, dialogue stem, subtitle SRT tiếng Anh đã rà soát, cue sheet/as-recorded script và voice map để lần sau sửa không đổi giọng.

### Gaps
- Chưa có phim được cấp phép và stems nên chưa thể báo chất lượng tách giọng, độ khớp môi, chi phí/phút hay thời gian xử lý thực.
- Chưa xác nhận quyền clone của diễn viên cụ thể nào; bản kế hoạch mặc định cast giọng original/được cấp phép hợp từng vai.
- Không khuyến nghị giả giọng người nổi tiếng, hứa diễn viên gốc đã lồng tiếng Anh, hoặc tạo false endorsement.

## Bài thử 60–90 giây nên kiểm tra những gì?

### Takeaway
Làm một đoạn thử khó nhưng ngắn trước khi xử lý cả phim: ba nhân vật, một câu chồng thoại, thay đổi cỡ cảnh, một câu căng thẳng và một cảnh có nhạc/hiệu ứng mạnh. Đây là thiết kế kiểm thử đề xuất, không phải benchmark hay chuẩn bắt buộc của nền tảng.

### Cited Findings
- Dubbing Studio hỗ trợ đổi phân vai, chỉnh thời lượng clip và sinh lại từng đoạn; transcript có speaker_id và timecode là nền tảng cho kiểm tra nhất quán. — [Dubbing Studio](https://elevenlabs.io/docs/eleven-creative/products/dubbing/dubbing-studio); [Transcript guide](https://elevenlabs.io/docs/eleven-api/guides/how-to/dubbing/bring-your-own-transcript)
- Hướng dẫn sáng tạo coi trọng giữ trải nghiệm diễn xuất và âm thanh gốc; xử lý vấn đề M&E thay vì để bản dub phá không gian phim. — [Dubbing Creative Guidelines](https://partnerhelp.netflixstudios.com/hc/en-us/articles/11220839130771-Dubbing-Creative-Guidelines-Films-Series-English)

### Inferences
- Cấu trúc bài thử: 0–20 giây thoại nhỏ ở cảnh cận; 20–45 giây đối đáp ba vai, có ngắt lời; 45–70 giây hành động/bộ đàm/hét; 70–90 giây trở về giọng bình thường cùng nhân vật để kiểm tra drift.
- Điều kiện duyệt nội bộ đề xuất: không gán nhầm người nói; không thay voice ID giữa cảnh; người kiểm tiếng Anh hiểu lời mà không nhìn phụ đề; tên và thuật ngữ đọc nhất quán; không còn thoại Trung chồng lên tiếng Anh ngoài chủ ý; tiếng súng/nhạc/foley không bị hụt hoặc méo do tách giọng; không clip/chói/cắt mất phụ âm; thoại không trượt rõ so với miệng; nghe kiểm bằng tai nghe và loa điện thoại.
- Cần ít nhất một người hiểu tiếng Trung so nghĩa và một người tiếng Anh tốt đánh giá tự nhiên/diễn xuất. Có thể cùng một người nếu đủ năng lực hai ngôn ngữ.
- Ghi cost thực của bài thử: số giây thoại, số ký tự/credit, số take phải làm lại, phút dịch/chỉnh lời, phút mix, phút QC. Dùng tỷ lệ làm lại thực để ước tính pilot 5 phút tiếp theo; không nhân máy móc chi phí 90 giây cho cả phim nhiều bối cảnh.
- Đề xuất schema nội bộ mở rộng: cue_id, speaker_id, in, out, source_zh, dialogue_en, intention, pronunciation_note, voice_id, take_id, qc_status. CSV theo engine sẽ được chuyển từ bảng này khi chọn xong công cụ.

### Gaps
- Đây chỉ là kế hoạch test. Chưa có file nào được lồng tiếng và không có số đo chất lượng/kết quả giả định.

