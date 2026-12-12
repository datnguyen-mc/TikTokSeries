# Tiến độ quay "Ba Mươi Năm Ở Rể" trên Google Flow

- Dự án Flow: https://flow.google.com/project/4ae0daea-205b-453a-b9d1-703373948a1a (tên "Ba Muoi Nam O Re"), tài khoản ULTRA.
- Trình duyệt tích hợp hay bị đăng xuất khi khung bị đóng → nhờ anh đăng nhập lại; tải xuống từ trình duyệt tích hợp KHÔNG ra file.
- Đã có 18 nhân vật Flow: Khiem Khiem28 Khiem40 Thuc Thuc25 Doan Doan50 Doan62 Vuong Vuong30 Vuong41 Dieu Bach BeBach Chau Tuong Chinh ThoAnh.
- ĐÃ TẠO đủ 9 nhân vật theo bộ đồ (11/12): chân dung từ nhân vật gốc đính kèm + ảnh thân; Khiem28AoXanh/Thuc25Cuoi đã chỉnh tuổi:
  KhiemTapDe (sơ mi ngà + tạp dề, đêm P25-26) · KhiemTho (áo phông xám + tạp dề, P27) · Khiem28AoXanh (sơ mi xanh sờn, P3 cuối-P4) ·
  Khiem28Cuoi (sơ mi trắng cưới, P7) · ThucNha (áo bộ tím nhạt, P25-26) · Thuc25Cuoi (áo dài cưới đỏ + khăn vấn đỏ, P7) ·
  DoanNau (áo cánh nâu + gậy tre, P27) · VuongTapDe (sơ mi trắng xắn tay + tạp dề mới, P27) · BachTapDe (áo phông xám + tạp dề mới, P27)
- Ảnh cảnh đã đặt tên: CanhGianTho CanhSanSau CanhCongNha CanhXuongMoc CanhBoAo CanhXuongNhoKhiem1996 CanhBuongCuChinh1996 CanhSanCuoi1996 · đạo cụ DaoCuBachHac DaoCuConCo.
- Luật Flow đã đo: tối đa 3 nhân vật/lần tạo; không có nút Kéo dài → mỗi clip quay riêng (Thành phần = ảnh cảnh + ≤3 nhân vật [+ đạo cụ]).
  Thời lượng: thanh trượt input[type=range] giá trị = giây − 3. 3 tín dụng/giây ở 720p.
- Lệnh từng clip: flow/rieng/pNN/<mã>.txt; dữ liệu gọn cho bộ chạy: flow/fx/dict.json + flow/fx/pNN.json; bộ chạy: _tools/fx.js.
- Đã quay & đặt tên trên Flow: P1 (9), P2 (10), P3 A–C (9). Bản hỏng đổi tên x01-A2, x01-B1 (người lạ áo hồng ở nền) → quay lại với luật 'nobody else visible'.
- Bộ chạy trong trang: localStorage fxCode..fxCode8 + fxD; dữ liệu gọn flow/fx3/pNN.json (có tổng kiểm k).
- Tải về: trình duyệt tích hợp bật hộp thoại lưu cho người dùng; shell không tới được flow.google.com → cuối cùng nhờ anh tải dự án về Downloads.

## Cập nhật 11/12/2026
- ĐÃ QUAY XONG đủ 311/311 clip trên Flow, mỗi clip đặt tên đúng mã (01-A1 … 27-C2). Bản hỏng đổi tên tiền tố x (20 bản: x01-A2, x01-B1, x04-A4, x05-B1, x05-C2, x06-B1, x07-A1, x07-A4, x09-B3, x10-A1, x11-A2, x11-B3, x12-A3, x12-D1, x15-A1, x20-A4, x23-A1, x25-A1, x26-A1, x27-C2).
- Lỗi đã sửa trong lệnh: (1) người lạ ở nền → "nobody else is visible"; (2) máy quay/chân máy lọt khung → bỏ "ARRI Alexa", "tripod" trong lệnh, thêm AVOID thiết bị quay (riêng P1, P24 cho phép máy ảnh của thợ ảnh); (3) cảnh không người có @tag → hiện nhãn chữ @Tên → khối BLOCKING riêng cho cảnh không người + AVOID "name tags or @labels".
- Dựng: _tools/dung.py + flow/edl.json (giữ ~26,1 phút). Chạy: python3 _tools/dung.py <zip> <ra> [--qa].
- Còn lại: phiên Flow đã hết hạn đăng nhập; cần anh tải dự án ZIP (⋮ → Tải dự án xuống) về Downloads, rồi dựng + kiểm tra bảng ảnh.

