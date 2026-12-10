# Cái Lò Trong Bếp — Quy tắc sản xuất

Phim này dùng lại khuôn của *Bát Cơm Chờ Mẹ* (`bat-com-cho-me/_san-xuat/QUY_TAC_SAN_XUAT.md`) và các bài học của *Món Quà Kỷ Niệm*. File này chỉ ghi những gì riêng của phim.

## Cấu trúc thư mục

| File | Nội dung | Sửa ở đâu |
|---|---|---|
| `KICH_BAN_GOC.md` | Kịch bản gốc, nguyên văn | Không sửa |
| `CAU_CHUYEN.md` | Tóm tắt, nhân vật, gài – trả, quyết định chuyển thể | Sửa tay |
| `_tools/build_phim.py` | **Nguồn duy nhất** cho nhân vật, bộ đồ, đạo cụ, bối cảnh, shot, thoại | Sửa ở đây rồi chạy lại |
| `NHAN_VAT_FLOW.md` | Khóa mặt và giọng, 9 bộ đồ, 3 đạo cụ, 6 bối cảnh, prompt tạo ảnh | Script sinh ra |
| `kich-ban/README.md`, `kich-ban/canh-NN.md` | Bảng shot từng cảnh | Script sinh ra |
| `film/v1/cNN/NN-SS.txt` | Prompt từng shot | Script sinh ra |
| `film/v1/SHOTS.md`, `film/v1/shots.json` | Tổng hợp shot; `shots.json` dùng khi dựng | Script sinh ra |
| `film/v1/KIEM_TRA.md` | Cổng kiểm tra tự động, thời lượng từng cảnh | Script sinh ra |

## Thiết lập Flow

- **Video → Thành phần (Ingredients) → Omni 1.2 Flash**, 16:9, 720p, **x1**. Giá đo ngày 09/12/2026: 3 tín dụng mỗi giây (6 giây x2 = 36).
- Độ dài lấy đúng số giây ở dòng đầu prompt (thanh trượt 3–15 giây; script dùng 4–15).
- Đính đúng các ảnh ghi ở cột "Đính trên Flow", không thêm ảnh khác. Tối đa 7 ảnh mỗi shot.
- Mỗi shot là một lần tạo mới, **không** nối khung cuối của clip trước (phim 16:9, theo `FLOW_GUIDE.md`).
- Tên clip: `CL <mã shot>`, ví dụ `CL 04-10`.
- Tín dụng: 1.631 giây ≈ 4.900 cho một lượt; tính cả tạo lại ước 6.000–7.000.
- Prompt dài 2.300–4.400 ký tự. Kiểm ở đợt clip thử xem Flow có cắt bớt không.
- **Không gửi hàng loạt bằng script.** Ngày 08/12 Flow đã báo "hoạt động bất thường" sau khoảng 50 lượt gửi tự động. Tạo bằng thao tác thường, từng cảnh một; nếu Flow báo lỗi đó thì dừng hẳn, không lách.

## Quy tắc prompt (đã khóa trong script)

| Quy tắc | Cổng kiểm tra |
|---|---|
| Người đang nói phải có trong khung, thấy rõ mặt | Lỗi nếu người nói không có trong danh sách đính |
| Tối đa 2 người nói mỗi shot; mỗi câu nói đúng một lần | Lỗi nếu hơn 2 |
| Tốc độ 3,6 âm tiết/giây; im 0,5 giây trước câu đầu, 0,9 giây sau câu cuối | Script tự tính độ dài |
| Thoại không có ngoặc kép (Omni hiểu ngoặc kép là chữ hiện lên hình) | Lỗi nếu có |
| Một máy, không cắt trong clip; không chữ, không logo, không nhạc | Dòng đầu và khối `[AVOID]` của mọi prompt |
| Giọng Nam (Sài Gòn) cho mọi nhân vật | `[DIALOGUE]` và `[AVOID]` |
| Cận tay thì không đính nhân vật, chỉ tả bàn tay và tay áo | Tránh hiện mặt lạc vào khung |
| Tiền mặt không lên hình | Cảnh báo nếu có từ khóa tiền |
| Câu dài hơn 17 âm tiết | Cảnh báo để nghe kỹ khi soát (02-12, 04-05, 06-11, 10-18) |
| Tên nhân vật nhắc trong hành động thì phải đính nhân vật đó | Lỗi nếu thiếu (tránh Omni vẽ ra một người lạ) |
| Hai người trong khung phải ghi ai trái, ai phải | Cảnh báo nếu thiếu |
| Cận một người có thoại mang dòng `Eyeline` theo vị trí cố định của cảnh (bảng `NHIN`, ngoại lệ ở `EYE`) | Tự sinh; 68 shot |

