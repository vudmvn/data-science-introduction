# Bài 5 · Nhập và lưu trữ dữ liệu với Python

[Bài giảng tương tác](bai-5-bai-giang-tuong-tac.html) · [Slide PDF](<Bài 5_Nhập và lưu trữ dữ liệu.pdf>) · [Quiz](bai-5-quiz-tu-cham.md) · [Bài tập](bai-5-bai-tap-tu-lam.md)

Cuối ca, NeuTech Coffee nhận dữ liệu từ máy bán hàng và sổ Excel của từng cửa hàng. Hãy đối chiếu số đơn, kiểm tra các ô trống rồi gửi một báo cáo mà kế toán có thể đọc lại.

StringIO mô phỏng tệp văn bản, BytesIO giữ nội dung XLSX trong bộ nhớ. Mỗi ví dụ chạy độc lập. Lần chạy đầu cần Internet để tải Pyodide và Pandas. Ví dụ Excel sẽ tải thêm openpyxl.

|Mục|PDF tr.|Mã Python|
|---|---|---|
|01. Nhận diện cấu trúc CSV|1–4|2 ví dụ + 1 thực hành|
|02. Đọc dòng tiêu đề|5|2 ví dụ + 1 thực hành|
|03. Tệp không có header|6|2 ví dụ + 1 thực hành|
|04. Dấu phân tách và chỉ mục|7|2 ví dụ + 1 thực hành|
|05. Xuất CSV và đọc lại|8|2 ví dụ + 1 thực hành|
|06. Đọc Excel theo sheet|9–11|2 ví dụ + 1 thực hành|
|07. Ghi báo cáo nhiều sheet|12|2 ví dụ + 1 thực hành|
|08. Bỏ dòng thừa và kiểm kê ô thiếu|13–15|2 ví dụ + 1 thực hành|
|09. Chọn dropna hay fillna|16|2 ví dụ + 1 thực hành|
|10. Chuẩn hóa ngày và đối soát|17–19|2 ví dụ + 1 thực hành|

## MỤC 01/10 · Nhận diện cấu trúc CSV (PDF tr. 1–4)

Một đơn hàng chiếm mấy cột?

> 💡 CSV lưu bảng dưới dạng văn bản. Dòng đầu thường chứa tên trường, các dòng sau chứa bản ghi. Dấu phẩy bên trong tên món cần nằm trong nháy kép nếu dấu phẩy cũng dùng để tách trường.

- **Dòng gốc** → **Ba trường** → Kiểm tra kích thước

> 💼 **NeuTech Coffee** · Đếm thủ công các dấu phẩy sẽ khiến quán ghi nhầm số cột. Hãy so sánh kích thước bảng với số trường dự kiến.

### Một dòng đại diện cho điều gì?

CSV viết tắt của Comma-Separated Values. Một trường chứa một giá trị, một bản ghi tập hợp các trường liên quan. Chẳng hạn, với dòng A1,Latte,1, ba trường lần lượt là mã đơn, tên món và số ly. Dấu phân tách do bên xuất tệp quy định. Ngoài dấu phẩy, bạn có thể gặp dấu chấm phẩy hoặc ký tự tab.

CSV chỉ lưu văn bản nên phần mềm bán hàng và phần mềm kế toán có thể trao đổi dữ liệu dù dùng hai hệ thống khác nhau. Đổi lại, người nhận cần biết đơn vị tính, quy ước mã và cách ghi ngày. Chẳng hạn, con số 25 có thể là 25 đồng hoặc 25 nghìn đồng. Tệp vẫn đọc được trong cả hai trường hợp.

Trước khi đếm, hãy hỏi một hàng ứng với một đơn, một món trong đơn hay một lần thanh toán. Trong ví dụ đầu, mỗi đơn chỉ có một hàng. Bây giờ khách mua thêm Latte trong cùng đơn A1. Hãy dự đoán số dòng, số đơn và số ly trước khi chạy.

|Câu hỏi|Phép tính|Điều kiện để kết quả có nghĩa|
|---|---|---|
|Có mấy dòng hàng?|len(df)|Mỗi dòng là một món trong đơn|
|Có mấy đơn?|df["Ma"].nunique()|Mã đầy đủ và duy nhất cho từng đơn trong phạm vi báo cáo|
|Bán mấy ly?|df["Ly"].sum()|Ly là số lượng của từng dòng, cùng đơn vị|

### Ví dụ 01


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Mon,Ly\nA1,"Trà, đào",2\nA2,Latte,3'))
print(df.shape)
```

**Kết quả in ra (Output):**


```text
(2, 3)
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|Dòng gốc|A1,"Trà, đào",2|
|Ba trường|A1 · Trà, đào · 2|

**Đọc kết quả.** Kết quả (2, 3) nghĩa là có hai đơn, mỗi đơn gồm mã, tên món và số ly. Thử bỏ cặp nháy quanh Trà, đào rồi kiểm tra lại cột Ma. Dữ liệu có thể lệch cột ngay cả khi chương trình không báo lỗi.

### Ví dụ mở rộng 01 · Một hóa đơn có hai món

```python
import pandas as pd
from io import StringIO, BytesIO

raw = 'Ma,Mon,Ly\nA1,"Trà, đào",2\nA1,Latte,1\nA2,Đen,1'
df = pd.read_csv(StringIO(raw))
print("Tách bằng split:", raw.splitlines()[1].split(","))
print("Tên món Pandas đọc:", df.loc[0, "Mon"])
print("Dòng hàng:", len(df))
print("Đơn:", df["Ma"].nunique(), "• Ly:", df["Ly"].sum())
```

**Kết quả in ra (Output):**

```text
Tách bằng split: ['A1', '"Trà', ' đào"', '2']
Tên món Pandas đọc: Trà, đào
Dòng hàng: 3
Đơn: 2 • Ly: 4
```

Có 3 dòng hàng, 2 đơn và 4 ly. Tách chuỗi bằng split tạo thêm một trường vì gặp dấu phẩy trong tên món. Trình đọc CSV hiểu cặp nháy kép nên giữ trọn tên. Nếu đếm số dòng làm số đơn, báo cáo sẽ cao hơn thực tế 50%.

> ⚠️ **Lưu ý khi áp dụng** · Nếu mã đơn bắt đầu lại từ A1 mỗi ngày, cần kết hợp ngày và mã đơn trước khi đếm nhiều ngày.

> 📌 **Thực hành 01** · In tên món của đơn đầu tiên. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Mon,Ly\nA1,"Trà, đào",2\nA2,Latte,3'))
print(df.loc[0, ...])
```

> 💡 **Xem lời giải mẫu Thực hành 01:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Mon,Ly\nA1,"Trà, đào",2\nA2,Latte,3'))
print(df.loc[0, 'Mon'])
```

### Kiểm tra mục 01

Tên món có dấu phẩy đặt trong nháy kép được đọc thành mấy trường?

- [ ] **A.** Hai
- [ ] **B.** Một
- [ ] **C.** Ba

## MỤC 02/10 · Đọc dòng tiêu đề (PDF tr. 5)

Đơn A1 có biến mất sau khi nhập?

> 💡 Với tệp trong thư mục làm việc, dùng df = pd.read_csv('don.csv'). Trong ví dụ, StringIO cung cấp cùng nội dung từ chuỗi văn bản. pd.read_csv trả về DataFrame. Khi không truyền names, mặc định Pandas lấy dòng hợp lệ đầu tiên làm tiêu đề. Dòng này không tính vào số đơn.

- **header=0** → **df.shape[0]** → Đối chiếu tổng ly

> 💼 **NeuTech Coffee** · Máy in hai đơn có tổng 5 ly. Đối chiếu cả số đơn và tổng số ly giúp phát hiện một dòng bị mất.

### Phân biệt nhãn cột, chỉ mục và kiểu dữ liệu

