# Bài 5 · Quiz CSV và Excel · Đáp án và giải thích

[Quiz tự chấm](bai-5-quiz-tu-cham.html) · 30 câu · 100 điểm · Mỗi câu chọn một phương án.

## Nhận biết

### Câu 1 · CSV và tiêu đề · 2 điểm

CSV cơ bản lưu dữ liệu dưới dạng nào?

- [ ] **A.** Sổ nhiều sheet
- [ ] **B.** Văn bản phân tách trường
- [ ] **C.** Ảnh bảng tính
- [ ] **D.** Cơ sở dữ liệu quan hệ

> **Đáp án B.** Các trường được phân cách bằng ký tự như dấu phẩy.

### Câu 2 · CSV và tiêu đề · 2 điểm

Hàm nào đọc CSV thành DataFrame?

- [ ] **A.** pd.read_excel
- [ ] **B.** df.to_csv
- [ ] **C.** pd.read_csv
- [ ] **D.** pd.ExcelWriter

> **Đáp án C.** read_csv phân tích văn bản dạng bảng.

### Câu 3 · Phân tách và chỉ mục · 2 điểm

Tham số nào chọn dấu ngăn cách trường?

- [ ] **A.** names
- [ ] **B.** header
- [ ] **C.** index_col
- [ ] **D.** sep

> **Đáp án D.** sep mô tả ký tự tách trường.

### Câu 4 · Phân tách và chỉ mục · 2 điểm

Muốn dùng Ma làm nhãn hàng ngay khi đọc, chọn gì?

- [ ] **A.** index_col='Ma'
- [ ] **B.** header='Ma'
- [ ] **C.** names='Ma'
- [ ] **D.** index=False

> **Đáp án A.** index_col chỉ định trường làm chỉ mục.

### Câu 5 · Xuất CSV · 2 điểm

Phương thức ghi CSV là gì?

- [ ] **A.** df.read_csv
- [ ] **B.** pd.to_excel
- [ ] **C.** df.to_csv
- [ ] **D.** df.to_stringio

> **Đáp án C.** to_csv tuần tự hóa bảng thành văn bản CSV.

### Câu 6 · Xuất CSV · 2 điểm

Tham số nào bỏ số thứ tự tự sinh khi ghi CSV?

- [ ] **A.** header=False
- [ ] **B.** index_col=None
- [ ] **C.** sep=None
- [ ] **D.** index=False

> **Đáp án D.** index điều khiển việc ghi nhãn hàng.

### Câu 7 · Excel nhiều sheet · 2 điểm

Hàm đọc tệp XLSX là gì?

- [ ] **A.** pd.read_excel
- [ ] **B.** pd.read_csv
- [ ] **C.** pd.ExcelWriter
- [ ] **D.** df.to_excel

> **Đáp án A.** read_excel đọc dữ liệu từ trang tính.

### Câu 8 · Excel nhiều sheet · 2 điểm

Tham số chọn tab khi đọc Excel là gì?

- [ ] **A.** sheet_id
- [ ] **B.** sheet_name
- [ ] **C.** header
- [ ] **D.** index_col

> **Đáp án B.** sheet_name nhận tên hoặc vị trí.

### Câu 9 · Dòng thừa và ô thiếu · 2 điểm

Tham số bỏ n dòng mở đầu là gì?

- [ ] **A.** header=None
- [ ] **B.** names=n
- [ ] **C.** index_col=n
- [ ] **D.** skiprows=n

> **Đáp án D.** skiprows dạng số bỏ n dòng đầu.

### Câu 10 · Làm sạch và ngày tháng · 2 điểm

Phương thức nào thay ô thiếu bằng giá trị chỉ định?

- [ ] **A.** fillna
- [ ] **B.** dropna
- [ ] **C.** isna
- [ ] **D.** sum

> **Đáp án A.** fillna trả bảng hoặc cột đã điền.

## Thông hiểu

### Câu 11 · CSV và tiêu đề · 3 điểm

CSV không tiêu đề có 8 dòng đơn. Đọc mặc định với tên cột suy ra thì còn mấy đơn?

- [ ] **A.** 8
- [ ] **B.** 7
- [ ] **C.** 9
- [ ] **D.** 0

> **Đáp án B.** Dòng đầu bị dùng làm nhãn.

### Câu 12 · CSV và tiêu đề · 3 điểm

