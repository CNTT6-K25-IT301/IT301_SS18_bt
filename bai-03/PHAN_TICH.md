PHÂN TÍCH VÀ THIẾT KẾ: LỊCH SUẤT CHIẾU CGV
1. Input / Output
  Chức năng                         Dữ liệu nhập      Kết quả khi hợp lệ            Thông báo trong các trường hợp lỗi
(kiểu)                                          
  make_shows()                    Không có          Trả về danh sách 6 suất chiếu Không có
mẫu                           

  check_criterion(text)           Chuỗi tiêu chí    Trả về chuỗi "1", "2"     Lỗi: Tiêu chí phải là 1, 2 hoặc 3
hoặc "3" sau khi bỏ khoảng
trắng                         

  sort_shows(shows, criterion)    Danh sách suất    Trả về danh sách mới đã sắp   Tiêu chí không hợp lệ:
chiếu và tiêu chí xếp theo tiêu chí             Lỗi: Tiêu chí phải là 1, 2 hoặc 3

  find_show(shows, code)          Danh sách suất    Trả về suất chiếu có mã tương Lỗi: Không có suất <mã>
chiếu và mã suất  ứng, không phân biệt hoa
thường                        

  book(shows, code, seats_text)   Danh sách suất,   Cập nhật số ghế trống, trả về Lỗi: Không có suất <mã>;
mã suất và số vé  (mã suất, số ghế còn lại)   Lỗi: Suất <mã> đã hết vé;
dạng chuỗi                                      Lỗi: Số vé phải từ 1 đến <ghế trống>
still_open(shows)               Danh sách suất    Trả về danh sách mới chỉ gồm  Không có
chiếu             suất còn ghế, xếp theo giờ
tăng và phòng tăng
Dữ liệu nhập ở menu
  Chức năng         Dữ liệu nhập
  Xem lịch          Số tiêu chí: 1, 2 hoặc 3
Đặt vé            Mã suất chiếu và số vé cần đặt
Xem suất còn vé   Không cần nhập thêm
Thoát             Chọn 4
2. Luồng chương trình
Sơ đồ luồng
BẮT ĐẦU
   |
   v
Khởi tạo danh sách suất chiếu bằng make_shows()
   |
   v
Hiển thị menu và nhập lựa chọn
   |
   +-------------------------------+
   |               |               |
   v               v               v
  Chọn 1          Chọn 2          Chọn 3
   |               |               |
Nhập tiêu chí    Nhập mã suất    Lọc suất còn ghế
   |               |               |
Kiểm tra tiêu chí Tìm suất chiếu  Sắp xếp theo tiêu chí 1
   |               |               |
Sắp xếp bằng     Nhập số vé      In danh sách
sorted()           |
   |             Kiểm tra số vé
In lịch             |
   |             Cập nhật ghế
   |               |
   +---------------+---------------+
                   |
                   v
             Quay lại menu
                   |
              Chọn 4?
               /    \
             Chưa    Rồi
              |       |
          Quay lại  KẾT THÚC
           menu
Mô tả xử lý
1. Chương trình gọi make_shows() để tạo danh sách suất chiếu ban đầu.
2. Hiển thị menu và nhận lựa chọn của người dùng.
3. Nếu chọn xem lịch, chương trình nhận tiêu chí, kiểm tra tính hợp lệ,
   sau đó gọi sort_shows() để sắp xếp và hiển thị kết quả.
4. Nếu chọn đặt vé, chương trình tìm suất chiếu theo mã, nhận số vé,
   kiểm tra số ghế còn trống và cập nhật dữ liệu.
5. Nếu chọn xem suất còn vé, chương trình gọi still_open() để lọc các
   suất có ghế trống và sắp xếp theo giờ.
6. Nếu chọn thoát, chương trình kết thúc.
7. Nếu dữ liệu nhập không hợp lệ, chương trình hiển thị thông báo lỗi
   và tiếp tục cho người dùng thao tác.
3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2
a. Khóa tuple
Mỗi suất chiếu có cấu trúc:

[mã, phim, giờ, phòng, ghế trống]
  Tiêu chí                Khóa tuple                        Ý nghĩa
  1                       (show[2], show[3])              Giờ tăng dần; nếu trùng
giờ thì phòng tăng dần

  2                       (-show[4], show[2], show[3])    Ghế trống giảm dần; nếu
bằng nhau thì giờ tăng
dần, sau đó phòng tăng
dần
3                       (show[1].casefold(), show[2])   Tên phim A-Z; nếu trùng
phim thì giờ tăng dần
Python so sánh tuple lần lượt từ trái sang phải. Thành phần đầu tiên
được dùng để phân loại trước; chỉ khi hai thành phần đầu bằng nhau thì
Python mới xét thành phần tiếp theo.
b. Chạy tay tiêu chí 2
Dữ liệu ban đầu:

  Mã    Phim        Giờ       Phòng   Ghế trống
  S01   Lật Mặt 8   19:30         3          42
S02   Doraemon    09:15         1         120
S03   Lật Mặt 8   09:15         2          42
S04   Mai         21:50         1           0
S05   Doraemon    14:00         2          80
S06   Mai         19:30         1          42