Khi đọc tệp, Pandas xác định tên trường, chia các dòng thành cột rồi suy luận kiểu của từng cột. Chỉ mục mặc định 0, 1, 2… dùng để nhận diện hàng trong bảng hiện tại. Sau khi lọc, các nhãn này có thể không liên tiếp. Để đối chiếu với phiếu bán hàng, hãy dùng mã nghiệp vụ đã lưu trong tệp.

Tệp CSV không yêu cầu cột Ma phải là văn bản. Nếu toàn bộ mã chỉ gồm chữ số, Pandas có thể đọc 0012 thành số 12. Đổi số 12 sang chuỗi sau đó chỉ thu được "12". Khi số 0 ở đầu có ý nghĩa, hãy quy định kiểu ngay lúc nhập bằng dtype.

Với tệp thật, đường dẫn tương đối như data/don.csv được tính từ thư mục làm việc của Python. Có thể xem thư mục này bằng Path.cwd() sau khi nhập Path từ pathlib. Nếu gặp FileNotFoundError, kiểm tra vị trí tệp trước khi thay tham số đọc.

|Kiểm tra nhanh|Cách xem|Câu hỏi cần trả lời|
|---|---|---|
|Mẫu đầu bảng|df.head(3)|Đơn đầu có đúng như trên máy bán hàng?|
|Cấu trúc|df.shape và df.columns.tolist()|Có thiếu trường hoặc xuất hiện cột lạ?|
|Kiểu dữ liệu|df.dtypes|Mã còn đủ ký tự và số ly có thể cộng được?|

### Ví dụ 02


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly\nA1,2\nA2,3'))
print(df.columns.tolist(), len(df))
```

**Kết quả in ra (Output):**


```text
['Ma', 'Ly'] 2
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|header=0|Dòng đầu là nhãn|
|df.shape[0]|Số hàng dữ liệu|

**Đọc kết quả.** Danh sách ['Ma', 'Ly'] cho biết Pandas đã lấy đúng nhãn. Số 2 phía sau là số đơn. Muốn trả lời câu hỏi quán đã bán bao nhiêu ly, cần cộng các giá trị 2 và 3 trong cột Ly.

### Ví dụ mở rộng 02 · Mã 0012 có giống số 12?

```python
import pandas as pd
from io import StringIO, BytesIO

raw = "Ma,Ly\n0012,2\n0013,3"
tu_dong = pd.read_csv(StringIO(raw))
giu_ma = pd.read_csv(StringIO(raw), dtype={"Ma": "string"})
print("Mặc định:", tu_dong["Ma"].tolist())
print("Giữ mã:", giu_ma["Ma"].tolist())
print("Chỉ mục:", giu_ma.index.tolist())
print("Tìm thấy 0012:", "0012" in giu_ma["Ma"].values)
```

**Kết quả in ra (Output):**

```text
Mặc định: [12, 13]
Giữ mã: ['0012', '0013']
Chỉ mục: [0, 1]
Tìm thấy 0012: True
```

Hai bảng có cùng số hàng, nhưng chỉ bảng thứ hai tra được đúng mã 0012. Chỉ mục [0, 1] vẫn giống nhau ở cả hai. Như vậy, kiểm tra kích thước là cần thiết nhưng chưa đủ để xác nhận dữ liệu đúng.

> ⚠️ **Lưu ý khi áp dụng** · Hãy thử thay 0013 bằng SP13. Khi một giá trị có chữ, kiểu suy luận của cả cột có thể thay đổi. Khai báo dtype giúp các lần nhập nhất quán.

> 📌 **Thực hành 02** · In tổng cột Ly. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly\nA1,2\nA2,3'))
print(df[...].sum())
```

> 💡 **Xem lời giải mẫu Thực hành 02:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly\nA1,2\nA2,3'))
print(df['Ly'].sum())
```

### Kiểm tra mục 02

Có một dòng tiêu đề và 12 dòng bán hàng. len(df) mặc định bằng bao nhiêu?

- [ ] **A.** 12
- [ ] **B.** 13
- [ ] **C.** 11

## MỤC 03/10 · Tệp không có header (PDF tr. 6)

Máy cũ xuất thẳng dữ liệu A1,2 ở dòng đầu.

> 💡 Đặt header=None để giữ mọi dòng dữ liệu. Nếu chưa gán tên, cột được đánh số từ 0. Truyền names theo đúng thứ tự trường để tra cứu theo tên.

- **header=None** → **names** → Tra theo tên

> 💼 **NeuTech Coffee** · Nếu tệp đã có tiêu đề và cần thay tên, dùng header=0 cùng names để tránh tính tiêu đề cũ thành đơn hàng.

### Chọn đúng cách đọc khi tên trường nằm ngoài tệp

Phiếu xuất kho từ hệ thống quản lý kho có thể chỉ chứa các giá trị theo thứ tự đã thỏa thuận. Với dòng đầu 2,25000,50000,Latte,P01, ba số đầu đều hợp lệ về mặt cú pháp. Muốn biết số nào là đơn giá, cần đối chiếu mẫu xuất hoặc tài liệu mô tả trường của hệ thống.

Hai tham số giải quyết hai câu hỏi riêng. header cho biết dòng nào đang đóng vai trò tiêu đề. names cung cấp nhãn mà bạn muốn dùng sau khi nhập. Khi truyền names và giữ header ở chế độ suy luận mặc định, Pandas xử lý như tệp không có tiêu đề. Ghi rõ header=None giúp người đọc mã thấy ngay ý định.

Sau khi gán nhãn, hãy kiểm tra một quan hệ nghiệp vụ. Với phiếu chưa có thuế và giảm giá, thành tiền phải bằng số lượng nhân đơn giá. Phép kiểm tra này phát hiện được một số lỗi lệch cột, nhưng vẫn có thể bỏ sót trường hợp hai thừa số bị đổi chỗ.

|Tệp nguồn|Tham số khi đọc|Điều xảy ra với dòng đầu|
|---|---|---|
|Có tên đúng|header=0|Lấy làm nhãn|
|Chưa có tên|header=None, names=cot|Giữ làm dữ liệu|
|Có tên cần thay|header=0, names=cot|Thay nhãn cũ bằng danh sách mới|

### Ví dụ 03


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('A1,2\nA2,3'), header=None, names=['Ma','Ly'])
print(df.iloc[0]['Ma'], int(df.iloc[0]['Ly']))
```

**Kết quả in ra (Output):**


```text
A1 2
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|header=None|Giữ đơn đầu|
|names|Đặt nhãn Ma, Ly|

**Đọc kết quả.** Kết quả A1 2 xác nhận đơn đầu vẫn còn. Thử thay cả cụm header=None, names=['Ma','Ly'] bằng header=0 rồi in df.columns.tolist(). Hai giá trị A1 và 2 sẽ xuất hiện ở vị trí tên cột.

### Ví dụ mở rộng 03 · Kiểm tra phiếu xuất kho bằng phép nhân

```python
import pandas as pd
from io import StringIO, BytesIO

raw = "2,25000,50000,Latte,P01\n3,20000,60000,Đen,P02"
cot = ["So_Luong", "Don_Gia", "Thanh_Tien", "Mon", "Ma_Phieu"]
sai = pd.read_csv(StringIO(raw))
dung = pd.read_csv(StringIO(raw), header=None, names=cot)
print("Số dòng mặc định:", len(sai))
print("Phiếu giữ được:", dung["Ma_Phieu"].tolist())
print("Tổng tiền:", dung["Thanh_Tien"].sum())
khop = dung["So_Luong"] * dung["Don_Gia"] == dung["Thanh_Tien"]
print("Phiếu lệch tiền:", dung.loc[~khop, "Ma_Phieu"].tolist())
```

**Kết quả in ra (Output):**

```text
Số dòng mặc định: 1
Phiếu giữ được: ['P01', 'P02']
Tổng tiền: 110000
Phiếu lệch tiền: []
```

