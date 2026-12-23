# Bài 6 · Bài tập và lời giải

[Đề tự luyện](bai-6-bai-tap-tu-lam.md)

## Bài 01 · Quy đổi sentinel

Quy đổi chuỗi rỗng và -999 thành NA rồi đếm ô thiếu.

**Gợi ý:** Dùng replace trước isna().

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series([5,'',None,-999])
kq=int(s.replace({'':pd.NA,-999:pd.NA}).isna().sum())
print(kq)
```

**Đầu ra mẫu:** `3`

## Bài 02 · Đếm toàn bảng

Đếm tổng ô thiếu trong DataFrame.

**Gợi ý:** Cộng số thiếu theo cột rồi cộng lần nữa.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})
kq=int(df.isna().sum().sum())
print(kq)
```

**Đầu ra mẫu:** `3`

## Bài 03 · Giữ dòng đủ thông tin

Bảng có ba cột. Đếm số dòng có ít nhất hai ô có dữ liệu.

**Gợi ý:** thresh là số ô có dữ liệu tối thiểu.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'A':[1,2,None],'B':[3,None,None],'C':[4,5,6]})
kq=len(df.dropna(thresh=2))
print(kq)
```

**Đầu ra mẫu:** `2`

## Bài 04 · Điền trung vị

Điền ô thiếu trong cột số bằng trung vị, trả danh sách sau điền.

**Gợi ý:** median bền trước ngoại lệ hơn mean.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series([20,30,None])
kq=s.fillna(s.median()).tolist()
print(kq)
```

**Đầu ra mẫu:** `[20.0, 30.0, 25.0]`

## Bài 05 · Điền nhóm phổ biến

Điền tên khu vực thiếu bằng mode rồi trả danh sách.

**Gợi ý:** mode().iloc[0] lấy giá trị phổ biến đầu tiên.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series(['Bắc','Nam','Bắc',None])
kq=s.fillna(s.mode().iloc[0]).tolist()
print(kq)
```

**Đầu ra mẫu:** `['Bắc', 'Nam', 'Bắc', 'Bắc']`

## Bài 06 · Điền theo phía trước

Dùng giá trị có mặt gần nhất phía trước rồi trả danh sách.

**Gợi ý:** Giá trị đầu còn thiếu nếu không có phần tử trước.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
s=pd.Series([10,None,30])
kq=[None if pd.isna(x) else int(x) for x in s.ffill().tolist()]
print(kq)
```

**Đầu ra mẫu:** `[10, 10, 30]`

## Bài 07 · Đếm bản ghi trùng

Đếm bản ghi trùng theo Khach và Mon, bỏ qua mã tự sinh.

**Gợi ý:** duplicated mặc định giữ bản đầu.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'Khach':['Minh','Lan','Minh'],'Mon':['Trà','Sữa','Trà']})
kq=int(df.duplicated(subset=['Khach','Mon']).sum())
print(kq)
```

**Đầu ra mẫu:** `1`

## Bài 08 · Giữ bản ghi cuối

Loại trùng theo Khach sau khi bỏ khoảng trắng và thống nhất hoa thường; giữ bản cuối, trả mã còn lại.

**Gợi ý:** Chuẩn hóa chuỗi trước khi xét trùng.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df=pd.DataFrame({'Ma':['A','B','C'],'Khach':['Minh','Lan',' minh ']})
df['Key']=df['Khach'].str.strip().str.casefold()
kq=df.drop_duplicates(subset=['Key'],keep='last')['Ma'].tolist()
print(kq)
```

**Đầu ra mẫu:** `['B', 'C']`

## Bài 09 · Tính Min–Max

Fit MinMaxScaler trên dãy điểm, trả giá trị tại vị trí idx làm tròn hai chữ số.

**Gợi ý:** Min và max được học từ dãy đã cho.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
values=[30,50,70,90,100]; idx=1
z=MinMaxScaler().fit_transform(pd.DataFrame({'v':values}))[:,0]
kq=round(float(z[idx]),2)
print(kq)
```

**Đầu ra mẫu:** `0.29`

## Bài 10 · Tính Z-score

Fit StandardScaler trên dãy điểm, trả z-score tại idx làm tròn hai chữ số.

**Gợi ý:** StandardScaler dùng std với ddof=0.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
values=[30,50,70,90,100]; idx=0
z=StandardScaler().fit_transform(pd.DataFrame({'v':values}))[:,0]
kq=round(float(z[idx]),2)
print(kq)
```

**Đầu ra mẫu:** `-1.48`

