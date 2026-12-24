# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem các bưu cục | Không cần nhập | Số thứ tự, tên bưu cục và số bưu phẩm hiện có | Không có |
| Nhận bưu phẩm | Số bưu cục (chuỗi), mã bưu phẩm (chuỗi), giờ nhận (chuỗi HH:MM) | Thông báo nhận thành công và tên bưu cục | `Bưu cục phải từ 1 đến 3`; `Mã bưu phẩm phải có dạng VP và 4 chữ số`; `Mã bưu phẩm đã có: <mã>`; `Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; `Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)` |
| Xem bảng kê chung | Không cần nhập | Danh sách bưu phẩm theo giờ tăng dần và tổng số bưu phẩm, số phép so sánh | Không có |
| Xem bưu phẩm trong khung giờ | Giờ bắt đầu và giờ kết thúc (chuỗi HH:MM) | Danh sách bưu phẩm nằm trong khoảng giờ đã chọn | `Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; `Giờ bắt đầu không được muộn hơn giờ kết thúc`; `Không có bưu phẩm trong khung giờ này` |
| Thoát | Không cần nhập | `Tạm biệt!` | Không có |
| Chọn chức năng | Số từ 1 đến 5 (chuỗi) | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Quy tắc dữ liệu:**
- Mã bưu phẩm có dạng `VP` theo sau bởi đúng 4 chữ số.
- Mã không phân biệt chữ hoa, chữ thường và không được trùng trong toàn bộ các bưu cục.
- Giờ nhận có dạng `HH:MM`, nằm trong khoảng từ 06:00 đến 21:00.
- Mỗi bưu cục phải duy trì danh sách bưu phẩm theo giờ tăng dần.
- Khi nhận bưu phẩm mới, giờ nhận không được sớm hơn giờ của bưu phẩm cuối trong bưu cục đó.
- Khung giờ tìm kiếm tính cả thời điểm bắt đầu và kết thúc.

## 2. Luồng chương trình

Chương trình bắt đầu bằng việc gọi `make_offices()` để tạo dữ liệu mẫu cho ba bưu cục.

Sau đó, chương trình hiển thị menu và nhận lựa chọn từ người dùng. Tùy theo lựa chọn, chương trình thực hiện:

1. **Xem các bưu cục:** Duyệt danh sách `offices`, in tên và số lượng bưu phẩm của từng bưu cục.
2. **Nhận bưu phẩm:** Gọi `add_parcel()` để kiểm tra số bưu cục, mã bưu phẩm, giờ nhận và thứ tự thời gian. Nếu hợp lệ, thêm bưu phẩm vào cuối danh sách tương ứng.
3. **Xem bảng kê chung:** Gọi `merge_all()` để trộn danh sách của các bưu cục thành một bảng kê chung. Sau đó in danh sách và số phép so sánh.
4. **Xem bưu phẩm trong khung giờ:** Gọi `in_window()` để kiểm tra khoảng thời gian và lọc các bưu phẩm phù hợp từ bảng kê chung.
5. **Thoát:** In thông báo tạm biệt và kết thúc vòng lặp.

Nếu dữ liệu nhập không hợp lệ, chương trình bắt lỗi `ValueError` và in thông báo bắt đầu bằng `Lỗi:`. Sau đó, menu tiếp tục được hiển thị.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

### 3.1. Giải thuật

Sử dụng giải thuật Merge hai danh sách đã được sắp xếp theo giờ nhận.

Hàm `merge_two(left, right)` thực hiện:
- Tạo danh sách kết quả mới, ban đầu rỗng.
- Dùng hai biến `i`, `j` lần lượt theo dõi vị trí hiện tại của hai danh sách.
- Khi cả hai danh sách vẫn còn phần tử, so sánh giờ nhận tại hai vị trí.
- Nếu giờ bên trái nhỏ hơn hoặc bằng giờ bên phải, đưa phần tử bên trái vào kết quả.
- Ngược lại, đưa phần tử bên phải vào kết quả.
- Khi một danh sách hết phần tử, nối các phần tử còn lại của danh sách kia vào kết quả.
- Trả về danh sách mới và số phép so sánh.

Hàm `merge_all(offices)` thực hiện:
- Khởi tạo kết quả bằng danh sách rỗng.
- Duyệt từng bưu cục theo thứ tự ban đầu.
- Lấy danh sách bưu phẩm của bưu cục hiện tại và gọi `merge_two()` để trộn với kết quả đang có.
- Cộng số phép so sánh của từng lần trộn.
- Trả về bảng kê chung và tổng số phép so sánh.

### 3.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Khởi tạo kết quả rỗng và số so sánh = 0]
    B --> C[Duyệt từng bưu cục theo thứ tự]
    C --> D{Còn bưu cục?}
    D -- Không --> H[Trả về kết quả và số so sánh]
    D -- Có --> E[Lấy danh sách bưu phẩm của bưu cục]
    E --> F[Trộn kết quả hiện tại với danh sách mới]
    F --> G[Cộng số phép so sánh]
    G --> C
    H --> I([Kết thúc])