Đọc mặc định làm mất phiếu P01 trị giá 50.000 đồng. Khi có đủ hai phiếu, tổng là 110.000 đồng. Danh sách phiếu lệch tiền rỗng vì cả hai phép nhân đều khớp.

> ⚠️ **Lưu ý khi áp dụng** · Đổi 60000 thành 61000 và chạy lại. Phiếu P02 phải xuất hiện trong danh sách cần xem xét. Hãy kiểm tra phụ phí trước khi kết luận dữ liệu sai.

> 📌 **Thực hành 03** · In mã đơn cuối. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('A1,2\nA2,3'), header=None, names=['Ma','Ly'])
print(df['Ma'].iloc[...])
```

> 💡 **Xem lời giải mẫu Thực hành 03:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('A1,2\nA2,3'), header=None, names=['Ma','Ly'])
print(df['Ma'].iloc[-1])
```

### Kiểm tra mục 03

Với header=None và không có names, nhãn cột đầu là gì?

- [ ] **A.** 1
- [ ] **B.** A1
- [ ] **C.** 0

## MỤC 04/10 · Dấu phân tách và chỉ mục (PDF tr. 7)

Vì sao cả hàng lại nằm trong một cột?

> 💡 Kiểm tra dòng thô để chọn sep. Sau khi tách đúng, index_col đưa một trường ra khỏi nhóm cột dữ liệu và dùng nó làm nhãn hàng. Với mã duy nhất, loc giúp tra trực tiếp số ly.

- **sep=';'** → **index_col='Ma'** → Tra theo mã

> 💼 **NeuTech Coffee** · Nếu mã lặp, một lần tra có thể trả nhiều hàng. Cần xác định mỗi dòng là một đơn hay một món trong đơn.

### Dấu phân cách trường khác dấu thập phân ra sao?

Một số phần mềm kế toán ghi 25,5 để biểu diễn hai mươi lăm phẩy năm. Dòng SP01;Bắc;25,5 có ba trường. Dấu chấm phẩy tách trường, còn dấu phẩy nằm trong giá. Chọn đúng sep giúp chia đúng cột. Chọn đúng decimal giúp cột giá được hiểu là số.

Nếu tệp dùng tab, truyền sep='\t'. Khi mở một tệp mới, hãy xem vài dòng bằng trình soạn thảo văn bản để nhận diện ký tự thật. Bảng đã mở trong Excel có thể che mất thông tin này.

Một mã hàng có thể xuất hiện tại nhiều kho. index_col chỉ chọn nhãn hàng và vẫn cho phép nhãn trùng. Kiểm tra index.is_unique trước khi kỳ vọng mỗi lần tra trả về đúng một giá. Nếu mỗi cặp mã và kho là duy nhất, có thể dùng cả hai làm chỉ mục.

|Dấu hiệu|Giả thuyết|Cần kiểm tra|
|---|---|---|
|Chỉ có cột Ma;Kho;Gia|Sai dấu phân tách|sep|
|Giá hiển thị 25,5 dưới dạng chữ|Sai quy ước thập phân|decimal và df.dtypes|
|Một mã trả về hai giá|Mã xuất hiện ở nhiều kho|df.index.is_unique|

### Ví dụ 04


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma;Ly\nA1;2\nA2;3'), sep=';', index_col='Ma')
print(df.loc['A1','Ly'])
```

**Kết quả in ra (Output):**


```text
2
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|sep=';'|Tách Ma và Ly|
|index_col='Ma'|Dùng mã làm nhãn|

**Đọc kết quả.** Lệnh loc nhận mã đơn ở vị trí thứ nhất và tên trường ở vị trí thứ hai. Kết quả 2 là số ly của A1. Nếu nhận lỗi KeyError, hãy in df.index.tolist() để xem mã đang nằm ở chỉ mục hay trong một cột.

### Ví dụ mở rộng 04 · Tra giá theo cả mã hàng và kho

```python
import pandas as pd
from io import StringIO, BytesIO

raw = "Ma;Kho;Gia\nSP01;Bắc;25,5\nSP01;Nam;26,0\nSP02;Bắc;30,0"
df = pd.read_csv(StringIO(raw), sep=";", decimal=",", index_col="Ma")
print("Mã duy nhất:", df.index.is_unique)
print("Giá theo kho:", df.loc["SP01", "Gia"].tolist())
bang = pd.read_csv(StringIO(raw), sep=";", decimal=",",
                   index_col=["Ma", "Kho"])
print("Giá tại kho Nam:", bang.loc[("SP01", "Nam"), "Gia"])
```

**Kết quả in ra (Output):**

```text
Mã duy nhất: False
Giá theo kho: [25.5, 26.0]
Giá tại kho Nam: 26.0
```

SP01 có hai giá tính theo nghìn đồng. Tra theo mã cho cả 25,5 và 26,0. Kết hợp SP01 với kho Nam xác định được mức 26,0. Cặp nhãn trong ngoặc tròn chỉ ra một hàng, còn Gia chỉ ra cột.

> ⚠️ **Lưu ý khi áp dụng** · Nếu cùng mã và kho vẫn lặp theo ngày, cần xác định ngày hiệu lực của giá. Lấy dòng đầu tiên có thể khiến đơn được tính theo giá cũ.

> 📌 **Thực hành 04** · Tra số ly của A2. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma;Ly\nA1;2\nA2;3'), sep=';', index_col='Ma')
print(df.loc[...,'Ly'])
```

> 💡 **Xem lời giải mẫu Thực hành 04:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma;Ly\nA1;2\nA2;3'), sep=';', index_col='Ma')
print(df.loc['A2','Ly'])
```

### Kiểm tra mục 04

Đặt Ma làm chỉ mục của bảng Ma, Ly. Còn mấy cột dữ liệu?

- [ ] **A.** 2
- [ ] **B.** 1
- [ ] **C.** 0

## MỤC 05/10 · Xuất CSV và đọc lại (PDF tr. 8)

Kế toán cần đúng hai trường Ma và Ly.

> 💡 to_csv ghi cả chỉ mục theo mặc định. Dùng index=False khi chỉ mục chỉ là số thứ tự. Nếu mã đơn nằm ở chỉ mục, đưa mã trở lại cột bằng reset_index trước khi bỏ chỉ mục.

- **index=False** → **header=True** → Mở lại tệp

> 💼 **NeuTech Coffee** · Mở lại bản xuất và kiểm tra tên cột. Khi ghi ra đĩa có thể dùng df.to_csv('don.csv', index=False, encoding='utf-8-sig') để hỗ trợ đọc tiếng Việt trong Excel.

### Từ bảng đã lọc đến tệp dùng được trên máy khác

Quyết định giữ những hàng và cột nào trước khi ghi. NeuTech Coffee chỉ giao cho bộ phận pha chế các đơn đã xác nhận. Thông tin trạng thái giúp lọc ở bước đầu, còn bản giao chỉ cần mã và món. Giữ nguyên tệp nguồn để có thể giải thích vì sao đơn bị hủy không xuất hiện.

Mã hóa quy định cách biến ký tự thành byte. UTF-8 biểu diễn được tiếng Việt. Khi ghi với utf-8-sig, Python thêm ba byte EF BB BF ở đầu tệp, gọi là BOM. Dấu này giúp một số phiên bản Excel nhận diện UTF-8 khi mở trực tiếp. Nếu hệ thống nhận yêu cầu UTF-8 không BOM, hãy dùng utf-8.

StringIO làm việc với ký tự đã giải mã nên không thể minh họa các byte đầu tệp. BytesIO lưu dữ liệu nhị phân. Sau khi ghi, seek(0) đưa con trỏ về đầu để đọc lại. Khi dùng đường dẫn thật, hãy mở chính tệp vừa ghi và đối chiếu với bảng đã lọc.

