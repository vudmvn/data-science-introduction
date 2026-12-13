# Bài 5 · Bài tập CSV và Excel · Đáp án

[Chấm tự động](bai-5-bai-tap-tu-lam.html) · 10 bài × 10 điểm · Giữ nguyên phần dữ liệu mẫu. Mỗi tiêu chí cần đạt cả ba bộ kiểm thử. Biến kq chiếm 6 điểm, kết quả in chiếm 4 điểm.

StringIO mô phỏng tệp văn bản, BytesIO giữ nội dung XLSX trong bộ nhớ. Mỗi ví dụ chạy độc lập. Lần chạy đầu cần Internet để tải Pyodide và Pandas. Ví dụ Excel sẽ tải thêm openpyxl.

## Bài 01 · Đếm đơn trong ca · Điền chỗ trống (...)

Mỗi hàng sau tiêu đề là một đơn. Đếm số đơn trong chuỗi CSV nguon, kể cả khi tên món chứa dấu phẩy. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
nguon = 'Ma,Mon\nA,"Trà, đào"\nB,Cà phê'
# === KẾT THÚC DỮ LIỆU MẪU ===

df = pd.read_csv(StringIO(...))
kq = ...(df)
print(kq)
```

**Kết quả mẫu**

```text
2
```

> 💡 Bọc văn bản bằng StringIO trước khi đọc.

**Lời giải sau dòng đánh dấu**

```python
df = pd.read_csv(StringIO(nguon))
kq = len(df)
print(kq)
```


## Bài 02 · Tổng số ly bán ra · Điền chỗ trống (...)

Tệp có tiêu đề Ma,Ly. Tính tổng số ly của cả ca. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
nguon = 'Ma,Ly\nA1,2\nA2,3'
# === KẾT THÚC DỮ LIỆU MẪU ===

df = pd.read_csv(StringIO(nguon))
kq = int(df[...].sum())
print(kq)
```

**Kết quả mẫu**

```text
5
```

> 💡 Lấy tổng cột Ly, tránh đếm số dòng.

**Lời giải sau dòng đánh dấu**

```python
df = pd.read_csv(StringIO(nguon))
kq = int(df['Ly'].sum())
print(kq)
```


## Bài 03 · Khôi phục đơn đầu · Điền chỗ trống (...)

Tệp không có tiêu đề gồm mã đơn và số ly. Trả về mã đơn đầu tiên dưới dạng chuỗi. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
nguon = 'A1,2\nA2,3'
# === KẾT THÚC DỮ LIỆU MẪU ===

df = pd.read_csv(StringIO(nguon), header=..., names=['Ma','Ly'])
kq = df['Ma'].iloc[...]
print(kq)
```

**Kết quả mẫu**

```text
A1
```

> 💡 Chỉ rõ header và đặt tên hai trường theo thứ tự.

**Lời giải sau dòng đánh dấu**

```python
df = pd.read_csv(StringIO(nguon), header=None, names=['Ma','Ly'])
kq = df['Ma'].iloc[0]
print(kq)
```


## Bài 04 · Tra cứu hóa đơn · Điền chỗ trống (...)

Chuỗi nguon dùng dấu chấm phẩy. Dùng Ma làm chỉ mục và trả số ly của đơn có mã ma. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
nguon = 'Ma;Ly\nA;2\nB;3'
ma = 'B'
# === KẾT THÚC DỮ LIỆU MẪU ===

df = pd.read_csv(StringIO(nguon), sep=..., index_col=...)
kq = int(df.loc[..., 'Ly'])
print(kq)
```

**Kết quả mẫu**

```text
3
```

> 💡 Dùng loc với nhãn hàng và tên cột.

**Lời giải sau dòng đánh dấu**

```python
df = pd.read_csv(StringIO(nguon), sep=';', index_col='Ma')
kq = int(df.loc[ma, 'Ly'])
print(kq)
```


## Bài 05 · Xuất bản giao kế toán · Điền chỗ trống (...)

Xuất df thành chuỗi CSV có tiêu đề, phân tách bằng dấu chấm phẩy, không ghi chỉ mục. Dùng xuống dòng LF và bỏ ký tự xuống dòng cuối. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
# === KẾT THÚC DỮ LIỆU MẪU ===

