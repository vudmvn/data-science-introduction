# Bài 6 · Làm sạch và chuẩn bị dữ liệu

[Bài giảng tương tác](bai-6-bai-giang-tuong-tac.html) · [Slide PDF](<Bài 6_Làm sạch và chuẩn bị dữ liệu.pdf>) · [Quiz](bai-6-quiz-tu-cham.md) · [Bài tập](bai-6-bai-tap-tu-lam.md)

NeuTech Coffee gộp dữ liệu đơn hàng từ nhiều cửa hàng. Trước khi báo cáo doanh thu hoặc huấn luyện mô hình, hãy kiểm tra ô thiếu, bản ghi lặp và thang đo các cột số.

Sau bài học, bạn có thể giải thích vì sao dữ liệu bị thiếu, chọn quy tắc điền hoặc loại, xác định bản ghi trùng theo khóa nghiệp vụ, tính Min–Max và Z-score, rồi kiểm tra kết quả trước khi dùng dữ liệu cho báo cáo hoặc mô hình.

| Mục | PDF tr. | Mã Python |
|---|---|---|
|01. Nhận diện dữ liệu thiếu|1–5|3 ví dụ + 1 thực hành|
|02. Kiểm kê ô thiếu|6–8|3 ví dụ + 1 thực hành|
|03. Loại bỏ có kiểm soát|9–11|3 ví dụ + 1 thực hành|
|04. Điền bằng thống kê|12–14|3 ví dụ + 1 thực hành|
|05. Điền theo thứ tự thời gian|15|3 ví dụ + 1 thực hành|
|06. Phát hiện trùng lặp|16–20|3 ví dụ + 1 thực hành|
|07. Loại trùng và giữ bản ghi|21|3 ví dụ + 1 thực hành|
|08. Min–Max Scaling|22–26|3 ví dụ + 1 thực hành|
|09. Z-score Standardization|27–29|3 ví dụ + 1 thực hành|
|10. Quy trình chuẩn bị dữ liệu|30–34|6 ví dụ + 1 thực hành|

## MỤC 01/10 · Nhận diện dữ liệu thiếu (PDF tr. 1–5)

Giá trị nào phải quy đổi trước khi isna() nhận là thiếu?

> 💡 Dữ liệu thiếu là giá trị không được ghi lại hoặc không tồn tại. Slide nêu NaN, NULL, None, chuỗi rỗng và mã sentinel như -999. Trong Pandas, None và NaN thường được isna() nhận diện; chuỗi rỗng và -999 cần quy tắc riêng.

Nguồn thiếu có thể là biểu mẫu bỏ trống, lỗi thu thập, ghép bảng không khớp, cột mới không có dữ liệu lịch sử hoặc giá trị không áp dụng.

Nếu bỏ dòng thiếu theo một quy luật, tập còn lại có thể thiên lệch. Điền sai cũng có thể làm méo phân phối và quan hệ giữa các biến.

### Dữ liệu thiếu, giá trị bằng 0 và lỗi nhập liệu

Mỗi dòng trong bảng bán hàng có thể đại diện cho một đơn hoặc một món trong đơn. Trước khi đổi dữ liệu, hãy xác định đơn vị của dòng, kiểu dữ liệu của cột và trường nào bắt buộc. Cùng một dấu gạch ngang có thể là mã thiếu ở cột số ly nhưng là nội dung hợp lệ ở cột ghi chú.

| Tình huống | Ví dụ ở NeuTech Coffee | Xử lý ban đầu |
| --- | --- | --- |
| Đã có ký hiệu thiếu | `None`, `NaN`, `pd.NA`, `NaT` trong cột ngày | Dùng `isna()` để phát hiện |
| Mã thiếu do nguồn quy định | `-999` ở cột số ly, chuỗi chỉ chứa dấu cách | Quy đổi trong đúng cột sau khi kiểm tra tài liệu nguồn |
| Giá trị hợp lệ | Phí vận chuyển bằng 0 vì khách tự đến lấy | Giữ nguyên |
| Không áp dụng | Đơn mua tại quầy không có địa chỉ giao hàng | Giữ trạng thái không áp dụng hoặc ghi rõ lý do |
| Lỗi định dạng | Số ly được nhập là “hai” | Tách để đối soát với nguồn |

`isna()` kiểm tra trạng thái thiếu theo kiểu dữ liệu. So sánh `x == np.nan` không thay thế được phép kiểm tra này. Chuỗi `"NULL"` còn trong DataFrame vẫn là văn bản nếu chưa được trình đọc hoặc quy tắc nhập liệu chuyển đổi.

> 💼 **NeuTech Coffee** · Nếu máy POS của một cửa hàng tắt giữa ca, dữ liệu thiếu tập trung theo cửa hàng và khung giờ. Hãy đối chiếu nhật ký POS trước khi dùng các giao dịch còn lại để ước lượng doanh thu.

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

**Đọc kết quả.** Pandas đánh dấu hai phần tử thiếu là None và NaN. Chuỗi rỗng và mã −999 vẫn mang giá trị cho tới khi được quy đổi.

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

**Đọc kết quả.** Sau khi quy đổi chuỗi rỗng và mã −999, số ô thiếu tăng lên 3. Quy tắc này chỉ áp dụng cho cột đã xác minh mã nguồn.

### Ví dụ mở rộng 01 · Chuẩn hóa ký hiệu thiếu và giữ dấu vết lỗi nhập

```python
import pandas as pd

goc = pd.Series([" 2 ", "", "-999", "0", "hai", None], dtype="string")
ky_hieu = goc.str.strip().replace({"": pd.NA, "-999": pd.NA})
so_ly = pd.to_numeric(ky_hieu, errors="coerce")
loi_nhap = ky_hieu.notna() & so_ly.isna()
print("Số ly:", so_ly.astype("Int64").tolist())
print("Lỗi cần kiểm tra:", goc[loi_nhap].tolist())
```

**Kết quả in ra (Output):**

```text
Số ly: [2, <NA>, <NA>, 0, <NA>, <NA>]
Lỗi cần kiểm tra: ['hai']
```

**Đọc kết quả.** Đoạn mã giữ 0 và phân biệt các ô vốn thiếu với chuỗi “hai” vừa bị chuyển thành NA. Chỉ kiểm tra `so_ly.isna()` sau khi ép kiểu sẽ gộp hai nhóm này.

> ⚠️ Không tự động coi 0 là thiếu: doanh thu 0 có thể hợp lệ.

> 📌 **Thực hành 01** · Quy đổi hai mã thiếu trong cột số ly, rồi đếm số ô thiếu. Kết quả cần là 3. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