|Triệu chứng|Nguyên nhân thường gặp|Bước đối chiếu|
|---|---|---|
|Xuất hiện Unnamed: 0|Đã ghi cả chỉ mục mặc định|So sánh danh sách cột|
|Tên món bị sai dấu|Phần mềm đọc nhầm mã hóa|Mở lại với mã hóa nguồn đã xác nhận|
|Còn cả đơn hủy|Xuất nhầm bảng gốc|So sánh tập mã đơn trước và sau lọc|

### Ví dụ 05


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
s = df.to_csv(index=False, lineterminator='\n')
print(s.strip())
print(pd.read_csv(StringIO(s)).columns.tolist())
```

**Kết quả in ra (Output):**


```text
Ma,Ly
A1,2
A2,3
['Ma', 'Ly']
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|index=False|Bỏ số thứ tự|
|header=True|Giữ tên cột|

**Đọc kết quả.** Hàm to_csv không nhận đường dẫn nên trả về chuỗi s. Khi đọc lại s, danh sách cột chỉ gồm Ma và Ly. Hãy thử index=True và quan sát tên cột mới xuất hiện.

### Ví dụ mở rộng 05 · Lọc đơn, ghi tiếng Việt rồi đọc lại

```python
import pandas as pd
from io import StringIO, BytesIO

raw = "Ma,Mon,Trang_Thai\nA1,Trà đào,Xong\nA2,Đen,Hủy\nA3,Sữa,Xong"
df = pd.read_csv(StringIO(raw))
xong = df.loc[df["Trang_Thai"] == "Xong", ["Ma", "Mon"]]
tep = BytesIO()
xong.to_csv(tep, index=False, encoding="utf-8-sig")
print("Ba byte đầu:", tep.getvalue()[:3].hex())
tep.seek(0)
doc_lai = pd.read_csv(tep, encoding="utf-8-sig")
print(doc_lai.columns.tolist(), doc_lai["Mon"].tolist())
print("Khớp dữ liệu:", doc_lai.equals(xong.reset_index(drop=True)))
```

**Kết quả in ra (Output):**

```text
Ba byte đầu: efbbbf
['Ma', 'Mon'] ['Trà đào', 'Sữa']
Khớp dữ liệu: True
```

Chuỗi efbbbf xác nhận có BOM. Hai món còn lại là Trà đào và Sữa. Sau khi lọc, xong có chỉ mục 0 và 2, còn tệp đọc lại có chỉ mục 0 và 1. Vì thế cần chuẩn hóa chỉ mục trước khi so sánh bằng equals.

> ⚠️ **Lưu ý khi áp dụng** · Nếu đã nhập sai dấu rồi lưu lại, thêm BOM không khôi phục được chữ gốc. Hãy quay lại tệp gốc và xác định đúng mã hóa khi đọc.

> 📌 **Thực hành 05** · Xuất với dấu chấm phẩy và giữ tên cột. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
print(df.to_csv(sep=..., index=False, lineterminator='\n').strip())
```

> 💡 **Xem lời giải mẫu Thực hành 05:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
print(df.to_csv(sep=';', index=False, lineterminator='\n').strip())
```

### Kiểm tra mục 05

Chỉ mục chứa mã đơn. Làm gì để giữ mã khi xuất với index=False?

- [ ] **A.** dropna() trước khi ghi
- [ ] **B.** reset_index() trước khi ghi
- [ ] **C.** Bỏ luôn chỉ mục

## MỤC 06/10 · Đọc Excel theo sheet (PDF tr. 9–11)

Sổ có hai chi nhánh. Làm sao tránh lấy nhầm doanh số?

> 💡 Một tệp XLSX có thể chứa nhiều trang tính. read_excel mặc định đọc sheet đầu tiên. Tên sheet ổn định hơn vị trí khi người gửi đổi thứ tự tab.

- **sheet_name=0** → **sheet_name=None** → Chọn chi nhánh

> 💼 **NeuTech Coffee** · Đọc theo tên để báo cáo đúng cửa hàng. Với tệp thật, thay biến so bằng đường dẫn như 'thang5.xlsx'.

### Chọn CSV hay Excel theo người nhận

Một sổ Excel là tập hợp các trang tính có tên. Mỗi trang có thể trình bày một loại dữ liệu khác nhau. Sổ nhân sự và lịch sử bán hàng có thể có cùng số dòng nhưng khác hẳn ý nghĩa. Việc đọc thành công trang đầu chưa chứng minh đó là bảng giao dịch.

Khi biết tên, truyền sheet_name trực tiếp cho read_excel. Khi chưa biết cấu trúc, mở pd.ExcelFile một lần, xem sheet_names rồi gọi parse cho trang cần dùng. Truyền danh sách tên cho sheet_name để nhận từ điển các bảng đã chọn. Giá trị None đọc toàn bộ các trang, có thể tốn bộ nhớ với sổ lớn.

XLSX hỗ trợ định dạng, biểu đồ và công thức. Khi nạp thành DataFrame, mục tiêu là phân tích giá trị trong bảng. Đọc rồi ghi lại bằng Pandas có thể làm mất cách trình bày của sổ gốc. Hãy tạo bản báo cáo riêng nếu cần giữ mẫu gốc.

|Tiêu chí|CSV|XLSX|
|---|---|---|
|Cấu trúc|Một bảng văn bản trong mỗi tệp|Nhiều trang tính trong một sổ|
|Trao đổi|Dễ tích hợp vào hệ thống bán hàng|Thuận tiện cho người xem nhiều bảng|
|Dung lượng|Ít thông tin định dạng|Có thêm cấu trúc và nén, kích thước tùy dữ liệu|
|Kiểu và cách trình bày|Cần thỏa thuận kiểu khi nhập|Có kiểu ô, định dạng, công thức và biểu đồ|

### Ví dụ 06


```python
import pandas as pd
from io import StringIO, BytesIO
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    pd.DataFrame({'Ly': [2, 3]}).to_excel(w, sheet_name='HaNoi', index=False)
    pd.DataFrame({'Ly': [3, 5]}).to_excel(w, sheet_name='Hue', index=False)
so.seek(0)
print(pd.read_excel(so, sheet_name='HaNoi'))
```

**Kết quả in ra (Output):**


```text
   Ly
0   2
1   3
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|sheet_name=0|Trang tính đầu|
|sheet_name=None|Từ điển tên sheet và DataFrame|

**Đọc kết quả.** Hai lần gọi to_excel đầu tạo sổ mẫu cho bài đọc. Lệnh seek(0) đưa con trỏ về đầu tệp. Sheet HaNoi chứa hai dòng 2 và 3, còn Hue chứa 3 và 5. Nếu chỉ đổi tên sheet mà kết quả vẫn như cũ, hãy kiểm tra lại biến truyền vào read_excel.

### Ví dụ mở rộng 06 · Khảo sát sổ trước khi chọn bảng

```python
import pandas as pd
from io import StringIO, BytesIO

so = BytesIO()
with pd.ExcelWriter(so, engine="openpyxl") as w:
    pd.DataFrame({"Ten": ["An", "Lan"]}).to_excel(
        w, sheet_name="Nhan_Vien", index=False)
    pd.DataFrame({"Tien": [40000, 25000]}).to_excel(
        w, sheet_name="Lich_Su_Ban_Hang", index=False)
so.seek(0)
with pd.ExcelFile(so, engine="openpyxl") as xls:
    print("Các tab:", xls.sheet_names)
    print("Cột của tab đầu:", xls.parse(0).columns.tolist())
    ban = xls.parse("Lich_Su_Ban_Hang")
