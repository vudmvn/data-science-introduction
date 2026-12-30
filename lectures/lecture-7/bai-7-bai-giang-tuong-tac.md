# Bài 7 · Sắp xếp và biến đổi dữ liệu

[Bài giảng tương tác](bai-7-bai-giang-tuong-tac.html) · [Slide PDF](<Bài 7_SapXep_BienDoiDuLieu.pdf>) · [Quiz](bai-7-quiz-tu-cham.md) · [Bài tập](bai-7-bai-tap-tu-lam.md)

NeuTech Coffee tổng hợp dữ liệu từ nhiều cửa hàng, bảng khách hàng và chiến dịch marketing. Hãy dùng MultiIndex, merge/concat và stack/unstack để sắp xếp, ghép nối và tái cấu trúc bảng dữ liệu.

| Mục | PDF tr. | Mã Python |
|---|---|---|
|01. Chỉ số phân cấp (MultiIndex) là gì?|1–4|2 ví dụ + 1 thực hành tự chấm|
|02. Tạo và sắp xếp MultiIndex|5|2 ví dụ + 1 thực hành tự chấm|
|03. Thống kê tóm tắt theo cấp & reset_index|6|2 ví dụ + 1 thực hành tự chấm|
|04. Kết hợp bảng với pd.merge() — 4 kiểu nối|7–8|2 ví dụ + 1 thực hành tự chấm|
|05. Nối 3 bảng: Khách hàng, Giao dịch, Chiến dịch|9|2 ví dụ + 1 thực hành tự chấm|
|06. Nối dữ liệu theo trục với pd.concat()|10|2 ví dụ + 1 thực hành tự chấm|
|07. Xoay trục dữ liệu với stack() và unstack()|11–12|2 ví dụ + 1 thực hành tự chấm|
|08. Dạng Rộng (Wide) và Dạng Dài (Long) — Khi nào dùng?|13|2 ví dụ + 1 thực hành tự chấm|
|09. Thực hành tổng hợp: Báo cáo vi phạm hành chính|14|2 ví dụ + 1 thực hành tự chấm|
|10. Nâng cao & Tổng kết quy trình biến đổi dữ liệu|14–15|2 ví dụ + 1 thực hành tự chấm|

## MỤC 01/10 · Chỉ số phân cấp (MultiIndex) là gì? (PDF tr. 1–4)

Khi nào nên dùng MultiIndex trong Pandas?

> 💡 Trong Pandas, chỉ số phân cấp (MultiIndex) cho phép một trục (thường là trục hàng) có từ 2 cấp nhãn trở lên, thay vì chỉ một cột chỉ số phẳng duy nhất.

Khi dữ liệu có cấu trúc lồng nhau tự nhiên — chẳng hạn Quốc gia → Thành phố, Kênh → Chiến dịch, hoặc Khu vực → Cửa hàng — MultiIndex giúp biểu diễn mối quan hệ cha–con trực tiếp trên chỉ số của DataFrame hoặc Series.

Bốn thao tác nền tảng làm việc với MultiIndex gồm: set_index() để tạo chỉ số phân cấp, sort_index() để sắp xếp theo cấp, groupby(level=...) để tổng hợp theo cấp, và reset_index() để đưa chỉ số về lại thành cột thường.

| Thao tác | Cú pháp mẫu | Công dụng chính |
| --- | --- | --- |
| Tạo MultiIndex | df.set_index(['Country', 'City']) | Chuyển các cột phân cấp thành chỉ số nhiều tầng |
| Sắp xếp theo cấp | df_multi.sort_index() | Sắp xếp tăng dần từ cấp ngoài vào cấp trong |
| Tổng hợp theo cấp | df_multi.groupby(level='Country').sum() | Tính thống kê theo một cấp chỉ số cụ thể |
| Làm phẳng chỉ số | df_multi.reset_index() | Đưa các cấp chỉ số trở lại thành cột bình thường |

1. **Cấu trúc phân cấp: Cột phẳng → MultiIndex → Truy xuất & Tổng hợp:** Chuyển cột cha–con thành MultiIndex bằng set_index(), dùng loc/xs để lọc nhanh theo nhóm, rồi reset_index() khi cần xuất bảng.

> 💼 **NeuTech Coffee:** NeuTech Coffee quản lý doanh thu theo Khu vực (Bắc, Trung, Nam) và Mã cửa hàng (HN01, SG01...). Dùng MultiIndex giúp xem ngay tổng doanh thu từng khu vực mà vẫn giữ chi tiết từng cửa hàng.

### Ví dụ 01 (PDF tr. 1–4)

```python
import pandas as pd
df = pd.DataFrame({'Country':['UK','UK','USA','Vietnam'],'City':['London','Manchester','Los Angeles','Hanoi'],'Sales':[1300,1100,1800,1000]})
df_multi = df.set_index(['Country','City'])
print('Tên các cấp:', df_multi.index.names)
print('Số cấp chỉ số:', df_multi.index.nlevels)
```

**Kết quả in ra (Output):**

```text
Tên các cấp: ['Country', 'City']
Số cấp chỉ số: 2
```

### Ví dụ 02 (PDF tr. 1–4)

```python
import pandas as pd
df = pd.DataFrame({'Khu':['Bắc','Bắc','Nam'],'CuaHang':['HN01','HN02','SG01'],'DoanhThu':[45,38,62]})
m = df.set_index(['Khu','CuaHang'])
print('Cửa hàng miền Bắc:', m.loc['Bắc']['DoanhThu'].to_dict())
```

**Kết quả in ra (Output):**

```text
Cửa hàng miền Bắc: {'HN01': 45, 'HN02': 38}
```

> ⚠️ Không nên tạo MultiIndex quá nhiều cấp (3–4 cấp trở lên) nếu chỉ cần lọc đơn giản bằng cột thông thường.

### Thực hành 01

```python
import pandas as pd
df = pd.DataFrame({'Khu':['Bắc','Nam','Bắc'],'CuaHang':['HN01','SG01','HN02'],'DoanhThu':[45,62,38]})
# Điền danh sách 2 cột ['Khu', 'CuaHang'] vào set_index
m = df.set_index(___)
print(list(m.index.names))
```

> 💡 **Xem lời giải mẫu Thực hành 01:**

```python
import pandas as pd
df = pd.DataFrame({'Khu':['Bắc','Nam','Bắc'],'CuaHang':['HN01','SG01','HN02'],'DoanhThu':[45,62,38]})
m = df.set_index(['Khu','CuaHang'])
print(list(m.index.names))
```

**Kết quả chuẩn (Output):**

```text
['Khu', 'CuaHang']
```

### Kiểm tra mục 01

Khi nào nên dùng MultiIndex trong Pandas?

- [ ] **A.** Khi dữ liệu có cấu trúc phân cấp nhiều chiều
- [ ] **B.** Chỉ khi bảng có đúng 1 cột
- [ ] **C.** Khi muốn xóa toàn bộ chỉ số

## MỤC 02/10 · Tạo và sắp xếp MultiIndex (PDF tr. 5)

