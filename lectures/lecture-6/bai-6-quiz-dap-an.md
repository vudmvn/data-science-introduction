# Bài 6 · Quiz và đáp án

[Đề tự luyện](bai-6-quiz-tu-cham.md)

## Câu 01 · Nhận diện thiếu · Nhận biết · 2đ

Giá trị nào Pandas thường nhận là thiếu?

- [ ] **A.** 0
- [ ] **B.** Chuỗi "0"
- [ ] **C.** None
**Đáp án: C.** None được isna() nhận là thiếu.

## Câu 02 · Nhận diện thiếu · Nhận biết · 2đ

Mã -999 trong slide là gì?

- [ ] **A.** Mã sentinel có thể báo thiếu
- [ ] **B.** Luôn là số hợp lệ
- [ ] **C.** Tên cột
**Đáp án: A.** Chỉ coi -999 là thiếu khi nguồn dữ liệu quy định.

## Câu 03 · Kiểm kê thiếu · Nhận biết · 2đ

Phương thức đánh dấu ô thiếu?

- [ ] **A.** std()
- [ ] **B.** isna()
- [ ] **C.** drop_duplicates()
**Đáp án: B.** isna() trả Boolean theo ô.

## Câu 04 · Kiểm kê thiếu · Nhận biết · 2đ

Phương thức đánh dấu ô có dữ liệu?

- [ ] **A.** fillna()
- [ ] **B.** mean()
- [ ] **C.** notna()
**Đáp án: C.** notna() là phủ định của isna().

## Câu 05 · Xử lý thiếu · Nhận biết · 2đ

Hàm nào điền giá trị thiếu?

- [ ] **A.** fillna()
- [ ] **B.** duplicated()
- [ ] **C.** drop_duplicates()
**Đáp án: A.** fillna thay ô thiếu bằng giá trị chỉ định.

## Câu 06 · Xử lý thiếu · Nhận biết · 2đ

Hàm nào loại hàng thiếu?

- [ ] **A.** mode()
- [ ] **B.** dropna()
- [ ] **C.** isna()
**Đáp án: B.** dropna loại hàng hoặc cột theo điều kiện.

## Câu 07 · Phát hiện trùng · Nhận biết · 2đ

Phương thức đánh dấu bản ghi trùng?

- [ ] **A.** ffill()
- [ ] **B.** min()
- [ ] **C.** duplicated()
**Đáp án: C.** duplicated trả Boolean theo dòng.

## Câu 08 · Loại trùng · Nhận biết · 2đ

Phương thức loại bản ghi trùng?

- [ ] **A.** drop_duplicates()
- [ ] **B.** dropna()
- [ ] **C.** fillna()
**Đáp án: A.** drop_duplicates loại theo cột xét.

## Câu 09 · Chuẩn hóa số · Nhận biết · 2đ

Min–Max mặc định đưa tập fit về khoảng nào?

- [ ] **A.** [0,100]
- [ ] **B.** [0,1]
- [ ] **C.** [-1,1]
**Đáp án: B.** Min và max của tập fit lần lượt thành 0 và 1.

## Câu 10 · Chuẩn hóa số · Nhận biết · 2đ

Z-score dùng thống kê nào?

- [ ] **A.** Min và max
- [ ] **B.** Mode và median
- [ ] **C.** Mean và std
**Đáp án: C.** Z-score=(x−mean)/std.

## Câu 11 · Nhận diện thiếu · Thông hiểu · 3đ

isna() với chuỗi rỗng thông thường cho gì?

- [ ] **A.** False
- [ ] **B.** True
- [ ] **C.** Lỗi
**Đáp án: A.** Chuỗi rỗng cần quy đổi riêng nếu mang nghĩa thiếu.

## Câu 12 · Nhận diện thiếu · Thông hiểu · 3đ

Vì sao không tự đổi mọi 0 thành NA?

- [ ] **A.** NA chỉ dùng cho chữ
- [ ] **B.** 0 có thể có nghĩa nghiệp vụ
- [ ] **C.** Pandas không hỗ trợ
**Đáp án: B.** Doanh thu 0 có thể là quan sát hợp lệ.

## Câu 13 · Kiểm kê thiếu · Thông hiểu · 3đ

df.isna().sum() cho biết gì?

- [ ] **A.** Số ô thiếu từng dòng
- [ ] **B.** Số cột
- [ ] **C.** Số ô thiếu từng cột
**Đáp án: C.** sum mặc định theo cột.

## Câu 14 · Kiểm kê thiếu · Thông hiểu · 3đ

Một dòng thiếu 2 ô. Đếm ô thiếu và dòng thiếu lần lượt là?

- [ ] **A.** 2 và 1
- [ ] **B.** 1 và 2
- [ ] **C.** 2 và 2
**Đáp án: A.** Một dòng có thể chứa nhiều ô thiếu.

## Câu 15 · Xử lý thiếu · Thông hiểu · 3đ

dropna(how="all") xóa dòng nào?

- [ ] **A.** Không thiếu ô nào
- [ ] **B.** Thiếu mọi ô
- [ ] **C.** Thiếu ít nhất một ô
**Đáp án: B.** how="all" yêu cầu toàn bộ ô thiếu.