print("Doanh thu:", ban["Tien"].sum())
```

**Kết quả in ra (Output):**

```text
Các tab: ['Nhan_Vien', 'Lich_Su_Ban_Hang']
Cột của tab đầu: ['Ten']
Doanh thu: 65000
```

Trang đầu chỉ có cột Ten. Danh sách sheet giúp tìm đúng Lich_Su_Ban_Hang để cộng 40.000 và 25.000 thành 65.000 đồng. Nếu đọc trang đầu rồi truy cập Tien thì sẽ gặp KeyError.

> ⚠️ **Lưu ý khi áp dụng** · Đổi thứ tự hai lệnh to_excel và chạy lại. Cột của trang đầu thay đổi, nhưng tổng thu từ trang được chọn theo tên vẫn giữ nguyên.

> 📌 **Thực hành 06** · In tổng số ly ở sheet Hue. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    pd.DataFrame({'Ly': [2, 3]}).to_excel(w, sheet_name='HaNoi', index=False)
    pd.DataFrame({'Ly': [3, 5]}).to_excel(w, sheet_name='Hue', index=False)
so.seek(0)
print(pd.read_excel(so, sheet_name=...)['Ly'].sum())
```

> 💡 **Xem lời giải mẫu Thực hành 06:**


```python
import pandas as pd
from io import StringIO, BytesIO
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    pd.DataFrame({'Ly': [2, 3]}).to_excel(w, sheet_name='HaNoi', index=False)
    pd.DataFrame({'Ly': [3, 5]}).to_excel(w, sheet_name='Hue', index=False)
so.seek(0)
print(pd.read_excel(so, sheet_name='Hue')['Ly'].sum())
```

### Kiểm tra mục 06

sheet_name=None trả về gì?

- [ ] **A.** Từ điển
- [ ] **B.** Một DataFrame gộp sẵn
- [ ] **C.** Danh sách tên cột

## MỤC 07/10 · Ghi báo cáo nhiều sheet (PDF tr. 12)

Gửi cả chi tiết và tổng số ly trong một tệp.

> 💡 Để lưu trên máy, dùng with pd.ExcelWriter('baocao.xlsx', engine='openpyxl') as w: rồi viết các lệnh ghi thụt vào trong khối. Mở một ExcelWriter cho cả báo cáo. Gọi to_excel với tên riêng cho từng bảng trong cùng khối with. Khi thoát khối, trình ghi hoàn tất cấu trúc tệp XLSX.

- **ChiTiet** → **TongHop** → Kiểm tra hai tab

> 💼 **NeuTech Coffee** · Mở lại cùng đường dẫn ở chế độ ghi mới cho bảng thứ hai có thể ghi đè bảng đầu. Hãy kiểm tra danh sách tab sau khi đóng trình ghi.

### Kiểm tra báo cáo ở hai cấp độ

ChiTiet phục vụ tra từng giao dịch, còn TongHop trả lời có bao nhiêu đơn và thu được bao nhiêu tiền. Trước khi tính tổng, cần xác định bảng chi tiết có một dòng cho mỗi đơn hay một dòng cho mỗi món. Ví dụ dưới đây giả định mỗi đơn có đúng một dòng và số tiền tính bằng đồng.

ExcelWriter quản lý toàn bộ sổ. Mỗi lệnh to_excel nhận cùng đối tượng ghi và một tên trang riêng. Các lệnh bên trong with được thụt vào cùng mức. Khi khối kết thúc, trình ghi đóng sổ. Đọc lại ở ngoài khối giúp kiểm tra chính tệp mà người nhận sẽ mở.

Kiểm tra cấu trúc và kiểm tra số liệu bổ sung cho nhau. Tên trang đúng vẫn có thể đi kèm tổng sai. Ngược lại, tổng tiền trùng nhau vẫn có thể che giấu một đơn bị bỏ sót và một đơn khác trùng giá trị bị ghi hai lần. Báo cáo quan trọng nên đối chiếu thêm danh sách mã với nguồn.

|Cấp kiểm tra|Điều kiện mong đợi|Nếu sai|
|---|---|---|
|Cấu trúc|Đủ hai sheet và đúng cột|Kiểm tra tên và đối tượng writer|
|Số dòng|Số đơn chi tiết khớp tổng hợp|Kiểm tra điều kiện lọc và mã trùng|
|Giá trị|Chênh lệch tổng tiền bằng 0|Kiểm tra đơn vị, giảm giá và phạm vi ngày|

### Ví dụ 07


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    df.to_excel(w, sheet_name='ChiTiet', index=False)
    tong = pd.DataFrame({'Ly': [df['Ly'].sum()]})
    tong.to_excel(w, sheet_name='TongHop', index=False)
so.seek(0)
print(list(pd.read_excel(so, sheet_name=None)))
```

**Kết quả in ra (Output):**


```text
['ChiTiet', 'TongHop']
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|ChiTiet|Mỗi hàng là một đơn|
|TongHop|Một hàng tổng số ly|

**Đọc kết quả.** Danh sách ['ChiTiet', 'TongHop'] xác nhận hai tab cùng tồn tại. Để kiểm tra cả nội dung, đọc riêng TongHop bằng pd.read_excel(so, sheet_name='TongHop'). Ô Ly đầu tiên phải bằng 5, đúng bằng 2 + 3 ở ChiTiet.

### Ví dụ mở rộng 07 · Tự kiểm tra sổ sau khi ghi

```python
import pandas as pd
from io import StringIO, BytesIO

don = pd.DataFrame({"Ma": ["A1", "A2"], "Tien": [40000, 25000]})
so = BytesIO()
tong = pd.DataFrame({"So_Don": [len(don)], "Thu": [don["Tien"].sum()]})
with pd.ExcelWriter(so, engine="openpyxl") as w:
    don.to_excel(w, sheet_name="ChiTiet", index=False)
    tong.to_excel(w, sheet_name="TongHop", index=False)
so.seek(0)
tabs = pd.read_excel(so, sheet_name=None)
ct, th = tabs["ChiTiet"], tabs["TongHop"]
print("Đủ cột:", ct.columns.tolist() == ["Ma", "Tien"])
print("Đủ đơn:", len(ct) == th.loc[0, "So_Don"])
print("Chênh lệch:", ct["Tien"].sum() - th.loc[0, "Thu"])
```

**Kết quả in ra (Output):**

```text
Đủ cột: True
Đủ đơn: True
Chênh lệch: 0
```

Hai phép so sánh đầu trả về True và chênh lệch bằng 0 đồng. Thử cộng thêm 1000 vào giá trị Thu lúc tạo bảng tong. Cấu trúc và số đơn vẫn đúng nhưng chênh lệch trở thành âm 1.000 đồng.

> ⚠️ **Lưu ý khi áp dụng** · Giữ cố định chiều lấy chi tiết trừ tổng hợp. Chênh lệch âm cho biết tổng hợp đang lớn hơn chi tiết. Quy ước này giúp hai người kiểm tra diễn giải kết quả giống nhau.

> 📌 **Thực hành 07** · Đặt tên sheet tổng là BaoCao. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    df.to_excel(w, sheet_name='ChiTiet', index=False)
    tong = pd.DataFrame({'Ly': [df['Ly'].sum()]})
    tong.to_excel(w, sheet_name=..., index=False)
so.seek(0)
print(list(pd.read_excel(so, sheet_name=None)))
```

> 💡 **Xem lời giải mẫu Thực hành 07:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    df.to_excel(w, sheet_name='ChiTiet', index=False)
    tong = pd.DataFrame({'Ly': [df['Ly'].sum()]})
    tong.to_excel(w, sheet_name='BaoCao', index=False)
so.seek(0)
print(list(pd.read_excel(so, sheet_name=None)))
```

### Kiểm tra mục 07

Khi nào nên đọc lại tệp vừa tạo?

- [ ] **A.** Ngay khi khởi tạo writer
- [ ] **B.** Trước lần gọi to_excel cuối
- [ ] **C.** Sau khi thoát with

## MỤC 08/10 · Bỏ dòng thừa và kiểm kê ô thiếu (PDF tr. 13–15)

Tệp có ghi chú trước tiêu đề và thiếu số ly của một đơn.

> 💡 skiprows=n bỏ n dòng đầu trước khi xác định tiêu đề. Dòng trống hoàn toàn thường bị bỏ qua khi đọc CSV. Hàng có mã và ô Ly rỗng vẫn cần kiểm tra.

