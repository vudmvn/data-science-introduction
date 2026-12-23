# Bài 6 · Bài tập tự làm (10 bài · 100 điểm)

[Bài tập tương tác](bai-6-bai-tap-tu-lam.html) · [Bài giảng](bai-6-bai-giang-tuong-tac.html)

Mỗi bài 10 điểm. Dùng dữ liệu được cung cấp; không ghi cố định kết quả.

## Bài 01 · Quy đổi sentinel (10 điểm)

Quy đổi chuỗi rỗng và -999 thành NA rồi đếm ô thiếu.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series([5,'',None,-999])
```

## Bài 02 · Đếm toàn bảng (10 điểm)

Đếm tổng ô thiếu trong DataFrame.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})
```

## Bài 03 · Giữ dòng đủ thông tin (10 điểm)

Bảng có ba cột. Đếm số dòng có ít nhất hai ô có dữ liệu.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'A':[1,2,None],'B':[3,None,None],'C':[4,5,6]})
```

## Bài 04 · Điền trung vị (10 điểm)

Điền ô thiếu trong cột số bằng trung vị, trả danh sách sau điền.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series([20,30,None])
```

## Bài 05 · Điền nhóm phổ biến (10 điểm)

Điền tên khu vực thiếu bằng mode rồi trả danh sách.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series(['Bắc','Nam','Bắc',None])
```

## Bài 06 · Điền theo phía trước (10 điểm)

Dùng giá trị có mặt gần nhất phía trước rồi trả danh sách.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series([10,None,30])
```

## Bài 07 · Đếm bản ghi trùng (10 điểm)

Đếm bản ghi trùng theo Khach và Mon, bỏ qua mã tự sinh.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'Khach':['Minh','Lan','Minh'],'Mon':['Trà','Sữa','Trà']})
```

## Bài 08 · Giữ bản ghi cuối (10 điểm)

Loại trùng theo Khach sau khi bỏ khoảng trắng và thống nhất hoa thường; giữ bản cuối, trả mã còn lại.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'Ma':['A','B','C'],'Khach':['Minh','Lan',' minh ']})
```

## Bài 09 · Tính Min–Max (10 điểm)

Fit MinMaxScaler trên dãy điểm, trả giá trị tại vị trí idx làm tròn hai chữ số.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
values=[30,50,70,90,100]; idx=1
```

## Bài 10 · Tính Z-score (10 điểm)

Fit StandardScaler trên dãy điểm, trả z-score tại idx làm tròn hai chữ số.

Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.

**Dữ liệu mẫu:**

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
values=[30,50,70,90,100]; idx=0
```

