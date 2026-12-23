# Bài 6 · Làm sạch và chuẩn bị dữ liệu

[Bài giảng tương tác](bai-6-bai-giang-tuong-tac.html) · [Slide PDF](<Bài 6_Làm sạch và chuẩn bị dữ liệu.pdf>) · [Quiz](bai-6-quiz-tu-cham.md) · [Bài tập](bai-6-bai-tap-tu-lam.md)

NeuTech Coffee gộp dữ liệu đơn hàng từ nhiều cửa hàng. Trước khi báo cáo doanh thu hoặc huấn luyện mô hình, hãy kiểm tra ô thiếu, bản ghi lặp và thang đo các cột số.

| Mục | PDF tr. | Mã Python |
|---|---|---|
|01. Nhận diện dữ liệu thiếu|1–5|2 ví dụ + 1 thực hành|
|02. Kiểm kê ô thiếu|6–8|2 ví dụ + 1 thực hành|
|03. Loại bỏ có kiểm soát|9–11|2 ví dụ + 1 thực hành|
|04. Điền bằng thống kê|12–14|2 ví dụ + 1 thực hành|
|05. Điền theo thứ tự thời gian|15|2 ví dụ + 1 thực hành|
|06. Phát hiện trùng lặp|16–20|2 ví dụ + 1 thực hành|
|07. Loại trùng và giữ bản ghi|21|2 ví dụ + 1 thực hành|
|08. Min–Max Scaling|22–26|2 ví dụ + 1 thực hành|
|09. Z-score Standardization|27–29|2 ví dụ + 1 thực hành|
|10. Quy trình chuẩn bị dữ liệu|30–34|2 ví dụ + 1 thực hành|

## MỤC 01/10 · Nhận diện dữ liệu thiếu (PDF tr. 1–5)

Giá trị nào phải quy đổi trước khi isna() nhận là thiếu?

> 💡 Dữ liệu thiếu là giá trị không được ghi lại hoặc không tồn tại. Slide nêu NaN, NULL, None, chuỗi rỗng và mã sentinel như -999. Trong Pandas, None và NaN thường được isna() nhận diện; chuỗi rỗng và -999 cần quy tắc riêng.

Nguồn thiếu có thể là biểu mẫu bỏ trống, lỗi thu thập, ghép bảng không khớp, cột mới không có dữ liệu lịch sử hoặc giá trị không áp dụng.

Nếu bỏ dòng thiếu theo một quy luật, tập còn lại có thể thiên lệch. Điền sai cũng có thể làm méo phân phối và quan hệ giữa các biến.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 1–5)

```python
import pandas as pd
s = pd.Series([12, None, float('nan'), '', -999])
print(s.isna().tolist())
print(int(s.isna().sum()))
```

**Kết quả in ra (Output):**

```text
[False, True, True, False, False]
2
```

### Ví dụ 02 (PDF tr. 1–5)

```python
import pandas as pd
s = pd.Series([12, '', -999, None]).replace({'': pd.NA, -999: pd.NA})
print(int(s.isna().sum()))
```

**Kết quả in ra (Output):**

```text
3
```

> ⚠️ Không tự động coi 0 là thiếu: doanh thu 0 có thể hợp lệ.

### Thực hành 01

```python
import pandas as pd
s = pd.Series([5, '', None, -999])
s = s.replace({'': pd.NA, -999: pd.NA})
print(int(s.isna().sum()))
```

> 💡 **Xem lời giải mẫu Thực hành 01:**

```python
import pandas as pd
s = pd.Series([5, '', None, -999])
s = s.replace({'': pd.NA, -999: pd.NA})
print(int(s.isna().sum()))
```

### Kiểm tra mục 01

Giá trị nào phải quy đổi trước khi isna() nhận là thiếu?

- [ ] **A.** None
- [ ] **B.** NaN
- [ ] **C.** -999 theo quy ước

## MỤC 02/10 · Kiểm kê ô thiếu (PDF tr. 6–8)

df.isna().sum() mặc định trả gì?

> 💡 isna() hoặc isnull() trả bảng Boolean cùng kích thước; notna() đánh dấu giá trị có mặt. Tổng theo cột cho biết số ô thiếu của từng trường.

Có thể chọn một số cột để kiểm tra, dùng info() xem số giá trị không thiếu, hoặc cộng hai lần để lấy tổng ô thiếu toàn bảng.