- **isna()** → **isna().sum()** → Xác minh đơn

> 💼 **NeuTech Coffee** · Bỏ quá một dòng có thể biến đơn đầu thành tiêu đề. Hãy kiểm tra df.columns trước khi báo số ô thiếu.

### Định vị tiêu đề trước khi đo dữ liệu thiếu

Báo cáo xuất từ phần mềm kế toán thường có tên công ty, kỳ báo cáo và dòng đơn vị tính. Nếu bốn dòng đầu đều là mô tả, dùng skiprows=4. Nếu dòng thứ hai mới là tiêu đề và sau đó có dòng giải nghĩa, dùng skiprows=[0, 2]. Danh sách dùng vị trí bắt đầu từ 0 trên tệp nguồn. Sau khi bỏ các dòng này, Pandas mới lấy tiêu đề từ phần còn lại.

Pandas có thể hiển thị giá trị thiếu dưới dạng NaN, NA hoặc NaT tùy kiểu cột. NaN thường xuất hiện trong cột số, NaT biểu thị thời gian bị thiếu. isnull() và isna() đều tạo bảng đúng, sai cho từng ô. Cộng theo cột để đếm, lấy trung bình để tìm tỷ lệ thiếu vì True được tính là 1 và False là 0.

Ký hiệu riêng của phần mềm như dấu hỏi có thể được đọc thành văn bản. Dùng na_values để quy định ý nghĩa theo từng cột. Chỉ đánh dấu khi đã hiểu quy ước của bên xuất. Một ký hiệu trong cột ghi chú có thể là nội dung hợp lệ.

|Dữ liệu trong Ly|Diễn giải|Xử lý|
|---|---|---|
|Ô trống|Chưa nhập|Đánh dấu thiếu theo mặc định|
|Dấu hỏi|Máy chưa đồng bộ|Khai báo na_values cho Ly|
|Số 0|Đã xác nhận không bán ly nào|Giữ là số và tìm hiểu lý do|

### Ví dụ 08


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ca sáng\nHà Nội\nMa,Ly\nA1,2\nA2,'), skiprows=2)
print(df.isna().sum().to_dict())
```

**Kết quả in ra (Output):**


```text
{'Ma': 0, 'Ly': 1}
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|isna()|Đánh dấu từng ô thiếu|
|isna().sum()|Đếm theo cột|

**Đọc kết quả.** Kết quả cho thấy Ma không thiếu ô nào, còn Ly thiếu một ô. Cột Ma đầy đủ cho phép truy ngược về đơn cần hỏi lại nhân viên. Dùng mặt nạ isna() của Ly để chọn mã tương ứng.

### Ví dụ mở rộng 08 · Bỏ hai dòng rời nhau và tìm giao dịch cần xác minh

```python
import pandas as pd
from io import StringIO, BytesIO

raw = "Quán NEU\nMa,Ly\nMã đơn,Số ly\nA1,2\nA2,\nA3,0\nA4,?"
df = pd.read_csv(StringIO(raw), skiprows=[0, 2], na_values={"Ly": ["?"]})
print("Ô thiếu:", df.isnull().sum().to_dict())
print("Tỷ lệ thiếu (%):", 100 * df["Ly"].isna().mean())
print("Cần xác minh:", df.loc[df["Ly"].isna(), "Ma"].tolist())
print("Đã ghi số 0:", df.loc[df["Ly"] == 0, "Ma"].tolist())
```

**Kết quả in ra (Output):**

```text
Ô thiếu: {'Ma': 0, 'Ly': 2}
Tỷ lệ thiếu (%): 50.0
Cần xác minh: ['A2', 'A4']
Đã ghi số 0: ['A3']
```

Sau khi bỏ dòng 0 và 2, bốn đơn còn nguyên. A2 trống và A4 chứa dấu hỏi nên tỷ lệ thiếu là 2/4, tức 50%. A3 có số 0 nên không nằm trong danh sách cần bổ sung. Nếu bỏ qua dấu hỏi, tỷ lệ thiếu chỉ còn 25% và cột Ly có thể bị hiểu là văn bản.

> ⚠️ **Lưu ý khi áp dụng** · Khi báo tỷ lệ thiếu, luôn nêu mẫu số. Hai ô trống trong bốn đơn nghiêm trọng hơn hai ô trống trong bốn nghìn đơn.

