# Bài 6 · Quiz tự luyện (30 câu · 100 điểm)

[Quiz tương tác](bai-6-quiz-tu-cham.html) · [Bài giảng](bai-6-bai-giang-tuong-tac.html)

10 câu nhận biết × 2đ, 10 câu thông hiểu × 3đ, 10 câu vận dụng × 5đ.

## Câu 01 · Nhận diện thiếu · Nhận biết · 2đ

Giá trị nào Pandas thường nhận là thiếu?

- [ ] **A.** 0
- [ ] **B.** Chuỗi "0"
- [ ] **C.** None

## Câu 02 · Nhận diện thiếu · Nhận biết · 2đ

Mã -999 trong slide là gì?

- [ ] **A.** Mã sentinel có thể báo thiếu
- [ ] **B.** Luôn là số hợp lệ
- [ ] **C.** Tên cột

## Câu 03 · Kiểm kê thiếu · Nhận biết · 2đ

Phương thức đánh dấu ô thiếu?

- [ ] **A.** std()
- [ ] **B.** isna()
- [ ] **C.** drop_duplicates()

## Câu 04 · Kiểm kê thiếu · Nhận biết · 2đ

Phương thức đánh dấu ô có dữ liệu?

- [ ] **A.** fillna()
- [ ] **B.** mean()
- [ ] **C.** notna()

## Câu 05 · Xử lý thiếu · Nhận biết · 2đ

Hàm nào điền giá trị thiếu?

- [ ] **A.** fillna()
- [ ] **B.** duplicated()
- [ ] **C.** drop_duplicates()

## Câu 06 · Xử lý thiếu · Nhận biết · 2đ

Hàm nào loại hàng thiếu?

- [ ] **A.** mode()
- [ ] **B.** dropna()
- [ ] **C.** isna()

## Câu 07 · Phát hiện trùng · Nhận biết · 2đ

Phương thức đánh dấu bản ghi trùng?

- [ ] **A.** ffill()
- [ ] **B.** min()
- [ ] **C.** duplicated()

## Câu 08 · Loại trùng · Nhận biết · 2đ

Phương thức loại bản ghi trùng?

- [ ] **A.** drop_duplicates()
- [ ] **B.** dropna()
- [ ] **C.** fillna()

## Câu 09 · Chuẩn hóa số · Nhận biết · 2đ

Min–Max mặc định đưa tập fit về khoảng nào?

- [ ] **A.** [0,100]
- [ ] **B.** [0,1]
- [ ] **C.** [-1,1]

## Câu 10 · Chuẩn hóa số · Nhận biết · 2đ

Z-score dùng thống kê nào?

- [ ] **A.** Min và max
- [ ] **B.** Mode và median
- [ ] **C.** Mean và std

## Câu 11 · Nhận diện thiếu · Thông hiểu · 3đ

isna() với chuỗi rỗng thông thường cho gì?

- [ ] **A.** False
- [ ] **B.** True
- [ ] **C.** Lỗi

## Câu 12 · Nhận diện thiếu · Thông hiểu · 3đ

Vì sao không tự đổi mọi 0 thành NA?

- [ ] **A.** NA chỉ dùng cho chữ
- [ ] **B.** 0 có thể có nghĩa nghiệp vụ
- [ ] **C.** Pandas không hỗ trợ

## Câu 13 · Kiểm kê thiếu · Thông hiểu · 3đ

df.isna().sum() cho biết gì?

- [ ] **A.** Số ô thiếu từng dòng
- [ ] **B.** Số cột
- [ ] **C.** Số ô thiếu từng cột

## Câu 14 · Kiểm kê thiếu · Thông hiểu · 3đ

Một dòng thiếu 2 ô. Đếm ô thiếu và dòng thiếu lần lượt là?

- [ ] **A.** 2 và 1
- [ ] **B.** 1 và 2
- [ ] **C.** 2 và 2

## Câu 15 · Xử lý thiếu · Thông hiểu · 3đ

dropna(how="all") xóa dòng nào?

- [ ] **A.** Không thiếu ô nào
- [ ] **B.** Thiếu mọi ô
- [ ] **C.** Thiếu ít nhất một ô

