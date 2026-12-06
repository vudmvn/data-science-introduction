# Đề Trắc nghiệm Tự luyện — Bài 4: Giới thiệu thư viện Pandas
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Thời gian làm bài gợi ý:** 45 – 50 phút  
> **Quy mô:** 30 câu hỏi trắc nghiệm · **Tổng điểm:** 100 điểm  
> **Phân bổ thang điểm:** Nhận biết: 2 điểm/câu · Thông hiểu: 3 điểm/câu · Vận dụng: 5 điểm/câu  
> **Giao diện làm bài & chấm điểm trực tuyến:** [`bai-4-quiz-tu-cham.html`](./bai-4-quiz-tu-cham.html)

---

## 📊 Cấu trúc ma trận đề thi (30 câu - 100 điểm)

| STT | Chủ đề | Số câu | Nhận biết (2đ) | Thông hiểu (3đ) | Vận dụng (5đ) | Tổng điểm | Tỷ lệ (%) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **Giới thiệu & Series** | 4 | 2 câu (4đ) | 1 câu (3đ) | 1 câu (5đ) | **12đ** | 12% |
| 2 | **Cấu trúc DataFrame** | 4 | 2 câu (4đ) | 1 câu (3đ) | 1 câu (5đ) | **12đ** | 12% |
| 3 | **Xem mẫu (head/tail/sample)** | 3 | 1 câu (2đ) | 1 câu (3đ) | 1 câu (5đ) | **10đ** | 10% |
| 4 | **Kích thước & info()** | 4 | 1 câu (2đ) | 2 câu (6đ) | 1 câu (5đ) | **13đ** | 13% |
| 5 | **Thống kê describe() & Bất thường** | 5 | 1 câu (2đ) | 2 câu (6đ) | 2 câu (10đ) | **18đ** | 18% |
| 6 | **Truy xuất cột & loc/iloc** | 5 | 2 câu (4đ) | 1 câu (3đ) | 2 câu (10đ) | **17đ** | 17% |
| 7 | **Lọc dữ liệu & Mặt nạ Boolean** | 5 | 1 câu (2đ) | 2 câu (6đ) | 2 câu (10đ) | **18đ** | 18% |
| | **TỔNG CỘNG** | **30** | **10 câu (20đ)** | **10 câu (30đ)** | **10 câu (50đ)** | **100đ** | **100%** |

---

## 📝 Danh sách câu hỏi tự luyện

### Câu 1. Quy ước nhập thư viện Pandas ngắn gọn và chuẩn mực nhất trong Python là gì?
- **Chủ đề:** `Giới thiệu & Series` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** include pandas as pd
- [ ] **B.** import pandas as pd
- [ ] **C.** import pd from pandas
- [ ] **D.** using pandas

---

### Câu 2. Hai cấu trúc dữ liệu chính của thư viện Pandas là gì?
- **Chủ đề:** `Giới thiệu & Series` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** list và tuple
- [ ] **B.** Series (1 chiều) và DataFrame (2 chiều)
- [ ] **C.** dict và set
- [ ] **D.** int và float

---

### Câu 3. Ba thuộc tính cốt lõi tương ứng với tên cột, nhãn hàng và dữ liệu của `DataFrame` `df` là gì?
- **Chủ đề:** `Cấu trúc DataFrame` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** df.keys, df.rows, df.data
- [ ] **B.** df.columns, df.index, df.values
- [ ] **C.** df.header, df.id, df.body
- [ ] **D.** df.head, df.tail, df.info

---

### Câu 4. Mối quan hệ chính xác giữa `DataFrame` và `Series` là gì?
- **Chủ đề:** `Cấu trúc DataFrame` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Mỗi Series gồm nhiều DataFrame
- [ ] **B.** DataFrame gồm tập các cột và mỗi cột là một Series
- [ ] **C.** DataFrame và Series hoàn toàn không liên quan nhau
- [ ] **D.** Series là bảng 2 chiều, DataFrame là mảng 1 chiều

---

### Câu 5. Khi gọi `df.head()` mà không truyền tham số, Pandas mặc định hiển thị bao nhiêu dòng đầu tiên?
- **Chủ đề:** `Xem mẫu (head/tail/sample)` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** 3 dòng
- [ ] **B.** 5 dòng
- [ ] **C.** 10 dòng
- [ ] **D.** Toàn bộ bảng