## Vị trí cố định (trục 180°)

| Nơi | Trái → phải |
|---|---|
| Bếp nhà bà Thu (máy đứng phía cửa trước nhìn vào) | Liên · Minh · bà Thu. Lò bạc ở cuối kệ bếp bên trái; bàn làm bánh sát cửa sổ bên phải; bàn ăn ở giữa |
| Hiên nhà bà Thu | Tấn (đứng dưới hẻm) · Liên (trên bậc hiên) · cửa lưới, Minh đứng sau cửa |
| Bếp nhà Hương, cảnh 07 | Hương · Liên |
| Bếp nhà Hương, cảnh 09 | Liên · Minh |
| Chiều hôm sau và bếp thuê | Liên · bà Thu |

## Soát sau mỗi đợt

1. Tải clip về, giữ mã shot trong tên file, gom vào `film/v1/clips/`.
2. Xem 4–8 khung mỗi shot: mặt và bộ đồ khớp ảnh tham chiếu; lò có băng keo xanh; không chữ, không logo ở bốn góc; không tự cắt góc máy.
3. Nghe lại thoại bằng máy (whisper), so từng chữ với `shots.json`. Sai chữ, lặp, mất câu hoặc sai giọng thì tạo lại.
4. Ghi kết quả vào `film/v1/REVIEW.md`.

## Dựng

- Thứ tự theo `shots.json`. Độ dài dùng lấy theo `cut_s`, đo theo luồng hình.
- **Chữ chèn khi dựng:** "6 giờ 40 sáng" trên 01-01 · tựa **CÁI LÒ TRONG BẾP** sau 01-22 · thẻ "Chiều hôm sau" trước cảnh 10 · "Ba tuần sau" trước cảnh 11 · bong bóng tin nhắn trên 08-23 (*Mẹ ơi, mai con dùng bếp tới trưa nha mẹ.*) và 05-17 (*Để em*).
- **Tiếng chuông lò ở 11-22** dùng lại đúng tiếng chuông của 03-19 (lần chuông đầu tiên trong phim).
- **Tiếng điện thoại:** tách tiếng từ `04-A1`, `05-A1`, `11-A1`, lọc dải 300–3400 Hz, hạ nhẹ, đặt dưới các shot có ghi `vo`. Cảnh 04: tiếng Minh chạy xuyên 04-09 → 04-10 → 04-11, câu "Vợ em đồng ý rồi" rơi đúng lúc Liên ngước lên ở 04-10.
- Không nhạc trong clip. Nếu lót nhạc thì chỉ ở cuối cảnh 06, cuối cảnh 10 và cảnh 11, rất nhỏ, tự hạ khi có thoại.
- Âm lượng: bản full −16 LUFS, shorts −14 LUFS, đỉnh −1,5 dBFS.
- Kết: giữ khung 11-24 cho tới hết cử chỉ đẩy nửa trái cam, rồi **cắt đen**, không thẻ chữ.
- Đăng YouTube nhớ bật "Nội dung bị thay đổi hoặc tổng hợp: Có".

## Gợi ý shorts

1. **"Mẹ bán cái lò của con hả?"** (01-09 → 01-22)
2. **"Vợ em đồng ý rồi"** (04-03 → 04-15)
3. **"Em hỏi anh ba lần từ sáng"** (06-19 → 06-30)
4. **"Trái trứng cũng ra bảy lạng"** (07-06 → 07-16)
5. **"Con ăn gì chưa?"** (08-13 → 08-24)
6. **"Anh nói dối"** (09-04 → 09-13)
7. **"Mẹ xin lỗi con"** (10-12 → 10-18)
8. **"Mẹ vô được không?"** (11-08 → 11-24)

Short 6, 7 và 8 lộ đoạn kết, chỉ đăng sau khi bản full đã lên.
