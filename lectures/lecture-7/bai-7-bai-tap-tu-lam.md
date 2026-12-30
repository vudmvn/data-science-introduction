# Bài 7 · Bài tập tự làm (10 bài · 100 điểm)

[Bài tập tương tác](bai-7-bai-tap-tu-lam.html) · [Bài giảng](bai-7-bai-giang-tuong-tac.html)

5 bài điền chỗ trống (`...`) + 5 bài tự viết mã hoàn toàn. Mỗi bài 10 điểm (3 bộ kiểm thử). Dùng dữ liệu được cung cấp; không ghi cố định kết quả.

## Bài 01 · Tạo và sắp xếp MultiIndex · Điền chỗ trống (...) (10 điểm)

Đặt MultiIndex từ ['Country', 'City'], gọi sort_index(), trả về danh sách các cặp index.

Yêu cầu: Thay các chỗ ... bằng mã hợp lệ, giữ nguyên cấu trúc. Lưu kết quả vào kq và in bằng print(kq).

**Khung mã mẫu:**

```python
import pandas as pd
df=pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})
df_sorted = df.set_index([...]).sort_index()
kq = [list(x) for x in df_sorted.index.tolist()]
print(kq)
```

## Bài 02 · Tổng hợp theo cấp Channel · Điền chỗ trống (...) (10 điểm)

Tính tổng cột Spend theo cấp chỉ số Channel bằng groupby(level='Channel') và trả về dict.

Yêu cầu: Thay các chỗ ... bằng mã hợp lệ, giữ nguyên cấu trúc. Lưu kết quả vào kq và in bằng print(kq).

**Khung mã mẫu:**

```python
import pandas as pd
df=pd.DataFrame({'Spend':[100,200,800]},index=pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')],names=['Channel','Campaign']))
kq = df.groupby(level=...)['Spend'].sum().to_dict()
print(kq)
```

## Bài 03 · Làm phẳng chỉ số · Điền chỗ trống (...) (10 điểm)

Dùng reset_index() trên bảng có MultiIndex và trả về danh sách tên cột.

Yêu cầu: Thay các chỗ ... bằng mã hợp lệ, giữ nguyên cấu trúc. Lưu kết quả vào kq và in bằng print(kq).

**Khung mã mẫu:**

```python
import pandas as pd
df=pd.DataFrame({'Spend':[100]},index=pd.MultiIndex.from_tuples([('Email','C1')],names=['Channel','Campaign']))
kq = df....().columns.tolist()
print(kq)
```

## Bài 04 · Nối bảng inner join · Điền chỗ trống (...) (10 điểm)

Nối left và right theo cột key bằng how='inner', trả về danh sách key khớp theo thứ tự.

Yêu cầu: Thay các chỗ ... bằng mã hợp lệ, giữ nguyên cấu trúc. Lưu kết quả vào kq và in bằng print(kq).

**Khung mã mẫu:**

```python
import pandas as pd
left=pd.DataFrame({'key':['K1','K2','K3'],'a':[1,2,3]}); right=pd.DataFrame({'key':['K2','K3','K4'],'b':[4,5,6]})
kq = pd.merge(left, right, on=..., how='inner')['key'].tolist()
print(kq)
```

## Bài 05 · Nối bảng khác tên khóa · Điền chỗ trống (...) (10 điểm)

Left join bảng don với bảng khach theo left_on='cust_id', right_on='id', trả về số dòng kết quả.

Yêu cầu: Thay các chỗ ... bằng mã hợp lệ, giữ nguyên cấu trúc. Lưu kết quả vào kq và in bằng print(kq).

**Khung mã mẫu:**

```python
import pandas as pd
don=pd.DataFrame({'cust_id':[1,2,3],'amt':[50,60,70]}); khach=pd.DataFrame({'id':[1,2],'ten':['An','Bình']})
m = pd.merge(don, khach, left_on=..., right_on='id', how='left')
kq = len(m)
print(kq)
```

## Bài 06 · Nối 3 bảng không mất doanh thu · Tự viết mã (10 điểm)

Nối tx với cust theo customer_id (left), rồi nối với cmp theo campaign_id (left), trả về tổng cột amount dạng int.

Yêu cầu: Lưu kết quả vào kq và in bằng print(kq). Dùng dữ liệu đã cho, không ghi cố định đáp án.

**Dữ liệu mẫu:**

```python
import pandas as pd
tx=pd.DataFrame({'customer_id':[1,2,3],'campaign_id':['C1',None,'C2'],'amount':[50,40,60]}); cust=pd.DataFrame({'customer_id':[1,2,3],'tier':['G','S','G']}); cmp=pd.DataFrame({'campaign_id':['C1','C2'],'ch':['Email','FB']})
```

## Bài 07 · Ghép dọc có đánh dấu nguồn · Tự viết mã (10 điểm)

Dùng pd.concat nối dọc df1 và df2 với keys=['N1', 'N2'], names=['Nguon'], trả về danh sách nhãn cấp Nguon.

Yêu cầu: Lưu kết quả vào kq và in bằng print(kq). Dùng dữ liệu đã cho, không ghi cố định đáp án.

**Dữ liệu mẫu:**

```python
import pandas as pd
df1=pd.DataFrame({'v':[10,20]}); df2=pd.DataFrame({'v':[30]})
```

## Bài 08 · Ghép ngang theo cột · Tự viết mã (10 điểm)

Dùng pd.concat([a, b], axis=1) rồi trả về danh sách tên cột.

Yêu cầu: Lưu kết quả vào kq và in bằng print(kq). Dùng dữ liệu đã cho, không ghi cố định đáp án.

**Dữ liệu mẫu:**

```python
import pandas as pd
a=pd.DataFrame({'DoanhThu':[100,120]},index=['T1','T2']); b=pd.DataFrame({'ChiPhi':[40,50]},index=['T1','T2'])
```

## Bài 09 · Xoay sang dạng dài với stack() · Tự viết mã (10 điểm)

Đặt Linh_vuc làm index, gọi stack(), đặt tên cấp là ['Linh_vuc', 'Nam'], trả về số phần tử của Series.

Yêu cầu: Lưu kết quả vào kq và in bằng print(kq). Dùng dữ liệu đã cho, không ghi cố định đáp án.

**Dữ liệu mẫu:**

```python
import pandas as pd
df=pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính','Lao động'],'2021':[120,80,60],'2022':[140,95,75]})
```

## Bài 10 · Tính trung bình theo năm sau stack() · Tự viết mã (10 điểm)

Từ bảng rộng df (đã có index Linh_vuc), stack(), đặt tên cấp ['Linh_vuc', 'Nam'], tính trung bình theo cấp Nam làm tròn 1 chữ số và trả về dict.

Yêu cầu: Lưu kết quả vào kq và in bằng print(kq). Dùng dữ liệu đã cho, không ghi cố định đáp án.

**Dữ liệu mẫu:**

```python
import pandas as pd
df=pd.DataFrame({'2021':[120,80,60],'2022':[140,95,75]},index=pd.Index(['Thương mại','Tài chính','Lao động'],name='Linh_vuc'))
```

