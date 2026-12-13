# Bài 5 · Quiz CSV và Excel

[Quiz tự chấm](bai-5-quiz-tu-cham.html) · 30 câu · 100 điểm · Mỗi câu chọn một phương án.

## Nhận biết

### Câu 1 · CSV và tiêu đề · 2 điểm

CSV cơ bản lưu dữ liệu dưới dạng nào?

- [ ] **A.** Sổ nhiều sheet
- [ ] **B.** Văn bản phân tách trường
- [ ] **C.** Ảnh bảng tính
- [ ] **D.** Cơ sở dữ liệu quan hệ

### Câu 2 · CSV và tiêu đề · 2 điểm

Hàm nào đọc CSV thành DataFrame?

- [ ] **A.** pd.read_excel
- [ ] **B.** df.to_csv
- [ ] **C.** pd.read_csv
- [ ] **D.** pd.ExcelWriter

### Câu 3 · Phân tách và chỉ mục · 2 điểm

Tham số nào chọn dấu ngăn cách trường?

- [ ] **A.** names
- [ ] **B.** header
- [ ] **C.** index_col
- [ ] **D.** sep

### Câu 4 · Phân tách và chỉ mục · 2 điểm

Muốn dùng Ma làm nhãn hàng ngay khi đọc, chọn gì?

- [ ] **A.** index_col='Ma'
- [ ] **B.** header='Ma'
- [ ] **C.** names='Ma'
- [ ] **D.** index=False

### Câu 5 · Xuất CSV · 2 điểm

Phương thức ghi CSV là gì?

- [ ] **A.** df.read_csv
- [ ] **B.** pd.to_excel
- [ ] **C.** df.to_csv
- [ ] **D.** df.to_stringio

### Câu 6 · Xuất CSV · 2 điểm

Tham số nào bỏ số thứ tự tự sinh khi ghi CSV?

- [ ] **A.** header=False
- [ ] **B.** index_col=None
- [ ] **C.** sep=None
- [ ] **D.** index=False

### Câu 7 · Excel nhiều sheet · 2 điểm

Hàm đọc tệp XLSX là gì?

- [ ] **A.** pd.read_excel
- [ ] **B.** pd.read_csv
- [ ] **C.** pd.ExcelWriter
- [ ] **D.** df.to_excel

### Câu 8 · Excel nhiều sheet · 2 điểm

Tham số chọn tab khi đọc Excel là gì?

- [ ] **A.** sheet_id
- [ ] **B.** sheet_name
- [ ] **C.** header
- [ ] **D.** index_col

### Câu 9 · Dòng thừa và ô thiếu · 2 điểm

Tham số bỏ n dòng mở đầu là gì?

- [ ] **A.** header=None
- [ ] **B.** names=n
- [ ] **C.** index_col=n
- [ ] **D.** skiprows=n

### Câu 10 · Làm sạch và ngày tháng · 2 điểm

Phương thức nào thay ô thiếu bằng giá trị chỉ định?

- [ ] **A.** fillna
- [ ] **B.** dropna
- [ ] **C.** isna
- [ ] **D.** sum

## Thông hiểu

### Câu 11 · CSV và tiêu đề · 3 điểm

CSV không tiêu đề có 8 dòng đơn. Đọc mặc định với tên cột suy ra thì còn mấy đơn?

- [ ] **A.** 8
- [ ] **B.** 7
- [ ] **C.** 9
- [ ] **D.** 0

### Câu 12 · CSV và tiêu đề · 3 điểm

Tệp có tiêu đề cũ. Cách nào thay nhãn mà vẫn giữ đúng số hàng?

- [ ] **A.** header=None, names=['Ma','Ly']
- [ ] **B.** header=None
- [ ] **C.** header=0, names=['Ma','Ly']
- [ ] **D.** skiprows=2

### Câu 13 · Phân tách và chỉ mục · 3 điểm

CSV dùng dấu chấm phẩy, không có dấu phẩy. Đọc mặc định thường thấy gì?

- [ ] **A.** Mỗi hàng dồn vào một cột
- [ ] **B.** Mỗi ký tự thành một cột
- [ ] **C.** Mất mọi hàng
- [ ] **D.** Tự động thành hai sheet

### Câu 14 · Xuất CSV · 3 điểm

Ghi với header=False, index=False thì dòng đầu của bảng không rỗng chứa gì?

- [ ] **A.** Tên cột
- [ ] **B.** Dữ liệu đầu tiên
- [ ] **C.** Chỉ mục
- [ ] **D.** Tên tệp

### Câu 15 · Excel nhiều sheet · 3 điểm

Sổ có ba tab. sheet_name=1 lấy tab nào?

- [ ] **A.** Thứ nhất
- [ ] **B.** Thứ ba
- [ ] **C.** Thứ hai
- [ ] **D.** Tất cả

### Câu 16 · Dòng thừa và ô thiếu · 3 điểm

df.isna().sum() cho biết gì theo mặc định?

- [ ] **A.** Số dòng đủ dữ liệu
- [ ] **B.** Tổng các số trong bảng
- [ ] **C.** Danh sách tên cột
- [ ] **D.** Số ô thiếu từng cột

### Câu 17 · Dòng thừa và ô thiếu · 3 điểm