Tệp có tiêu đề cũ. Cách nào thay nhãn mà vẫn giữ đúng số hàng?

- [ ] **A.** header=None, names=['Ma','Ly']
- [ ] **B.** header=None
- [ ] **C.** header=0, names=['Ma','Ly']
- [ ] **D.** skiprows=2

> **Đáp án C.** header=0 chỉ rõ dòng nhãn cũ cần thay.

### Câu 13 · Phân tách và chỉ mục · 3 điểm

CSV dùng dấu chấm phẩy, không có dấu phẩy. Đọc mặc định thường thấy gì?

- [ ] **A.** Mỗi hàng dồn vào một cột
- [ ] **B.** Mỗi ký tự thành một cột
- [ ] **C.** Mất mọi hàng
- [ ] **D.** Tự động thành hai sheet

> **Đáp án A.** Dấu phẩy mặc định không xuất hiện trong dòng.

### Câu 14 · Xuất CSV · 3 điểm

Ghi với header=False, index=False thì dòng đầu của bảng không rỗng chứa gì?

- [ ] **A.** Tên cột
- [ ] **B.** Dữ liệu đầu tiên
- [ ] **C.** Chỉ mục
- [ ] **D.** Tên tệp

> **Đáp án B.** Cả nhãn cột và chỉ mục đều bị bỏ.

### Câu 15 · Excel nhiều sheet · 3 điểm

Sổ có ba tab. sheet_name=1 lấy tab nào?

- [ ] **A.** Thứ nhất
- [ ] **B.** Thứ ba
- [ ] **C.** Thứ hai
- [ ] **D.** Tất cả

> **Đáp án C.** Vị trí trang tính bắt đầu từ 0.

### Câu 16 · Dòng thừa và ô thiếu · 3 điểm

df.isna().sum() cho biết gì theo mặc định?

- [ ] **A.** Số dòng đủ dữ liệu
- [ ] **B.** Tổng các số trong bảng
- [ ] **C.** Danh sách tên cột
- [ ] **D.** Số ô thiếu từng cột

> **Đáp án D.** True được tính là 1 khi lấy tổng theo hàng cho từng cột.

### Câu 17 · Dòng thừa và ô thiếu · 3 điểm

Ma,Ly có dòng A1, và dòng A2,0. Có mấy giá trị Ly thiếu?

- [ ] **A.** 0
- [ ] **B.** 1
- [ ] **C.** 2
- [ ] **D.** Không đọc được

> **Đáp án B.** Ô rỗng khác giá trị số 0.

### Câu 18 · Làm sạch và ngày tháng · 3 điểm

dropna(subset=['Ma']) giữ hàng nào?

- [ ] **A.** Chỉ hàng thiếu Ma
- [ ] **B.** Chỉ hàng đủ mọi trường
- [ ] **C.** Ma có giá trị dù Ly thiếu
- [ ] **D.** Chỉ hàng có Ly

> **Đáp án C.** Chỉ Ma được xét khi loại hàng.

### Câu 19 · Làm sạch và ngày tháng · 3 điểm

Vì sao truyền parse_dates=['Ngay'] khi đọc dữ liệu ngày hợp lệ?

- [ ] **A.** Để xóa ngày trùng
- [ ] **B.** Để tự sắp xếp
- [ ] **C.** Để điền ngày thiếu
- [ ] **D.** Để thao tác theo tháng và năm

> **Đáp án D.** Kiểu thời gian hỗ trợ truy cập dt.

### Câu 20 · Excel nhiều sheet · 3 điểm

Đọc sheet_name=None trên sổ có hai tab cùng cột trả gì?

- [ ] **A.** Từ điển hai DataFrame
- [ ] **B.** Một bảng nối dọc
- [ ] **C.** Hai đường dẫn
- [ ] **D.** Một Series

> **Đáp án A.** Pandas giữ riêng từng tab theo tên.

## Vận dụng

### Câu 21 · CSV và tiêu đề · 5 điểm

Tệp không tiêu đề có dòng A1,"Trà, đào",2. Đọc với header=None cho kích thước nào?

- [ ] **A.** (1, 4)
- [ ] **B.** (0, 3)
- [ ] **C.** (1, 3)
- [ ] **D.** (3, 1)

> **Đáp án C.** Dấu phẩy trong nháy kép thuộc về tên món.

### Câu 22 · Phân tách và chỉ mục · 5 điểm