s = pd.Series([5, "", None, -999, 0])
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 01:**

```python
import pandas as pd

s = pd.Series([5, "", None, -999, 0])
ket_qua = int(s.replace({"": pd.NA, -999: pd.NA}).isna().sum())
print(ket_qua)
```

**Kết quả in ra:** `3`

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

### Đọc bảng kiểm kê theo cột, theo dòng và theo nhóm

Ma trận từ `df.isna()` có một ô Boolean ứng với mỗi ô trong bảng gốc. Cộng `True` như cộng 1. Trước khi tính tỷ lệ, hãy nêu rõ mẫu số là số dòng, số ô hay số dòng của từng cửa hàng.

| Câu hỏi | Biểu thức | Diễn giải |
| --- | --- | --- |
| Cột nào thiếu nhiều nhất? | `df.isna().sum()` | Số ô thiếu trong mỗi cột |
| Tỷ lệ ô thiếu ở mỗi cột? | `df.isna().mean().mul(100)` | Phần trăm trên số dòng của bảng |
| Dòng nào thiếu trường thiết yếu? | `df[cot_can].isna().any(axis=1)` | Một cờ cho mỗi dòng |
| Một dòng thiếu bao nhiêu ô? | `df.isna().sum(axis=1)` | Dùng để kiểm tra quy tắc loại nhiều ô thiếu |
| Có bao nhiêu ô thiếu trong toàn bảng? | `df.isna().sum().sum()` | Một dòng có thể đóng góp nhiều ô |

`df.info()` giúp đọc kiểu cột và số ô có dữ liệu. Dùng `df.info(show_counts=True)` nếu cần buộc hiển thị số lượng trên bảng lớn. Báo cáo thiếu nên ghi cả số dòng và tỷ lệ, vì 10 đơn thiếu giá ở cửa hàng có 20 đơn có ý nghĩa khác 10 đơn thiếu giá trên 2.000 đơn.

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

**Đọc kết quả.** Gia và Khu mỗi cột thiếu một ô. Ma không thiếu. Cộng các số đếm được 2 ô thiếu.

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

**Đọc kết quả.** Hai ô thiếu nằm trên cùng dòng B. Vì vậy kết quả của phép đếm theo dòng là 1.

### Ví dụ mở rộng 01 · Đếm độ phủ dữ liệu theo cửa hàng

```python
import pandas as pd

df = pd.DataFrame({
    "CuaHang": ["A", "A", "B", "B", "B"],
    "Gia": [25, 30, None, None, 20],
    "Kenh": ["POS", None, None, "App", "POS"],
})
thieu = df[["Gia", "Kenh"]].isna()
print("Ô thiếu:", thieu.sum().to_dict())
print("Dòng có thiếu:", int(thieu.any(axis=1).sum()))
ty_le = thieu["Gia"].groupby(df["CuaHang"]).mean().mul(100)
print("% thiếu giá theo cửa hàng:", ty_le.round(1).to_dict())
```

**Kết quả in ra (Output):**

```text
Ô thiếu: {'Gia': 2, 'Kenh': 2}
Dòng có thiếu: 3
% thiếu giá theo cửa hàng: {'A': 0.0, 'B': 66.7}
```

**Đọc kết quả.** Có 4 ô thiếu trên 3 dòng. Cửa hàng A không thiếu giá, còn B thiếu giá ở 2/3 đơn. Báo cáo theo nhóm chỉ ra nơi cần kiểm tra nguồn.

> ⚠️ Đếm ô thiếu theo cột trước khi điền hay xóa.

> 📌 **Thực hành 02** · Đếm tổng ô thiếu trên hai cột Gia và Khu. Kết quả cần là 3. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B"], "Gia": [20, None], "Khu": [None, None]})
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 02:**

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B"], "Gia": [20, None], "Khu": [None, None]})
ket_qua = int(df[["Gia", "Khu"]].isna().sum().sum())
print(ket_qua)
```

**Kết quả in ra:** `3`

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

### Chọn hàng hay cột, chọn điều kiện và đo phần bị loại

Dùng `dropna` sau khi biết dòng bị bỏ thực sự cản trở mục tiêu nào. Đơn thiếu địa chỉ giao hàng có thể không dùng được để điều phối giao nhận nhưng vẫn tính doanh thu nếu giá đã xác nhận. Giữ một bảng giao dịch cần bổ sung để không đánh đồng số dòng đưa vào báo cáo với số dòng nguồn.

| Muốn giữ lại | Lệnh mẫu | Cần kiểm tra |
| --- | --- | --- |
| Dòng đủ tất cả trường | `df.dropna()` | Có thể bỏ quá nhiều khi bảng có cột tùy chọn |
| Dòng có ít nhất một ô có dữ liệu | `df.dropna(how="all")` | Dòng có mã nhưng thiếu các trường khác vẫn còn |
| Cột không thiếu ô nào | `df.dropna(axis=1)` | Có thể xóa cả cột thiết yếu |
| Dòng có mã và giá | `df.dropna(subset=["Ma", "Gia"])` | Chỉ hai cột này quyết định giữ hay bỏ |
| Dòng có ít nhất 3 ô có dữ liệu | `df.dropna(thresh=3)` | `thresh` đếm ô có dữ liệu. Không truyền cùng `how` |

Với `k` cột đang xét và quy tắc “bỏ từ `m` ô thiếu trở lên”, ngưỡng giữ là `thresh=k-m+1`. Chẳng hạn 5 cột và bỏ từ 2 ô thiếu thì phải có ít nhất 4 ô có dữ liệu.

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

**Đọc kết quả.** Chỉ yêu cầu đủ mã và giá thì giữ A và C. Yêu cầu đủ 3 cột thì C bị loại vì thiếu Khu.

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

**Đọc kết quả.** Mặc định giữ 1 dòng đủ 3 ô. Với `how="all"` hoặc `thresh=2`, giữ 2 dòng. Dòng B đủ mã và khu, dòng cuối không đủ điều kiện.

### Ví dụ mở rộng 01 · Tách đơn cần đối soát và kiểm tra mức mất dữ liệu

```python
import pandas as pd