---

### Câu 6. Lệnh nào trả về kích thước `(số_hàng, số_cột)` của DataFrame `df`?
- **Chủ đề:** `Kích thước & info()` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** df.shape()
- [ ] **B.** df.shape
- [ ] **C.** df.size()
- [ ] **D.** df.info

---

### Câu 7. Hàm `df.describe()` mặc định tính các đại lượng thống kê mô tả cho nhóm cột nào?
- **Chủ đề:** `Thống kê describe() & Bất thường` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Tất cả các cột chứa chuỗi
- [ ] **B.** Tất cả các cột chứa dữ liệu số
- [ ] **C.** Chỉ cột đầu tiên của bảng
- [ ] **D.** Chỉ các cột có giá trị thiếu

---

### Câu 8. Trong `DataFrame`, hai trục chỉ mục (hàng và cột) được lưu trong cặp thuộc tính nào?
- **Chủ đề:** `Truy xuất cột & loc/iloc` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** df.index và df.columns
- [ ] **B.** df.rows và df.cols
- [ ] **C.** df.x và df.y
- [ ] **D.** df.keys và df.values

---

### Câu 9. Điểm khác biệt cốt lõi giữa `df.loc` và `df.iloc` là gì?
- **Chủ đề:** `Truy xuất cột & loc/iloc` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** loc truy xuất theo vị trí số nguyên; iloc theo nhãn tên
- [ ] **B.** loc truy xuất theo nhãn tên; iloc truy xuất theo vị trí số nguyên
- [ ] **C.** loc chỉ đọc được 1 dòng; iloc đọc được nhiều dòng
- [ ] **D.** Cả hai hoàn toàn giống nhau

---

### Câu 10. Toán tử nào dùng cho phép VÀ (AND), HOẶC (OR), PHỦ ĐỊNH (NOT) khi lọc nhiều điều kiện trong Pandas?
- **Chủ đề:** `Lọc dữ liệu & Mặt nạ Boolean` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** and, or, not
- [ ] **B.** &, |, ~
- [ ] **C.** &&, ||, !
- [ ] **D.** +, -, *

---

### Câu 11. Cho `s = pd.Series([20000, 25000, 30000], index=['Đen', 'Sữa', 'Bạc xỉu'])`. Kết quả của `s['Sữa']` là bao nhiêu?
- **Chủ đề:** `Giới thiệu & Series` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** 20000
- [ ] **B.** 25000
- [ ] **C.** 30000
- [ ] **D.** Lỗi KeyError

---

### Câu 12. Điều gì xảy ra nếu khởi tạo `pd.DataFrame({'Mon': ['Đen', 'Sữa'], 'Gia': [20000]})` với độ dài hai danh sách khác nhau?
- **Chủ đề:** `Cấu trúc DataFrame` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** Tự động điền 0 cho phần tử thiếu
- [ ] **B.** Báo lỗi ValueError: All arrays must be of the same length
- [ ] **C.** Chỉ lấy 1 dòng đầu tiên
- [ ] **D.** Tự động xóa cột 'Mon'

---

### Câu 13. Tại sao khi mới nạp bảng dữ liệu kế toán từ Excel, chuyên gia thường kiểm tra thêm `df.tail()` bên cạnh `df.head()`?
- **Chủ đề:** `Xem mẫu (head/tail/sample)` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** Vì tail() tính trung bình nhanh hơn head()
- [ ] **B.** Để phát hiện các dòng tổng cộng, ghi chú thừa hoặc dòng trắng ở cuối bảng
- [ ] **C.** Vì head() chỉ đọc được tối đa 2 cột
- [ ] **D.** Để sắp xếp dữ liệu giảm dần

---

### Câu 14. Trong kết quả `df.info()`, một bảng có `RangeIndex: 200 entries`, nhưng cột `'SĐT'` chỉ ghi `185 non-null`. Điều này có nghĩa là gì?
- **Chủ đề:** `Kích thước & info()` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** Cột SĐT có 185 giá trị bị thiếu
- [ ] **B.** Cột SĐT bị thiếu 15 giá trị (Null/NaN)
- [ ] **C.** Bảng chỉ có 185 hàng
- [ ] **D.** Cột SĐT có kiểu int64

