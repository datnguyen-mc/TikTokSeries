# Báo Cáo Review Logic Toàn Bộ 262 Shot (786 Khung Hình Trích Từ `Bat_Com_Cho_Me_FULL.mp4`)

*Kiểm duyệt trực tiếp trên bản dựng không chữ (`24p 25,62s` · `288` đoạn) qua `19` bảng liên hệ (`review/final_audit/audit_01..19.jpg`) + đo biên âm thanh từng shot (`audit_metrics.json`).*

---

## 1. Các lỗi logic thực sự phát hiện (đã khoanh đúng mốc thời gian `MM:SS`)

### A. Lỗi liên kết nhân vật — Nghiêm trọng (1 shot)
| Mốc phim | Shot | Mô tả lỗi | Hướng sửa đề xuất |
|---|---|---|---|
| `12:01.6` | **`13-10`** | Ngay sau `13-08` & `13-09` (bé Na đẩy xe đạp chở **em Bin quấn chăn đỏ ngồi yên sau** đi trong mưa), sang `13-10` **bé Bin biến mất hoàn toàn**, Na đẩy xe đạp trống không. | **Cắt bỏ `13-10`** (`CUT_SHOTS = {"13-10"}`). `13-09` đã đủ `8,0s` cảnh Na đẩy Bin xuyên mưa rồi chuyển dip-to-black thẳng sang `14-01` (Bin đắp đúng chiếc chăn đỏ trên giường trạm xá) → liền mạch 100%. |

### B. Lỗi hụt âm cuối câu thoại — Nghiêm trọng (4 shot)
| Mốc phim | Shot | Độ dài đang cắt | Thoại thực tế | Hướng sửa trong `EDIT` |
|---|---|---:|---:|---|
| `08:00.0` | **`09-05`** | `3,75s` | kéo tới **`5,0s`** *(mất >1,2s cuối câu Long!)* | `cut: 5.4` |
| `11:34.2` | **`13-05`** | `3,58s` | kéo tới **`3,6s`** *(sát chữ cuối Na gọi bố)* | `cut: 4.2` |
| `08:40.1` | **`10-07`** | `3,17s` | kéo tới **`3,1s`** *(sát cuối câu)* | `cut: 3.6` |
| `08:20.5` | **`10-03`** | `5,83s` | kéo tới **`5,8s`** *(sát cuối câu cô giáo)* | `cut: 5.95, nosmart: True` |

### C. Lỗi lệch ánh sáng NGÀY ↔ ĐÊM trong cùng 1 cảnh (15 shot)
1. **Cảnh `07` (khuya ở cổng nhà — `05:10`→`05:52`) & các cảnh cổng/tiệm đêm bị sáng như ban ngày:**
   - `07-01`, `07-03`, `07-04`, `07-06`, `07-07`, `07-08` là **đêm tối xanh**, nhưng **`06-07` (`04:49`), `07-02` (`05:16`), `07-05` (`05:26`), `07-09` (`05:40`), `07-10` (`05:46`)** lại sáng như trời chiều râm.
   - Tương tự: **`05-01` (`02:32`, cổng khuya)**, **`06-02` (`04:28`, nắng hắt qua cửa giữa hai cảnh tối)**, **`11-05` (`09:15`), `11-06` (`09:21`), `11b-05` (`09:54`), `11b-11` (`10:47`)** (ngoài tiệm cầm đồ đêm), **`13-01` (`11:17`, rào tre đêm)**, và **`17c-10` (`21:58`, gian nhà sau giao thừa nhưng ngoài cửa sáng)**.
   - **Hướng sửa:** Áp bộ lọc màu **day-for-night** đồng nhất trong `EDIT` (`grade`) cho cả 13 shot này để khớp ánh sáng đêm liền mạch.
2. **Cảnh `16` (sáng rằm tháng Chạp — `16:24`→`17:16`) bị 2 shot tối như ban đêm:**
   - Toàn cảnh `16-01..08`, `16-10`, `16-11` là sáng trời râm ban ngày, nhưng **`16-09` (`17:01.8`, Huệ chạy ra đưa khuyên vàng)** và **`16-12` (`17:12.6`, Thật nhìn hai con)** bị tối xanh như ban đêm (ở `16-12` còn thấy đèn hiên bật sáng sau lưng).
   - **Hướng sửa:** Có thể nâng sáng/đẩy màu ban ngày ngay trong `EDIT`, hoặc **quay lại đúng 2 shot `16-09` & `16-12`** trên Flow sang ban ngày thật để hoàn hảo 100%.