df = pd.DataFrame({
    "Ma": ["A1", "B1", "B2", "B3"],
    "CuaHang": ["A", "B", "B", "B"],
    "Gia": [25, None, 30, None],
    "GhiChu": [None, None, "Giao tại quầy", None],
})
can = ["Ma", "Gia"]
bao_cao = df.dropna(subset=can)
cho_kiem_tra = df[df[can].isna().any(axis=1)]
print("Giữ:", bao_cao["Ma"].tolist())
print("Cần đối soát:", cho_kiem_tra["Ma"].tolist())
print("Số dòng mất theo cửa hàng:", cho_kiem_tra["CuaHang"].value_counts().to_dict())
```

**Kết quả in ra (Output):**

```text
Giữ: ['A1', 'B2']
Cần đối soát: ['B1', 'B3']
Số dòng mất theo cửa hàng: {'B': 2}
```

**Đọc kết quả.** A1 vẫn vào báo cáo dù thiếu ghi chú. Hai dòng bị loại đều thuộc B. Tổng doanh thu từ bảng đã lọc chỉ phản ánh các đơn có giá đã ghi nhận.

> ⚠️ So sánh số hàng và phân phối khách trước và sau khi xóa.

> 📌 **Thực hành 03** · Giữ các đơn có mã và có giá. Kết quả cần là ['A', 'C']. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B", "C", None], "Gia": [20, None, 30, 40]})
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 03:**

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B", "C", None], "Gia": [20, None, 30, 40]})
ket_qua = df.dropna(subset=["Ma", "Gia"])["Ma"].tolist()
print(ket_qua)
```

**Kết quả in ra:** `['A', 'C']`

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

### Điền theo ý nghĩa cột và lượng thông tin đang có

Điền khuyết tạo một giá trị ước tính hoặc một nhãn quy ước. Giữ cờ như `Gia_da_dien` khi cần phân biệt số đo với giá trị ước tính. Nếu cột dùng để tính doanh thu thực tế, hãy xác minh giá từ hóa đơn trước khi cộng, dù mô hình có thể nhận giá đã điền.

| Lựa chọn | Khi phù hợp | Hệ quả cần quan sát |
| --- | --- | --- |
| Giá trị cố định | Quy định khuyến mãi để trống là 0, hoặc còn thiếu thì gắn nhãn “Chưa rõ” | Mã thay thế phải có nghĩa thống nhất |
| Mean | Cột số tương đối cân đối, ít giá trị cực lớn | Giá trị rất lớn hoặc rất nhỏ có thể kéo mean |
| Median | Cột số lệch, chẳng hạn số tiền mỗi đơn | Giá điền có thể tập trung quá nhiều ở giữa |
| Mode | Cột phân loại có một mức phổ biến rõ | Nếu có nhiều mode, xác định cách chọn và ghi lại |
| Dự đoán từ cột khác | Trường quan trọng, có đủ dữ liệu đối chiếu | Đánh giá sai số và giữ dấu vết giá trị ước tính |

`df.fillna({"PhiShip": 0, "Kenh": "Chưa rõ"})` áp dụng quy tắc theo từng cột. Cột hoàn toàn thiếu không có median hay mode hữu ích. Kiểm tra `mode().empty` trước khi lấy phần tử đầu, hoặc để ô chưa điền và đưa ra danh sách cần xác minh.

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

**Đọc kết quả.** Giá 100 kéo mean lên 47,33, nhưng median vẫn là 22. Sau khi điền, ô trống lấy mức 22.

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

**Đọc kết quả.** Bắc xuất hiện hai lần nên là mode duy nhất. Ô thiếu nhận Bắc trong ví dụ này.

### Ví dụ mở rộng 01 · Điền trung vị theo cửa hàng, có phương án dự phòng

```python
import pandas as pd

df = pd.DataFrame({
    "CuaHang": ["A", "A", "A", "B", "B", "C"],
    "Gia": [20, 24, None, 40, None, None],
})
gia = df["Gia"]
trung_vi_nhom = df.groupby("CuaHang")["Gia"].transform("median")
df["Gia_da_dien"] = gia.isna()
df["Gia"] = gia.fillna(trung_vi_nhom).fillna(gia.median())
print("Giá:", df["Gia"].tolist())
print("Giá ước tính:", df.loc[df["Gia_da_dien"], "Gia"].tolist())
```

**Kết quả in ra (Output):**

```text
Giá: [20.0, 24.0, 22.0, 40.0, 40.0, 24.0]
Giá ước tính: [22.0, 40.0, 24.0]
```

**Đọc kết quả.** A lấy 22, B lấy 40 và C dùng trung vị toàn bảng là 24 vì không có quan sát nào trong nhóm. Trong thực tế, nên quy định số quan sát tối thiểu trước khi tin vào thống kê theo nhóm.

> ⚠️ mode() có thể có nhiều giá trị cùng tần suất; cần quy tắc khi hòa.

> 📌 **Thực hành 04** · Điền ô thiếu bằng median của các giá đã ghi nhận. Kết quả cần là [20.0, 30.0, 25.0]. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

s = pd.Series([20, 30, None])
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 04:**

```python
import pandas as pd

s = pd.Series([20, 30, None])
ket_qua = s.fillna(s.median()).tolist()
print(ket_qua)
```

**Kết quả in ra:** `[20.0, 30.0, 25.0]`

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

### Tôn trọng thứ tự thời gian và ranh giới giữa các nhóm

`ffill` phù hợp với thuộc tính được coi là giữ nguyên đến lần cập nhật tiếp theo, chẳng hạn giá niêm yết của một món tại một cửa hàng. Nếu đang phân tích lượng bán theo ngày, dùng lượng bán hôm qua để điền hôm nay cần một giả định khác và có thể làm sai tổng.

1. Sắp xếp theo khóa của chuỗi, ví dụ cửa hàng và mã món, rồi theo thời điểm.
2. Quyết định cách xử lý hai bản ghi cùng thời điểm trước khi lan giá trị.
3. Điền trong từng nhóm. Dùng `limit` nếu chỉ được điền một số ô trống liên tiếp.
4. Đếm phần còn thiếu và kiểm tra thời gian đã trôi qua. Trên chuỗi không đều, `limit=1` nghĩa là một dòng, có thể cách lần quan sát trước nhiều ngày.

`bfill` dùng lần quan sát phía sau và hữu ích khi đối soát lịch sử nếu nghiệp vụ cho phép. Để dự báo tại thời điểm T, chỉ dùng thông tin có sẵn đến T. Ngay cả `ffill` cũng cần kiểm tra nguồn quan sát thực sự đã xuất hiện tại thời điểm dự báo.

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

**Đọc kết quả.** Hai ô giữa nhận 10 khi lấy quan sát đã biết trước đó, hoặc 40 khi lấy quan sát phía sau.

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

**Đọc kết quả.** Giá 10 được truyền trong nhóm A. Ô đầu nhóm B vẫn thiếu vì chưa có quan sát trước đó của B.

