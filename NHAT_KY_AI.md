# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity AI (Google DeepMind) | Phiên làm việc cục bộ trên Antigravity IDE (Conversation ID: `c19ff96a-724f-40e6-9465-874c52662de5`) | Gợi ý thiết kế & kiểm tra biên cho Nhóm B: `tram_sac.py` (FR-05–07), `tien_sac.py` (FR-08), `do_hieu_nang.py` (FR-09), `main.py` (FR-10), phản biện `ai_thong_ke.py` (FR-11) |

*(Ghi chú: Toàn bộ Phần 1 / Nhóm A gồm `ctdl.py`, `lich_sac.py`, `test_cua_toi.py` tuân thủ đúng nguyên tắc nắm rõ và tự giải thích được từng dòng code, biến trạng thái `head`/`tail`/`_size` và các trường hợp biên.)*

## 2. Giữ – sửa – loại bỏ (`ai_thong_ke.py`)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | **giữ** | `[]` → `0`; `[{"bien_so":"51K-111.11","kwh":10,"trang_thai":"xong"}, {"bien_so":"51K-222.22","kwh":25,"trang_thai":"dang_sac"}]` → `35` | Logic đúng ở mọi trường hợp (kể cả danh sách rỗng), độ phức tạp tối ưu $O(n)$, không sửa dữ liệu đầu vào |
| `ai_bo_phien_xong` | **loại bỏ** *(viết lại thành `bo_phien_xong`)* | `[{"bien_so":"51K-111.11","kwh":10,"trang_thai":"xong"}, {"bien_so":"51K-222.22","kwh":20,"trang_thai":"xong"}, {"bien_so":"51K-333.33","kwh":30,"trang_thai":"dang_sac"}]` → bản AI trả sai `['51K-222.22', '51K-333.33']` (bỏ sót phiên `"xong"` thứ hai) và làm biến đổi luôn danh sách gốc | Xóa phần tử trên chính danh sách đang duyệt gây bỏ sót phần tử liền kề, vi phạm yêu cầu không sửa `ds_phien` và có độ phức tạp $O(n^2)$; viết lại `bo_phien_xong` tạo list mới trong $O(n)$ |
| `ai_dem_luot` | **sửa** *(nếu dùng cho dữ liệu lớn; giữ nếu chỉ chạy danh sách nhỏ trong phạm vi ràng buộc C-03 không dùng `dict`)* | `["51K-111.11", "30A-222.22", "51K-111.11"]` → `[("51K-111.11", 2), ("30A-222.22", 1)]` (đúng kết quả nhưng với `n = 10.000` biển số chạy $O(n^2)$ vì gọi `count()` và dựng list comprehension lặp lại trong vòng `for`) | Đúng về chức năng nhưng kém hiệu năng ($O(n^2)$); trong hệ thống thực tế nên sửa bằng bảng băm `dict` để giảm xuống $O(n)$ |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp 1 (Phát hiện lỗi logic nghiêm trọng ở `ai_bo_phien_xong`):**
  - **Đoạn mã AI viết:** `for phien in ds_phien: if phien["trang_thai"] == "xong": ds_phien.remove(phien)`.
  - **Dữ liệu thử làm lộ lỗi:** Danh sách có **2 phiên `"xong"` đứng liên tiếp nhau** (`51K-111.11` và `51K-222.22`) trước một phiên `"dang_sac"` (`51K-333.33`). Khi xóa `51K-111.11` ở chỉ số `0`, `51K-222.22` bị dồn về chỉ số `0` còn con trỏ vòng lặp nhảy sang chỉ số `1` (`51K-333.33`), nên `51K-222.22` bị **bỏ sót không xóa** và danh sách gốc bị sửa hỏng.
  - **Cách sửa:** Viết hàm mới `bo_phien_xong(ds_phien)` duyệt một lượt và thêm các phiên có `phien["trang_thai"] != "xong"` vào một `list` mới `ket_qua`, đạt $O(n)$ và giữ nguyên `ds_phien`.

- **Trường hợp 2 (Kiểm chứng biên cho `TramSac.goi_xe` và `main.py` chức năng 5–8):**
  - Kiểm chứng kịch bản SRS FR-06 với 5 xe ưu tiên (`U1..U5`) và 2 xe thường (`T1, T2`): đảm bảo thứ tự gọi ra đúng chính xác `U1, U2, U3, T1, U4, U5, T2`, và `gan_day` chỉ giữ đúng 5 xe cuối (`U3, T1, U4, U5, T2`).
  - Kiểm chứng quy tắc in `Lịch sạc: <ds>` ở mục 3.2 SRS: chức năng 5–8 chỉ bỏ qua dòng `Lịch sạc:` khi gặp `"Lỗi: Biển số không hợp lệ"` hoặc `"Lỗi: Xe đã có lịch sạc"`, còn các trường hợp khác (kể cả huỷ xe không có lịch hoặc hoàn tác khi rỗng) vẫn in đầy đủ dòng `Lịch sạc:`.
