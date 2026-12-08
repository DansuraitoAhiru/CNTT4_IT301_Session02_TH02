# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | List sách trong kho| In danh sách sách, tổng số đầu sách, số cuốn, giá trị tồn kho | "Ds đơn chưa có dữ liệu" |
| 2 | Mã sách (str), tên sách (str) giá bán (int), số lượng nhập (int) | Mã đã có thì cộng số lượng vào tồn kho, còn mã mới thì thêm sách vào cuối danh sách | "Mã đơn trùng", "Không được để trống", "Giá bán ko âm" |
| 3 | Mã sách (str), số lượng nhập (int) | 	Trừ số lượng tồn và in ra số cuốn còn lại | "Mã đơn ko tồn tại hoặc trống", "Số lượng bán ko hợp lệ" |
| 4 | list sách trong kho | In top 3 sách có số lượng tồn cao nhất | Số sách ít hơn 3 vẫn in số sách hiện có, nếu tồn bằng nhau giữ thứ tự ban đầu |
| Menu | các lựa chọn (integer) | Thực hiện các chức năng | "Ko có lựa chọn này" |

## 2. Luồng chương trình
Người dùng nhập 1 số:
Nếu số không có trong danh sách chức năng:
  Thông báo "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
Nếu số hợp lệ:
  Nhập 1: Hiện danh sách sách và tổng giá trị tồn kho
  Nhập 2: Thêm sách mới hoặc cộng dồn số lượng sách đã có
  Nhập 3: Bán sách và cập nhật lại số lượng tồn
  Nhập 4: Xem top 3 sách tồn nhiều nhất
  Nhập 5: Thoát chương trình 

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ
Vì sao không sắp xếp trực tiếp danh sách kho?

Vì sort() làm thay đổi mảng gốc, khiến sau khi sort sẽ giữ thứ tự sách luôn thứ tự đó để thực hiện các chức năng sau, cần tạo danh sách phụ để sắp xếp, giữ nguyên danh sách kho ban đầu nên chắc chắn sẽ tốn bộ nhớ phụ chứa n đc đầu sách


## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1 | O(n) | Duyệt toàn bộ n đầu sách để in và tính tổng |
| 2 | O(n) | Phải duyết ds kiểm tra mã đã có hay chưa, nếu thêm cuối thì chỉ thêm 1 bước là n+1, thêm đầu thì phải dịch các phần tử xuống, mất n bước thì là 2n suy ra vẫn là O(n) |
| 3 | O(n) | Tìm mã sách thì phải duyệt hết ds, tối đa n bước |
| 4 | O(nlogn) | Vừa sao chép hết danh sách tốn n vừa sắp xếp n đầu sách tốn logn |
| 5 | O(1) | Chỉ return để thoát chương trình mất 1 bước |