Số ô thiếu và số dòng bị ảnh hưởng khác nhau: một dòng có thể thiếu nhiều ô. Nên lưu cả hai chỉ số để đối soát.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 6–8)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khu':['Bắc',None,'Nam']})
print(df.isna().sum().to_dict())
print(int(df.isna().sum().sum()))
```

**Kết quả in ra (Output):**

```text
{'Ma': 0, 'Gia': 1, 'Khu': 1}
2
```

### Ví dụ 02 (PDF tr. 6–8)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khu':['Bắc',None,'Nam']})
print(int(df[['Gia','Khu']].isna().any(axis=1).sum()))
```

**Kết quả in ra (Output):**

```text
1
```

> ⚠️ Đếm ô thiếu theo cột trước khi điền hay xóa.

### Thực hành 02

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})
print(int(df.isna().sum().sum()))
```

> 💡 **Xem lời giải mẫu Thực hành 02:**

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})
print(int(df.isna().sum().sum()))
```

### Kiểm tra mục 02

df.isna().sum() mặc định trả gì?

- [ ] **A.** Số ô thiếu từng cột
- [ ] **B.** Số dòng thiếu
- [ ] **C.** Trung bình mỗi cột

## MỤC 03/10 · Loại bỏ có kiểm soát (PDF tr. 9–11)

Bảng 4 cột; muốn giữ dòng có ít nhất 3 giá trị, dùng gì?

> 💡 dropna() mặc định xóa hàng có ít nhất một ô thiếu. how="all" chỉ xóa hàng thiếu toàn bộ; axis=1 đổi sang xóa cột.

subset giới hạn cột dùng để quyết định. thresh đặt số ô có dữ liệu tối thiểu để giữ dòng; bảng 4 cột muốn loại dòng thiếu từ 2 ô trở lên dùng thresh=3.

Mốc thiếu dưới 5% trên slide là gợi ý, không thay thế việc xem nhóm bị xóa có đại diện cho dữ liệu gốc hay không.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 9–11)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khu':['Bắc','Nam',None]})
print(df.dropna(subset=['Ma','Gia'])['Ma'].tolist())
print(df.dropna(thresh=3)['Ma'].tolist())
```

**Kết quả in ra (Output):**

```text
['A', 'C']
['A']
```

### Ví dụ 02 (PDF tr. 9–11)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B',None],'Gia':[20,None,None],'Khu':['Bắc','Nam',None]})
print(len(df.dropna()))
print(len(df.dropna(how='all')))
print(len(df.dropna(thresh=2)))
```

**Kết quả in ra (Output):**

```text
1
2
2
```

> ⚠️ So sánh số hàng và phân phối khách trước và sau khi xóa.

### Thực hành 03

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30]})
print(df.dropna(subset=['Ma'])['Ma'].tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 03:**

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30]})
print(df.dropna(subset=['Ma'])['Ma'].tolist())
```

### Kiểm tra mục 03

Bảng 4 cột; muốn giữ dòng có ít nhất 3 giá trị, dùng gì?

- [ ] **A.** thresh=2
- [ ] **B.** thresh=3
- [ ] **C.** how="all"

## MỤC 04/10 · Điền bằng thống kê (PDF tr. 12–14)

Dãy 20, 22, 100 có ngoại lệ lớn. Nên điền bằng gì?

> 💡 fillna(value) điền hằng số; mean hợp với cột số tương đối cân đối, median bền hơn trước ngoại lệ, mode cho giá trị phổ biến nhất hoặc cột phân loại.

Giá trị điền phải tính từ dữ liệu phù hợp. Với mô hình học máy, chỉ tính trên tập huấn luyện rồi áp dụng cho tập kiểm tra.

Điền 0 chỉ đúng khi 0 có nghĩa nghiệp vụ rõ ràng, chẳng hạn mức giảm giá trống được quy ước là không giảm.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 12–14)

```python
import pandas as pd
s = pd.Series([20,22,100,None])
print(round(s.mean(),2))
print(s.median())
print(s.fillna(s.median()).tolist())
```

**Kết quả in ra (Output):**

```text
47.33
22.0
[20.0, 22.0, 100.0, 22.0]
```

### Ví dụ 02 (PDF tr. 12–14)

```python
import pandas as pd
s = pd.Series(['Bắc','Nam','Bắc',None])
print(s.mode().iloc[0])
print(s.fillna(s.mode().iloc[0]).tolist())
```

**Kết quả in ra (Output):**

```text
Bắc
['Bắc', 'Nam', 'Bắc', 'Bắc']
```

> ⚠️ mode() có thể có nhiều giá trị cùng tần suất; cần quy tắc khi hòa.

### Thực hành 04

```python
import pandas as pd
s = pd.Series([20,30,None])
print(s.fillna(s.median()).tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 04:**

```python
import pandas as pd
s = pd.Series([20,30,None])
print(s.fillna(s.median()).tolist())
```

### Kiểm tra mục 04

Dãy 20, 22, 100 có ngoại lệ lớn. Nên điền bằng gì?

- [ ] **A.** Mean
- [ ] **B.** Median
- [ ] **C.** Tổng

## MỤC 05/10 · Điền theo thứ tự thời gian (PDF tr. 15)

ffill() lấy giá trị ở đâu?

> 💡 ffill() dùng giá trị gần nhất phía trước, bfill() dùng giá trị gần nhất phía sau. Cả hai phụ thuộc thứ tự dòng.

Với doanh thu theo thời gian, cần sắp xếp theo thời điểm và nhóm cửa hàng. Không để giá trị cửa hàng này lan sang cửa hàng khác.

Nếu ô thiếu ở đầu dãy, ffill không có nguồn; nếu ở cuối dãy, bfill cũng vậy. Các ô còn thiếu cần phương án riêng.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 15)