```

### 3.3. Chạy tay với dữ liệu mẫu

Dữ liệu ban đầu:

| Bưu cục | Danh sách bưu phẩm |
|---|---|
| Cầu Giấy | 07:10 VP1001, 08:40 VP1004, 10:05 VP1007 |
| Hà Đông | 07:10 VP1002, 09:00 VP1005 |
| Long Biên | 06:55 VP1003, 08:40 VP1006, 11:30 VP1008 |

**Lần trộn 1: Khởi tạo với Cầu Giấy**

Kết quả ban đầu:

`07:10 VP1001 → 08:40 VP1004 → 10:05 VP1007`

Số phép so sánh: **0** vì trộn danh sách đầu tiên với danh sách rỗng.

**Lần trộn 2: Trộn với Hà Đông**

| Lần | So sánh | Phần tử được đưa vào kết quả |
|---|---|---|
| 1 | 07:10 VP1001 và 07:10 VP1002 | VP1001 |
| 2 | 08:40 VP1004 và 07:10 VP1002 | VP1002 |
| 3 | 08:40 VP1004 và 09:00 VP1005 | VP1004 |
| 4 | 10:05 VP1007 và 09:00 VP1005 | VP1005 |

Kết quả sau lần trộn 2:

`07:10 VP1001 → 07:10 VP1002 → 08:40 VP1004 → 09:00 VP1005 → 10:05 VP1007`

Số phép so sánh: **4**.

**Lần trộn 3: Trộn với Long Biên**

| Lần | So sánh | Phần tử được đưa vào kết quả |
|---|---|---|
| 1 | 07:10 VP1001 và 06:55 VP1003 | VP1003 |
| 2 | 07:10 VP1001 và 08:40 VP1006 | VP1001 |
| 3 | 07:10 VP1002 và 08:40 VP1006 | VP1002 |
| 4 | 08:40 VP1004 và 08:40 VP1006 | VP1004 |
| 5 | 09:00 VP1005 và 08:40 VP1006 | VP1006 |
| 6 | 09:00 VP1005 và 11:30 VP1008 | VP1005 |
| 7 | 10:05 VP1007 và 11:30 VP1008 | VP1007 |

Kết quả cuối cùng:

`06:55 VP1003 → 07:10 VP1001 → 07:10 VP1002 → 08:40 VP1004 → 08:40 VP1006 → 09:00 VP1005 → 10:05 VP1007 → 11:30 VP1008`

Số phép so sánh: **7**.

Tổng số phép so sánh:

`0 + 4 + 7 = 11 phép so sánh`.

## 4. Quy định cùng giờ

Trong hàm `merge_two()`, sử dụng điều kiện:

```python
if left[i][0] <= right[j][0]:
```

Dấu `<=` giúp phần tử ở danh sách bên trái được đưa vào kết quả trước khi hai phần tử có cùng giờ nhận.

Trong hàm `merge_all()`, các bưu cục được duyệt theo thứ tự xuất hiện trong danh sách ban đầu. Kết quả của những lần trộn trước luôn nằm ở bên trái khi trộn với bưu cục tiếp theo.

Vì vậy, khi hai bưu phẩm có cùng giờ nhận:
- Bưu phẩm của bưu cục đứng trước được ưu tiên.
- Bưu phẩm của bưu cục đứng sau được xếp tiếp theo.
- Thứ tự này được duy trì qua các lần trộn.

Ví dụ: VP1001 của Cầu Giấy và VP1002 của Hà Đông đều nhận lúc 07:10. Kết quả là VP1001 đứng trước VP1002 vì Cầu Giấy đứng trước Hà Đông trong danh sách bưu cục.

## 5. Chi phí khi có k bưu cục

Gọi:
- `k` là số lượng bưu cục.
- `m` là số lượng bưu phẩm trung bình của mỗi bưu cục.
- `n = k × m` là tổng số bưu phẩm.

### 5.1. Thời gian thực hiện

Mỗi lần gọi `merge_two(left, right)` có độ phức tạp:

`O(len(left) + len(right))`.

Khi trộn lần lượt:
- Lần 1 xử lý khoảng `m` phần tử.
- Lần 2 xử lý khoảng `2m` phần tử.
- Lần 3 xử lý khoảng `3m` phần tử.
- Tiếp tục đến lần thứ k xử lý khoảng `km` phần tử.

Tổng chi phí:

`m + 2m + 3m + ... + km`

`= m × k(k + 1) / 2`

Do đó, độ phức tạp thời gian xấp xỉ:

**O(m × k²)**, hay **O(n × k)** khi `n = k × m`.

### 5.2. Bộ nhớ

Mỗi lần trộn tạo ra một danh sách kết quả mới và không sửa các danh sách ban đầu.

Danh sách kết quả lớn nhất chứa `n` phần tử, do đó bộ nhớ phụ trợ tối đa là:

**O(n)**.

### 5.3. Hướng cải tiến

Khi số lượng bưu cục lớn, có thể sử dụng thuật toán trộn k danh sách bằng hàng đợi ưu tiên Min-Heap.

Ý tưởng:
- Đưa phần tử đầu tiên của mỗi bưu cục vào Min-Heap.
- Lấy phần tử có giờ nhận nhỏ nhất ra trước.
- Sau khi lấy một phần tử, đưa phần tử kế tiếp của cùng bưu cục vào Heap.
- Tiếp tục đến khi tất cả bưu phẩm được xử lý.

Độ phức tạp thời gian của phương pháp này là **O(n log k)**, phù hợp hơn khi có nhiều bưu cục.

Tuy nhiên, trong bài này sử dụng cách trộn lần lượt bằng `merge_two()` và `merge_all()` để thực hành giải thuật Merge hai danh sách đã được sắp xếp.