## Câu 16 · Loại trùng · Thông hiểu · 3đ

drop_duplicates(keep=False) giữ bản nào trong nhóm trùng?

- [ ] **A.** Bản đầu
- [ ] **B.** Bản cuối
- [ ] **C.** Không bản nào

## Câu 17 · Phát hiện trùng · Thông hiểu · 3đ

duplicated() mặc định đánh dấu bản nào?

- [ ] **A.** Từ bản thứ hai
- [ ] **B.** Bản đầu
- [ ] **C.** Mọi bản

## Câu 18 · Phát hiện trùng · Thông hiểu · 3đ

"Minh" và " minh " là dạng gì?

- [ ] **A.** Ô thiếu
- [ ] **B.** Trùng gần đúng
- [ ] **C.** Trùng chính xác

## Câu 19 · Loại trùng · Thông hiểu · 3đ

keep="last" giữ bản nào?

- [ ] **A.** Bản đầu
- [ ] **B.** Không bản nào
- [ ] **C.** Bản cuối

## Câu 20 · Chuẩn hóa số · Thông hiểu · 3đ

Z-score có bị giới hạn trong [0,1]?

- [ ] **A.** Không
- [ ] **B.** Có
- [ ] **C.** Chỉ với số nguyên

## Câu 21 · Nhận diện thiếu · Vận dụng · 5đ

Cột Gia=[20,-999,30], -999 là thiếu. Đếm đúng thế nào?

- [ ] **A.** Bỏ giá 20
- [ ] **B.** replace -999 bằng NA rồi isna
- [ ] **C.** isna trực tiếp

## Câu 22 · Kiểm kê thiếu · Vận dụng · 5đ

Gia và Khu cùng thiếu ở một dòng. df.isna().sum().sum() là?

- [ ] **A.** 1
- [ ] **B.** 0
- [ ] **C.** 2

## Câu 23 · Xử lý thiếu · Vận dụng · 5đ

Bảng 4 cột, muốn xóa dòng thiếu từ 2 ô trở lên?

- [ ] **A.** dropna(thresh=3)
- [ ] **B.** dropna(thresh=2)
- [ ] **C.** dropna(how="all")

## Câu 24 · Xử lý thiếu · Vận dụng · 5đ

Giá trị [20,22,100,NA]. Điền bằng median cho giá trị nào?

- [ ] **A.** 100
- [ ] **B.** 22
- [ ] **C.** 47,33

## Câu 25 · Phát hiện trùng · Vận dụng · 5đ

Hai dòng khác mã tự sinh nhưng cùng khách, món, ngày. Muốn kiểm tra trùng nên dùng gì?

- [ ] **A.** subset mã tự sinh
- [ ] **B.** Chỉ so vị trí dòng
- [ ] **C.** subset các cột nghiệp vụ

## Câu 26 · Phát hiện trùng · Vận dụng · 5đ

Cột tên có "Minh" và " minh ". Bước đầu hợp lý?

- [ ] **A.** str.strip().str.casefold()
- [ ] **B.** str.len()
- [ ] **C.** sort_values()

## Câu 27 · Loại trùng · Vận dụng · 5đ

Có A, B, A theo khóa. keep=False còn bao nhiêu bản?

- [ ] **A.** 3
- [ ] **B.** 1
- [ ] **C.** 2

## Câu 28 · Loại trùng · Vận dụng · 5đ

Muốn giữ cập nhật mới nhất trước khi bỏ trùng?

- [ ] **A.** Chỉ dùng keep=False
- [ ] **B.** Xóa cột thời gian
- [ ] **C.** Sắp theo thời điểm rồi keep="last"

## Câu 29 · Chuẩn hóa số · Vận dụng · 5đ

Với min=30,max=100, x=50; Min–Max gần bằng?

- [ ] **A.** 0,29
- [ ] **B.** 0,50
- [ ] **C.** 0,70

## Câu 30 · Chuẩn hóa số · Vận dụng · 5đ

StandardScaler kiểm tra std=1 bằng tham số nào?

- [ ] **A.** axis=1
- [ ] **B.** ddof=0
- [ ] **C.** ddof=1