kq = df.to_csv(sep=..., index=..., lineterminator='\n').rstrip()
print(kq)
```

**Kết quả mẫu**

```text
Ma;Ly
A1;2
A2;3
```

> 💡 to_csv không truyền đường dẫn trả về chuỗi. Dùng rstrip để bỏ xuống dòng cuối.

**Lời giải sau dòng đánh dấu**

```python
kq = df.to_csv(sep=';', index=False, lineterminator='\n').rstrip()
print(kq)
```


## Bài 06 · Doanh số theo chi nhánh · Tự viết mã

Sổ XLSX so chứa các sheet HaNoi và Hue. Tính tổng cột Ly của sheet có tên trong biến cn. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    pd.DataFrame({'Ly': [1]}).to_excel(w, sheet_name='HaNoi', index=False)
    pd.DataFrame({'Ly': [2, 3]}).to_excel(w, sheet_name='Hue', index=False)
so.seek(0)
cn = 'Hue'
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
5
```

> 💡 Truyền biến cn vào sheet_name.

**Lời giải sau dòng đánh dấu**

```python
bang = pd.read_excel(so, sheet_name=cn)
kq = int(bang['Ly'].sum())
print(kq)
```


## Bài 07 · Lập sổ đối soát · Tự viết mã

Tạo BytesIO tên so. Ghi df vào ChiTiet và bảng một cột Ly, một hàng tổng số ly vào TongHop, theo đúng thứ tự, không ghi chỉ mục. Đọc lại tổng từ TongHop làm số nguyên kq. Hệ thống kiểm tra cả hai sheet. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
df = pd.DataFrame({'Ma': ['A1','A2'], 'Ly': [2,3]})
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
5
```

> 💡 Dùng chung ExcelWriter với engine openpyxl, đóng writer rồi đưa con trỏ về đầu.

**Lời giải sau dòng đánh dấu**

```python
so = BytesIO()
with pd.ExcelWriter(so, engine='openpyxl') as w:
    df.to_excel(w, sheet_name='ChiTiet', index=False)
    tong = pd.DataFrame({'Ly': [df['Ly'].sum()]})
    tong.to_excel(w, sheet_name='TongHop', index=False)
so.seek(0)
kq = int(pd.read_excel(so, sheet_name='TongHop').loc[0, 'Ly'])
print(kq)
```


## Bài 08 · Đếm đơn chưa rõ số ly · Tự viết mã

Bỏ n dòng mô tả ở đầu nguon, đọc tiêu đề rồi đếm ô thiếu trong Ly. Số 0 là dữ liệu hợp lệ. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
nguon = 'Quán\nCa 1\nMa,Ly\nA,\nB,0'
n = 2
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
1
```

> 💡 Kết hợp skiprows, isna và sum.

**Lời giải sau dòng đánh dấu**

```python
df = pd.read_csv(StringIO(nguon), skiprows=n)
kq = int(df['Ly'].isna().sum())
print(kq)
```


## Bài 09 · Tính tiền sau giảm · Tự viết mã

Loại đơn thiếu Tien. Giam trống nghĩa là không giảm. Tính tổng Tien trừ Giam trên các đơn hợp lệ, trả số nguyên theo nghìn đồng. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
nguon = 'Tien,Giam\n40,\n,5\n20,3'
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
57
```

> 💡 Dùng subset cho Tien rồi chỉ điền 0 vào Giam.

**Lời giải sau dòng đánh dấu**

```python
df = pd.read_csv(StringIO(nguon)).dropna(subset=['Tien'])
kq = int((df['Tien'] - df['Giam'].fillna(0)).sum())
print(kq)
```


## Bài 10 · Chốt số ly theo tháng · Tự viết mã

Các đơn cùng năm. Đọc Ngay thành datetime, cộng số ly thuộc tháng thang và trả về số nguyên. Không có đơn thì trả 0. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from io import StringIO, BytesIO
nguon = 'Ngay,Ly\n2026-05-31,3\n2026-06-01,2\n2026-06-03,4'
thang = 6
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
6
```

> 💡 Dùng parse_dates rồi lọc theo dt.month.

**Lời giải sau dòng đánh dấu**

```python
df = pd.read_csv(StringIO(nguon), parse_dates=['Ngay'])
kq = int(df.loc[df['Ngay'].dt.month == thang, 'Ly'].sum())
print(kq)
```
