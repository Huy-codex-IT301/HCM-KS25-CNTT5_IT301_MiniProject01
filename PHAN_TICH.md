# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Trịnh Trần Công Huy
- **Lớp:** HCM-KS25-CNTT5
- **Link repository:** https://github.com/Huy-codex-IT301/HCM-KS25-CNTT5_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 154, Windows 11 (`10.0.26300`), Python `3.13.15` (64-bit)

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue`: $O(1)$, `dequeue`: $O(1)$, `size`: $O(1)$ | Đảm bảo FIFO chuẩn, thêm cuối và lấy đầu đều $O(1)$ không dịch phần tử; thỏa ràng buộc C-02 tự cài bằng `Node` | `list` Python (`pop(0)`): mỗi lần gọi xe dịch toàn bộ phần tử sang trái tốn $O(n)$, xả $n$ xe thành $O(n^2)$ |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe`: $O(1)$, `so_xe_cho`: $O(1)$ | Tách rõ 2 mức ưu tiên, vẫn giữ FIFO trong từng hàng và kiểm soát quy tắc tối đa 3 xe ưu tiên liên tiếp trong $O(1)$ | Một hàng chung rồi quét tìm xe pin < 20%: mỗi lần gọi xe tốn $O(n)$ và phải xử lý phức tạp việc chống bỏ đói xe thường |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang(value)` (duyệt tìm & nối lại con trỏ) | `roi_hang`: $O(n)$ | Xóa được nút ở bất kỳ vị trí nào (đầu, giữa, cuối, nút duy nhất) mà không cần dịch mảng, chỉ cập nhật con trỏ `prev.next` và `tail` | `dict`/`set` tra cứu nhanh: bị cấm bởi ràng buộc C-03 và không tự giữ thứ tự hàng đợi FIFO theo `Node` |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) kết hợp 2 `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` trên stack: $O(1)$; `dat_lich`: $O(n)$ (kiểm tra trùng); `huy_lich`: $O(n)$ | Hai ngăn xếp LIFO tự nhiên cho cặp Hoàn tác / Làm lại; `ds_lich` hỗ trợ chèn lại đúng chỉ số `vi_tri` khi hoàn tác thao tác huỷ | Một `list` + chỉ số vị trí `pos`: dễ lệch chỉ số khi rẽ nhánh mới và phải cắt mảng `history[:pos+1]` tốn $O(n)$ bộ nhớ |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append`: $O(1)$ | Khi vượt quá 5 xe tự động đẩy bỏ xe cũ nhất bên trái trong $O(1)$, giữ đúng thứ tự cũ trước → mới sau | `list` rồi `pop(0)` khi `len > 5`: dài dòng hơn và dịch mảng mỗi lần cắt đầu |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá `bang_gia` (không vòng lặp) | `tien_sac`: $O(k)$ với $k$ là số bậc giá ($k = 3 \Rightarrow O(1)$) | Tách rõ từng bậc theo cấu trúc bài toán con `kwh - gioi_han` trên `bang_gia[1:]`, thỏa ràng buộc FR-08 không dùng vòng lặp/`sum`/`map` | Vòng lặp `for`/`while` hoặc `if/elif` cứng cho 3 bậc: vi phạm ràng buộc đệ quy và không tổng quát khi truyền `bang_gia` tùy biến |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | $O(1)$ | Chỉ tạo một `Node` mới, nối trực tiếp sau `self.tail` và tăng `self._size`. |
| `LinkedQueue.dequeue` | $O(1)$ | Chỉ lấy `self.head.value`, dời `self.head = self.head.next` (cập nhật `tail = None` nếu rỗng) và giảm `self._size`. |
| `LinkedQueue.roi_hang` | $O(n)$ | Phải duyệt tuần tự từ `head` đến tối đa nút cuối `tail` để tìm biển số cần xóa. |
| `LichSac.huy_lich` | $O(n)$ | Tìm vị trí `bien_so` trong `ds_lich` và gọi `pop(vi_tri)` dịch các phần tử phía sau sang trái. |
| `LichSac.hoan_tac` (thao tác huỷ) | $O(n)$ | Pop thao tác từ `_lich_su` tốn $O(1)$, nhưng chèn lại `ds_lich.insert(vi_tri, bien_so)` ở đầu danh sách phải dịch $n$ phần tử. |
| `TramSac.xe_den` | $O(n)$ | Phải duyệt cả hai hàng chờ để kiểm tra trùng biển số trước khi `enqueue` ($O(1)$). |
| `TramSac.goi_xe` | $O(1)$ | Chỉ kiểm tra điều kiện `_lien_tiep`, gọi `dequeue()` ở một trong hai hàng và `gan_day.append()` đều là $O(1)$. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 43.4 | 2.3 | 0.4
40000 | 116.5 | 4.1 | 0.8
80000 | 501.4 | 12.8 | 1.6
```

**Nhận xét:**
- Khi $n$ tăng gấp đôi (`20.000 → 40.000 → 80.000`), cột `list.pop(0)` tăng **2,7 lần** rồi **4,3 lần** (xấp xỉ $2^2 = 4$ lần theo độ phức tạp $O(n^2)$ vì mỗi lần xóa đầu phải dịch toàn bộ phần tử còn lại sang trái).
- Ngược lại, `LinkedQueue.dequeue()` tăng gần tuyến tính (`2,3 → 4,1 → 12,8 ms`) và `deque.popleft()` tăng **chính xác 2,0 lần** mỗi bước (`0,4 → 0,8 → 1,6 ms`), khớp hoàn toàn với độ phức tạp $O(n)$ khi lấy hết $n$ phần tử.
- Ở mốc `80.000` phần tử, `deque` nhanh hơn `list.pop(0)` hơn **310 lần** và nhanh hơn `LinkedQueue` khoảng **8 lần** (nhờ cài đặt bằng C theo khối mảng liên kết thay vì tạo từng đối tượng `Node` Python).
- **Kết luận cho VoltGo:** Trong học tập/ràng buộc tự cài (FR-01) dùng `LinkedQueue` đã giải quyết triệt để nút thắt $O(n^2)$ của `list.pop(0)`; còn khi triển khai hệ thống trạm sạc thực tế nhiều xe, **`collections.deque`** là lựa chọn tối ưu nhất cả về tốc độ lẫn bộ nhớ.

## 4. Phân tích mã do AI sinh (`ai_thong_ke.py`)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | **Đúng** | $O(n)$ | Duyệt một lần qua `ds_phien`, cộng dồn `phien["kwh"]`; đúng cả khi danh sách rỗng (trả `0`). |
| `ai_bo_phien_xong` | **Sai** | $O(n^2)$ | Vi phạm 2 yêu cầu nghiêm trọng: (1) vừa duyệt vừa `ds_phien.remove(phien)` làm **sửa trực tiếp danh sách đầu vào**; (2) khi có 2 phiên `"xong"` đứng liền kề, xóa phần tử trước làm dịch chỉ số khiến vòng `for` **bỏ sót phần tử `"xong"` kế tiếp**, đồng thời `remove()` tốn $O(n)$ mỗi lần nên tổng là $O(n^2)$. |
| `ai_dem_luot` | **Đúng kết quả, nhưng chậm** | $O(n^2)$ | Kết quả và thứ tự xuất hiện đầu tiên đúng, nhưng mỗi vòng lặp vừa tạo lại list `[cap[0] for cap in ket_qua]` ($O(n)$) vừa gọi `ds_bien_so.count(bs)` ($O(n)$) nên tổng thời gian bị đẩy lên $O(n^2)$ với dữ liệu lớn. |
