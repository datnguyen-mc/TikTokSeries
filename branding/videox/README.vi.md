# VideoX — bộ nhận diện mới

Nhận diện mới dùng biểu tượng **Cut-X** gồm ba mảng cắt rộng, bảng màu ink–lime–chalk và wordmark VideoX với chữ X được vẽ riêng. Các đường cắt gợi thao tác dựng phim, nhịp chuyển cảnh và chuyển động tiến về phía trước.

## Chọn tệp để dùng

| Nhu cầu | Tệp/thư mục |
| --- | --- |
| Logo đặt trên nền tối | `svg/videox-logo-dark.svg` |
| Logo đặt trên nền sáng | `svg/videox-logo-light.svg` |
| Logo đơn sắc sáng / đen | `svg/videox-logo-mono-white.svg`, `svg/videox-logo-mono-black.svg` |
| Biểu tượng Cut-X đứng độc lập, lime / ink | `svg/videox-mark.svg`, `svg/videox-mark-ink.svg` |
| Icon ứng dụng có nền ink | `svg/videox-icon.svg` |
| Biểu tượng đơn sắc sáng / đen | `svg/videox-icon-mono-white.svg`, `svg/videox-icon-mono-black.svg` |
| Wordmark riêng trên nền tối / sáng | `svg/videox-wordmark-dark.svg`, `svg/videox-wordmark-light.svg` |
| Họa tiết nhận diện | `svg/videox-pattern.svg` |
| PNG logo trong suốt, bản 1× và 2× | `png/logo/` |
| PNG biểu tượng từ 16 đến 1024 px | `png/icon/` |
| Icon 1024 px có nền vuông đặc | `png/app-store-1024.png` |
| Favicon, Apple touch icon, Android và maskable icon | `favicons/` |
| Avatar 1080 × 1080 | `social/avatar-1080.png` |
| Cover 1640 × 624 | `social/cover-1640x624.png` |
| Mẫu bài đăng 1080 × 1080 | `social/post-1080.png` |
| Mẫu story 1080 × 1920 | `social/story-1080x1920.png` |
| Bảng xem trước toàn bộ nhận diện | `preview/videox-brand-board.png` |

Tên `dark` / `light` chỉ **nền đặt logo**. Dùng SVG cho website hoặc khi cần phóng lớn; dùng PNG cho công cụ đăng bài và trình biên tập không nhận SVG. Chữ trong SVG đã chuyển thành đường nét, không cần cài font để hiển thị đúng.

## Quy tắc nhanh

- Màu chính: ink `#11151B`, lime `#C9FF5C`, chalk `#F4F5EF`.
- Nền ink dùng logo sáng hoặc lime; nền chalk dùng logo ink. Không dùng lime làm chữ nội dung trên nền chalk.
- Khoảng trống quanh logo tối thiểu bằng **1/4 chiều cao biểu tượng Cut-X**.
- Logo ngang nên cao ít nhất **32 px**. Khi không đủ chỗ, dùng biểu tượng riêng.
- Favicon 16 px dùng bản xuất trong `favicons/`; không tự thu nhỏ ảnh avatar.
- Giữ nguyên tỉ lệ, khe cắt và vị trí ba mảng của biểu tượng. Không thêm chuyển sắc, bóng, viền hoặc hiệu ứng nổi.

Xem `BRAND-GUIDE.vi.md` để biết cách dùng màu, chữ, bố cục và ngôn ngữ chuyển động.

## Gắn vào website

Sao chép các tệp cần dùng vào thư mục tài nguyên của website. `web-integration.html` có đoạn `<head>` mẫu với đường dẫn `/assets/videox/`; đổi đường dẫn nếu dự án dùng vị trí khác. Khi di chuyển thư mục favicon, kiểm tra lại các đường dẫn trong `site.webmanifest`.

Chọn phiên bản logo theo nền thực tế của header. Dùng `maskable-512.png` cho chế độ biểu tượng thích ứng; dùng `png/app-store-1024.png` khi cần bàn giao icon vuông có nền đặc.

## Nguồn thiết kế và xuất lại

- `source/master.svg`: vector nguồn của nhận diện.
- `source/build-assets.cjs`: chương trình xuất các biến thể và kích thước.
- `source/fonts/`: Montserrat Bold, Montserrat Regular và giấy phép OFL đi kèm.
- `exploration/prompts.txt`: prompt khám phá ý tưởng bằng công cụ ImageGen tích hợp.

Để xuất lại, mở terminal tại thư mục `source/` và chạy:

```sh
npm install
npm run build
```

Ý tưởng được phát triển bằng ImageGen tích hợp, sau đó dựng lại thành vector cho bộ tài nguyên sản xuất. Bảng xem trước cuối được xuất từ bộ vector bàn giao.

Các tệp sẵn sàng để tích hợp. Website trực tiếp chưa được cập nhật.
