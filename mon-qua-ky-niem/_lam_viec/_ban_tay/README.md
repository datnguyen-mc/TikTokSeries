# Món Quà Kỷ Niệm

Phim drama gia đình khoảng 26 phút: bảy ngày trước tiệc kỷ niệm 10 năm cưới, Daniel biết vợ mình ngoại tình với bạn học cũ và im lặng chuẩn bị một món quà để trao giữa bữa tiệc.

Tóm tắt kịch bản, bối cảnh và quy trình kiểm lỗi: https://claude.ai/artifact/AXt7oS19JnLPyVksoro6AJ

## File trong thư mục

| File | Nội dung |
| --- | --- |
| `plan/common.py` | Khoá nhân vật, trang phục, bối cảnh, đạo cụ. Nguồn duy nhất cho mọi prompt |
| `plan/scenes_a.py`, `scenes_b.py`, `scenes_c.py` | 17 cảnh, 163 clip: độ dài, người trong khung, góc máy, hành động, thoại |
| `plan/build_prompts.py` | Kiểm lỗi kịch bản và sinh các file dưới đây |
| `MASTER_RULES.txt` | Bộ luật chung dán vào Flow Agent khi mở dự án và đầu mỗi cảnh |
| `REF_PROMPTS.md` | Prompt cho 19 ảnh nhân vật và 11 ảnh bối cảnh |
| `FLOW_PROMPTS.md` | Prompt của cả 163 clip, theo cảnh |
| `prompts/MQ_Sxx-Cyy.txt` | Mỗi clip một file prompt |
| `KICH_BAN_TUNG_CLIP.md` | Kịch bản từng clip để đọc và duyệt thoại |
| `clips.json` | Danh sách clip để theo dõi trạng thái tạo và kiểm |

## Sửa kịch bản

Sửa trong `plan/scenes_*.py` hoặc `plan/common.py`, rồi chạy:

```bash
python3 plan/build_prompts.py
```

Script báo lỗi nếu một clip có thoại dài quá 2,5 chữ mỗi giây, quá 3 người rõ mặt, quá 2 người nói, hoặc người nói không có trong khung.

## Thứ tự làm

1. Tạo và duyệt 30 ảnh tham chiếu theo `REF_PROMPTS.md`.
2. Tạo thử 3 clip của cảnh 4 (S04-C03, S04-C08, S04-C10) để kiểm mặt, giọng và khẩu hình tiếng Việt.
3. Tạo theo từng cảnh, đặt tên clip trên Flow là `MQ Sxx-Cyy`.
4. Kiểm từng cảnh bằng bảng 12 điểm, nghe thoại bằng máy.
5. Dựng phim, chèn chữ, cân âm lượng.