Hàm sort_index() trên MultiIndex mặc định làm gì?

> 💡 Gọi df.set_index(['Country', 'City']) để chuyển hai cột thành hai cấp chỉ số. Thứ tự trong danh sách rất quan trọng: cột đứng trước là cấp ngoài (level 0), cột đứng sau là cấp trong (level 1).

Sau khi tạo MultiIndex, các dòng vẫn giữ nguyên thứ tự gốc. Gọi sort_index() sẽ sắp xếp dữ liệu theo thứ tự tăng dần (alphabet hoặc số) từ cấp 0 trước rồi đến cấp 1.

Sắp xếp MultiIndex không chỉ giúp bảng trình bày gọn gàng theo nhóm mà còn là điều kiện bắt buộc nếu bạn muốn cắt lát (slice) theo khoảng nhãn bằng loc (ví dụ loc['UK':'USA']).

| Tham số / Lệnh | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| set_index([c1, c2]) | Đặt c1 làm level 0, c2 làm level 1 | df.set_index(['Country', 'City']) |
| sort_index() | Sắp xếp tăng dần tất cả các cấp | df_multi.sort_index() |
| sort_index(level=...) | Chỉ sắp xếp theo một cấp chỉ định | df_multi.sort_index(level='City') |
| sort_index(ascending=False) | Sắp xếp giảm dần theo chỉ số | df_multi.sort_index(ascending=False) |

1. **Bảng lộn xộn → set_index([cấp 0, cấp 1]) → sort_index():** Nhờ sort_index(), các thành phố cùng quốc gia được gom liền kề nhau theo thứ tự alphabet.

> 💼 **NeuTech Coffee:** Khi gộp dữ liệu bán hàng từ nhiều chi nhánh NeuTech Coffee, thứ tự dòng thường bị xáo trộn. Đặt MultiIndex (Kênh, Chiến dịch) rồi sort_index() giúp kiểm tra nhanh từng nhóm chiến dịch.

### Ví dụ 01 (PDF tr. 5)

```python
import pandas as pd
df = pd.DataFrame({'Country':['Vietnam','UK','USA','UK'],'City':['Hanoi','Manchester','Los Angeles','London'],'Sales':[1000,1100,1800,1300]})
df_sorted = df.set_index(['Country','City']).sort_index()
print(df_sorted.index.tolist())
```

**Kết quả in ra (Output):**

```text
[('UK', 'London'), ('UK', 'Manchester'), ('USA', 'Los Angeles'), ('Vietnam', 'Hanoi')]
```

### Ví dụ 02 (PDF tr. 5)

```python
import pandas as pd
df = pd.DataFrame({'Kenh':['Google','Email','Facebook'],'ChienDich':['Tet','He','Tet'],'ChiPhi':[1100,300,800]})
df_sorted = df.set_index(['Kenh','ChienDich']).sort_index()
print(df_sorted['ChiPhi'].to_dict())
```

**Kết quả in ra (Output):**

```text
{('Email', 'He'): 300, ('Facebook', 'Tet'): 800, ('Google', 'Tet'): 1100}
```

> ⚠️ Nếu MultiIndex chưa sắp xếp, thao tác cắt lát theo khoảng nhãn bằng loc có thể phát sinh lỗi UnsortedIndexError.

### Thực hành 02