### Ví dụ mở rộng 01 · Sắp xếp ca bán, điền một lần trong từng cửa hàng

```python
import pandas as pd

df = pd.DataFrame({
    "CuaHang": ["A", "B", "A", "B", "A"],
    "Ca": [3, 1, 1, 2, 2],
    "GiaNiemYet": [None, None, 25, 40, None],
})
theo_ca = df.sort_values(["CuaHang", "Ca"]).copy()
theo_ca["GiaMoi"] = theo_ca.groupby("CuaHang")["GiaNiemYet"].ffill(limit=1)
print("Giá theo thứ tự đã sắp:", theo_ca["GiaMoi"].astype("Int64").tolist())
print("Còn thiếu:", int(theo_ca["GiaMoi"].isna().sum()))
```

**Kết quả in ra (Output):**

```text
Giá theo thứ tự đã sắp: [25, 25, <NA>, <NA>, 40]
Còn thiếu: 2
```

**Đọc kết quả.** Ca 2 của A lấy giá 25. Ca 3 của A vượt giới hạn, còn ca 1 của B chưa có giá trước đó. Cả hai vẫn được ghi nhận là thiếu.

> ⚠️ bfill có thể đưa thông tin tương lai về quá khứ.

> 📌 **Thực hành 05** · Điền giá cho tối đa một ca thiếu liên tiếp bằng giá gần nhất đã biết. Kết quả cần là [10, 10, <NA>, 30]. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

s = pd.Series([10, None, None, 30], dtype="Int64")
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 05:**

```python
import pandas as pd

s = pd.Series([10, None, None, 30], dtype="Int64")
ket_qua = s.ffill(limit=1).tolist()
print(ket_qua)
```

**Kết quả in ra:** `[10, 10, <NA>, 30]`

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

### Tách bản sao chính xác khỏi cặp bản ghi cần xác minh

Trước khi so trùng, xác định **một dòng là gì**. Với bảng đầu hóa đơn, khóa có thể là cửa hàng, ngày và mã đơn. Với bảng chi tiết hóa đơn, cần thêm mã dòng. Khách mua hai ly Latte ở hai giao dịch khác nhau vẫn có thể tạo hai dòng giống nhau ở cột khách và món.

| Cách dò | Kết quả dùng để làm gì? |
| --- | --- |
| `df.duplicated()` | Tìm bản sao giống nhau trên các cột của bảng, đánh dấu từ lần xuất hiện thứ hai |
| `df.duplicated(subset=khoa)` | Tìm dòng lặp theo khóa đang xét dù các cột khác có thể khác nhau |
| `df.duplicated(subset=khoa, keep=False)` | Lấy mọi dòng trong nhóm để xem cả dòng đầu và các bản sao |
| `str.strip()` và `str.casefold()` | Chuẩn hóa khóa đối chiếu tên, giữ nguyên cột tên gốc để kiểm tra |

Bản ghi lặp có thể đến từ nhập tệp hai lần, gửi biểu mẫu lại hoặc nối bảng một-nhiều làm nhân bản dòng. Sau một phép nối, kiểm tra số dòng và tính duy nhất của khóa. Chỉ dùng `merge(validate="one_to_one")` khi cả hai bảng được kỳ vọng có đúng một dòng cho mỗi khóa.

> 💼 **NeuTech Coffee** · “Minh” và “ minh ” sau chuẩn hóa có thể là cùng tên. Hãy đối chiếu mã khách hoặc thời điểm và mã giao dịch trước khi kết luận hai đơn là một. Các dòng thiếu thành phần của khóa cần được xem riêng.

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

**Đọc kết quả.** Hai dòng A1 và A3 có cùng khách và món. Cờ True chỉ xuất hiện ở A3. Điều này giúp khoanh cặp cần kiểm tra, chưa chứng minh là cùng giao dịch.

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

**Đọc kết quả.** Tên “Minh” và “minh ” cho cùng khóa sau khi bỏ dấu cách và chuẩn hóa hoa thường. Dòng Lan vẫn thuộc nhóm khác.

### Ví dụ mở rộng 01 · Đếm bản sao dư và xem toàn bộ nhóm trùng

```python
import pandas as pd

df = pd.DataFrame({
    "CuaHang": ["A", "A", "B", "A"],
    "MaDon": ["01", "01", "01", "02"],
    "Tien": [25, 25, 40, 25],
})
khoa = ["CuaHang", "MaDon"]
du_thua = df.duplicated(subset=khoa)
ca_nhom = df.duplicated(subset=khoa, keep=False)
print("Số bản sao dư:", int(du_thua.sum()))
print("Chỉ số cần đối chiếu:", df.index[ca_nhom].tolist())
print("Số đơn theo khóa:", len(df) - int(du_thua.sum()))
```

**Kết quả in ra (Output):**

```text
Số bản sao dư: 1
Chỉ số cần đối chiếu: [0, 1]
Số đơn theo khóa: 3
```

**Đọc kết quả.** Đơn 01 ở A và đơn 01 ở B là hai đơn riêng. Nhóm trùng tại A có hai dòng nhưng chỉ có một dòng dư. Hai cách đếm trả lời hai câu hỏi khác nhau.

> ⚠️ Cùng khách mua cùng món hai lần vẫn có thể là hai đơn thật.

> 📌 **Thực hành 06** · Đánh dấu mọi dòng có khóa CuaHang, MaDon lặp. Kết quả cần là [True, False, True]. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

df = pd.DataFrame({"CuaHang": ["A", "B", "A"], "MaDon": ["01", "01", "01"]})
khoa = ["CuaHang", "MaDon"]
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 06:**

```python
import pandas as pd

df = pd.DataFrame({"CuaHang": ["A", "B", "A"], "MaDon": ["01", "01", "01"]})
khoa = ["CuaHang", "MaDon"]
ket_qua = df.duplicated(subset=khoa, keep=False).tolist()
print(ket_qua)
```

**Kết quả in ra:** `[True, False, True]`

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

### Chọn bản ghi giữ lại theo bằng chứng

`keep="first"` và `keep="last"` xét theo thứ tự hiện tại của DataFrame. Muốn giữ bản đã cập nhật gần nhất, chuyển ngày giờ về đúng kiểu, sắp xếp và giải quyết trường hợp đồng hạng bằng quy tắc nguồn đáng tin cậy. Bản ghi đến cuối trong một tệp chưa chắc là bản mới nhất.