---

### Câu 15. Lệnh nào bị lỗi `TypeError: 'tuple' object is not callable` khi chạy?
- **Chủ đề:** `Kích thước & info()` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** df.info()
- [ ] **B.** df.describe()
- [ ] **C.** df.shape()
- [ ] **D.** df.head()

---

### Câu 16. Khi chạy `df.info()`, cột `'Độ tuổi'` hiển thị kiểu dữ liệu là `object`. Nguyên nhân phổ biến nhất là gì?
- **Chủ đề:** `Thống kê describe() & Bất thường` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** Vì tất cả giá trị tuổi đều là số nguyên
- [ ] **B.** Vì trong cột có lẫn ký tự/chuỗi (như '25 tuổi', 'Chưa rõ'), không thuần là số
- [ ] **C.** Vì tuổi có giá trị lớn hơn 18
- [ ] **D.** Vì bảng có quá nhiều hàng

---

### Câu 17. Trong kết quả `df.describe()`, chỉ số `50%` biểu thị đại lượng thống kê nào?
- **Chủ đề:** `Thống kê describe() & Bất thường` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** Giá trị trung bình cộng (mean)
- [ ] **B.** Trung vị (median) — giá trị chia đôi tập dữ liệu đã sắp xếp
- [ ] **C.** Độ lệch chuẩn (std)
- [ ] **D.** Tổng của 50 dòng đầu tiên

---

### Câu 18. Khi truy xuất một cột bằng `df['Gia']` so với `df[['Gia']]`, kiểu dữ liệu trả về lần lượt là gì?
- **Chủ đề:** `Truy xuất cột & loc/iloc` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** DataFrame và Series
- [ ] **B.** Series và DataFrame
- [ ] **C.** Cả hai đều là Series
- [ ] **D.** list và dict

---

### Câu 19. Bước 1 của quy trình lọc dữ liệu trong Pandas (`mask = df['Gia'] >= 30000`) tạo ra đối tượng gì?
- **Chủ đề:** `Lọc dữ liệu & Mặt nạ Boolean` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** Một DataFrame mới đã lọc xong
- [ ] **B.** Một Series chứa các giá trị Boolean True/False tương ứng từng dòng
- [ ] **C.** Một số nguyên đếm số dòng thỏa mãn
- [ ] **D.** Một chuỗi JSON

---

### Câu 20. Tại sao câu lệnh `df[df['Gia'] > 20000 & df['So_ly'] > 2]` gây lỗi?
- **Chủ đề:** `Lọc dữ liệu & Mặt nạ Boolean` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** Vì Pandas không hỗ trợ dấu >
- [ ] **B.** Vì thiếu cặp ngoặc đơn ( ) bọc quanh mỗi điều kiện
- [ ] **C.** Vì phải dùng dấu + thay cho &
- [ ] **D.** Vì không được dùng chữ df hai lần

---

### Câu 21. Cho `gia = pd.Series([20000, 25000, 35000], index=['Đen', 'Sữa', 'Đào'])`. Kết quả của `(gia * 0.8)['Đào']` là bao nhiêu?
- **Chủ đề:** `Giới thiệu & Series` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 28000.0
- [ ] **B.** 20000.0
- [ ] **C.** 35000.0
- [ ] **D.** Lỗi TypeError

---

### Câu 22. Cho `df = pd.DataFrame({'Mon': ['Đen', 'Sữa', 'Đào'], 'Gia': [20000, 25000, 35000]})`. Lệnh `len(df.index) + len(df.columns)` trả về giá trị nào?
- **Chủ đề:** `Cấu trúc DataFrame` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 3
- [ ] **B.** 5
- [ ] **C.** 6
- [ ] **D.** 2

---

### Câu 23. Cho `df` có 10 dòng có cột `'Gia'` lần lượt là `10, 20, 30, 40, 50, 60, 70, 80, 90, 100`. Kết quả của `df.tail(2)['Gia'].sum()` là bao nhiêu?
- **Chủ đề:** `Xem mẫu (head/tail/sample)` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 30
- [ ] **B.** 190
- [ ] **C.** 100
- [ ] **D.** 550