```python
import pandas as pd
s = pd.Series([10,None,None,40])
print(s.ffill().tolist())
print(s.bfill().tolist())
```

**Kết quả in ra (Output):**

```text
[10.0, 10.0, 10.0, 40.0]
[10.0, 40.0, 40.0, 40.0]
```

### Ví dụ 02 (PDF tr. 15)

```python
import pandas as pd
df = pd.DataFrame({'CuaHang':['A','A','B','B'],'Gia':[10,None,None,50]})
print(df.groupby('CuaHang')['Gia'].ffill().tolist())
```

**Kết quả in ra (Output):**

```text
[10.0, 10.0, nan, 50.0]
```

> ⚠️ bfill có thể đưa thông tin tương lai về quá khứ.

### Thực hành 05

```python
import pandas as pd
s = pd.Series([10,None,30])
print(s.ffill().tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 05:**

```python
import pandas as pd
s = pd.Series([10,None,30])
print(s.ffill().tolist())
```

### Kiểm tra mục 05

ffill() lấy giá trị ở đâu?

- [ ] **A.** Dòng trước gần nhất
- [ ] **B.** Dòng sau gần nhất
- [ ] **C.** Trung vị toàn cột

## MỤC 06/10 · Phát hiện trùng lặp (PDF tr. 16–20)

duplicated() mặc định đánh dấu lần nào?

> 💡 Trùng chính xác là bản ghi giống nhau ở các trường xét. Trùng gần đúng có thể khác hoa thường, khoảng trắng, viết tắt hoặc lỗi chính tả.

duplicated() mặc định đánh dấu lần xuất hiện thứ hai trở đi. subset chọn các cột xác định một bản ghi, nhất là khi mã đơn tự sinh khác nhau.

Trùng có thể làm lệch thống kê, tăng chi phí và gây rò rỉ nếu cùng bản ghi xuất hiện ở cả tập huấn luyện và kiểm tra.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 16–20)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A1','A2','A3'],'Khach':['Minh','Lan','Minh'],'Mon':['Trà','Cà phê','Trà']})
print(df.duplicated(subset=['Khach','Mon']).tolist())
print(int(df.duplicated(subset=['Khach','Mon']).sum()))
```

**Kết quả in ra (Output):**

```text
[False, False, True]
1
```

### Ví dụ 02 (PDF tr. 16–20)

```python
import pandas as pd
df = pd.DataFrame({'Khach':['Minh','minh ','Lan'],'Mon':['Trà','Trà','Sữa']})
df['Key'] = df['Khach'].str.strip().str.casefold()
print(df.duplicated(subset=['Key','Mon']).tolist())
```

**Kết quả in ra (Output):**

```text
[False, True, False]
```

> ⚠️ Cùng khách mua cùng món hai lần vẫn có thể là hai đơn thật.