| Tình huống | Cách giữ bản ghi |
| --- | --- |
| Nạp lại cùng một tệp | Giữ một bản của dòng giống hệt |
| Bản cập nhật từ hệ thống nguồn | Giữ phiên bản có thời điểm hoặc số phiên bản mới nhất đã xác minh |
| Cùng khóa, số tiền khác nhau và chưa rõ nguyên nhân | Tách cả nhóm để đối soát, tránh chọn tùy ý |
| Thiếu mã giao dịch | Tìm thông tin bổ sung. Tránh gộp nhiều đơn chưa có mã thành một |

`keep=False` trên `drop_duplicates` loại toàn bộ các dòng thuộc nhóm xuất hiện nhiều lần. Nếu mục tiêu là giữ một đơn để tính doanh thu, lựa chọn này sẽ làm mất cả đơn. Lưu danh sách mã dòng bị loại và kiểm tra tổng tiền trước, sau để thấy hậu quả của quy tắc.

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

**Đọc kết quả.** Giữ đầu chọn A và B, giữ cuối chọn B và C. Ví dụ dùng tên món để minh họa, đơn thực tế cần khóa giao dịch.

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

**Đọc kết quả.** Với `keep=False` chỉ còn B vì món Sữa xuất hiện một lần. Theo quy tắc giữ đầu, chỉ loại một dòng.

### Ví dụ mở rộng 01 · Giữ bản cập nhật mới nhất và lưu các dòng bị thay thế

```python
import pandas as pd

df = pd.DataFrame({
    "Dong": ["r1", "r2", "r3", "r4"],
    "MaDon": ["A01", "A01", "B01", "A01"],
    "CapNhat": ["2026-01-04 10:15", "2026-01-04 09:00",
               "2026-01-04 10:00", "2026-01-04 09:30"],
    "Tien": [45, 25, 30, 35],
})
ordered = df.assign(CapNhat=pd.to_datetime(df["CapNhat"])).sort_values("CapNhat")
thay_the = ordered.duplicated(subset=["MaDon"], keep="last")
print("Dòng giữ:", ordered.loc[~thay_the, "Dong"].tolist())
print("Dòng bị thay:", ordered.loc[thay_the, "Dong"].tolist())
print("Tổng của bản giữ:", int(ordered.loc[~thay_the, "Tien"].sum()))
```

**Kết quả in ra (Output):**

```text
Dòng giữ: ['r3', 'r1']
Dòng bị thay: ['r2', 'r4']
Tổng của bản giữ: 75
```

**Đọc kết quả.** Bản r1 nằm đầu tệp nhưng có thời điểm mới nhất của đơn A01. Sau đối soát, mỗi đơn còn một phiên bản, tổng tiền là 75 đơn vị.

> ⚠️ Không bỏ trùng trên cột món đơn lẻ trong dữ liệu thật.

> 📌 **Thực hành 07** · Trong bảng đã sắp theo phiên bản tăng dần, giữ dòng cuối của mỗi mã đơn. Kết quả cần là [2, 3]. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

df = pd.DataFrame({"MaDon": ["A", "B", "A"], "PhienBan": [1, 2, 3]})
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 07:**

```python
import pandas as pd

df = pd.DataFrame({"MaDon": ["A", "B", "A"], "PhienBan": [1, 2, 3]})
ket_qua = df.drop_duplicates(subset=["MaDon"], keep="last")["PhienBan"].tolist()
print(ket_qua)
```

**Kết quả in ra:** `[2, 3]`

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

### Đọc công thức, diễn giải khoảng và xử lý biên

Một cột ngàn đồng và một cột số ly có độ lớn khác nhau. Với thuật toán dựa trên khoảng cách như KNN, độ chênh trên cột có thang lớn dễ lấn át các cột khác. Min–Max biến đổi mỗi cột riêng theo công thức **(x − min) / (max − min)**. Khi muốn khoảng [a, b], nhân kết quả với (b − a) rồi cộng a.

| Điểm gốc | Hiệu so với min = 30 | Chia cho 70 | Giá trị gần đúng |
| --- | --- | --- | --- |
| 30 | 0 | 0/70 | 0,00 |
| 50 | 20 | 20/70 | 0,29 |
| 70 | 40 | 40/70 | 0,57 |
| 90 | 60 | 60/70 | 0,86 |
| 100 | 70 | 70/70 | 1,00 |

Phép biến đổi giữ thứ tự và quan hệ tuyến tính khi cột có khoảng biến thiên dương. Một giá trị cực lớn làm khoảng kéo dài, vì vậy phần lớn quan sát có thể bị dồn sát nhau. Nếu `max == min`, không chia trực tiếp. `MinMaxScaler` đưa các giá trị trên tập fit của cột hằng về cận dưới. Với dữ liệu mới ngoài khoảng đã học, `clip=True` có thể chặn đầu ra tại cận đã chọn nhưng cũng che mất độ lớn vượt ngưỡng.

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

**Đọc kết quả.** Điểm thấp nhất thành 0, điểm cao nhất thành 1. Khoảng cách 20 điểm giữa 30 và 50 tương ứng 20/70 trên thang mới.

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

**Đọc kết quả.** Kết quả từ thư viện khớp phép tính tay. `df[["Diem"]]` giữ đầu vào dạng bảng hai chiều gồm một cột.

### Ví dụ mở rộng 01 · Dùng cùng min và max cho dữ liệu mới

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

train = pd.DataFrame({"Diem": [30, 50, 100], "SoLanThi": [1, 1, 1]})
test = pd.DataFrame({"Diem": [20, 110], "SoLanThi": [1, 1]})
scaler = MinMaxScaler().fit(train)
print("Min đã học:", scaler.data_min_.tolist())
print("Max đã học:", scaler.data_max_.tolist())
print("Tập mới:", scaler.transform(test).round(2).tolist())
```

**Kết quả in ra (Output):**

```text
Min đã học: [30.0, 1.0]
Max đã học: [100.0, 1.0]
Tập mới: [[-0.14, 0.0], [1.14, 0.0]]
```

**Đọc kết quả.** Điểm 20 dưới cận huấn luyện nên thành −0,14. Điểm 110 vượt cận nên thành 1,14. Cột SoLanThi hằng trên tập fit và các giá trị mới vẫn là 1, nên cột này nhận 0.

> ⚠️ Giá trị mới ngoài khoảng fit có thể vượt [0,1].

> 📌 **Thực hành 08** · Tính điểm Min–Max của 70 khi min = 30, max = 100, làm tròn hai chữ số. Kết quả cần là 0.57. Thay dấu ... rồi chạy lại.

```python
x, min_fit, max_fit = 70, 30, 100
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 08:**

```python
x, min_fit, max_fit = 70, 30, 100
ket_qua = round((x - min_fit) / (max_fit - min_fit), 2)
print(ket_qua)
```

