# VideoX — hướng dẫn nhận diện

## Ý tưởng

**Cut-X** là biểu tượng X rộng, tạo bởi ba mảng đặc và những khe cắt dứt khoát. Hình thức này lấy cảm hứng từ việc cắt dựng: chọn chất liệu, tạo nhịp và ghép thành một video hoàn chỉnh. Biểu tượng hoạt động độc lập trên avatar và icon. Wordmark kết hợp chữ **Video** với chữ **X** vẽ riêng theo tỉ lệ chữ, có một khe cắt ngắn ở nhánh trên trái để đồng bộ với biểu tượng và giữ tên VideoX dễ đọc.

Giữ nguyên ba mảng, khe cắt và góc chéo. Không tự gõ lại chữ X bằng font để thay cho wordmark bàn giao.

## Màu

| Màu | Mã | Vai trò |
| --- | --- | --- |
| Ink | `#11151B` | Nền tối chủ đạo, logo và chữ trên nền sáng |
| Electric lime | `#C9FF5C` | Biểu tượng, điểm nhấn và mảng nhấn lớn |
| Chalk | `#F4F5EF` | Nền sáng, chữ và logo trên nền ink |

Các phối màu ưu tiên là **lime trên ink**, **chalk trên ink**, **ink trên chalk** và **ink trên lime**. Lime không dùng cho đoạn văn trên nền chalk. Với nền ảnh, chọn vùng ít chi tiết hoặc đặt logo trong một vùng ink/chalk rõ ràng.

Nhận diện dùng màu phẳng. Không thêm chuyển sắc, hiệu ứng kim loại, đổ bóng, viền sáng hoặc chất liệu lên logo.

## Chữ

- **Montserrat Bold**: tiêu đề, thông điệp chính và nhãn ngắn cần nhấn mạnh.
- **Montserrat Regular**: đoạn văn, chú thích và nội dung giải thích.
- Giữ hệ thống phân cấp rõ: tiêu đề nổi bật, nội dung dễ đọc, chú thích nhỏ hơn. Hạn chế dùng nhiều độ đậm trong cùng một bố cục.
- Logo dùng bản vector có chữ đã chuyển thành đường nét. Font trong `source/fonts/` dành cho các nội dung truyền thông và tài liệu; giấy phép OFL đi kèm.

## Khoảng trống và kích thước

Đặt **H** bằng chiều cao biểu tượng Cut-X. Giữ vùng trống tối thiểu **H/4** ở cả bốn phía của logo hoặc biểu tượng. Không đặt chữ, hình, đường viền hay mép khung vào vùng này.

Logo ngang dùng từ **32 px chiều cao**. Ở không gian nhỏ hơn, chuyển sang biểu tượng. Favicon 16 px có bản xuất riêng; không thay bằng ảnh avatar đã thu nhỏ. Khi xuất ảnh mới, giữ đúng tỉ lệ và kiểm tra ở kích thước sử dụng thực tế.

## Bố cục và hình ảnh

Dùng nền rộng, ít màu và một điểm nhấn lime rõ ràng. Họa tiết `videox-pattern.svg` hoặc các mảng cắt chéo có thể tạo nhịp ở mép khung; tránh phủ dày phía sau chữ. Có thể phóng lớn họa tiết và cho tràn mép, nhưng logo hoàn chỉnh vẫn cần giữ khoảng trống an toàn.

Ảnh hoặc khung hình video nên chiếm một vùng rõ ràng, kết hợp với chữ ngắn và tương phản cao. Dùng hướng chéo của biểu tượng để cắt khung hoặc định hướng bố cục; không thêm các góc nghiêng tùy ý khiến hệ thống thiếu đồng bộ.

Các tệp trong `social/` là tài nguyên bố cục xuất sẵn. Với ảnh cover và story, giữ thông tin quan trọng gần vùng trung tâm để hạn chế bị giao diện từng nền tảng che khuất.

## Ngôn ngữ chuyển động

Nếu phát triển motion sau này, ưu tiên thao tác **cắt**, **trượt theo đường chéo** và **hiện từng mảng** theo cấu trúc Cut-X. Giữ chuyển động ngắn, rõ, có điểm dừng; kết thúc bằng logo đầy đủ và đứng yên để người xem nhận diện.

Không kéo giãn, bẻ cong, xoay 3D hoặc làm biến dạng ba mảng logo. Hướng dẫn này mô tả ngôn ngữ chuyển động; bộ bàn giao hiện tại là tài nguyên ảnh và vector.

## Bàn giao

Xem `README.vi.md` để chọn tệp và xem cách xuất lại. `web-integration.html` là đoạn tích hợp mẫu; cần đổi đường dẫn theo dự án trước khi sử dụng. Website trực tiếp chưa được cập nhật.

Thiết kế được khám phá bằng ImageGen tích hợp rồi dựng lại thành vector. Các SVG, PNG và bảng preview cuối thuộc cùng một bộ nhận diện sản xuất.