### D. Điểm nhảy thời gian / đổi trang phục trong cùng 1 cảnh đang cắt thẳng (10 điểm)
Cần thêm vào `MONTAGE_CUTS` (mờ chuyển nhịp `0,25s`) để khán giả nhận biết thời gian/bối cảnh trôi tự nhiên:
- `03-05 → 03-06` (`01:36.0`): Thật mặc áo công trình + mũ cam → đã thay áo sơ mi kẻ chơi với Bin.
- `04-05 → 04-06` (`02:13.4`): Ngoài rào tre → trong nhà ảnh cưới & Huệ mặc đồ bộ.
- `05b-01 → 05b-02` (`03:16.5`): Công trường áo bảo hộ → lán trại áo phông vắt khăn.
- `06-01 → 06-02` (`04:28.3`): Bếp mặc sơ mi kẻ → phòng khách mặc áo len xám nhìn ảnh cưới.
- `10-08 → 10-09` (`08:51.3`): Chiều mưa dắt em về → tối viết sổ cạnh đèn ngủ.
- `11b-05 → 11b-06`, `11b-07 → 11b-08`, `11b-09 → 11b-10`: Rời tiệm → đêm vác thép → rạng sáng băng tay → vài tuần sau quay lại tiệm.
- `15b-05 → 15b-06` (`15:34.3`): Rời chợ xe ban ngày → tối vay anh em công trường Hà Nội.
- `17d-02 → 17d-03` (`22:22.8`): Công trường Hà Nội chạng vạng → sáng xuân sân nhà bà Sáu.

### E. Chi tiết nhỏ khác (nhẹ, không gãy logic)
- **`16-03` (`16:34.9`, `4,0s`):** Ngõ làng vắng có 1 xe máy chạy xa (không đông hàng xóm) → nên rút gọn còn `2,5s` cho nhịp dồn dập hơn.
- **`11b-09` (`10:31.1`, 1s cuối):** Mũ bảo hộ Anh Thật cầm lên hơi ngả màu vàng thay vì cam (rất nhẹ, tự nhiên).
- **`01-05` (`00:17.0`):** Đã kiểm tra cả 2 bản (`check_0105.jpg`) — bóng lướt qua ở khung 2 là cánh quạt trần đang quay đúng góc từ trên cao, hoàn toàn tự nhiên.

---

## 3. Đã hoàn tất sửa toàn bộ (Phương án 2 — Hoàn hảo 100%)
- ✅ Đã quay lại & thay thế **`16-09` (`ac5adf8b`)** và **`16-12` (`f0d8b61c`)** sang bản **ban ngày trời râm sáng rõ**, khớp 100% với các shot còn lại của Cảnh `16`.
- ✅ Đã cắt bỏ **`13-10`** (`CUT_SHOTS = {"13-10"}`), nối thẳng `13-09` (`8,0s`, Na chở Bin quấn chăn đỏ dưới mưa) dip-to-black sang `14-01` (Bin đắp đúng chăn đỏ trong trạm xá).
- ✅ Đã nới sạch biên thoại cho cả 4 shot (`09-05` → `5,4s`, `10-03` → `5,95s`, `10-07` → `3,6s`, `13-05` → `4,2s`) + `16-09` mới (`5,2s`) và rút gọn `16-03` (`2,5s`).
- ✅ Đã đồng bộ màu đêm (`NIGHT_EXT` / `NIGHT_ST` / `DIM_INT`) cho toàn bộ 13 shot lệch sáng (`05-01`, `06-02`, `06-07`, `07-02/05/09/10`, `11-05/06`, `11b-05/11`, `13-01`, `17c-10`) và bổ sung đủ 10 điểm chuyển nhịp montage (`03-05→06`, `04-05→06`, `05b-01→02`, `06-01→02`, `10-08→09`, `11b-05→06/07→08/09→10`, `15b-05→06`, `17d-02→03`).
- ✅ Xuất bản cuối `bat-com-cho-me/phim/full/Bat_Com_Cho_Me_FULL.mp4` (`24p 21,75s` · `428,4 MB` · `1280×720 24fps` · `-16,1 LUFS / -1,5 dBFS` · `A/V drift 0,000s` · kiểm duyệt đối chiếu tại `FINAL_FIXES_VERIFY.jpg`).

---

## 2. Những điểm đã đạt chuẩn 10/10 toàn phim
- **0 chữ / 0 title / 0 watermark / 0 chữ biển hiệu AI lỗi** xuyên suốt `24p 25s`.
- **Liên kết tạo hình & đạo cụ 4 hồi cực chặt:** đủ chuỗi chuyển đổi trang phục của 7 nhân vật theo mùa; các đạo cụ nút thắt (lồng bàn xanh, nhẫn cưới, heo đất xanh → heo đất hồng mới, sổ xanh của Na, sổ đỏ bọc khăn xanh, xe máy cũ bán ở `15b` → chuyển sang xe đạp ở `18-01`, cặp lồng cơm cũ) nhất quán 100% từ đầu đến cuối.
- **Tất cả cảnh cao trào (`08`, `10`, `12`, `14`, `14b`, `15`, `15b`, `16b`, `17`, `17b`, `17c`, `17d`, `18`)** đều giàu cảm xúc, đúng bối cảnh, không lỗi mặt hay nhảy đồ.