**Kết quả in ra:** `0.57`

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

### Diễn giải khoảng cách đến trung bình và chọn thang đo

Tính z-score qua hai bước: trừ trung bình để đặt tâm về 0, rồi chia độ lệch chuẩn để đo theo đơn vị độ lệch chuẩn. Với 5 điểm của slide, tổng bình phương khoảng cách đến 68 là 3.280. Nếu dùng quy ước tổng thể, phương sai bằng 3.280/5 = 656 và độ lệch chuẩn xấp xỉ 25,61. Giá trị 100 có z xấp xỉ 1,25 khi làm tròn hai chữ số.

| Điểm gốc | Hiệu so với mean = 68 | Z-score gần đúng |
| --- | --- | --- |
| 30 | −38 | −1,48 |
| 50 | −18 | −0,70 |
| 70 | 2 | 0,08 |
| 90 | 22 | 0,86 |
| 100 | 32 | 1,25 |

Z âm nằm dưới trung bình, z dương nằm trên trung bình. Mean gần 0 và độ lệch chuẩn bằng 1 chỉ được kỳ vọng trên tập fit và với cột có phương sai dương. `StandardScaler` dùng `ddof=0`. `Series.std()` của Pandas mặc định dùng `ddof=1`. Với cột hằng, scaler vẫn trừ trung bình nhưng dùng hệ số chia 1.

| Khi cần | Cách cân nhắc |
| --- | --- |
| Khoảng [0, 1] trên tập fit | Min–Max. Kiểm tra ảnh hưởng của hai giá trị cực biên |
| Thang đo theo đơn vị độ lệch chuẩn | Z-score. Kiểm tra ngoại lệ kéo mean và std |
| Cột số lệch mạnh và có ngoại lệ hợp lệ | Có thể cân nhắc `RobustScaler`, dùng trung vị và khoảng tứ phân vị mặc định |
| Mô hình cây quyết định | Thường có thể giữ thang gốc vì điều kiện tách dựa trên thứ tự giá trị |

> ⚠️ **Đọc đúng z-score** · Z-score giữ dạng phân phối khi co giãn. Không suy ra dữ liệu có phân phối chuẩn hoặc tự động xóa mọi đơn trên 3 độ lệch chuẩn. Một đơn lớn có thể là hợp đồng hợp lệ.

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

**Đọc kết quả.** Mean là 68 và std tổng thể làm tròn là 25,61. Điểm 70 hơi cao hơn mean nên có z dương nhỏ.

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

**Đọc kết quả.** `StandardScaler` cho cùng kết quả với phép tính tay. Dùng cùng `ddof=0` khi kiểm tra độ lệch chuẩn của kết quả.

### Ví dụ mở rộng 01 · So sánh quy ước độ lệch chuẩn và kiểm tra cột hằng

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler

df = pd.DataFrame({"Diem": [30, 50, 70, 90, 100], "SoLanThi": [1] * 5})
z = pd.DataFrame(StandardScaler().fit_transform(df), columns=df.columns)
print("Mean:", round(df["Diem"].mean(), 2))
print("Std tổng thể:", round(df["Diem"].std(ddof=0), 2))
print("Std mẫu:", round(df["Diem"].std(ddof=1), 2))
print("Std sau chuẩn hóa:", z.std(ddof=0).round(2).to_dict())
```

**Kết quả in ra (Output):**

```text
Mean: 68.0
Std tổng thể: 25.61
Std mẫu: 28.64
Std sau chuẩn hóa: {'Diem': 1.0, 'SoLanThi': 0.0}
```

**Đọc kết quả.** Độ lệch chuẩn tổng thể là 25,61, còn độ lệch chuẩn mẫu là 28,64. Sau biến đổi, Diem có độ lệch chuẩn tổng thể 1. SoLanThi vẫn là cột hằng nên có độ lệch chuẩn 0.

> ⚠️ Kiểm tra std=1 bằng ddof=0 để khớp StandardScaler.

> 📌 **Thực hành 09** · Tính z-score cho điểm 90 theo quy ước tổng thể. Làm tròn hai chữ số, kết quả cần là 0.86. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

s = pd.Series([30, 50, 70, 90, 100])
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 09:**

```python
import pandas as pd

s = pd.Series([30, 50, 70, 90, 100])
ket_qua = round((90 - s.mean()) / s.std(ddof=0), 2)
print(ket_qua)
```

**Kết quả in ra:** `0.86`

### Kiểm tra mục 09

Z-score bằng 0 nghĩa là gì?

- [ ] **A.** Giá trị bằng mean
- [ ] **B.** Giá trị nhỏ nhất
- [ ] **C.** Giá trị thiếu

## MỤC 10/10 · Quy trình chuẩn bị dữ liệu (PDF tr. 30–34)

Tham số fit scaler nên lấy từ đâu?

> 💡 Ba bài thực hành cuối slide yêu cầu xử lý thiếu bằng thresh/median/mode; chuẩn hóa tên khách rồi bỏ trùng; thêm bốn cột Min–Max/Z-score cho điểm và giờ học.

Quy trình tái lập bắt đầu bằng kiểm kê, chuẩn hóa kiểu và khóa, rồi đối soát bản sao. Sau đó chọn cách xử lý thiếu và học tham số chuẩn hóa trên tập huấn luyện nếu chuẩn bị dữ liệu cho mô hình.

Đối soát sau mỗi bước: số dòng thay đổi bao nhiêu, còn ô thiếu không, nhóm nào bị ảnh hưởng và min/max/mean/std có đúng kỳ vọng.

### Từ slide đến quy trình có thể chạy lại và đối soát

Các ví dụ dưới đây dùng dữ liệu minh họa nhỏ theo ba yêu cầu ở trang 31–33. Hãy thử dự đoán số dòng bị loại, trường được điền và các giá trị chuẩn hóa trước khi chạy.

| Đầu việc | Trước khi xử lý | Sau khi xử lý |
| --- | --- | --- |
| Thiếu dữ liệu sinh viên | Đếm theo cột và đếm tổng | Đối chiếu số dòng giữ, số ô đã điền và số ô còn thiếu |
| Trùng lặp đơn hàng | Xác định dòng dư theo khóa gốc, chuẩn hóa tên | Kiểm tra khóa đã chọn và lưu mã dòng bị loại |
| Chuẩn hóa điểm và số giờ học | Giữ cột gốc và xác định cột số cần biến đổi | Tạo bốn cột mới, kiểm tra Min–Max và mean/std tổng thể |

1. Giữ bản gốc và ghi lại đơn vị, kiểu dữ liệu, khóa và các trường bắt buộc.
2. Chuẩn hóa cách đọc cột, nhận diện ký hiệu thiếu và xác minh khóa trước khi loại bản sao. Tránh dùng giá trị vừa điền làm bằng chứng hai giao dịch là một.
3. Với mô hình, tách tập theo thời gian hoặc nhóm khi phù hợp. Bản sao và các phiên bản của cùng giao dịch không nên nằm ở cả hai tập. Chỉ học median, mode và tham số scaler từ tập huấn luyện.
4. Chạy lại bằng cùng quy tắc và đối chiếu số dòng, ô thiếu, khóa trùng, tổng số liệu theo cửa hàng và tham số biến đổi.

> 📌 **Báo cáo và mô hình** · Báo cáo doanh thu giữ đơn vị tiền gốc. Chuỗi tiền xử lý cho mô hình sinh đặc trưng mới, nên giữ mã giao dịch để truy vết nhưng loại mã khỏi những cột đưa vào scaler.

### Ví dụ 01 (PDF tr. 30–34)

```python
import pandas as pd