## Câu 16 · Loại trùng · Thông hiểu · 3đ

drop_duplicates(keep=False) giữ bản nào trong nhóm trùng?

- [ ] **A.** Bản đầu
- [ ] **B.** Bản cuối
- [ ] **C.** Không bản nào
**Đáp án: C.** keep=False bỏ mọi bản trong nhóm trùng.

## Câu 17 · Phát hiện trùng · Thông hiểu · 3đ

duplicated() mặc định đánh dấu bản nào?

- [ ] **A.** Từ bản thứ hai
- [ ] **B.** Bản đầu
- [ ] **C.** Mọi bản
**Đáp án: A.** keep="first" giữ bản đầu.

## Câu 18 · Phát hiện trùng · Thông hiểu · 3đ

"Minh" và " minh " là dạng gì?

- [ ] **A.** Ô thiếu
- [ ] **B.** Trùng gần đúng
- [ ] **C.** Trùng chính xác
**Đáp án: B.** Cần chuẩn hóa hoa thường và khoảng trắng.

## Câu 19 · Loại trùng · Thông hiểu · 3đ

keep="last" giữ bản nào?

- [ ] **A.** Bản đầu
- [ ] **B.** Không bản nào
- [ ] **C.** Bản cuối
**Đáp án: C.** keep="last" giữ lần xuất hiện cuối.

## Câu 20 · Chuẩn hóa số · Thông hiểu · 3đ

Z-score có bị giới hạn trong [0,1]?

- [ ] **A.** Không
- [ ] **B.** Có
- [ ] **C.** Chỉ với số nguyên
**Đáp án: A.** Z-score không có khoảng cố định.

## Câu 21 · Nhận diện thiếu · Vận dụng · 5đ

Cột Gia=[20,-999,30], -999 là thiếu. Đếm đúng thế nào?

- [ ] **A.** Bỏ giá 20
- [ ] **B.** replace -999 bằng NA rồi isna
- [ ] **C.** isna trực tiếp
**Đáp án: B.** Sentinel cần quy đổi.

## Câu 22 · Kiểm kê thiếu · Vận dụng · 5đ

Gia và Khu cùng thiếu ở một dòng. df.isna().sum().sum() là?

- [ ] **A.** 1
- [ ] **B.** 0
- [ ] **C.** 2
**Đáp án: C.** Đếm hai ô, dù cùng một dòng.

## Câu 23 · Xử lý thiếu · Vận dụng · 5đ

Bảng 4 cột, muốn xóa dòng thiếu từ 2 ô trở lên?

- [ ] **A.** dropna(thresh=3)
- [ ] **B.** dropna(thresh=2)
- [ ] **C.** dropna(how="all")
**Đáp án: A.** Cần ít nhất 3 ô có dữ liệu để giữ.

## Câu 24 · Xử lý thiếu · Vận dụng · 5đ

Giá trị [20,22,100,NA]. Điền bằng median cho giá trị nào?

- [ ] **A.** 100
- [ ] **B.** 22
- [ ] **C.** 47,33
**Đáp án: B.** Median của ba số là 22.

## Câu 25 · Phát hiện trùng · Vận dụng · 5đ

Hai dòng khác mã tự sinh nhưng cùng khách, món, ngày. Muốn kiểm tra trùng nên dùng gì?

- [ ] **A.** subset mã tự sinh
- [ ] **B.** Chỉ so vị trí dòng
- [ ] **C.** subset các cột nghiệp vụ
**Đáp án: C.** Mã tự sinh khác nhau che mất bản ghi trùng.

## Câu 26 · Phát hiện trùng · Vận dụng · 5đ

Cột tên có "Minh" và " minh ". Bước đầu hợp lý?

- [ ] **A.** str.strip().str.casefold()
- [ ] **B.** str.len()
- [ ] **C.** sort_values()
**Đáp án: A.** Loại khoảng trắng và thống nhất hoa thường.

## Câu 27 · Loại trùng · Vận dụng · 5đ

Có A, B, A theo khóa. keep=False còn bao nhiêu bản?

- [ ] **A.** 3
- [ ] **B.** 1
- [ ] **C.** 2
**Đáp án: B.** Hai bản A đều bị loại, còn B.

## Câu 28 · Loại trùng · Vận dụng · 5đ

Muốn giữ cập nhật mới nhất trước khi bỏ trùng?

- [ ] **A.** Chỉ dùng keep=False
- [ ] **B.** Xóa cột thời gian
- [ ] **C.** Sắp theo thời điểm rồi keep="last"
**Đáp án: C.** Thứ tự quyết định bản được giữ.

## Câu 29 · Chuẩn hóa số · Vận dụng · 5đ

Với min=30,max=100, x=50; Min–Max gần bằng?

- [ ] **A.** 0,29
- [ ] **B.** 0,50
- [ ] **C.** 0,70
**Đáp án: A.** (50−30)/70≈0,29.

## Câu 30 · Chuẩn hóa số · Vận dụng · 5đ

StandardScaler kiểm tra std=1 bằng tham số nào?

- [ ] **A.** axis=1
- [ ] **B.** ddof=0
- [ ] **C.** ddof=1
**Đáp án: B.** Scaler dùng độ lệch chuẩn tổng thể.