### Thực hành 06

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B'],'Mon':['Trà','Trà']})
print(df.duplicated(subset=['Mon']).tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 06:**

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B'],'Mon':['Trà','Trà']})
print(df.duplicated(subset=['Mon']).tolist())
```

### Kiểm tra mục 06

duplicated() mặc định đánh dấu lần nào?

- [ ] **A.** Mọi lần
- [ ] **B.** Lần thứ hai trở đi
- [ ] **C.** Chỉ lần đầu

## MỤC 07/10 · Loại trùng và giữ bản ghi (PDF tr. 21)

keep=False trong drop_duplicates() làm gì?

> 💡 drop_duplicates() giữ bản ghi đầu theo mặc định. keep="last" giữ bản ghi cuối; keep=False loại mọi bản ghi trong nhóm trùng.

Thứ tự quyết định bản ghi được giữ. Nếu muốn giữ bản cập nhật mới nhất, sắp xếp theo thời điểm cập nhật trước khi loại.

Kiểm tra số dòng trước sau và lưu mã bản ghi bị loại. Có thể giữ mã đơn để truy vết dù so trùng bằng các cột nghiệp vụ.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 21)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})
print(df.drop_duplicates(subset=['Mon'])['Ma'].tolist())
print(df.drop_duplicates(subset=['Mon'],keep='last')['Ma'].tolist())
```

**Kết quả in ra (Output):**

```text
['A', 'B']
['B', 'C']
```

### Ví dụ 02 (PDF tr. 21)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})
print(df.drop_duplicates(subset=['Mon'],keep=False)['Ma'].tolist())
print(len(df)-len(df.drop_duplicates(subset=['Mon'])))
```

**Kết quả in ra (Output):**

```text
['B']
1
```

> ⚠️ Không bỏ trùng trên cột món đơn lẻ trong dữ liệu thật.

### Thực hành 07

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})
print(df.drop_duplicates(subset=['Mon'],keep='last')['Ma'].tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 07:**

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})
print(df.drop_duplicates(subset=['Mon'],keep='last')['Ma'].tolist())
```

### Kiểm tra mục 07

keep=False trong drop_duplicates() làm gì?

- [ ] **A.** Giữ đầu
- [ ] **B.** Giữ cuối
- [ ] **C.** Bỏ cả nhóm trùng

## MỤC 08/10 · Min–Max Scaling (PDF tr. 22–26)

Min–Max của 50 khi min=30, max=100 gần bằng bao nhiêu?

> 💡 Min–Max đưa x về (x − min)/(max − min). Slide tính tay với D=[30,50,70,90,100]: 50 thành 20/70 ≈ 0,29.

Phép biến đổi tuyến tính giữ thứ tự. Giá trị mới ngoài khoảng huấn luyện có thể nằm ngoài [0,1]; cột hằng cần xử lý mẫu số bằng 0.

MinMaxScaler lưu min và max khi fit. Chỉ fit trên tập huấn luyện rồi transform dữ liệu mới bằng cùng tham số.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 22–26)

```python
import pandas as pd
s = pd.Series([30,50,70,90,100])
z = (s-s.min())/(s.max()-s.min())
print(z.round(2).tolist())
```

**Kết quả in ra (Output):**

```text
[0.0, 0.29, 0.57, 0.86, 1.0]
```

### Ví dụ 02 (PDF tr. 22–26)

```python
from sklearn.preprocessing import MinMaxScaler
import pandas as pd
df = pd.DataFrame({'Diem':[30,50,70,90,100]})
print(MinMaxScaler().fit_transform(df[['Diem']])[:,0].round(2).tolist())
```

**Kết quả in ra (Output):**

```text
[0.0, 0.29, 0.57, 0.86, 1.0]
```

> ⚠️ Giá trị mới ngoài khoảng fit có thể vượt [0,1].

### Thực hành 08

```python
import pandas as pd
s = pd.Series([30,50,70,90,100])
print(round(((s-s.min())/(s.max()-s.min())).iloc[1],2))
```

> 💡 **Xem lời giải mẫu Thực hành 08:**

```python
import pandas as pd
s = pd.Series([30,50,70,90,100])
print(round(((s-s.min())/(s.max()-s.min())).iloc[1],2))
```

### Kiểm tra mục 08

Min–Max của 50 khi min=30, max=100 gần bằng bao nhiêu?

- [ ] **A.** 0,29
- [ ] **B.** 0,50
- [ ] **C.** 1,00

## MỤC 09/10 · Z-score Standardization (PDF tr. 27–29)

Z-score bằng 0 nghĩa là gì?

> 💡 Z-score dùng (x − mean)/std. Trên tập dùng để fit, kết quả có mean 0 và độ lệch chuẩn tổng thể 1, không bị giới hạn [0,1].

Với D=[30,50,70,90,100], mean=68 và std tổng thể xấp xỉ 25,61; điểm 30 thành khoảng −1,48. StandardScaler dùng ddof=0.