```python
import pandas as pd
df = pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})
# Tạo MultiIndex ['Country','City'] rồi gọi sort_index()
df_sorted = df.set_index(['Country','City']).___()
print(df_sorted.index.tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 02:**

```python
import pandas as pd
df = pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})
df_sorted = df.set_index(['Country','City']).sort_index()
print(df_sorted.index.tolist())
```

**Kết quả chuẩn (Output):**

```text
[('UK', 'London'), ('UK', 'Manchester'), ('Vietnam', 'Hanoi')]
```

### Kiểm tra mục 02

Hàm sort_index() trên MultiIndex mặc định làm gì?

- [ ] **A.** Sắp xếp theo thứ tự tăng dần ở từng cấp chỉ số
- [ ] **B.** Xóa cấp chỉ số thứ hai
- [ ] **C.** Chuyển chỉ số thành cột

## MỤC 03/10 · Thống kê tóm tắt theo cấp & reset_index (PDF tr. 6)

Lệnh nào chuyển các cấp MultiIndex về lại thành cột thường?

> 💡 Với DataFrame có MultiIndex, lệnh df.groupby(level='Channel').sum() cho phép cộng dồn trực tiếp theo một cấp chỉ số mà không cần đưa cấp đó trở lại thành cột.

Bạn có thể truyền tên cấp (level='Channel') hoặc số thứ tự cấp (level=0). Để trích xuất nhanh một nhãn ở cấp bên trong mà không cần chỉ định cấp ngoài, dùng phương thức df.xs(key, level=...).

Trước khi nối bảng (merge) hoặc xuất dữ liệu ra CSV/Excel cho báo cáo phẳng, hãy gọi reset_index() để biến toàn bộ các cấp MultiIndex trở lại thành các cột bình thường.

| Lệnh | Tác dụng | Khi nào dùng |
| --- | --- | --- |
| df.groupby(level='Channel').sum() | Tính tổng các cột số theo cấp Channel | Tổng hợp doanh thu/chi phí theo nhóm cấp cao |
| df.xs('London', level='City') | Lấy dữ liệu có City = London ở bất kỳ Country nào | Truy xuất nhanh theo cấp bên trong |
| df.reset_index() | Chuyển mọi cấp index về cột thường | Trước khi pd.merge() hoặc xuất file báo cáo |

1. **MultiIndex (Channel, Campaign) → groupby(level="Channel").sum() → reset_index():** Tính tổng nhanh theo từng kênh, sau đó làm phẳng bảng để dễ ghép nối hoặc lưu trữ.

> 💼 **NeuTech Coffee:** Bộ phận Marketing của NeuTech Coffee theo dõi chi phí và lượt hiển thị ở cấp Chiến dịch. Nhờ groupby(level="Channel").sum(), quản lý thấy ngay tổng chi phí của Email (300), Facebook (800) và Google (1100).

### Ví dụ 01 (PDF tr. 6)

```python
import pandas as pd
idx = pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Facebook','C3'),('Google','C4')], names=['Channel','Campaign'])
df = pd.DataFrame({'Spend':[100,200,800,1100],'Impressions':[3000,5000,18000,27000]}, index=idx)
summary = df.groupby(level='Channel').sum()
print(summary['Spend'].to_dict())
```

**Kết quả in ra (Output):**

```text
{'Email': 300, 'Facebook': 800, 'Google': 1100}
```

### Ví dụ 02 (PDF tr. 6)

```python
import pandas as pd
idx = pd.MultiIndex.from_tuples([('Email','C1'),('Facebook','C2'),('Google','C3')], names=['Channel','Campaign'])
df = pd.DataFrame({'Spend':[300,800,1100]}, index=idx)
print(df.reset_index().columns.tolist())
```

**Kết quả in ra (Output):**

```text
['Channel', 'Campaign', 'Spend']
```

> ⚠️ Nhớ reset_index() trước khi xuất bảng tổng hợp sang hệ thống khác hoặc merge theo cột.

### Thực hành 03

```python
import pandas as pd
idx = pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')], names=['Channel','Campaign'])
df = pd.DataFrame({'Spend':[120,180,900]}, index=idx)
# Điền tên cấp 'Channel' vào tham số level
sum_df = df.groupby(level=___)['Spend'].sum()
print(sum_df.to_dict())
```

> 💡 **Xem lời giải mẫu Thực hành 03:**

```python
import pandas as pd
idx = pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')], names=['Channel','Campaign'])
df = pd.DataFrame({'Spend':[120,180,900]}, index=idx)
sum_df = df.groupby(level='Channel')['Spend'].sum()
print(sum_df.to_dict())
```

**Kết quả chuẩn (Output):**

```text
{'Email': 300, 'Google': 900}
```

### Kiểm tra mục 03

Lệnh nào chuyển các cấp MultiIndex về lại thành cột thường?

- [ ] **A.** reset_index()
- [ ] **B.** sort_index()
- [ ] **C.** set_index()

## MỤC 04/10 · Kết hợp bảng với pd.merge() — 4 kiểu nối (PDF tr. 7–8)

Kiểu nối nào giữ toàn bộ dòng của bảng trái và điền NaN nếu bảng phải không khớp?

> 💡 pd.merge() kết hợp hai DataFrame theo một hoặc nhiều cột khóa chung, hoạt động tương tự phép JOIN trong SQL. Tham số how quyết định các dòng nào được giữ lại trong bảng kết quả.

Có 4 kiểu nối: inner (mặc định — chỉ giữ key xuất hiện ở cả hai bảng), left (giữ toàn bộ bảng trái, điền NaN nếu bảng phải không khớp), right (giữ toàn bộ bảng phải) và outer (giữ tất cả dòng của cả hai bảng).

Nếu cột khóa ở hai bảng có tên khác nhau, truyền left_on='ten_cot_trai' và right_on='ten_cot_phai'. Trong phân tích thực tế, ưu tiên left join từ bảng giao dịch chính để không làm mất dữ liệu.

| Kiểu nối (how) | Dòng được giữ lại | Giá trị khi không khớp |
| --- | --- | --- |
| how='inner' (mặc định) | Chỉ key có mặt ở CẢ hai bảng | Bị loại bỏ |
| how='left' | Toàn bộ dòng của bảng TRÁI | Cột bảng phải điền NaN |
| how='right' | Toàn bộ dòng của bảng PHẢI | Cột bảng trái điền NaN |
| how='outer' | Tất cả dòng của CẢ HAI bảng | Ô thiếu ở mỗi bên điền NaN |

1. **Bảng trái (left) + Bảng phải (right) → pd.merge(..., on=khóa, how=kiểu):** Chọn how="left" khi muốn bảo toàn 100% số dòng của bảng giao dịch chính.

> 💼 **NeuTech Coffee:** Tại NeuTech Coffee, bảng Đơn hàng là bảng chính. Khi ghép thêm bảng Mã giảm giá bằng left join, các đơn hàng không dùng mã vẫn được giữ nguyên với mức giảm là NaN.

### Ví dụ 01 (PDF tr. 7–8)

```python
import pandas as pd
left = pd.DataFrame({'key':['K1','K2','K3'],'gia':[30,45,50]})
right = pd.DataFrame({'key':['K2','K3','K4'],'giam':[5,10,15]})
print('inner:', pd.merge(left, right, on='key', how='inner')['key'].tolist())
print('left:', pd.merge(left, right, on='key', how='left')['key'].tolist())
```

**Kết quả in ra (Output):**

```text
inner: ['K2', 'K3']
left: ['K1', 'K2', 'K3']
```

### Ví dụ 02 (PDF tr. 7–8)

```python
import pandas as pd
khach = pd.DataFrame({'id':[1,2],'ten':['An','Bình']})
don = pd.DataFrame({'cust_id':[2,3],'tien':[50,70]})
m = pd.merge(don, khach, left_on='cust_id', right_on='id', how='left')
print(m[['cust_id','ten']].to_dict(orient='records'))
```

**Kết quả in ra (Output):**

```text
[{'cust_id': 2, 'ten': 'Bình'}, {'cust_id': 3, 'ten': nan}]
```

> ⚠️ Kiểm tra xem khóa ở bảng phải có bị trùng lặp không trước khi merge; nếu trùng, số dòng bảng trái có thể bị nhân bản gây sai tổng doanh thu.

### Thực hành 04

```python
import pandas as pd
left = pd.DataFrame({'key':['A','B','C'],'val':[1,2,3]})
right = pd.DataFrame({'key':['B','D'],'tag':['x','y']})
# Điền kiểu nối 'outer' để giữ tất cả key từ cả hai bảng
m = pd.merge(left, right, on='key', how=___)
print(len(m))
```

> 💡 **Xem lời giải mẫu Thực hành 04:**

```python
import pandas as pd
left = pd.DataFrame({'key':['A','B','C'],'val':[1,2,3]})
right = pd.DataFrame({'key':['B','D'],'tag':['x','y']})
m = pd.merge(left, right, on='key', how='outer')
print(len(m))
```

**Kết quả chuẩn (Output):**

```text
4
```

### Kiểm tra mục 04

Kiểu nối nào giữ toàn bộ dòng của bảng trái và điền NaN nếu bảng phải không khớp?

- [ ] **A.** left
- [ ] **B.** inner
- [ ] **C.** right

## MỤC 05/10 · Nối 3 bảng: Khách hàng, Giao dịch, Chiến dịch (PDF tr. 9)

Vì sao ví dụ nối 3 bảng ưu tiên how="left" khi ghép chiến dịch vào giao dịch?

> 💡 Trong hệ thống dữ liệu kinh doanh, thông tin thường được chuẩn hóa thành nhiều bảng riêng: Giao dịch (transactions), Khách hàng (customers) và Chiến dịch (campaigns).

Để phân tích doanh thu theo kênh chiến dịch, ta nối theo 2 bước: Bước 1 ghép transactions với customers qua customer_id (how='left'); Bước 2 ghép kết quả với campaigns qua campaign_id (how='left').

Việc dùng how='left' ở cả hai bước đảm bảo toàn bộ 6 giao dịch ban đầu đều được giữ lại — kể cả các giao dịch tự nhiên không gắn campaign_id — giúp tổng doanh thu không bị thất thoát.

| Bước | Lệnh thực hiện | Mục đích |
| --- | --- | --- |
| Bước 1 | df1 = pd.merge(transactions, customers, on='customer_id', how='left') | Gắn thông tin khách hàng vào từng giao dịch |
| Bước 2 | df2 = pd.merge(df1, campaigns, on='campaign_id', how='left') | Gắn kênh chiến dịch, giữ cả giao dịch không có campaign |
| Bước 3 | df2.groupby('channel')['amount'].sum() | Tính tổng doanh thu theo từng kênh chiến dịch |

1. **transactions ──(customer_id)──▶ customers ──(campaign_id)──▶ campaigns:** Luôn xuất phát từ bảng sự kiện/giao dịch làm bảng trái và dùng left join để bảo toàn doanh thu.

> 💼 **NeuTech Coffee:** Nếu dùng inner join khi nối với bảng Chiến dịch, các đơn khách tự đến quán NeuTech Coffee (campaign_id = NaN) sẽ bị loại bỏ, làm báo cáo tổng doanh thu bị thiếu hụt nghiêm trọng.

### Ví dụ 01 (PDF tr. 9)

```python
import pandas as pd
transactions = pd.DataFrame({'tx_id':[1,2,3,4,5,6],'customer_id':[101,102,101,103,102,104],'campaign_id':['C1',None,'C2','C1',None,'C2'],'amount':[50,40,60,70,30,80]})
customers = pd.DataFrame({'customer_id':[101,102,103,104],'tier':['Gold','Silver','Gold','New']})
campaigns = pd.DataFrame({'campaign_id':['C1','C2'],'channel':['Email','Facebook']})
df1 = pd.merge(transactions, customers, on='customer_id', how='left')
df2 = pd.merge(df1, campaigns, on='campaign_id', how='left')
print('Số giao dịch:', len(df2), '| Tổng doanh thu:', int(df2['amount'].sum()))
```

**Kết quả in ra (Output):**

```text
Số giao dịch: 6 | Tổng doanh thu: 330
```

### Ví dụ 02 (PDF tr. 9)

```python
import pandas as pd
df2 = pd.DataFrame({'channel':['Email',None,'Facebook','Email',None,'Facebook'],'amount':[50,40,60,70,30,80]})
print('Theo kênh (bỏ NaN):', df2.groupby('channel')['amount'].sum().to_dict())
print('Tổng toàn bộ bảng:', int(df2['amount'].sum()))
```

**Kết quả in ra (Output):**

```text
Theo kênh (bỏ NaN): {'Email': 120, 'Facebook': 140}
Tổng toàn bộ bảng: 330
```

> ⚠️ Lưu ý groupby("channel") mặc định bỏ qua nhóm NaN; dùng dropna=False nếu muốn hiển thị riêng phần doanh thu không gắn chiến dịch.

### Thực hành 05

```python
import pandas as pd
tx = pd.DataFrame({'id':[1,2,3],'cid':['C1',None,'C2'],'amt':[50,40,60]})
cmp = pd.DataFrame({'cid':['C1','C2'],'ch':['Email','FB']})
# Điền kiểu nối 'left' để giữ đủ 3 giao dịch
res = pd.merge(tx, cmp, on='cid', how=___)
print(len(res), int(res['amt'].sum()))
```

> 💡 **Xem lời giải mẫu Thực hành 05:**

```python
import pandas as pd
tx = pd.DataFrame({'id':[1,2,3],'cid':['C1',None,'C2'],'amt':[50,40,60]})
cmp = pd.DataFrame({'cid':['C1','C2'],'ch':['Email','FB']})
res = pd.merge(tx, cmp, on='cid', how='left')
print(len(res), int(res['amt'].sum()))
```

**Kết quả chuẩn (Output):**

```text
3 150
```

### Kiểm tra mục 05

Vì sao ví dụ nối 3 bảng ưu tiên how="left" khi ghép chiến dịch vào giao dịch?

- [ ] **A.** Để không mất các giao dịch không thuộc chiến dịch nào
- [ ] **B.** Để tự động xóa giao dịch có NaN
- [ ] **C.** Để sắp xếp bảng theo alphabet

## MỤC 06/10 · Nối dữ liệu theo trục với pd.concat() (PDF tr. 10)

Sự khác biệt chính giữa pd.concat() và pd.merge() là gì?

> 💡 Khác với pd.merge() nối theo giá trị cột khóa, pd.concat() xếp chồng các bảng theo trục: axis=0 nối dọc theo hàng (dùng cho nhiều bảng cùng cấu trúc cột), còn axis=1 nối ngang theo cột (dựa trên chỉ số dòng).

Khi nối dọc nhiều nguồn dữ liệu, tham số keys=[...] kết hợp với names=[...] tự động tạo thêm một cấp MultiIndex ở ngoài cùng giúp phân biệt rõ từng dòng đến từ bảng nào.

Tham số join='outer' (mặc định) giữ lại tất cả các cột có ở ít nhất một bảng và điền NaN vào cột thiếu; ngược lại, join='inner' chỉ giữ lại các cột chung có mặt ở mọi bảng.

| Tham số pd.concat() | Giá trị thường dùng | Tác dụng |
| --- | --- | --- |
| objs | [df1, df2, df3] | Danh sách các DataFrame/Series cần ghép |
| axis | 0 (dọc) hoặc 1 (ngang) | 0: ghép thêm hàng; 1: ghép thêm cột |
| join | 'outer' (mặc định) / 'inner' | outer giữ mọi cột; inner chỉ giữ cột chung |
| keys & names | keys=['N1','N2'], names=['Nguon'] | Tạo MultiIndex đánh dấu nguồn gốc dữ liệu |

1. **[df_dn, df_hd, df_bs] ──(axis=0, keys=...)──▶ 1 DataFrame có MultiIndex nguồn:** concat ghép bảng cùng cấu trúc theo trục; merge nối bảng khác cấu trúc theo cột khóa chung.

> 💼 **NeuTech Coffee:** NeuTech Coffee có 3 tệp khách hàng từ các nguồn khác nhau (Doanh nghiệp, Hợp đồng, Bổ sung). Dùng pd.concat(..., axis=0, keys=[...]) giúp gộp thành một danh sách chung mà vẫn truy vết được nguồn.

### Ví dụ 01 (PDF tr. 10)

```python
import pandas as pd
df_dn = pd.DataFrame({'Khach':['A','B'],'GiaTri':[100,200]})
df_hd = pd.DataFrame({'Khach':['C'],'GiaTri':[150]})
df_bs = pd.DataFrame({'Khach':['D'],'GiaTri':[90],'GhiChu':['Moi']})
out = pd.concat([df_dn, df_hd, df_bs], axis=0, join='outer', keys=['Doanh nghiep','Hop dong','Bo sung'], names=['Nguon du lieu'])
print('Nguồn:', out.index.get_level_values('Nguon du lieu').tolist())
print('Cột:', out.columns.tolist())
```

**Kết quả in ra (Output):**

```text
Nguồn: ['Doanh nghiep', 'Doanh nghiep', 'Hop dong', 'Bo sung']
Cột: ['Khach', 'GiaTri', 'GhiChu']
```

### Ví dụ 02 (PDF tr. 10)

```python
import pandas as pd
a = pd.DataFrame({'DoanhThu':[100,120]}, index=['T1','T2'])
b = pd.DataFrame({'ChiPhi':[40,50]}, index=['T1','T2'])
print(pd.concat([a, b], axis=1).to_dict())
```

**Kết quả in ra (Output):**

```text
{'DoanhThu': {'T1': 100, 'T2': 120}, 'ChiPhi': {'T1': 40, 'T2': 50}}
```

> ⚠️ Khi nối dọc nhiều bảng bằng concat(axis=0) mà không dùng keys, nên truyền ignore_index=True để đánh lại số thứ tự 0, 1, 2... tránh trùng index.

### Thực hành 06

```python
import pandas as pd
a = pd.DataFrame({'Ten':['An']})
b = pd.DataFrame({'Ten':['Bình']})
# Điền axis=0 để nối dọc 2 bảng
c = pd.concat([a, b], axis=___, keys=['N1','N2'], names=['Nguon'])
print(c.index.get_level_values('Nguon').tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 06:**

```python
import pandas as pd
a = pd.DataFrame({'Ten':['An']})
b = pd.DataFrame({'Ten':['Bình']})
c = pd.concat([a, b], axis=0, keys=['N1','N2'], names=['Nguon'])
print(c.index.get_level_values('Nguon').tolist())
```

**Kết quả chuẩn (Output):**

```text
['N1', 'N2']
```

### Kiểm tra mục 06

Sự khác biệt chính giữa pd.concat() và pd.merge() là gì?

- [ ] **A.** concat ghép theo trục hàng/cột; merge nối theo cột khóa chung
- [ ] **B.** concat chỉ dùng cho 2 bảng; merge dùng cho 1 bảng
- [ ] **C.** merge không hỗ trợ left join

## MỤC 07/10 · Xoay trục dữ liệu với stack() và unstack() (PDF tr. 11–12)

stack() chuyển dữ liệu theo hướng nào?

> 💡 stack() xoay các cột thành hàng — chuyển bảng từ dạng Rộng (Wide) sang dạng Dài (Long). Kết quả trả về là một Series có chỉ số phân cấp MultiIndex (với chỉ số dòng cũ ở cấp 0 và tên cột cũ ở cấp 1).

Sau khi gọi stack(), ta nên đặt tên rõ ràng cho các cấp chỉ số bằng index.set_names(['Linh_vuc', 'Nam']) và đặt tên cho Series giá trị bằng df_long.name = 'So_vu_xu_phat'.

unstack() thực hiện phép xoay ngược lại: đưa cấp chỉ số trong cùng lên thành các cột, khôi phục dữ liệu từ dạng Dài trở về dạng Rộng ban đầu.

| Lệnh | Chiều biến đổi | Kết quả |
| --- | --- | --- |
| df.stack() | Rộng (cột) → Dài (hàng) | Series có MultiIndex (index cũ, tên cột cũ) |
| s.index.set_names(['Linh_vuc','Nam']) | Đặt tên cho 2 cấp chỉ số | Giúp gọi groupby(level="Nam") dễ dàng |
| s.name = 'So_vu_xu_phat' | Đặt tên cho cột giá trị của Series | Hữu ích khi reset_index() thành DataFrame |
| s.unstack() | Dài (hàng) → Rộng (cột) | DataFrame dạng bảng chéo ban đầu |

1. **Dạng Rộng (nhiều cột năm) ──stack()──▶ Dạng Dài (MultiIndex) ──unstack()──▶ Dạng Rộng:** Trước khi stack(), nhớ đặt cột định danh làm index bằng set_index() để giữ nguyên khóa dòng.

> 💼 **NeuTech Coffee:** Bảng doanh thu NeuTech Coffee theo từng quý (Q1, Q2, Q3, Q4 nằm ngang) rất dễ đọc, nhưng để vẽ biểu đồ xu hướng theo thời gian ta cần stack() thành 1 cột Quy và 1 cột DoanhThu.

### Ví dụ 01 (PDF tr. 11–12)

```python
import pandas as pd
df = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[120,80],'2022':[140,95]}).set_index('Linh_vuc')
df_long = df.stack()
df_long.index = df_long.index.set_names(['Linh_vuc','Nam'])
df_long.name = 'So_vu_xu_phat'
print('2 dòng đầu:', df_long.head(2).to_dict())
print('Tên Series:', df_long.name)
```

**Kết quả in ra (Output):**

```text
2 dòng đầu: {('Thương mại', '2021'): 120, ('Thương mại', '2022'): 140}
Tên Series: So_vu_xu_phat
```

### Ví dụ 02 (PDF tr. 11–12)

```python
import pandas as pd
df = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[120,80],'2022':[140,95]}).set_index('Linh_vuc')
df_wide = df.stack().unstack()
print('Khớp bảng gốc:', df_wide.equals(df))
```

**Kết quả in ra (Output):**

```text
Khớp bảng gốc: True
```

> ⚠️ Nếu quên set_index() cột định danh trước khi stack(), cả cột định danh cũng bị xoay vào cùng giá trị số!

### Thực hành 07

```python
import pandas as pd
df = pd.DataFrame({'Mon':['Trà','Cà phê'],'T1':[10,20],'T2':[15,25]}).set_index('Mon')
# Gọi phương thức stack() để xoay các cột T1, T2 thành hàng
long_s = df.___()
print(len(long_s))
```

> 💡 **Xem lời giải mẫu Thực hành 07:**

```python
import pandas as pd
df = pd.DataFrame({'Mon':['Trà','Cà phê'],'T1':[10,20],'T2':[15,25]}).set_index('Mon')
long_s = df.stack()
print(len(long_s))
```

**Kết quả chuẩn (Output):**

```text
4
```

### Kiểm tra mục 07

stack() chuyển dữ liệu theo hướng nào?

- [ ] **A.** Từ dạng rộng (Wide) sang dạng dài (Long)
- [ ] **B.** Từ dạng dài sang dạng rộng
- [ ] **C.** Xóa toàn bộ cột số

## MỤC 08/10 · Dạng Rộng (Wide) và Dạng Dài (Long) — Khi nào dùng? (PDF tr. 13)

Theo nguyên tắc thực hành, dữ liệu nên được lưu trữ lâu dài ở dạng nào?

> 💡 Dạng Rộng (Wide Format) trình bày mỗi đối tượng trên một hàng và các mốc thời gian/biến số nằm trên nhiều cột. Ưu điểm là dễ đọc bằng mắt thường, phù hợp làm báo cáo, bảng Excel, pivot table; thường tạo bằng unstack() hoặc pivot_table().

Dạng Dài (Long / Tidy Format) tuân thủ nguyên tắc: mỗi hàng là một quan sát duy nhất, mỗi cột là một thuộc tính. Đây là định dạng chuẩn mà groupby(), seaborn và plotly yêu cầu; thường tạo bằng stack() hoặc melt().

Nguyên tắc thực hành trong Khoa học Dữ liệu: luôn lưu trữ và xử lý dữ liệu ở dạng Dài (tidy), chỉ xoay sang dạng Rộng ở bước cuối cùng khi cần xuất báo cáo hoặc so sánh ngang theo thời gian.

| Tiêu chí | Dạng Rộng (Wide) | Dạng Dài (Long / Tidy) |
| --- | --- | --- |
| Cấu trúc | Nhiều cột cùng loại (2021, 2022, 2023) | 1 cột phân loại (Nam) + 1 cột giá trị |
| Hàm tạo trong Pandas | unstack(), pivot_table() | stack(), melt() |
| Phù hợp cho | Báo cáo, Excel, đọc bằng mắt | groupby(), seaborn, plotly, lưu trữ lâu dài |

1. **Lưu trữ & Phân tích (Dạng Dài / Tidy) ──unstack()──▶ Trình bày Báo cáo (Dạng Rộng):** Giữ dữ liệu ở dạng Tidy giúp pipeline phân tích ổn định khi có thêm năm hoặc danh mục mới.

> 💼 **NeuTech Coffee:** Nếu NeuTech Coffee lưu bảng doanh thu theo từng cột tháng (T1..T12), sang năm mới phải sửa cấu trúc bảng. Lưu dạng Dài (CuaHang, Thang, DoanhThu) giúp thêm tháng mới mà không đổi schema.

### Ví dụ 01 (PDF tr. 13)

```python
import pandas as pd
wide = pd.DataFrame({'CuaHang':['HN01','SG01'],'2022':[500,650],'2023':[540,720]}).set_index('CuaHang')
tidy = wide.stack().rename_axis(['CuaHang','Nam']).reset_index(name='DoanhThu')
print(tidy.to_dict(orient='records'))
```

**Kết quả in ra (Output):**

```text
[{'CuaHang': 'HN01', 'Nam': '2022', 'DoanhThu': 500}, {'CuaHang': 'HN01', 'Nam': '2023', 'DoanhThu': 540}, {'CuaHang': 'SG01', 'Nam': '2022', 'DoanhThu': 650}, {'CuaHang': 'SG01', 'Nam': '2023', 'DoanhThu': 720}]
```

### Ví dụ 02 (PDF tr. 13)

```python
import pandas as pd
tidy = pd.DataFrame({'CuaHang':['HN01','HN01','SG01','SG01'],'Nam':['2022','2023','2022','2023'],'DoanhThu':[500,540,650,720]})
print('TB theo năm:', tidy.groupby('Nam')['DoanhThu'].mean().to_dict())
print('Dạng rộng:', tidy.set_index(['CuaHang','Nam'])['DoanhThu'].unstack().to_dict())
```

**Kết quả in ra (Output):**

```text
TB theo năm: {'2022': 575.0, '2023': 630.0}
Dạng rộng: {'2022': {'HN01': 500, 'SG01': 650}, '2023': {'HN01': 540, 'SG01': 720}}
```

> ⚠️ Khi unstack() nếu bảng có nhiều kiểu dữ liệu hỗn hợp (chữ và số), cột kết quả có thể bị ép về kiểu object.

### Thực hành 08

```python
import pandas as pd
tidy = pd.DataFrame({'Khu':['Bắc','Bắc','Nam','Nam'],'Nam':['2022','2023','2022','2023'],'SoDon':[10,14,12,18]})
# Xoay từ dạng dài về dạng rộng bằng unstack()
wide = tidy.set_index(['Khu','Nam'])['SoDon'].___()
print(wide.columns.tolist())
```

> 💡 **Xem lời giải mẫu Thực hành 08:**

```python
import pandas as pd
tidy = pd.DataFrame({'Khu':['Bắc','Bắc','Nam','Nam'],'Nam':['2022','2023','2022','2023'],'SoDon':[10,14,12,18]})
wide = tidy.set_index(['Khu','Nam'])['SoDon'].unstack()
print(wide.columns.tolist())
```

**Kết quả chuẩn (Output):**

```text
['2022', '2023']
```

### Kiểm tra mục 08

Theo nguyên tắc thực hành, dữ liệu nên được lưu trữ lâu dài ở dạng nào?

- [ ] **A.** Dạng Dài (Long / Tidy)
- [ ] **B.** Dạng Rộng (Wide)
- [ ] **C.** Dạng ảnh PNG

## MỤC 09/10 · Thực hành tổng hợp: Báo cáo vi phạm hành chính (PDF tr. 14)

Sau khi stack() bảng có chỉ số Linh_vuc và các cột năm, lệnh nào tính trung bình số vụ mỗi năm?

> 💡 Bài thực hành trang 14 sử dụng dữ liệu Báo cáo vi phạm hành chính gồm 3 lĩnh vực (Thương mại, Tài chính, Lao động) qua 3 năm 2021–2023.

Quy trình 4 bước cơ bản gồm: (1) gọi set_index('Linh_vuc'), (2) gọi stack() chuyển sang dạng dài, đặt tên cấp ['Linh_vuc', 'Nam'] và tên Series là So_vu_xu_phat, (3) gọi groupby(level='Nam').mean() tính trung bình số vụ mỗi năm, (4) gọi unstack() đưa về dạng rộng.

Cuối cùng, dùng phương thức df_wide.equals(df) để kiểm chứng quá trình xoay từ Rộng → Dài → Rộng bảo toàn nguyên vẹn giá trị và cấu trúc bảng ban đầu.

| Bước | Yêu cầu bài tập (PDF tr. 14) | Lệnh Pandas tương ứng |
| --- | --- | --- |
| 1 | Đặt Linh_vuc làm chỉ số | df = df.set_index('Linh_vuc') |
| 2 | Xoay sang dạng dài & đặt tên | df_long = df.stack(); df_long.name = 'So_vu_xu_phat' |
| 3 | Tính trung bình số vụ mỗi năm | df_long.groupby(level='Nam').mean() |
| 4 | Xoay về dạng rộng & đối chiếu | df_wide = df_long.unstack(); df_wide.equals(df) |

1. **Bước 1: set_index → Bước 2: stack() → Bước 3: groupby(level="Nam").mean() → Bước 4: unstack():** Kiểm tra đối soát bằng equals() sau bước 4 để chắc chắn không có sai lệch dữ liệu.

> 💼 **NeuTech Coffee:** Quy trình 4 bước này áp dụng trực tiếp khi xử lý bảng báo cáo nhiều năm từ Tổng cục Thống kê hoặc Sở Công Thương trước khi đưa vào mô hình dự báo.

### Ví dụ 01 (PDF tr. 14)

```python
import pandas as pd
df = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính','Lao động'],'2021':[120,80,60],'2022':[140,95,75],'2023':[150,105,85]}).set_index('Linh_vuc')
df_long = df.stack()
df_long.index = df_long.index.set_names(['Linh_vuc','Nam'])
df_long.name = 'So_vu_xu_phat'
print('TB mỗi năm:', df_long.groupby(level='Nam').mean().round(2).to_dict())
```

**Kết quả in ra (Output):**

```text
TB mỗi năm: {'2021': 86.67, '2022': 103.33, '2023': 113.33}
```

### Ví dụ 02 (PDF tr. 14)

```python
import pandas as pd
df = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính','Lao động'],'2021':[120,80,60],'2022':[140,95,75],'2023':[150,105,85]}).set_index('Linh_vuc')
df_long = df.stack()
df_long.index = df_long.index.set_names(['Linh_vuc','Nam'])
df_wide = df_long.unstack()
print('Khớp dữ liệu gốc:', df_wide.equals(df))
```

**Kết quả in ra (Output):**

```text
Khớp dữ liệu gốc: True
```

> ⚠️ Kiểm tra tên cấp chỉ số bằng df_long.index.names trước khi gọi groupby(level=...) để tránh lỗi KeyError.

### Thực hành 09

```python
import pandas as pd
df = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[100,80],'2022':[120,100]}).set_index('Linh_vuc')
df_long = df.stack()
df_long.index = df_long.index.set_names(['Linh_vuc','Nam'])
# Điền tên cấp 'Nam' vào groupby(level=...)
print(df_long.groupby(level=___).mean().to_dict())
```

> 💡 **Xem lời giải mẫu Thực hành 09:**

```python
import pandas as pd
df = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[100,80],'2022':[120,100]}).set_index('Linh_vuc')
df_long = df.stack()
df_long.index = df_long.index.set_names(['Linh_vuc','Nam'])
print(df_long.groupby(level='Nam').mean().to_dict())
```

**Kết quả chuẩn (Output):**

```text
{'2021': 90.0, '2022': 110.0}
```

### Kiểm tra mục 09

Sau khi stack() bảng có chỉ số Linh_vuc và các cột năm, lệnh nào tính trung bình số vụ mỗi năm?

- [ ] **A.** groupby(level="Nam").mean()
- [ ] **B.** groupby(level="Linh_vuc").mean()
- [ ] **C.** unstack().sum()

## MỤC 10/10 · Nâng cao & Tổng kết quy trình biến đổi dữ liệu (PDF tr. 14–15)

Tham số keys trong pd.concat() tạo ra cấu trúc gì?

> 💡 Phần nâng cao ở trang 14 yêu cầu tạo thêm 2 bảng (vi phạm Dân sự và vi phạm Hình sự) rồi dùng pd.concat() ghép cả 3 bảng với keys=['Hanh chinh', 'Dan su', 'Hinh su'] để quản lý tập trung trên một DataFrame MultiIndex.

Nhờ MultiIndex từ tham số keys, ta có thể tính tổng số vụ theo từng nhóm vi phạm bằng groupby(level='Nhom_vi_pham').sum() hoặc đưa về bảng phẳng bằng reset_index() để xuất báo cáo.

Tổng kết 3 trụ cột của Bài 7 (trang 15): (1) MultiIndex (set_index, sort_index, groupby theo level, reset_index); (2) Kết hợp bảng (pd.merge và pd.concat); (3) Xoay trục giữa dạng rộng và dạng dài (stack và unstack).

| Trụ cột Bài 7 | Hàm cốt lõi | Mục tiêu sử dụng |
| --- | --- | --- |
| 1. Chỉ số phân cấp | set_index, sort_index, groupby(level=...), reset_index | Tổ chức và tổng hợp dữ liệu đa tầng |
| 2. Kết hợp tập dữ liệu | pd.merge(..., how=...), pd.concat(..., axis=..., keys=...) | Ghép bảng theo khóa chung hoặc theo trục |
| 3. Tái cấu trúc bảng | stack(), unstack() | Xoay trục giữa dạng Rộng (Wide) và Dài (Long) |

1. **3 bảng (Hành chính, Dân sự, Hình sự) ──concat(keys=...)──▶ MultiIndex ──groupby(level=...)──▶ Báo cáo tổng hợp:** Kết hợp cả 3 trụ cột của Bài 7 tạo thành quy trình chuẩn bị dữ liệu hoàn chỉnh trước khi trực quan hóa ở Bài 8.

> 💼 **NeuTech Coffee:** Tại NeuTech Coffee, kết hợp concat (gộp nhiều cửa hàng) → merge (gắn thông tin khách/chiến dịch) → stack/unstack (chuẩn hóa dạng tidy) là quy trình chuẩn cho mọi báo cáo quản trị.

### Ví dụ 01 (PDF tr. 14–15)

```python
import pandas as pd
hc = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2022':[140,95],'2023':[150,105]}).set_index('Linh_vuc')
ds = pd.DataFrame({'Linh_vuc':['Hợp đồng','Đất đai'],'2022':[60,40],'2023':[70,45]}).set_index('Linh_vuc')
hs = pd.DataFrame({'Linh_vuc':['Kinh tế'],'2022':[25],'2023':[30]}).set_index('Linh_vuc')
all_vp = pd.concat([hc, ds, hs], keys=['Hanh chinh','Dan su','Hinh su'], names=['Nhom_vi_pham','Linh_vuc'])
print('Tổng năm 2023 theo nhóm:', all_vp.groupby(level='Nhom_vi_pham')['2023'].sum().to_dict())
```

**Kết quả in ra (Output):**

```text
Tổng năm 2023 theo nhóm: {'Dan su': 115, 'Hanh chinh': 255, 'Hinh su': 30}
```

### Ví dụ 02 (PDF tr. 14–15)

```python
import pandas as pd
hc = pd.DataFrame({'2022':[140,95],'2023':[150,105]}, index=['Thương mại','Tài chính'])
ds = pd.DataFrame({'2022':[60,40],'2023':[70,45]}, index=['Hợp đồng','Đất đai'])
all_vp = pd.concat([hc, ds], keys=['Hanh chinh','Dan su'], names=['Nhom_vi_pham','Linh_vuc'])
print('Kích thước sau reset_index:', all_vp.reset_index().shape)
```

**Kết quả in ra (Output):**

```text
Kích thước sau reset_index: (4, 4)
```

> ⚠️ Đặt tên cấp chỉ số rõ ràng bằng names=[...] để thuận tiện khi gọi groupby(level=...) hoặc reset_index() về sau.

### Thực hành 10

```python
import pandas as pd
a = pd.DataFrame({'2023':[10]}, index=['X'])
b = pd.DataFrame({'2023':[20]}, index=['Y'])
# Điền tham số keys=['N1','N2'] vào pd.concat
c = pd.concat([a, b], keys=___, names=['Nhom','Muc'])
print(c.groupby(level='Nhom')['2023'].sum().to_dict())
```

> 💡 **Xem lời giải mẫu Thực hành 10:**

```python
import pandas as pd
a = pd.DataFrame({'2023':[10]}, index=['X'])
b = pd.DataFrame({'2023':[20]}, index=['Y'])
c = pd.concat([a, b], keys=['N1','N2'], names=['Nhom','Muc'])
print(c.groupby(level='Nhom')['2023'].sum().to_dict())
```

**Kết quả chuẩn (Output):**

```text
{'N1': 10, 'N2': 20}
```

### Kiểm tra mục 10

Tham số keys trong pd.concat() tạo ra cấu trúc gì?

- [ ] **A.** Một cấp MultiIndex phân biệt nguồn dữ liệu
- [ ] **B.** Một file CSV mới
- [ ] **C.** Một phép inner join

## Kiểm tra tổng kết · 8 câu (đạt từ 7/8)

### Câu 1. Phương thức nào tạo MultiIndex từ hai cột Country và City?

- [ ] **A.** set_index(["Country","City"])
- [ ] **B.** reset_index(["Country","City"])
- [ ] **C.** sort_values(["Country","City"])

### Câu 2. Hàm nào sắp xếp các cấp của MultiIndex theo thứ tự tăng dần?

- [ ] **A.** sort_index()
- [ ] **B.** stack()
- [ ] **C.** unstack()

### Câu 3. Trước khi merge hoặc xuất CSV từ bảng có MultiIndex, nên gọi gì để đưa chỉ số về cột?

- [ ] **A.** reset_index()
- [ ] **B.** groupby(level=0)
- [ ] **C.** dropna()

### Câu 4. Kiểu nối nào của pd.merge() giữ toàn bộ dòng của bảng trái?

- [ ] **A.** left
- [ ] **B.** inner
- [ ] **C.** right

### Câu 5. Khi tên cột khóa ở hai bảng khác nhau (id và cust_id), dùng tham số nào trong pd.merge()?

- [ ] **A.** left_on và right_on
- [ ] **B.** axis=1
- [ ] **C.** keys

### Câu 6. Để nối dọc nhiều bảng cùng cấu trúc và đánh dấu nguồn dữ liệu, dùng hàm và tham số nào?

- [ ] **A.** pd.concat(..., axis=0, keys=[...])
- [ ] **B.** pd.merge(..., how="outer")
- [ ] **C.** stack()

### Câu 7. Hàm nào xoay cột thành hàng, chuyển bảng từ dạng Rộng (Wide) sang dạng Dài (Long)?

- [ ] **A.** stack()
- [ ] **B.** unstack()
- [ ] **C.** reset_index()

### Câu 8. Định dạng nào yêu cầu mỗi hàng là một quan sát duy nhất, phù hợp cho groupby() và seaborn?

- [ ] **A.** Dạng Dài (Long / Tidy)
- [ ] **B.** Dạng Rộng (Wide)
- [ ] **C.** Bảng nhiều tiêu đề gộp ô

## Chứng nhận

Hoàn thành 10 mục và đạt ít nhất 7/8 câu tổng kết để cấp PNG. Mã chứng nhận: `B7-[Năm]-[MãHexNgẫuNhiên]`.

## Đáp án checkpoint

| Mục | Đáp án | Giải thích |
|---|---|---|
|01|A|MultiIndex phù hợp cho dữ liệu phân cấp như Quốc gia → Thành phố hoặc Kênh → Chiến dịch.|
|02|A|sort_index() sắp xếp từ cấp ngoài vào cấp trong theo thứ tự tăng dần.|
|03|A|reset_index() đưa các cấp chỉ số trở lại thành cột dữ liệu.|
|04|A|left join giữ nguyên mọi dòng của bảng trái.|
|05|A|inner join sẽ làm rơi giao dịch có campaign_id là NaN và làm hụt doanh thu.|
|06|A|concat xếp chồng các bảng cùng cấu trúc, còn merge đối chiếu khóa giữa các bảng.|
|07|A|stack() nén các cột vào chỉ số hàng, tạo cấu trúc dài.|
|08|A|Dạng Dài giúp groupby, lọc và vẽ biểu đồ nhất quán; chỉ xoay sang Rộng khi trình bày báo cáo.|
|09|A|Đặt tên cấp chỉ số là Nam rồi groupby theo level="Nam".|
|10|A|keys gắn nhãn nguồn cho từng bảng con trong MultiIndex kết quả.|

## Lời giải thực hành

### Thực hành 01

```python
import pandas as pd
df = pd.DataFrame({'Khu':['Bắc','Nam','Bắc'],'CuaHang':['HN01','SG01','HN02'],'DoanhThu':[45,62,38]})
m = df.set_index(['Khu','CuaHang'])
print(list(m.index.names))
```

### Thực hành 02

```python
import pandas as pd
df = pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})
df_sorted = df.set_index(['Country','City']).sort_index()
print(df_sorted.index.tolist())
```

### Thực hành 03

```python
import pandas as pd
idx = pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')], names=['Channel','Campaign'])
df = pd.DataFrame({'Spend':[120,180,900]}, index=idx)
sum_df = df.groupby(level='Channel')['Spend'].sum()
print(sum_df.to_dict())
```

### Thực hành 04

```python
import pandas as pd
left = pd.DataFrame({'key':['A','B','C'],'val':[1,2,3]})
right = pd.DataFrame({'key':['B','D'],'tag':['x','y']})
m = pd.merge(left, right, on='key', how='outer')
print(len(m))
```

### Thực hành 05

```python
import pandas as pd
tx = pd.DataFrame({'id':[1,2,3],'cid':['C1',None,'C2'],'amt':[50,40,60]})
cmp = pd.DataFrame({'cid':['C1','C2'],'ch':['Email','FB']})
res = pd.merge(tx, cmp, on='cid', how='left')
print(len(res), int(res['amt'].sum()))
```

### Thực hành 06

```python
import pandas as pd
a = pd.DataFrame({'Ten':['An']})
b = pd.DataFrame({'Ten':['Bình']})
c = pd.concat([a, b], axis=0, keys=['N1','N2'], names=['Nguon'])
print(c.index.get_level_values('Nguon').tolist())
```

### Thực hành 07

```python
import pandas as pd
df = pd.DataFrame({'Mon':['Trà','Cà phê'],'T1':[10,20],'T2':[15,25]}).set_index('Mon')
long_s = df.stack()
print(len(long_s))
```

### Thực hành 08

```python
import pandas as pd
tidy = pd.DataFrame({'Khu':['Bắc','Bắc','Nam','Nam'],'Nam':['2022','2023','2022','2023'],'SoDon':[10,14,12,18]})
wide = tidy.set_index(['Khu','Nam'])['SoDon'].unstack()
print(wide.columns.tolist())
```

### Thực hành 09

```python
import pandas as pd
df = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[100,80],'2022':[120,100]}).set_index('Linh_vuc')
df_long = df.stack()
df_long.index = df_long.index.set_names(['Linh_vuc','Nam'])
print(df_long.groupby(level='Nam').mean().to_dict())
```

### Thực hành 10

```python
import pandas as pd
a = pd.DataFrame({'2023':[10]}, index=['X'])
b = pd.DataFrame({'2023':[20]}, index=['Y'])
c = pd.concat([a, b], keys=['N1','N2'], names=['Nhom','Muc'])
print(c.groupby(level='Nhom')['2023'].sum().to_dict())
```

## Đáp án tổng kết

| Câu | Đáp án |
|---|---|
|1|A|
|2|A|
|3|A|
|4|A|
|5|A|
|6|A|
|7|A|
|8|A|
