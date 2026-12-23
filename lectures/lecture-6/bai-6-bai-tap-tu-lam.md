# Bài 6 · Bài tập làm sạch và chuẩn bị dữ liệu

[Chấm tự động](bai-6-bai-tap-tu-lam.html) · 10 bài × 10 điểm · Giữ nguyên phần dữ liệu mẫu và dòng đánh dấu kết thúc. Mỗi tiêu chí cần đạt cả ba bộ kiểm thử. Biến kq chiếm 6 điểm, kết quả in chiếm 4 điểm.

## Bài 01 · Quy đổi sentinel · Điền chỗ trống (...)

Trong Series s, chuỗi rỗng và -999 là mã thiếu. Quy đổi cả hai thành giá trị thiếu rồi đếm tổng số ô thiếu. Số 0 vẫn là dữ liệu hợp lệ. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
s = pd.Series([5, "", None, -999])
# === KẾT THÚC DỮ LIỆU MẪU ===

sach = s.replace({"": ..., -999: ...})
kq = int(sach.isna().sum())
print(kq)
```

**Kết quả mẫu**

```text
3
```

## Bài 02 · Đếm toàn bảng · Điền chỗ trống (...)

Đếm tổng số ô thiếu trong toàn bộ DataFrame df. Nếu một dòng thiếu hai ô, cả hai đều được tính. Trả kết quả dạng số nguyên. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
df = pd.DataFrame({"Ma": ["A", "B"], "Gia": [20, None], "Khu": [None, None]})
# === KẾT THÚC DỮ LIỆU MẪU ===

thieu = ...
kq = int(thieu.sum().sum())
print(kq)
```

**Kết quả mẫu**

```text
3
```

## Bài 03 · Giữ dòng đủ thông tin · Điền chỗ trống (...)

Bảng df có ba cột. Giữ các dòng có ít nhất hai ô có dữ liệu, rồi đếm số dòng được giữ. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
df = pd.DataFrame({"A": [1, 2, None], "B": [3, None, None], "C": [4, 5, 6]})
# === KẾT THÚC DỮ LIỆU MẪU ===

du = df.dropna(thresh=...)
kq = len(du)
print(kq)
```

**Kết quả mẫu**

```text
2
```

## Bài 04 · Điền trung vị · Điền chỗ trống (...)

Tính trung vị từ các giá trị đã có trong Series s. Dùng trung vị điền các ô thiếu rồi trả danh sách theo thứ tự ban đầu. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
s = pd.Series([20, 30, None])
# === KẾT THÚC DỮ LIỆU MẪU ===

trung_vi = ...
kq = s.fillna(trung_vi).tolist()
print(kq)
```

**Kết quả mẫu**

```text
[20.0, 30.0, 25.0]
```

## Bài 05 · Điền nhóm phổ biến · Điền chỗ trống (...)

Điền tên khu vực thiếu trong Series s bằng giá trị xuất hiện nhiều nhất. Nếu có nhiều mode, lấy phần tử đầu trong kết quả s.mode(). Trả danh sách theo thứ tự ban đầu. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
s = pd.Series(["Bắc", "Nam", "Bắc", None])
# === KẾT THÚC DỮ LIỆU MẪU ===

pho_bien = s.mode().iloc[...]
kq = s.fillna(pho_bien).tolist()
print(kq)
```

**Kết quả mẫu**

```text
['Bắc', 'Nam', 'Bắc', 'Bắc']
```

## Bài 06 · Điền theo phía trước · Tự viết mã

Series s chứa dữ liệu đã xếp theo thời gian. Điền ô thiếu bằng giá trị có mặt gần nhất phía trước. Trả danh sách gồm số nguyên và None cho các ô vẫn còn thiếu. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
s = pd.Series([10, None, 30])
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
[10, 10, 30]
```

## Bài 07 · Đếm bản ghi trùng · Tự viết mã

Trong bảng df, xét trùng theo cặp Khach và Mon. Giữ lần xuất hiện đầu tiên của mỗi cặp khi đếm, rồi trả số dòng dư dưới dạng số nguyên. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
df = pd.DataFrame({"Khach": ["Minh", "Lan", "Minh"], "Mon": ["Trà", "Sữa", "Trà"]})
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
1
```

## Bài 08 · Giữ bản ghi cuối · Tự viết mã

Tạo khóa từ Khach bằng cách bỏ khoảng trắng ở hai đầu và thống nhất chữ hoa, chữ thường. Với mỗi khóa, giữ lần xuất hiện cuối trong thứ tự hiện có của df. Trả danh sách giá trị cột Ma của những dòng được giữ. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
df = pd.DataFrame({"Ma": ["A", "B", "C"], "Khach": ["Minh", "Lan", " minh "]})
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
['B', 'C']
```

## Bài 09 · Tính Min–Max · Tự viết mã

Dùng MinMaxScaler để đưa dãy values về thang [0, 1]. Lấy giá trị tại vị trí idx, đếm từ 0, rồi làm tròn đến hai chữ số thập phân. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
values = [30, 50, 70, 90, 100]
idx = 1
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
0.29
```

## Bài 10 · Tính Z-score · Tự viết mã

Dùng StandardScaler để tính z-score cho dãy values. Lấy kết quả tại vị trí idx, đếm từ 0, rồi làm tròn đến hai chữ số thập phân. Lưu kết quả vào biến kq và in bằng print(kq). Dùng dữ liệu đã cho, không nhập cố định kết quả.

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
values = [30, 50, 70, 90, 100]
idx = 0
# === KẾT THÚC DỮ LIỆU MẪU ===

# Viết mã xử lý và in kq ở đây
```

**Kết quả mẫu**

```text
-1.48
```