## 11/12 03:30 — dựng
- dung.py mới: tự cắt viền đen/góc bo (crops2.json), seg/<MÃ>_<cỡ>_<cắt>.mp4, bản sửa đặt ở dung/clips_fix/ (ưu tiên), chạy theo lượt --budget 140 (máy ảo không cho chạy nền).
- 21/27 phần đã dựng: dung/pNN.mp4. Chờ: 06,15,19,20,21,22 (9 clip thiếu) + 13 (thay 13-A1/B1/B4).
- Làm lại trên Flow (đã xong, đã đặt tên; bản cũ đổi x…): 13-A1, 13-B1, 13-B4 (dính chữ tên nhân vật), 21-B2 (vai người lạ). Lệnh sửa: flow/fix/fix1.json (trên máy mây).
- File bổ sung: BaMuoiNamORe_bosung.zip (13 clip) — chờ anh Dat bấm Lưu vào Downloads. 13-A1 mới đã có ở dung/clips_fix/.
- Tải từng clip: trong trang Flow dùng fx.dlByName (bắt blob, không hiện hộp thoại), gom zip bằng JS rồi tải một lần.
- dung/_to_delete/: file rác của dựng (xoá được).

## 11/12 03:40 — XONG PHIM
- dung/BaMuoiNamORe_full.mp4: 26:07.5 (1567.5 s), 1280x720 24fps H.264 + AAC 48k stereo, 412 MB. 27 phần ở dung/pNN.mp4.
- Kiểm: 311/311 clip; giải mã toàn phim không lỗi; hình/tiếng khớp tới 1 ms ở cuối phim; -17.6 LUFS, LRA 5.5; không còn viền đen; quét chữ: không còn nhãn tên.
- 13 clip bổ sung đã lấy từ Downloads/BaMuoiNamORe_bosung.zip (4 bản sửa ở dung/clips_fix/).

## 11/12 04:10 — sửa sạn lộ đồ nghề quay chụp
- Rà 311 clip (2 khung/clip). Lỗi: 01-A1, 01-A2, 01-B3, 24-A1, 24-B3 (máy ảnh trên chân máy trong khung), 01-B4 (tấm hắt sáng giống bánh xe sắt), 11-A4 (tranh đặt trên chân tripod kim loại).
- Gốc lỗi: lệnh quay ghi "from just behind the photographer's camera on its tripod", "the photographer stands in front of them with his camera" và AVOID cho phép máy ảnh. Sửa: góc nhìn chính là ống kính thợ ảnh, thợ ảnh luôn ngoài khung, AVOID cấm máy/chân máy; tranh đặt trên đế gỗ. Lệnh: flow/fix/fix2.json.
- Đã tạo lại cả 7, kiểm khung: sạch. Bản cũ trên Flow: x01-A1, xx01-A2, x01-B3, x01-B4, x11-A4, x24-A1, x24-B3.
- Thợ ảnh (23-D3, 24-B1, 24-C1, 24-C3) vẫn đeo máy ảnh nhỏ ở cổ: là đạo cụ của nhân vật, giữ nguyên.
- Phim dựng lại: dung/BaMuoiNamORe_full.mp4 26:07.5, giải mã sạch, A/V khớp, -17.6 LUFS, không viền.

## 11/12 06:08Z — Cầu nối chuyển cảnh (bridge) phần 2–27
- 262 bridge 3s (Frames mode: F<clip trước> → S<clip sau>), phát 2x, crop nội suy. 14 chỗ đổi bối cảnh/thời gian giữ hard cut.
- P1 xong (v2/p01). Đang chạy runner trên Flow: 43/262 đã đặt tên b<ID>.
- 05-A3→05-A4: Flow từ chối 2 lần (chính sách) → giữ hard cut.
- Sau khi đủ: tải zip → dung/bridges/<ID>.mp4 → `python3 _tools/dung2.py dung --budget 140` theo đợt → `--full`.

## 11/12 08:50Z — App khởi động lại lúc ~07:50 → mất runner + bộ nhớ tải
- Flow đổi giao diện: lưới 2 cột, tên ô nằm trong textContent; tải xuống có menu con (dùng fetch currentSrc ở trang chi tiết thay thế).
- Toàn bộ hàm đã lưu vào localStorage (fxCode13–16, fxDL); thứ tự nạp: localStorage.fxBootList (sau fxCode đặt fx.D = JSON.parse(localStorage.fxD)).
- Runner brun3 chạy lại; namer theo thứ tự cần mốc ảnh window.__anchor (đặt tên 1 ảnh rác ở đầu lưới).
- Cầu nối 06-C2 hỏng (ảnh F06-C2 sai) → làm lại cuối đợt. 05-A3 bị từ chối → nháy đen.

## 11/12 13:20Z — DỪNG: Flow báo "hoạt động bất thường"
- 26-B1..26-B4 bị Flow từ chối "Chúng tôi nhận thấy có hoạt động bất thường" → dừng toàn bộ (không lách), chờ anh Dat cho phép thử lại.
- Đã tạo 216/262 cầu nối; còn 53 chưa có (16-C2, 17-B1, 18-A3..20-D1, 23-C3, 24-B1, 26-B1..27-C1) + 06-C2 làm lại; 05-A3 bỏ (chính sách).
- Khung trình duyệt ẩn → Flow bị bóp nhịp (setTimeout 60s, video không tải) → phải giữ khung mở hoặc em gọi liên tục.
- Bước tiếp: (1) tạo nốt; (2) tải toàn bộ cầu nối (fetch video ở trang chi tiết), zip ≤60 file, anh bấm Save; (3) giải nén → bridge_match → dung2.py từng phần → --full.