Dòng đầu Ma;Ly;Gia và hai đơn. Với sep=';' và index_col=0, shape là gì?

- [ ] **A.** (2, 3)
- [ ] **B.** (3, 2)
- [ ] **C.** (2, 1)
- [ ] **D.** (2, 2)

> **Đáp án D.** Hai đơn và hai cột còn lại sau khi chuyển Ma thành nhãn.

### Câu 23 · Phân tách và chỉ mục · 5 điểm

Sau khi dùng Ma làm chỉ mục duy nhất, lấy Ly của A2 bằng gì?

- [ ] **A.** df.loc['A2','Ly']
- [ ] **B.** df.loc['Ly','A2']
- [ ] **C.** df.iloc['A2',0]
- [ ] **D.** df['Ma']['A2']

> **Đáp án A.** loc nhận nhãn hàng rồi nhãn cột.

### Câu 24 · Xuất CSV · 5 điểm

Mã đơn chỉ tồn tại ở chỉ mục có tên Ma. Cách nào xuất thành cột thường mà không thêm số thứ tự?

- [ ] **A.** df.to_csv(index=False)
- [ ] **B.** df.reset_index().to_csv(index=False)
- [ ] **C.** df.reset_index(drop=True).to_csv(index=False)
- [ ] **D.** df.to_csv(header=False,index=False)

> **Đáp án B.** reset_index giữ lại Ma trước khi bỏ chỉ mục mới.

### Câu 25 · Xuất CSV · 5 điểm

Đối tác yêu cầu dòng đầu Ma;Ly từ bảng có đúng hai cột này. Chọn lệnh nào?

- [ ] **A.** df.to_csv(index=False)
- [ ] **B.** df.to_csv(sep=';')
- [ ] **C.** df.to_csv(header=False)
- [ ] **D.** df.to_csv(sep=';',index=False)

> **Đáp án D.** Cần cả dấu chấm phẩy và bỏ chỉ mục.

### Câu 26 · Excel nhiều sheet · 5 điểm

Ghi ChiTiet rồi ghi TongHop bằng hai writer độc lập cùng đường dẫn ở chế độ w. Nguy cơ chính là gì?

- [ ] **A.** Mất ChiTiet
- [ ] **B.** Hai bảng tự nối
- [ ] **C.** Các cột đổi tên
- [ ] **D.** Mất riêng dòng tiêu đề

> **Đáp án A.** Chế độ ghi mới thay sổ cũ. Dùng chung một writer.

### Câu 27 · Dòng thừa và ô thiếu · 5 điểm

Hai ghi chú, một tiêu đề và bốn đơn. Đọc với skiprows=3 và header mặc định cho mấy đơn?

- [ ] **A.** 4
- [ ] **B.** 3
- [ ] **C.** 5
- [ ] **D.** 2

> **Đáp án B.** Tiêu đề bị bỏ nên đơn đầu thành nhãn.

### Câu 28 · Dòng thừa và ô thiếu · 5 điểm

Ba dòng có cặp (Ma,Ly) là (A,2), (B,trống), (trống,trống). Dòng cuối có dấu phẩy. Tổng số ô thiếu là bao nhiêu?

- [ ] **A.** 1
- [ ] **B.** 2
- [ ] **C.** 3
- [ ] **D.** 4

> **Đáp án C.** Dòng chứa dấu phẩy vẫn là bản ghi hai trường thiếu.

### Câu 29 · Làm sạch và ngày tháng · 5 điểm

Số ly là 2, trống, 4. Trung bình sau fillna(0) và sau dropna() lần lượt là gì?

- [ ] **A.** 2 và 3
- [ ] **B.** 3 và 2
- [ ] **C.** 2 và 2
- [ ] **D.** 3 và 3

> **Đáp án A.** Tổng 6 được chia cho 3 hoặc 2 quan sát.

### Câu 30 · Làm sạch và ngày tháng · 5 điểm

Cột Ngay có một giá trị sai, đọc với parse_dates nhưng dt báo lỗi. Nên làm gì trước?

- [ ] **A.** Đổi sep tùy ý
- [ ] **B.** Kiểm tra dtype và chuỗi ngày gốc
- [ ] **C.** Điền mọi ô bằng 0
- [ ] **D.** Xuất bỏ header

> **Đáp án B.** Một ngày không phân tích được có thể khiến cả cột vẫn là văn bản.