Khóa sử dụng:
(-show[4], show[2], show[3])
Các khóa tương ứng:

  Mã      Ghế trống Giờ       Phòng Khóa tuple
  S01            42 19:30         3 (-42, "19:30", 3)
S02           120 09:15         1 (-120, "09:15", 1)
S03            42 09:15         2 (-42, "09:15", 2)
S04             0 21:50         1 (0, "21:50", 1)
S05            80 14:00         2 (-80, "14:00", 2)
S06            42 19:30         1 (-42, "19:30", 1)

Kết quả sau khi sắp xếp:
Thứ tự Mã    Phim        Giờ       Phòng   Ghế trống

     1 S02   Doraemon    09:15         1         120
     2 S05   Doraemon    14:00         2          80
     3 S03   Lật Mặt 8   09:15         2          42
     4 S06   Mai         19:30         1          42
     5 S01   Lật Mặt 8   19:30         3          42
     6 S04   Mai         21:50         1           0
Giải thích:
- S02 đứng đầu vì có 120 ghế trống, nhiều nhất.
- S05 đứng thứ hai vì có 80 ghế trống.
- S03, S06 và S01 đều có 42 ghế trống nên được xét tiếp theo giờ.
- S03 có giờ 09:15 nên đứng trước hai suất 19:30.
- S06 và S01 cùng giờ 19:30 nên xét tiếp số phòng. Phòng 1 của S06
  đứng trước phòng 3 của S01.
- S04 đứng cuối vì không còn ghế trống.
4. Vì sao reverse=True sai
Nếu viết:
sorted(
    shows,
    key=lambda show: (show[4], show[2], show[3]),
    reverse=True
)
thì Python sẽ đảo ngược thứ tự so sánh của toàn bộ tuple. Kết quả là:
- Ghế trống giảm dần.
- Giờ cũng giảm dần.
- Phòng cũng giảm dần.
Trong khi yêu cầu chỉ có ghế trống giảm dần, còn giờ và phòng phải tăng
dần.

Ví dụ S01 và S06 đều có 42 ghế trống, cùng giờ 19:30:

  Mã    Giờ       Phòng   Ghế trống
  S01   19:30         3          42
S06   19:30         1          42

Theo yêu cầu, S06 phải đứng trước S01 vì phòng 1 nhỏ hơn phòng 3. Nhưng
khi dùng reverse=True, S01 lại đứng trước S06 vì phòng 3 lớn hơn phòng
1.

Cách viết đúng:
sorted(shows, key=lambda show: (-show[4], show[2], show[3]))
Dùng số âm -show[4] để ghế trống được xếp giảm dần. Hai thành phần còn
lại vẫn được so sánh theo thứ tự tăng dần.
5. Big-O, sorted() và list.sort()
a. Độ phức tạp Big-O
Gọi n là số lượng suất chiếu.
  Hàm                     Độ phức tạp             Giải thích
  make_shows()          O(1)                    Tạo danh sách có số
phần tử cố định

  check_criterion()     O(1)                    Kiểm tra một chuỗi tiêu
chí có độ dài nhỏ

  sort_shows()          O(n log n)              Sắp xếp danh sách bằng
sorted()

  find_show()           O(n)                    Duyệt danh sách để tìm
mã suất

  book()                O(n)                    Tìm suất chiếu trước
khi cập nhật số ghế
still_open()          O(n log n)              Lọc danh sách O(n), sau
đó sắp xếp O(n log n)
b. Phân biệt sorted() và list.sort()
  Tiêu chí                sorted()              list.sort()
  Cách sử dụng            Hàm có sẵn của Python   Phương thức của list

  Kết quả trả về          Một danh sách mới       None

  Thay đổi danh sách gốc  Không thay đổi thứ tự   Sắp xếp trực tiếp danh
danh sách gốc           sách gốc

  Đối tượng sử dụng       Có thể dùng với         Dùng với list
iterable                
Độ phức tạp thời gian   O(n log n)              O(n log n)
Ví dụ với sorted():
shows = [
    ["S01", "Lật Mặt 8", "19:30", 3, 42],
    ["S02", "Doraemon", "09:15", 1, 120]
]

new_shows = sorted(shows, key=lambda show: show[2])

print(new_shows)
print(shows)
new_shows là danh sách mới đã được sắp xếp. Danh sách shows vẫn giữ
nguyên thứ tự ban đầu.

Ví dụ với list.sort():
result = shows.sort(key=lambda show: show[2])

print(result)
Biến result nhận giá trị None vì list.sort() thay đổi trực tiếp
danh sách ban đầu và không trả về danh sách mới.
c. Kết luận
Bài toán CGV sử dụng sorted() kết hợp khóa tuple để sắp xếp suất chiếu
theo nhiều tiêu chí. Việc sử dụng số âm cho số ghế trống giúp sắp xếp
giảm dần riêng tiêu chí này mà không làm đảo ngược thứ tự giờ và phòng.
Ngoài ra, sorted() tạo danh sách mới nên giữ nguyên thứ tự của danh
sách ban đầu, đúng với yêu cầu đề bài.