---

### Câu 24. Cho `df` có `df.shape` là `(500, 6)`. Sau khi trích xuất `df_con = df[['Mon', 'Gia', 'So_ly']]`, giá trị `df_con.shape` là gì?
- **Chủ đề:** `Kích thước & info()` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** (500, 3)
- [ ] **B.** (3, 500)
- [ ] **C.** (500, 6)
- [ ] **D.** (497, 3)

---

### Câu 25. Bảng 5 khách hàng có cột Tuổi là `[22, 24, 200, 26, 28]`. Khi chạy `df.describe()`, giá trị `mean` và `50%` (trung vị) của cột Tuổi lần lượt là bao nhiêu?
- **Chủ đề:** `Thống kê describe() & Bất thường` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** mean = 25.0 và 50% = 26.0
- [ ] **B.** mean = 60.0 và 50% = 26.0
- [ ] **C.** mean = 60.0 và 50% = 200.0
- [ ] **D.** mean = 26.0 và 50% = 60.0

---

### Câu 26. Một bảng đơn hàng có cột `'Thanh_toan'` cho `min = -150000`, `50% = 55000`, `max = 450000`. Nhận xét hợp lý nhất là gì?
- **Chủ đề:** `Thống kê describe() & Bất thường` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** Dữ liệu hoàn toàn sạch
- [ ] **B.** Có dòng giá trị âm bất thường (lỗi nhập hoặc đơn hoàn tiền chưa tách riêng) cần kiểm tra lại
- [ ] **C.** Cột Thanh_toan đang có kiểu object
- [ ] **D.** Số lượng dòng bị thiếu là 150.000

---

### Câu 27. Cho `df` có 4 dòng với `index = ['M1', 'M2', 'M3', 'M4']`. Số dòng mà `df.loc['M1':'M3']` và `df.iloc[0:2]` trả về lần lượt là bao nhiêu?
- **Chủ đề:** `Truy xuất cột & loc/iloc` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 3 dòng và 2 dòng
- [ ] **B.** 2 dòng và 2 dòng
- [ ] **C.** 3 dòng và 3 dòng
- [ ] **D.** 2 dòng và 3 dòng

---

### Câu 28. Cho `df = pd.DataFrame({'Mon': ['Đen', 'Sữa', 'Đào'], 'Gia': [20000, 25000, 35000]}, index=['A', 'B', 'C'])`. Biểu thức nào lấy đúng giá trị `35000`?
- **Chủ đề:** `Truy xuất cột & loc/iloc` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** df.loc['C', 'Gia']
- [ ] **B.** df.iloc[2, 0]
- [ ] **C.** df.loc[2, 'Gia']
- [ ] **D.** df.iloc['C', 1]

---

### Câu 29. Cho `df` gồm 4 đơn có `(Khu_vuc, Tong)`: `('Nội thành', 60000)`, `('Ngoại thành', 120000)`, `('Ngoại thành', 50000)`, `('Nội thành', 80000)`. Câu lệnh `len(df[(df['Khu_vuc'] == 'Nội thành') | (df['Tong'] >= 100000)])` trả về bao nhiêu?
- **Chủ đề:** `Lọc dữ liệu & Mặt nạ Boolean` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 1
- [ ] **B.** 2
- [ ] **C.** 3
- [ ] **D.** 4

---

### Câu 30. Muốn lọc giữ lại các đơn hàng có `Trang_thai` KHÔNG PHẢI `'Hủy'` VÀ có `Gia >= 30000`, câu lệnh nào viết đúng chuẩn Pandas?
- **Chủ đề:** `Lọc dữ liệu & Mặt nạ Boolean` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** df[~(df['Trang_thai'] == 'Hủy') & (df['Gia'] >= 30000)]
- [ ] **B.** df[not (df['Trang_thai'] == 'Hủy') and (df['Gia'] >= 30000)]
- [ ] **C.** df[~df['Trang_thai'] == 'Hủy' & df['Gia'] >= 30000]
- [ ] **D.** df[(df['Trang_thai'] != 'Hủy') and (df['Gia'] >= 30000)]