Ma,Ly có dòng A1, và dòng A2,0. Có mấy giá trị Ly thiếu?

- [ ] **A.** 0
- [ ] **B.** 1
- [ ] **C.** 2
- [ ] **D.** Không đọc được

### Câu 18 · Làm sạch và ngày tháng · 3 điểm

dropna(subset=['Ma']) giữ hàng nào?

- [ ] **A.** Chỉ hàng thiếu Ma
- [ ] **B.** Chỉ hàng đủ mọi trường
- [ ] **C.** Ma có giá trị dù Ly thiếu
- [ ] **D.** Chỉ hàng có Ly

### Câu 19 · Làm sạch và ngày tháng · 3 điểm

Vì sao truyền parse_dates=['Ngay'] khi đọc dữ liệu ngày hợp lệ?

- [ ] **A.** Để xóa ngày trùng
- [ ] **B.** Để tự sắp xếp
- [ ] **C.** Để điền ngày thiếu
- [ ] **D.** Để thao tác theo tháng và năm

### Câu 20 · Excel nhiều sheet · 3 điểm

Đọc sheet_name=None trên sổ có hai tab cùng cột trả gì?

- [ ] **A.** Từ điển hai DataFrame
- [ ] **B.** Một bảng nối dọc
- [ ] **C.** Hai đường dẫn
- [ ] **D.** Một Series

## Vận dụng

### Câu 21 · CSV và tiêu đề · 5 điểm

Tệp không tiêu đề có dòng A1,"Trà, đào",2. Đọc với header=None cho kích thước nào?

- [ ] **A.** (1, 4)
- [ ] **B.** (0, 3)
- [ ] **C.** (1, 3)
- [ ] **D.** (3, 1)

### Câu 22 · Phân tách và chỉ mục · 5 điểm

Dòng đầu Ma;Ly;Gia và hai đơn. Với sep=';' và index_col=0, shape là gì?

- [ ] **A.** (2, 3)
- [ ] **B.** (3, 2)
- [ ] **C.** (2, 1)
- [ ] **D.** (2, 2)

### Câu 23 · Phân tách và chỉ mục · 5 điểm

Sau khi dùng Ma làm chỉ mục duy nhất, lấy Ly của A2 bằng gì?

- [ ] **A.** df.loc['A2','Ly']
- [ ] **B.** df.loc['Ly','A2']
- [ ] **C.** df.iloc['A2',0]
- [ ] **D.** df['Ma']['A2']

### Câu 24 · Xuất CSV · 5 điểm

Mã đơn chỉ tồn tại ở chỉ mục có tên Ma. Cách nào xuất thành cột thường mà không thêm số thứ tự?

- [ ] **A.** df.to_csv(index=False)
- [ ] **B.** df.reset_index().to_csv(index=False)
- [ ] **C.** df.reset_index(drop=True).to_csv(index=False)
- [ ] **D.** df.to_csv(header=False,index=False)

### Câu 25 · Xuất CSV · 5 điểm

Đối tác yêu cầu dòng đầu Ma;Ly từ bảng có đúng hai cột này. Chọn lệnh nào?

- [ ] **A.** df.to_csv(index=False)
- [ ] **B.** df.to_csv(sep=';')
- [ ] **C.** df.to_csv(header=False)
- [ ] **D.** df.to_csv(sep=';',index=False)

### Câu 26 · Excel nhiều sheet · 5 điểm

Ghi ChiTiet rồi ghi TongHop bằng hai writer độc lập cùng đường dẫn ở chế độ w. Nguy cơ chính là gì?

- [ ] **A.** Mất ChiTiet
- [ ] **B.** Hai bảng tự nối
- [ ] **C.** Các cột đổi tên
- [ ] **D.** Mất riêng dòng tiêu đề

### Câu 27 · Dòng thừa và ô thiếu · 5 điểm

Hai ghi chú, một tiêu đề và bốn đơn. Đọc với skiprows=3 và header mặc định cho mấy đơn?

- [ ] **A.** 4
- [ ] **B.** 3
- [ ] **C.** 5
- [ ] **D.** 2

### Câu 28 · Dòng thừa và ô thiếu · 5 điểm

Ba dòng có cặp (Ma,Ly) là (A,2), (B,trống), (trống,trống). Dòng cuối có dấu phẩy. Tổng số ô thiếu là bao nhiêu?

- [ ] **A.** 1
- [ ] **B.** 2
- [ ] **C.** 3
- [ ] **D.** 4

### Câu 29 · Làm sạch và ngày tháng · 5 điểm

Số ly là 2, trống, 4. Trung bình sau fillna(0) và sau dropna() lần lượt là gì?

- [ ] **A.** 2 và 3
- [ ] **B.** 3 và 2
- [ ] **C.** 2 và 2
- [ ] **D.** 3 và 3

### Câu 30 · Làm sạch và ngày tháng · 5 điểm

Cột Ngay có một giá trị sai, đọc với parse_dates nhưng dt báo lỗi. Nên làm gì trước?

- [ ] **A.** Đổi sep tùy ý
- [ ] **B.** Kiểm tra dtype và chuỗi ngày gốc
- [ ] **C.** Điền mọi ô bằng 0
- [ ] **D.** Xuất bỏ header
