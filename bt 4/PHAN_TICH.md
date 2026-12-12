# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                                                                                                                                                                                                                                                                                                                                                | Kết quả in ra khi hợp lệ                                                                                                                                                                                                       | Thông báo trong các bẫy                                                                   |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| 1           | không cần nhập                                                                                                                                                                                                                                                                                                                                                      | in ra lộ trình chuyến đi gốc ban đầu                                                                                                                                                                                        |                                                                                               |
| 2           | nhập vị trí chèn , tên điểm dừng                                                                                                                                                                                                                                                                                                                               | bao gồm vị trí đã chèn , điểm dừng và thông báo thành công sau khi chèn                                                                                                                                             | **Chèn ở hai đầu.** Chèn ở cuối dịch 0 điểm, chèn ở đầu dịch n điểm;  |
| 3           | nhập vị trí cần xoá                                                                                                                                                                                                                                                                                                                                               | thông báo đã xoá  sản phẩm và dịch k  điểm                                                                                                                                                                            | Xoá ở 2 đầu :  xóa điểm cuối dịch 0 điểm                                          |
| 4           | sau khi chọn chức năng 4 thì hiện menu phụ cho gồm 2 lựa chọn cho người dùng chọn gồm đảo ngược lộ trình , chọn 1 vị trí nhất định sau đó đảo vị trí đó lên đầu , những vị trí tiếp theo cũng sẽ được lần lượt theo  còn sau khi sắp xếp đầy đủ thì nó tự sắp những số đầu vị trí chọn đó ra sau | tuỳ vào lựa chọn nó sẽ hiện thị theo : nếu chọn 1 người dùng có thể thấy dữ liệu đã được đảo ngược ,nếu chọn 2 người dùng cos thể thấy dữ liệu đã được sắp xếp dựa vào vị trí chọn |                                                                                               |
| 5           | không cần nhập                                                                                                                                                                                                                                                                                                                                                      | Thoát chương trình                                                                                                                                                                                                             |                                                                                               |

## 2. Luồng chương trình

Khi bắt đầu, chương trình tạo lộ trình mẫu và hiển thị menu để người dùng lựa chọn chức năng. Tùy theo lựa chọn, chương trình thực hiện xem lộ trình, chèn điểm dừng, xóa điểm dừng hoặc sắp xếp lại lộ trình bằng cách đảo ngược và xoay danh sách. Sau mỗi thao tác, chương trình quay lại menu để người dùng tiếp tục sử dụng. Nếu người dùng chọn thoát, chương trình kết thúc và hiển thị lời chúc tài xế giao hàng thuận lợi.

## 3. Số điểm phải dịch


| Thao tác | Vị trí 1                       | Giữa                                         | Cuối             | Big-O |
| --------- | -------------------------------- | --------------------------------------------- | ----------------- | ----- |
| Chèn     | Dịch n phần tử sang phải     | Dịch các phần tử phía sau vị trí chèn | Không cần dịch | O(n)  |
| Xóa      | Dịch n - 1 phần tử sang trái | Dịch các phần tử phía sau vị trí xóa  | Không cần dịch | O(n)  |

## 4. Xoay bằng ba lần đảo



| Bước             | Lộ trình sau bước                                                         |
| ------------------ | ----------------------------------------------------------------------------- |
| Đảo đoạn đầu | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn sau   | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà |
| Đảo cả list     | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành |

Số lần đổi chỗ, bộ nhớ phụ:

Bộ nhớ phụ O(1) vì thực hiện đảo trực tiếp trên list ban đầu, không tạo list mới và độ phức tạp  o (n) do các phần tử được duyệt và đảo theo số lượng lộ trình