df = pd.DataFrame({
    "MaDon": ["A01", "A01", "B01", "C01"],
    "Gia": [20, 20, None, 30],
    "Khach": ["Minh", "Minh", "Lan", "Mai"],
})
can = ["MaDon", "Gia"]
doi_soat = df[df[can].isna().any(axis=1)]
bao_cao = df.dropna(subset=can).drop_duplicates()
print("Cần tra lại:", doi_soat["MaDon"].tolist())
print("Đơn đã xác minh:", bao_cao["MaDon"].tolist())
print("Doanh thu của đơn đã xác minh:", int(bao_cao["Gia"].sum()))
```

**Kết quả in ra (Output):**

```text
Cần tra lại: ['B01']
Đơn đã xác minh: ['A01', 'C01']
Doanh thu của đơn đã xác minh: 50
```

**Đọc kết quả.** Mã đơn và giá là hai trường bắt buộc trong báo cáo này. Đơn thiếu giá được tách để tra hóa đơn, rồi mới loại bản sao chính xác và cộng doanh thu đã xác minh.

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

**Đọc kết quả.** Mỗi cột được biến đổi riêng. Dòng đầu chứa min của cả hai cột nên nhận hai giá trị 0. Hai cột Z-score có mean gần 0 và std tổng thể gần 1.

### Ví dụ mở rộng 01 · Slide tr. 31: xử lý bảng điểm sinh viên thiếu dữ liệu

```python
import pandas as pd

df = pd.DataFrame({
    "MaSV": ["SV01", "SV02", "SV03", "SV04", "SV05"],
    "DiemToan": [8, None, 7, None, 9],
    "DiemLy": [7, 8, None, None, 9],
    "DiemHoa": [6, 8, 9, 9, 7],
    "Lop": ["K01", "K01", "K02", "K02", None],
})
diem = ["DiemToan", "DiemLy", "DiemHoa"]
print("Thiếu theo cột:", df.isna().sum().to_dict())
print("Tổng ô thiếu:", int(df.isna().sum().sum()))
sach = df.dropna(thresh=df.shape[1] - 1).copy()
sach[diem] = sach[diem].fillna(sach[diem].median())
sach["Lop"] = sach["Lop"].fillna(sach["Lop"].mode().iloc[0])
print(sach.to_string(index=False))
print("Còn thiếu:", int(sach.isna().sum().sum()))
```

**Kết quả in ra (Output):**

```text
Thiếu theo cột: {'MaSV': 0, 'DiemToan': 2, 'DiemLy': 2, 'DiemHoa': 0, 'Lop': 1}
Tổng ô thiếu: 5
MaSV  DiemToan  DiemLy  DiemHoa Lop
SV01       8.0     7.0        6 K01
SV02       8.0     8.0        8 K01
SV03       7.0     8.0        9 K02
SV05       9.0     9.0        7 K01
Còn thiếu: 0
```

**Đọc kết quả.** SV04 thiếu hai ô nên bị loại. Median từng cột điểm và mode của Lop được tính trên bốn dòng còn lại. Kiểm tra cuối cho thấy 0 ô thiếu.

### Ví dụ mở rộng 02 · Slide tr. 32: phát hiện và loại bản sao sau khi chuẩn hóa tên

```python
import pandas as pd

df = pd.DataFrame({
    "MaDon": ["DH001", "DH002", "DH003", "DH004", "DH005"],
    "KhachHang": ["Lan", "Minh", "Lan", "An", "minh"],
    "SanPham": ["Latte", "Trà", "Latte", "Bạc xỉu", "Trà"],
    "ThanhPho": ["Hà Nội", "Hà Nội", "Hà Nội", "Huế", "Hà Nội"],
})
khoa = ["KhachHang", "SanPham", "ThanhPho"]
goc = df.duplicated(subset=khoa)
print("Dòng dư trước chuẩn hóa:", int(goc.sum()), df.loc[goc, "MaDon"].tolist())
print(df.loc[df.duplicated(subset=khoa, keep=False)].to_string(index=False))
chuan = df.assign(KhachHang=df["KhachHang"].str.strip().str.casefold())
du = chuan.duplicated(subset=khoa)
print("Dòng dư sau chuẩn hóa:", int(du.sum()), df.loc[du, "MaDon"].tolist())
print(df.loc[~du].to_string(index=False))
```

**Kết quả in ra (Output):**

```text
Dòng dư trước chuẩn hóa: 1 ['DH003']
MaDon KhachHang SanPham ThanhPho
DH001       Lan   Latte   Hà Nội
DH003       Lan   Latte   Hà Nội
Dòng dư sau chuẩn hóa: 2 ['DH003', 'DH005']
MaDon KhachHang SanPham ThanhPho
DH001       Lan   Latte   Hà Nội
DH002      Minh     Trà   Hà Nội
DH004        An Bạc xỉu      Huế
```

**Đọc kết quả.** Trước chuẩn hóa chỉ DH003 bị đánh dấu dư. Sau chuẩn hóa, DH005 cũng trùng khóa với DH002. Dữ liệu được giữ vẫn dùng cách viết tên ban đầu. Bảng minh họa giả định đây là bản sao đã được xác minh.

### Ví dụ mở rộng 03 · Slide tr. 33: chuẩn hóa hai cột và giữ thang gốc

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"DiemThi": [30, 50, 70, 90, 100], "SoGioHoc": [2, 4, 6, 8, 10]})
cot = ["DiemThi", "SoGioHoc"]
minmax = ["DiemThi_MinMax", "SoGioHoc_MinMax"]
zscore = ["DiemThi_Zscore", "SoGioHoc_Zscore"]
df[minmax] = MinMaxScaler().fit_transform(df[cot])
df[zscore] = StandardScaler().fit_transform(df[cot])
print(df.round(2).to_string(index=False))
print("Min:", df[minmax].min().tolist(), "Max:", df[minmax].max().tolist())
print("Mean gần 0:", df[zscore].mean().abs().lt(1e-10).tolist())
print("Std tổng thể:", df[zscore].std(ddof=0).round(2).tolist())
```