Z-score không biến phân phối thành phân phối chuẩn; nó chỉ tịnh tiến và co giãn thang đo. Ngoại lệ vẫn ảnh hưởng mean và std.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 27–29)

```python
import numpy as np
a = np.array([30,50,70,90,100])
print(round(float(a.mean()),2))
print(round(float(a.std(ddof=0)),2))
print(np.round((a-a.mean())/a.std(ddof=0),2).tolist())
```

**Kết quả in ra (Output):**

```text
68.0
25.61
[-1.48, -0.7, 0.08, 0.86, 1.25]
```

### Ví dụ 02 (PDF tr. 27–29)

```python
from sklearn.preprocessing import StandardScaler
import pandas as pd
z = StandardScaler().fit_transform(pd.DataFrame({'Diem':[30,50,70,90,100]}))[:,0]
print(z.round(2).tolist())
print(round(float(z.std(ddof=0)),2))
```

**Kết quả in ra (Output):**

```text
[-1.48, -0.7, 0.08, 0.86, 1.25]
1.0
```

> ⚠️ Kiểm tra std=1 bằng ddof=0 để khớp StandardScaler.

### Thực hành 09

```python
import numpy as np
a = np.array([30,50,70,90,100])
print(round(float((a[0]-a.mean())/a.std(ddof=0)),2))
```

> 💡 **Xem lời giải mẫu Thực hành 09:**

```python
import numpy as np
a = np.array([30,50,70,90,100])
print(round(float((a[0]-a.mean())/a.std(ddof=0)),2))
```

### Kiểm tra mục 09

Z-score bằng 0 nghĩa là gì?

- [ ] **A.** Giá trị bằng mean
- [ ] **B.** Giá trị nhỏ nhất
- [ ] **C.** Giá trị thiếu

## MỤC 10/10 · Quy trình chuẩn bị dữ liệu (PDF tr. 30–34)

Tham số fit scaler nên lấy từ đâu?

> 💡 Ba bài thực hành cuối slide yêu cầu xử lý thiếu bằng thresh/median/mode; chuẩn hóa tên khách rồi bỏ trùng; thêm bốn cột Min–Max/Z-score cho điểm và giờ học.

Quy trình tái lập: kiểm kê, xác định khóa nghiệp vụ, xử lý thiếu, chuẩn hóa chuỗi, bỏ trùng có lưu dấu vết, rồi fit scaler trên tập huấn luyện.

Đối soát sau mỗi bước: số dòng thay đổi bao nhiêu, còn ô thiếu không, nhóm nào bị ảnh hưởng và min/max/mean/std có đúng kỳ vọng.

1. Quan sát dữ liệu gốc.
2. Chọn quy tắc có lý do nghiệp vụ.
3. Đối soát tác động sau xử lý.

### Ví dụ 01 (PDF tr. 30–34)

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khach':['Minh','minh','Lan']})
df['Gia'] = df['Gia'].fillna(df['Gia'].median())
df['Key'] = df['Khach'].str.strip().str.casefold()
print(int(df.isna().sum().sum()))
print(df.drop_duplicates(subset=['Key','Gia'])['Ma'].tolist())
```

**Kết quả in ra (Output):**

```text
0
['A', 'B', 'C']
```

### Ví dụ 02 (PDF tr. 30–34)

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler,StandardScaler
df = pd.DataFrame({'DiemThi':[30,50,70,90,100],'SoGioHoc':[2,4,6,8,10]})
a = MinMaxScaler().fit_transform(df)
z = StandardScaler().fit_transform(df)
print(a[0].round(2).tolist())
print(z.mean(axis=0).round(2).tolist())
print(z.std(axis=0,ddof=0).round(2).tolist())
```

**Kết quả in ra (Output):**

```text
[0.0, 0.0]
[0.0, 0.0]
[1.0, 1.0]
```

> ⚠️ Lưu quy tắc và số bản ghi bị ảnh hưởng ở mỗi bước.

### Thực hành 10

```python
import pandas as pd
df = pd.DataFrame({'Gia':[20,None,30]})
df['Gia'] = df['Gia'].fillna(df['Gia'].median())
print(int(df.isna().sum().sum()))
```

> 💡 **Xem lời giải mẫu Thực hành 10:**

```python
import pandas as pd
df = pd.DataFrame({'Gia':[20,None,30]})
df['Gia'] = df['Gia'].fillna(df['Gia'].median())
print(int(df.isna().sum().sum()))
```

### Kiểm tra mục 10

Tham số fit scaler nên lấy từ đâu?