> 📌 **Thực hành 08** · In danh sách mã đơn thiếu Ly. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ca sáng\nHà Nội\nMa,Ly\nA1,2\nA2,'), skiprows=2)
print(df.loc[df[...].isna(), 'Ma'].tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 08:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ca sáng\nHà Nội\nMa,Ly\nA1,2\nA2,'), skiprows=2)
print(df.loc[df['Ly'].isna(), 'Ma'].tolist())
```

### Kiểm tra mục 08

Có hai dòng ghi chú rồi đến dòng Ma,Ly. Cần bỏ mấy dòng?

- [ ] **A.** 3
- [ ] **B.** 2
- [ ] **C.** 1

## MỤC 09/10 · Chọn dropna hay fillna (PDF tr. 16)

Thiếu số ly và không có ưu đãi có cùng ý nghĩa không?

> 💡 dropna(subset=[...]) loại hàng thiếu trường bắt buộc. fillna thay giá trị thiếu bằng giá trị quy ước. Gán lại kết quả để giữ thay đổi và lưu bảng gốc cho việc đối soát.

- **Ly trống** → **Giam trống** → Đối soát

> 💼 **NeuTech Coffee** · Điền 0 vào số ly chưa biết sẽ kéo thấp trung bình. Xóa mọi dòng có ô trống lại làm mất đơn hợp lệ chưa ghi mức giảm.

### Một ô trống ảnh hưởng thế nào đến chỉ tiêu?

Trước khi xóa hoặc điền, xác định câu hỏi cần trả lời. Một đơn thiếu mã khách vẫn có thể dùng để cộng doanh thu nếu số tiền hợp lệ, nhưng không đủ thông tin để tính số khách quay lại. Vì vậy nên tạo bảng riêng cho từng mục tiêu và lưu lại các dòng bị loại.

dropna() mặc định bỏ hàng có ít nhất một ô thiếu. dropna(subset=[...]) chỉ xét các cột được chọn. fillna thay thế theo quy ước. Có thể điền nhãn Chưa phân công để phân nhóm công việc, còn điền mức lương trung bình tạo ra một con số ước tính. Đánh dấu các dòng được điền để người nhận phân biệt chúng với dữ liệu gốc.

Khi tính trung bình, Pandas thường bỏ qua ô thiếu. Điền 0 làm tăng số quan sát mà không tăng tổng. Điền trung bình của nhóm đã biết giữ nguyên trung bình của nhóm đó nhưng làm giảm mức phân tán. Nếu người chưa báo lương chủ yếu thuộc một nhóm chức vụ, trung bình chung còn có thể lệch đáng kể.

|Mục đích|Quy tắc|Phần cần lưu lại|
|---|---|---|
|Đối chiếu danh tính|Tách dòng thiếu định danh|Danh sách cần tra mã nhân viên|
|Thống kê phân công|Điền nhãn nếu đúng quy ước|Số người chưa có vai trò|
|Dự toán chi phí|So sánh số đã biết và ước tính|Giả định cùng số dòng đã điền|

### Ví dụ 09


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly,Giam\nA1,2,\nA2,,5\nA3,4,3'))
sach = df.dropna(subset=['Ly']).copy()
sach['Giam'] = sach['Giam'].fillna(0)
print(sach)
```

**Kết quả in ra (Output):**


```text
   Ma   Ly  Giam
0  A1  2.0   0.0
2  A3  4.0   3.0
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|Ly trống|Tách ra để xác minh|
|Giam trống|Điền 0 nếu quán xác nhận không giảm|

**Đọc kết quả.** Sau khi loại A2 vì thiếu Ly, bảng còn A1 và A3. A1 nhận mức giảm 0, còn A3 vẫn giữ mức giảm 3. Các nhãn hàng 0 và 2 giúp đối chiếu với vị trí ban đầu.

### Ví dụ mở rộng 09 · Vì sao hai cách xử lý cho hai quỹ lương?

```python
import pandas as pd
from io import StringIO, BytesIO

raw = "Ten,VaiTro,Luong\nAn,Thu ngân,6\nBình,,10\nChi,Pha chế,\n,Quản lý,20"
df = pd.read_csv(StringIO(raw))
nv = df.dropna(subset=["Ten"]).copy()
nv["VaiTro"] = nv["VaiTro"].fillna("Chưa phân công")
luong = nv["Luong"]
print("Số nhân viên nếu bỏ mọi hàng thiếu:", len(df.dropna()))
print("Số nhân viên có tên:", len(nv))
print("Trung bình đã biết:", luong.mean())
print("Nếu điền 0:", round(luong.fillna(0).mean(), 2))
print("Tổng đã biết:", luong.sum())
print("Tổng ước tính:", luong.fillna(luong.mean()).sum())
```

**Kết quả in ra (Output):**

```text
Số nhân viên nếu bỏ mọi hàng thiếu: 1
Số nhân viên có tên: 3
Trung bình đã biết: 8.0
Nếu điền 0: 5.33
Tổng đã biết: 16.0
Tổng ước tính: 24.0
```

Bài toán giả định hồ sơ thiếu tên phải được xác minh riêng. Trong ba hồ sơ còn lại, mức lương đã biết là 6 và 10 triệu đồng. Trung bình bằng 8 triệu. Điền 0 cho người thứ ba kéo trung bình xuống 5,33 triệu. Điền 8 làm tổng ước tính tăng từ 16 lên 24 triệu. Hồ sơ 20 triệu chưa xác minh vẫn phải được theo dõi riêng.

> ⚠️ **Lưu ý khi áp dụng** · Không dùng con số ước tính để chuyển lương. Nếu có mã nhân viên đáng tin cậy, hãy tra theo mã thay cho việc dựa vào họ tên vốn có thể trùng.

> 📌 **Thực hành 09** · In mã các đơn hợp lệ sau xử lý. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly,Giam\nA1,2,\nA2,,5\nA3,4,3'))
sach = df.dropna(subset=['Ly']).copy()
sach['Giam'] = sach['Giam'].fillna(0)
print(sach[...].tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 09:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly,Giam\nA1,2,\nA2,,5\nA3,4,3'))
sach = df.dropna(subset=['Ly']).copy()
sach['Giam'] = sach['Giam'].fillna(0)
print(sach['Ma'].tolist())
```

### Kiểm tra mục 09

Quán quy ước Giam trống là không giảm. Cách nào giữ đơn đúng quy ước?

- [ ] **A.** dropna() toàn bảng
- [ ] **B.** fillna(0) trên Giam
- [ ] **C.** Điền trung bình Giam

## MỤC 10/10 · Chuẩn hóa ngày và đối soát (PDF tr. 17–19)

Đơn cuối tháng thuộc kỳ báo cáo nào?

> 💡 Truyền parse_dates với danh sách tên cột khi đọc. Ngày dạng năm-tháng-ngày giúp giảm nhầm lẫn. Kiểm tra kiểu trước khi dùng dt.month vì ngày sai có thể khiến cột vẫn là văn bản.

- **Đầu vào** → **Đầu ra** → Chốt kỳ

> 💼 **NeuTech Coffee** · Trước khi gửi báo cáo, so sánh tổng theo kỳ với sổ bán hàng. CSV chỉ lưu văn bản nên lần đọc tiếp theo vẫn cần khai báo cột ngày.

### Ngày hợp lệ, ngày sai và ngày ngoài kỳ

Chuỗi 03/05/2026 có thể là ngày 3 tháng 5 hoặc ngày 5 tháng 3. Không thể xác định ý nghĩa chỉ từ chuỗi này. Hãy hỏi bên xuất đang dùng ngày/tháng/năm hay tháng/ngày/năm. Với mẫu ngày/tháng/năm, %d chỉ ngày, %m chỉ tháng và %Y chỉ năm bốn chữ số.

Khi nguồn nhất quán, có thể dùng parse_dates ngay trong read_csv hoặc pd.read_excel('ban.xlsx', sheet_name='GiaoDich', parse_dates=['Ngay']). Với dữ liệu có ngày sai, giữ cột gốc và chuyển sang một biến riêng bằng pd.to_datetime. Tham số errors='coerce' biến giá trị không đọc được thành NaT. Cần lập danh sách các dòng này trước khi lọc theo tháng.

Để chốt tháng 5/2026, kiểm tra cả năm và tháng. Lọc riêng tháng 5 sẽ lấy thêm tháng 5 của các năm khác. Dấu & kết hợp điều kiện đồng thời, dấu | biểu thị ít nhất một điều kiện đúng và dấu ~ đảo mặt nạ. Bao từng phép so sánh trong ngoặc để Pandas xử lý đúng thứ tự.

|Nhóm|Tiêu chí|Quyết định|
|---|---|---|
|Cần xác minh|Ngày không hợp lệ hoặc thiếu tiền|Giữ mã và dữ liệu gốc|
|Ngoài kỳ|Đủ thông tin nhưng khác tháng hoặc năm|Chuyển sang kỳ tương ứng|
|Trong kỳ|Ngày đúng kỳ và có tiền|Đưa vào báo cáo đã xác nhận|

### Ví dụ 10


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ngay,Ly\n2026-05-31,2\n2026-06-01,3'), parse_dates=['Ngay'])
print(pd.api.types.is_datetime64_any_dtype(df['Ngay']))
print(df.loc[df['Ngay'].dt.month == 5,'Ly'].sum())
```

**Kết quả in ra (Output):**


```text
True
2
```

|Điểm cần nhớ|Ý nghĩa|
|---|---|
|Đầu vào|Ngày ISO và số ly|
|Đầu ra|Tổng số ly trong tháng 5|

**Đọc kết quả.** Giá trị True xác nhận cột Ngay đã có kiểu thời gian. Ngày 31/05 đóng góp 2 ly, còn 3 ly của ngày 01/06 thuộc kỳ sau. Nếu tệp trải qua nhiều năm, cần xét thêm dt.year để tránh cộng chung các tháng cùng số.

### Ví dụ mở rộng 10 · Tình huống tổng hợp · Chốt doanh thu tháng 5/2026

```python
import pandas as pd
from io import StringIO, BytesIO

raw = ("Ca sáng\nMa;Ngay;Tien\nA1;03/05/2026;40000\n"
       "A2;31/05/2026;25000\nA3;31/02/2026;90000\n"
       "A4;03/05/2025;70000\nA5;04/05/2026;")
df = pd.read_csv(StringIO(raw), sep=";", skiprows=1)
ngay = pd.to_datetime(df["Ngay"], format="%d/%m/%Y", errors="coerce")
loi = ngay.isna() | df["Tien"].isna()
trong_ky = (ngay.dt.year == 2026) & (ngay.dt.month == 5)
hop_le = df.loc[~loi & trong_ky].copy()
hop_le["Ngay"] = ngay.loc[hop_le.index]
print("Cần xác minh:", df.loc[loi, "Ma"].tolist())
print("Ngoài kỳ:", df.loc[~loi & ~trong_ky, "Ma"].tolist())
print("Đã đối chiếu:", len(hop_le) + loi.sum() + (~loi & ~trong_ky).sum())
bao_cao = hop_le.to_csv(index=False, date_format="%Y-%m-%d")
lai = pd.read_csv(StringIO(bao_cao), parse_dates=["Ngay"])
print("Đơn trong kỳ:", lai["Ma"].tolist())
print("Doanh thu đã xác nhận:", int(lai["Tien"].sum()))
```

**Kết quả in ra (Output):**

```text
Cần xác minh: ['A3', 'A5']
Ngoài kỳ: ['A4']
Đã đối chiếu: 5
Đơn trong kỳ: ['A1', 'A2']
Doanh thu đã xác nhận: 65000
```

Có 5 đơn đầu vào. A3 ghi ngày 31/02 không tồn tại, A5 thiếu tiền, A4 thuộc tháng 5 năm trước. Còn A1 và A2 đóng góp 65.000 đồng đã xác nhận. Ba nhóm không giao nhau và tổng số hàng là 2 + 1 + 2 = 5. Con số này cho thấy không có dòng nào biến mất khi phân loại.

> ⚠️ **Lưu ý khi áp dụng** · Thử sửa ngày của A3 thành 31/05/2026. Số đơn cần xác minh giảm còn một, doanh thu tăng lên 155.000 đồng và tổng số dòng đối chiếu vẫn bằng 5. Đây là cách kiểm tra cả bước nhập, xử lý và xuất bằng một thay đổi có kết quả dự đoán được.

> 📌 **Thực hành 10** · Tính tổng số ly tháng 6. Thay dấu ... rồi chạy lại.


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ngay,Ly\n2026-05-31,2\n2026-06-01,3'), parse_dates=['Ngay'])
print(df.loc[df['Ngay'].dt.month == ...,'Ly'].sum())
```

> 💡 **Xem lời giải mẫu Thực hành 10:**


```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ngay,Ly\n2026-05-31,2\n2026-06-01,3'), parse_dates=['Ngay'])
print(df.loc[df['Ngay'].dt.month == 6,'Ly'].sum())
```

### Kiểm tra mục 10

Lấy tháng khi Ngay đã là datetime bằng cách nào?

- [ ] **A.** df['Ngay'].dt.month
- [ ] **B.** df['Ngay'].month()
- [ ] **C.** df.month

## Kiểm tra tổng kết

Hoàn thành 10 mục và đạt ít nhất 7/8 để nhận chứng nhận PNG có mã B5-[Năm]-[MãHexNgẫuNhiên].

**1. Tệp mở ra có một cột mang tên Ma;Ly. Nên thử tham số nào?**

- [ ] **A.** index_col=0
- [ ] **B.** sep=';'
- [ ] **C.** header=None

**2. CSV bắt đầu bằng A1,2. Cần giữ đơn này và gán tên mới. Chọn gì?**

- [ ] **A.** header=None, names=['Ma','Ly']
- [ ] **B.** header=0
- [ ] **C.** skiprows=1

**3. Đọc lại CSV thấy Unnamed: 0 chứa 0,1,2. Lần sau nên ghi thế nào nếu đó chỉ là số thứ tự?**

- [ ] **A.** header=False
- [ ] **B.** index=True
- [ ] **C.** index=False

**4. Sheet Hue chuyển từ vị trí hai sang một. Tham số nào vẫn chọn đúng?**

- [ ] **A.** sheet_name=1
- [ ] **B.** sheet_name='Hue'
- [ ] **C.** sheet_name=None để chỉ lấy Hue

**5. Cách nào tạo hai tab trong một sổ mới?**

- [ ] **A.** Hai tệp CSV
- [ ] **B.** Hai lần to_excel với cùng writer và hai tên sheet
- [ ] **C.** Hai lần mở mới cùng tệp ở chế độ w

**6. Có ba dòng mô tả trước tiêu đề. Cần tham số nào?**

- [ ] **A.** skiprows=3
- [ ] **B.** skiprows=4
- [ ] **C.** header=None

**7. Chỉ cần loại đơn thiếu Ma. Lệnh nào phù hợp?**

- [ ] **A.** df.dropna() trên mọi cột
- [ ] **B.** df.fillna(0)
- [ ] **C.** df.dropna(subset=['Ma'])

**8. Cần đọc Ngay dạng ISO thành thời gian. Chọn tham số nào?**

- [ ] **A.** index_col='Ngay'
- [ ] **B.** parse_dates=['Ngay']
- [ ] **C.** names=['Ngay']

## Đáp án 10 câu mở khóa

|Câu|Đáp án|Giải thích|
|---|---|---|
|1|B|Nháy kép giữ dấu phẩy bên trong giá trị.|
|2|A|Dòng tiêu đề chỉ cung cấp nhãn.|
|3|C|Pandas cấp nhãn số từ 0.|
|4|B|Chỉ Ly còn trong df.columns.|
|5|B|reset_index đưa mã về cột thông thường.|
|6|A|Mỗi khóa là tên một trang tính.|
|7|C|Thoát with hoàn tất việc ghi sổ.|
|8|B|Giữ dòng thứ ba để lấy tên cột.|
|9|B|Số 0 có ý nghĩa cụ thể ở cột Giam.|
|10|A|Thuộc tính dt cung cấp thành phần thời gian.|

## Tổng hợp lời giải thực hành

### Thực hành 01 · Nhận diện cấu trúc CSV

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Mon,Ly\nA1,"Trà, đào",2\nA2,Latte,3'))
print(df.loc[0, 'Mon'])
```


### Thực hành 02 · Đọc dòng tiêu đề

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly\nA1,2\nA2,3'))
print(df['Ly'].sum())
```


### Thực hành 03 · Tệp không có header

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('A1,2\nA2,3'), header=None, names=['Ma','Ly'])
print(df['Ma'].iloc[-1])
```


### Thực hành 04 · Dấu phân tách và chỉ mục

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma;Ly\nA1;2\nA2;3'), sep=';', index_col='Ma')
print(df.loc['A2','Ly'])
```


