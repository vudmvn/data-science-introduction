# Bài 7 · Bài tập và lời giải

[Đề tự luyện](bai-7-bai-tap-tu-lam.md)

## Bài 01 · Tạo và sắp xếp MultiIndex

Đặt MultiIndex từ ['Country', 'City'], gọi sort_index(), trả về danh sách các cặp index.

**Gợi ý:** Dùng set_index rồi sort_index().

```python
import pandas as pd
df=pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})
kq=[list(x) for x in df.set_index(['Country','City']).sort_index().index.tolist()]
print(kq)
```

**Đầu ra mẫu:** `[['UK', 'London'], ['UK', 'Manchester'], ['Vietnam', 'Hanoi']]`

## Bài 02 · Tổng hợp theo cấp Channel

Tính tổng cột Spend theo cấp chỉ số Channel bằng groupby(level='Channel') và trả về dict.

**Gợi ý:** Truyền level="Channel" vào groupby().

```python
import pandas as pd
df=pd.DataFrame({'Spend':[100,200,800]},index=pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')],names=['Channel','Campaign']))
kq=df.groupby(level='Channel')['Spend'].sum().to_dict()
print(kq)
```

**Đầu ra mẫu:** `{'Email': 300, 'Google': 800}`

## Bài 03 · Làm phẳng chỉ số

Dùng reset_index() trên bảng có MultiIndex và trả về danh sách tên cột.

**Gợi ý:** reset_index() đưa toàn bộ cấp chỉ số thành cột.

```python
import pandas as pd
df=pd.DataFrame({'Spend':[100]},index=pd.MultiIndex.from_tuples([('Email','C1')],names=['Channel','Campaign']))
kq=df.reset_index().columns.tolist()
print(kq)
```

**Đầu ra mẫu:** `['Channel', 'Campaign', 'Spend']`

## Bài 04 · Nối bảng inner join

Nối left và right theo cột key bằng how='inner', trả về danh sách key khớp theo thứ tự.

**Gợi ý:** how="inner" chỉ giữ các key có ở cả hai bảng.

```python
import pandas as pd
left=pd.DataFrame({'key':['K1','K2','K3'],'a':[1,2,3]}); right=pd.DataFrame({'key':['K2','K3','K4'],'b':[4,5,6]})
kq=pd.merge(left,right,on='key',how='inner')['key'].tolist()
print(kq)
```

**Đầu ra mẫu:** `['K2', 'K3']`

## Bài 05 · Nối bảng khác tên khóa

Left join bảng don với bảng khach theo left_on='cust_id', right_on='id', trả về số dòng kết quả.

**Gợi ý:** left join giữ toàn bộ số dòng của bảng trái.

```python
import pandas as pd
don=pd.DataFrame({'cust_id':[1,2,3],'amt':[50,60,70]}); khach=pd.DataFrame({'id':[1,2],'ten':['An','Bình']})
kq=len(pd.merge(don,khach,left_on='cust_id',right_on='id',how='left'))
print(kq)
```

**Đầu ra mẫu:** `3`

## Bài 06 · Nối 3 bảng không mất doanh thu

Nối tx với cust theo customer_id (left), rồi nối với cmp theo campaign_id (left), trả về tổng cột amount dạng int.

**Gợi ý:** Hai bước left join giữ nguyên mọi giao dịch.

```python
import pandas as pd
tx=pd.DataFrame({'customer_id':[1,2,3],'campaign_id':['C1',None,'C2'],'amount':[50,40,60]}); cust=pd.DataFrame({'customer_id':[1,2,3],'tier':['G','S','G']}); cmp=pd.DataFrame({'campaign_id':['C1','C2'],'ch':['Email','FB']})
df1=pd.merge(tx,cust,on='customer_id',how='left')
df2=pd.merge(df1,cmp,on='campaign_id',how='left')
kq=int(df2['amount'].sum())
print(kq)
```

**Đầu ra mẫu:** `150`

## Bài 07 · Ghép dọc có đánh dấu nguồn

Dùng pd.concat nối dọc df1 và df2 với keys=['N1', 'N2'], names=['Nguon'], trả về danh sách nhãn cấp Nguon.

**Gợi ý:** get_level_values("Nguon") lấy nhãn nguồn của từng dòng.

```python
import pandas as pd
df1=pd.DataFrame({'v':[10,20]}); df2=pd.DataFrame({'v':[30]})
out=pd.concat([df1,df2],axis=0,keys=['N1','N2'],names=['Nguon'])
kq=out.index.get_level_values('Nguon').tolist()
print(kq)
```

**Đầu ra mẫu:** `['N1', 'N1', 'N2']`

## Bài 08 · Ghép ngang theo cột

Dùng pd.concat([a, b], axis=1) rồi trả về danh sách tên cột.

**Gợi ý:** axis=1 ghép hai bảng cạnh nhau theo cột.

```python
import pandas as pd
a=pd.DataFrame({'DoanhThu':[100,120]},index=['T1','T2']); b=pd.DataFrame({'ChiPhi':[40,50]},index=['T1','T2'])
kq=pd.concat([a,b],axis=1).columns.tolist()
print(kq)
```

**Đầu ra mẫu:** `['DoanhThu', 'ChiPhi']`

## Bài 09 · Xoay sang dạng dài với stack()

Đặt Linh_vuc làm index, gọi stack(), đặt tên cấp là ['Linh_vuc', 'Nam'], trả về số phần tử của Series.

**Gợi ý:** Số phần tử bằng số dòng × số cột năm.

```python
import pandas as pd
df=pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính','Lao động'],'2021':[120,80,60],'2022':[140,95,75]})
s=df.set_index('Linh_vuc').stack()
s.index=s.index.set_names(['Linh_vuc','Nam'])
kq=len(s)
print(kq)
```

**Đầu ra mẫu:** `6`

## Bài 10 · Tính trung bình theo năm sau stack()

Từ bảng rộng df (đã có index Linh_vuc), stack(), đặt tên cấp ['Linh_vuc', 'Nam'], tính trung bình theo cấp Nam làm tròn 1 chữ số và trả về dict.

**Gợi ý:** Xoay sang dạng dài giúp groupby(level="Nam").mean() rất gọn.

```python
import pandas as pd
df=pd.DataFrame({'2021':[120,80,60],'2022':[140,95,75]},index=pd.Index(['Thương mại','Tài chính','Lao động'],name='Linh_vuc'))
s=df.stack()
s.index=s.index.set_names(['Linh_vuc','Nam'])
kq=s.groupby(level='Nam').mean().round(1).to_dict()
print(kq)
```

**Đầu ra mẫu:** `{'2021': 86.7, '2022': 103.3}`