- [ ] **A.** Cả tập test
- [ ] **B.** Chỉ tập huấn luyện
- [ ] **C.** Riêng tập test

## Kiểm tra tổng kết · 8 câu (đạt từ 7/8)

### Câu 1. -999 được quy ước là thiếu. Trước khi đếm isna() cần gì?

- [ ] **A.** Thay -999 bằng NA
- [ ] **B.** Sắp xếp
- [ ] **C.** Nhân -1

### Câu 2. df.isna().sum().sum() cho biết gì?

- [ ] **A.** Số cột
- [ ] **B.** Tổng ô thiếu
- [ ] **C.** Số dòng đủ

### Câu 3. Bảng 4 cột, giữ dòng có ít nhất 3 ô có dữ liệu?

- [ ] **A.** dropna(thresh=3)
- [ ] **B.** dropna(how="all")
- [ ] **C.** fillna(3)

### Câu 4. Cột giá có ngoại lệ rất lớn. Thống kê nào bền hơn để điền?

- [ ] **A.** Mean
- [ ] **B.** Median
- [ ] **C.** Max

### Câu 5. Nhận diện "Minh" và " minh " là cùng tên?

- [ ] **A.** strip và casefold
- [ ] **B.** Chỉ sort
- [ ] **C.** Đổi mã

### Câu 6. drop_duplicates(keep=False) xử lý nhóm trùng ra sao?

- [ ] **A.** Giữ đầu
- [ ] **B.** Giữ cuối
- [ ] **C.** Loại cả nhóm

### Câu 7. Min–Max của max trên tập fit là?

- [ ] **A.** 0
- [ ] **B.** 1
- [ ] **C.** Không xác định

### Câu 8. StandardScaler dùng std với quy ước nào?

- [ ] **A.** ddof=0
- [ ] **B.** ddof=1
- [ ] **C.** Không dùng std

## Chứng nhận

Hoàn thành 10 mục và đạt ít nhất 7/8 câu tổng kết để cấp PNG. Mã chứng nhận: `B6-[Năm]-[MãHexNgẫuNhiên]`.

## Đáp án checkpoint

| Mục | Đáp án | Giải thích |
|---|---|---|
|01|C|Sentinel chỉ là một số cho tới khi được định nghĩa là thiếu.|
|02|A|True được cộng như 1 theo từng cột.|
|03|B|thresh là số giá trị không thiếu tối thiểu.|
|04|B|Median ít bị kéo bởi 100.|
|05|A|Forward fill truyền quan sát phía trước.|
|06|B|keep="first" là mặc định.|
|07|C|Mọi dòng có bản sao đều bị loại.|
|08|A|20/70 ≈ 0,29.|
|09|A|x−mean bằng 0.|
|10|B|Tập test chỉ được transform.|

## Lời giải thực hành

### Thực hành 01

```python
import pandas as pd
s = pd.Series([5, '', None, -999])
s = s.replace({'': pd.NA, -999: pd.NA})
print(int(s.isna().sum()))
```

### Thực hành 02

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})
print(int(df.isna().sum().sum()))
```

### Thực hành 03

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30]})
print(df.dropna(subset=['Ma'])['Ma'].tolist())
```

### Thực hành 04

```python
import pandas as pd
s = pd.Series([20,30,None])
print(s.fillna(s.median()).tolist())
```

### Thực hành 05

```python
import pandas as pd
s = pd.Series([10,None,30])
print(s.ffill().tolist())
```

### Thực hành 06

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B'],'Mon':['Trà','Trà']})
print(df.duplicated(subset=['Mon']).tolist())
```

### Thực hành 07

```python
import pandas as pd
df = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})
print(df.drop_duplicates(subset=['Mon'],keep='last')['Ma'].tolist())
```

### Thực hành 08

```python
import pandas as pd
s = pd.Series([30,50,70,90,100])
print(round(((s-s.min())/(s.max()-s.min())).iloc[1],2))
```

### Thực hành 09

```python
import numpy as np
a = np.array([30,50,70,90,100])
print(round(float((a[0]-a.mean())/a.std(ddof=0)),2))
```

### Thực hành 10

```python
import pandas as pd
df = pd.DataFrame({'Gia':[20,None,30]})
df['Gia'] = df['Gia'].fillna(df['Gia'].median())
print(int(df.isna().sum().sum()))
```

## Đáp án tổng kết

| Câu | Đáp án |
|---|---|
|1|A|
|2|B|
|3|A|
|4|B|
|5|A|
|6|C|
|7|B|
|8|A|