**Kết quả in ra (Output):**

```text
 DiemThi  SoGioHoc  DiemThi_MinMax  SoGioHoc_MinMax  DiemThi_Zscore  SoGioHoc_Zscore
      30         2            0.00             0.00           -1.48            -1.41
      50         4            0.29             0.25           -0.70            -0.71
      70         6            0.57             0.50            0.08             0.00
      90         8            0.86             0.75            0.86             0.71
     100        10            1.00             1.00            1.25             1.41
Min: [0.0, 0.0] Max: [1.0, 1.0]
Mean gần 0: [True, True]
Std tổng thể: [1.0, 1.0]
```

**Đọc kết quả.** Bảng kết quả có hai cột gốc và bốn cột mới. Ta kiểm tra mean gần 0 với một sai số nhỏ vì các phép tính dùng số thực.

### Ví dụ mở rộng 04 · Mở rộng: ghép điền khuyết và chuẩn hóa bằng Pipeline

```python
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import MinMaxScaler

train = pd.DataFrame({"Gia": [20, 30, None, 40], "Ly": [1, 3, 2, 4]})
test = pd.DataFrame({"Gia": [None, 50], "Ly": [2, 5]})
tien_xu_ly = make_pipeline(SimpleImputer(strategy="median"), MinMaxScaler())
tien_xu_ly.fit(train)
print("Median đã học:", tien_xu_ly.named_steps["simpleimputer"].statistics_.tolist())
print("Tập kiểm tra:", tien_xu_ly.transform(test).round(2).tolist())
```

**Kết quả in ra (Output):**

```text
Median đã học: [30.0, 2.5]
Tập kiểm tra: [[0.5, 0.33], [1.5, 1.33]]
```

**Đọc kết quả.** Giá thiếu ở tập kiểm tra lấy median huấn luyện là 30. Đơn giá 50 và số ly 5 vượt cận huấn luyện nên có thể nhận kết quả lớn hơn 1. Các tham số không thay đổi khi gọi `transform`.

> ⚠️ Lưu quy tắc và số bản ghi bị ảnh hưởng ở mỗi bước.

> 📌 **Thực hành 10** · Sau khi điền giá, kiểm tra toàn bảng còn bao nhiêu ô thiếu. Kết quả cần là 0. Thay dấu ... rồi chạy lại.

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B", "C"], "Gia": [20, None, 30]})
df["Gia"] = df["Gia"].fillna(df["Gia"].median())
ket_qua = ...
print(ket_qua)
```

> 💡 **Xem lời giải mẫu Thực hành 10:**

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B", "C"], "Gia": [20, None, 30]})
df["Gia"] = df["Gia"].fillna(df["Gia"].median())
ket_qua = int(df.isna().sum().sum())
print(ket_qua)
```

**Kết quả in ra:** `0`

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

### Câu 7. Với cột không hằng và khoảng [0,1], Min–Max của max trên tập fit là?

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

s = pd.Series([5, "", None, -999, 0])
ket_qua = int(s.replace({"": pd.NA, -999: pd.NA}).isna().sum())
print(ket_qua)
```

**Kết quả in ra:** `3`

### Thực hành 02

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B"], "Gia": [20, None], "Khu": [None, None]})
ket_qua = int(df[["Gia", "Khu"]].isna().sum().sum())
print(ket_qua)
```

**Kết quả in ra:** `3`

### Thực hành 03

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B", "C", None], "Gia": [20, None, 30, 40]})
ket_qua = df.dropna(subset=["Ma", "Gia"])["Ma"].tolist()
print(ket_qua)
```

**Kết quả in ra:** `['A', 'C']`

### Thực hành 04

```python
import pandas as pd

s = pd.Series([20, 30, None])
ket_qua = s.fillna(s.median()).tolist()
print(ket_qua)
```

**Kết quả in ra:** `[20.0, 30.0, 25.0]`

### Thực hành 05

```python
import pandas as pd

s = pd.Series([10, None, None, 30], dtype="Int64")
ket_qua = s.ffill(limit=1).tolist()
print(ket_qua)
```

**Kết quả in ra:** `[10, 10, <NA>, 30]`

### Thực hành 06

```python
import pandas as pd

df = pd.DataFrame({"CuaHang": ["A", "B", "A"], "MaDon": ["01", "01", "01"]})
khoa = ["CuaHang", "MaDon"]
ket_qua = df.duplicated(subset=khoa, keep=False).tolist()
print(ket_qua)
```

**Kết quả in ra:** `[True, False, True]`

### Thực hành 07

```python
import pandas as pd

df = pd.DataFrame({"MaDon": ["A", "B", "A"], "PhienBan": [1, 2, 3]})
ket_qua = df.drop_duplicates(subset=["MaDon"], keep="last")["PhienBan"].tolist()
print(ket_qua)
```

**Kết quả in ra:** `[2, 3]`

### Thực hành 08

```python
x, min_fit, max_fit = 70, 30, 100
ket_qua = round((x - min_fit) / (max_fit - min_fit), 2)
print(ket_qua)
```

**Kết quả in ra:** `0.57`

### Thực hành 09

```python
import pandas as pd

s = pd.Series([30, 50, 70, 90, 100])
ket_qua = round((90 - s.mean()) / s.std(ddof=0), 2)
print(ket_qua)
```

**Kết quả in ra:** `0.86`

### Thực hành 10

```python
import pandas as pd

df = pd.DataFrame({"Ma": ["A", "B", "C"], "Gia": [20, None, 30]})
df["Gia"] = df["Gia"].fillna(df["Gia"].median())
ket_qua = int(df.isna().sum().sum())
print(ket_qua)
```

**Kết quả in ra:** `0`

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

## Tài liệu đọc thêm

- [pandas · DataFrame.dropna](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.dropna.html)
- [scikit-learn · MinMaxScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.MinMaxScaler.html)
- [scikit-learn · StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html)
- [scikit-learn · Tránh rò rỉ dữ liệu](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)
