# Setup MakeMyClip + VoiceStudio trên Mac

Cập nhật 05/12/2026. Dự án: /Users/iseul-a/Documents/TikTokSeries/english-dubbing

## Đã cài và kiểm tra

| Thành phần | Kết quả |
|---|---|
| MakeMyClip Editor | 0.6.2, cài riêng trong dự án |
| Node.js | v24.23.0, bản portable ARM64, đã đối chiếu SHA-256 của bản tải |
| FFmpeg / FFprobe | Dùng bản Homebrew hiện có, FFmpeg 9.0.2 |
| VoiceStudio | Ứng dụng 0.5.8 đã có trong /Applications |
| VoiceStudio backend | GET http://127.0.0.1:3900/health trả OK; MPS (Apple Silicon) |
| Kiểm tra dựng | Ingest → thêm chữ → xem preview → xuất MP4 2 giây thành công |
| Video thử | H.264 960×540, AAC 48 kHz, đúng 2 giây |
| Model sinh giọng | Chưa tải mới; đang chờ lựa chọn của bạn |
| Kiểm thử lồng tiếng | Chưa thực hiện; chưa có nguồn phim và cast giọng cho bài thử |

MakeMyClip được cài bằng Node riêng trong tools, không đổi Node toàn máy. Không cần cấu hình MCP để chạy CLI. Chưa thêm server vào cấu hình Codex.

## Mở công cụ

Nhấp đúp:
- /Users/iseul-a/Documents/TikTokSeries/english-dubbing/StartEditor.command
- /Users/iseul-a/Documents/TikTokSeries/english-dubbing/OpenVoiceStudio.command

Hoặc chạy trong Terminal:

```sh
cd /Users/iseul-a/Documents/TikTokSeries/english-dubbing
./bin/check-setup
./bin/clip ui
```

Để gọi từ bất kỳ thư mục nào:

```sh
/Users/iseul-a/Documents/TikTokSeries/english-dubbing/bin/clip ingest "/duong/dan/phim.mp4"
/Users/iseul-a/Documents/TikTokSeries/english-dubbing/bin/voicestudio --help
```

Các launcher và lệnh kiểm tra đã chạy được. Giao diện trình duyệt của lệnh ui chưa được kiểm thử tương tác trong lần setup này.

## Chọn model tiếng Anh

VoiceStudio hiện chọn OmniVoice. Theo thông báo của repo, weights mặc định có điều khoản CC-BY-NC; không coi việc ứng dụng chạy được là đủ quyền dùng model đó cho kênh kiếm tiền.

Hai lựa chọn đang chờ bạn chọn:
- Qwen3-TTS 0.6B Base 8-bit, khoảng 2 GB: giữ giọng theo mẫu được phép; model ID mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit.
- Qwen3-TTS 1.7B VoiceDesign 4-bit, khoảng 1,4 GB: tạo giọng mới riêng cho từng vai; model ID mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit.

Model card của hai bản này ghi Apache-2.0. Cần giữ đúng model/version và kiểm tra nguồn giọng, không suy ra quyền sử dụng giọng diễn viên chỉ từ license model.

Nguồn:
- https://github.com/debpalash/VoiceStudio/blob/main/LICENSE-NOTICE.md
- https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit
- https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit

Hướng dẫn agent của VoiceStudio yêu cầu hỏi trước khi tải model, nêu dung lượng và license:
https://github.com/debpalash/VoiceStudio/blob/main/docs/install/agent.md

## Bắt đầu phim đầu tiên

1. Đặt master vào input; phụ đề, thoại, M&E và mẫu giọng được phép vào references. Giữ nguyên bản gốc.
2. Mở PROMPT-DUB-ENGLISH.txt, điền INPUT_PATH, ASSET_PATHS và RIGHTS_AND_VOICE_SCOPE.
3. Dán prompt vào cuộc chat làm phim. Prompt trỏ tới hai CLI đã cài và yêu cầu tự kiểm tra capability của phiên bản thực tế.
4. Làm đoạn thử 60–90 giây, giữ giọng cố định theo vai; duyệt lỗi timing, phát âm và mix trước khi mở rộng.
5. Dùng M&E từ bên cung cấp phim để bảo toàn nhạc/hiệu ứng; bài thử cần đánh dấu lỗi nếu phải tách từ mix tổng.

Phim tiếng Trung cần ASR đa ngôn ngữ. VoiceStudio đã có model ASR; không tải thêm Whisper chỉ để chạy MakeMyClip. MakeMyClip hiện báo thiếu MAKEMYCLIP_WHISPER_MODEL cho chức năng transcript riêng của nó; phần dựng và xuất video vẫn hoạt động.

Không đặt token hoặc API key vào prompt. Nếu VoiceStudio cần Hugging Face token cho diarization, nhập trong phần cài đặt của ứng dụng.

## Thư mục và bằng chứng

- input: master nguồn.
- references: phụ đề, M&E, hồ sơ giọng.
- projects: phiên dựng MakeMyClip.
- pilot: bài thử từng phim.
- exports: đầu ra để bàn giao.
- config/runtime.json: đường dẫn công cụ và phiên bản thực tế.
- config/workflow.json: cấu hình quy trình tiếng Anh.
- qa/setup-status.json: kết quả kiểm tra thành phần.
- qa/editor-smoke-result.json: kết quả dựng thử.
- qa/setup-test-export.mp4: video thử đã xuất.
- qa/setup-test-preview.jpg: preview đã kiểm tra trực quan.

Đây là setup công cụ và bộ hướng dẫn. Chưa thực hiện lồng tiếng toàn phim, tải phim nguồn, gửi liên hệ mua quyền hoặc đăng YouTube.