### Thực hành 05 · Xuất CSV và đọc lại

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
print(df.to_csv(sep=';', index=False, lineterminator='\n').strip())
```


### Thực hành 06 · Đọc Excel theo sheet

```python
import pandas as pd
from io import StringIO, BytesIO
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    pd.DataFrame({'Ly': [2, 3]}).to_excel(w, sheet_name='HaNoi', index=False)
    pd.DataFrame({'Ly': [3, 5]}).to_excel(w, sheet_name='Hue', index=False)
so.seek(0)
print(pd.read_excel(so, sheet_name='Hue')['Ly'].sum())
```


### Thực hành 07 · Ghi báo cáo nhiều sheet

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    df.to_excel(w, sheet_name='ChiTiet', index=False)
    tong = pd.DataFrame({'Ly': [df['Ly'].sum()]})
    tong.to_excel(w, sheet_name='BaoCao', index=False)
so.seek(0)
print(list(pd.read_excel(so, sheet_name=None)))
```


### Thực hành 08 · Bỏ dòng thừa và kiểm kê ô thiếu

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ca sáng\nHà Nội\nMa,Ly\nA1,2\nA2,'), skiprows=2)
print(df.loc[df['Ly'].isna(), 'Ma'].tolist())
```


### Thực hành 09 · Chọn dropna hay fillna

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ma,Ly,Giam\nA1,2,\nA2,,5\nA3,4,3'))
sach = df.dropna(subset=['Ly']).copy()
sach['Giam'] = sach['Giam'].fillna(0)
print(sach['Ma'].tolist())
```


### Thực hành 10 · Chuẩn hóa ngày và đối soát

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.read_csv(StringIO('Ngay,Ly\n2026-05-31,2\n2026-06-01,3'), parse_dates=['Ngay'])
print(df.loc[df['Ngay'].dt.month == 6,'Ly'].sum())
```

## Đáp án tổng kết

|Câu|Đáp án|Giải thích|
|---|---|---|
|1|B|Dấu chấm phẩy chia hai trường.|
|2|A|Đơn đầu là dữ liệu.|
|3|C|Không xuất chỉ mục tự sinh.|
|4|B|Tên sheet không đổi.|
|5|B|Một writer quản lý cả sổ.|
|6|A|Giữ lại tiêu đề ở dòng thứ tư.|
|7|C|subset giới hạn cột xét.|
|8|B|parse_dates yêu cầu phân tích ngày.|
