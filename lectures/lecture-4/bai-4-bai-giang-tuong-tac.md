# Giáo Trình Bài Giảng Tương Tác — Bài 4: Giới thiệu thư viện Pandas
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Giao diện bài giảng tương tác trực tuyến:** [`bai-4-bai-giang-tuong-tac.html`](./bai-4-bai-giang-tuong-tac.html)  
> **Tài liệu học tập nguồn:** `Bài 4_Giới thiệu thư viện Pandas.pdf` (25 trang)  
> **Bộ đề trắc nghiệm tự chấm:** [`bai-4-quiz-tu-cham.md`](./bai-4-quiz-tu-cham.md) · [`bai-4-quiz-dap-an.md`](./bai-4-quiz-dap-an.md)  
> **Bộ 10 bài tập tự làm thực hành:** [`bai-4-bai-tap-tu-lam.md`](./bai-4-bai-tap-tu-lam.md) · [`bai-4-bai-tap-dap-an.md`](./bai-4-bai-tap-dap-an.md)  
> **Bối cảnh kinh doanh xuyên suốt:** Chuỗi cửa hàng cà phê giả định **NeuTech Coffee**

---

## 📌 Tổng quan lộ trình học tập tuần tự (10 mục học)
Mỗi mục học tương ứng với một khối kiến thức trọng tâm từ slide bài giảng Buổi 4 (`Bài 4_Giới thiệu thư viện Pandas.pdf`). Người học cần vượt qua câu hỏi chốt chặn (Checkpoint) của từng mục để mở khóa mục tiếp theo.

| Mục | Tiêu đề chuyên đề | Trang PDF | Khái niệm cốt lõi | Số khối code |
| :---: | :--- | :---: | :--- | :---: |
| **01** | **Thư viện Pandas là gì & Tại sao cần Pandas?** | tr. 1–6 | `import pandas as pd`, ưu thế xử lý dữ liệu bảng lớn | 1 khối ví dụ |
| **02** | **Cấu trúc 1 chiều: `Series` & Nhãn chỉ mục** | tr. 7–10 | Mảng 1D có `index` mặc định hoặc tùy biến bằng chuỗi | 2 khối (1 ví dụ + 1 thực hành) |
| **03** | **Cấu trúc 2 chiều: `DataFrame` & Ba thành phần cốt lõi** | tr. 8, 11–12 | `df.columns`, `df.index`, `df.values`, khởi tạo từ `dict` | 2 khối (1 ví dụ + 1 thực hành) |
| **04** | **Xem trước mẫu dữ liệu: `head()`, `tail()`, `sample()`** | tr. 13–14 | Xem dòng đầu, cuối và mẫu ngẫu nhiên `random_state` | 2 khối (1 ví dụ + 1 thực hành) |
| **05** | **Kiểm tra kích thước & cấu trúc bảng: `shape` và `info()`** | tr. 15 | `(số_hàng, số_cột)`, `Non-Null Count`, `Dtype`, RAM | 2 khối (1 ví dụ + 1 thực hành) |
| **06** | **Thống kê mô tả (`describe()`) & Tư duy phát hiện bất thường** | tr. 16–17 | `count, mean, std, min, 25%, 50%, 75%, max`; bắt lỗi `object` & ngoại lai | 2 khối (1 ví dụ + 1 thực hành) |
| **07** | **Chỉ mục (`Index`) & Truy xuất dữ liệu theo cột** | tr. 18–20 | Hai trục dữ liệu; `df['Col']` (`Series`) vs `df[['Col']]` (`DataFrame`) | 2 khối (1 ví dụ + 1 thực hành) |
| **08** | **Truy xuất theo hàng & cột: `df.loc` vs `df.iloc`** | tr. 21 | Nhãn tên (`loc` tính điểm cuối) vs vị trí số (`iloc` bỏ điểm cuối) | 2 khối (1 ví dụ + 1 thực hành) |
| **09** | **Lọc dữ liệu với Mặt nạ Boolean (`&`, `\|`, `~`)** | tr. 22–24 | Mặt nạ `True/False`, bắt buộc bọc ngoặc đơn `( )` cho từng điều kiện | 3 khối (2 ví dụ + 1 thực hành) |
| **10** | **Case study tổng hợp Pandas & Tổng kết Buổi 4** | tr. 25 | Quy trình EDA chuẩn kết hợp phát hiện ngoại lai và lọc dữ liệu | 1 khối ví dụ |
| | **TỔNG CỘNG** | **25 trang** | **Làm chủ Series, DataFrame, EDA sơ bộ & Lọc dữ liệu Pandas** | **19 khối (11 ví dụ + 8 thực hành)** |

---

## MỤC 01/10: Thư viện Pandas là gì & Tại sao cần Pandas?
> 📖 **Tham chiếu bài giảng:** PDF tr. 1–6 · **Trọng tâm:** *Từ danh sách Python rời rạc đến công cụ phân tích dữ liệu bảng hàng triệu dòng*

**Pandas** (viết tắt của *Panel Data*) là thư viện mã nguồn mở viết bằng Python từ năm 2008, phát triển chuyên biệt để xử lý, làm sạch và phân tích dữ liệu dạng bảng (giống như Excel hoặc SQL nhưng mạnh mẽ và tự động hơn rất nhiều).

- **1. Xử lý dữ liệu lớn:** Đọc và tính toán mượt mà trên bảng dữ liệu hàng trăm nghìn đến hàng triệu dòng giao dịch.
- **2. Cú pháp tinh gọn:** Thay vì viết vòng lặp `for` dài dòng cho từng cột, chỉ cần 1 dòng lệnh để lọc, tính trung bình hay tổng hợp.
- **3. Kết nối hệ sinh thái AI/ML:** Tích hợp trực tiếp với `NumPy`, `Matplotlib`, `Seaborn` và `Scikit-learn` để trực quan hóa và dự báo.

### 1. Bước chuyển từ Python thuần (Buổi 2–3) sang Pandas (Buổi 4)

| Tác vụ phân tích tại NeuTech Coffee | Python thuần (list / dict) | Thư viện Pandas (import pandas as pd) |
| :--- | :--- | :--- |
| Xem tổng quan bảng 10.000 đơn | Phải tự viết vòng lặp in từng dòng rất rối mắt. | df.head(), df.info(), df.describe(). |
| Tính doanh thu trung bình | Khởi tạo biến tong = 0, lặp qua từng phần tử rồi chia len(). | df['Doanh_thu'].mean() (tính toàn cột tức thì). |
| Lọc đơn hàng trên 100.000đ | Tạo list rỗng, lặp for + if rồi append(). | df[df['Tong'] >= 100000] (1 dòng duy nhất). |

#### 🧭 QUY TRÌNH 4 BƯỚC LÀM VIỆC CƠ BẢN VỚI PANDAS
- **BƯỚC 1 · Tạo / Nạp bảng:** Tổ chức dữ liệu thành Series (1D) và DataFrame (2D).
- **BƯỚC 2 · Khám phá (EDA):** Kiểm tra mẫu, kích thước và bất thường bằng head(), info(), describe().
- **BƯỚC 3 · Truy xuất dữ liệu:** Lấy đúng cột/hàng mong muốn bằng df[col], loc, iloc.
- **BƯỚC 4 · Lọc theo điều kiện:** Tạo mặt nạ Boolean True/False kết hợp &, |, ~.

### 2. Ví dụ khởi động (PDF tr. 6): Quy ước import pandas as pd

Theo chuẩn quốc tế, khi sử dụng Pandas ta luôn đặt bí danh là `pd`. Nhấn **▶ Run** để chạy trực tiếp thư viện Pandas thật trong trình duyệt (lần đầu nạp Pyodide + Pandas mất vài giây).

#### 🐼 PANDAS · Ví dụ 01 (PDF tr. 6)
```python
import pandas as pd

du_lieu = {
    "Mon": ["Cà phê đen", "Cà phê sữa", "Bạc xỉu", "Trà đào"],
    "Gia": [20000, 25000, 30000, 35000],
    "Da_ban": [45, 70, 55, 40]
}
df = pd.DataFrame(du_lieu)
print(df)
print("Giá trung bình:", df["Gia"].mean())
```
**Kết quả in ra (Output):**
```text
          Mon    Gia  Da_ban
0  Cà phê đen  20000      45
1  Cà phê sữa  25000      70
2     Bạc xỉu  30000      55
3     Trà đào  35000      40
Giá trung bình: 27500.0
```

### Bảng giải mã từng dòng mã nguồn:

| Dòng lệnh | Ý nghĩa kỹ thuật | Ý nghĩa tại NeuTech Coffee |
| :--- | :--- | :--- |
| import pandas as pd | Nạp thư viện Pandas và đặt tên viết tắt chuẩn pd. | Chuẩn bị bộ công cụ phân tích dữ liệu bảng. |
| df = pd.DataFrame(du_lieu) | Chuyển từ điển các danh sách thành bảng 2 chiều DataFrame. | Tạo bảng thực đơn kèm đơn giá và sản lượng bán. |
| df["Gia"].mean() | Lấy cột "Gia" và tính trung bình cộng toàn cột bằng 1 lệnh. | Biết ngay mức giá bình quân của các món trên menu (27500.0). |

> **💡 Lời khuyên của giảng viên:** Trong bài giảng này, biến `df` luôn đại diện cho `DataFrame` (bảng dữ liệu chính). Hãy làm quen với tư duy thao tác trên cả **cột** và **bảng** thay vì xử lý từng ô đơn lẻ.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Theo quy ước chuẩn trong Khoa học Dữ liệu, câu lệnh nào nạp thư viện Pandas đúng và ngắn gọn nhất?

- [ ] **A.** include pandas
- [ ] **B.** import pandas as pd
- [ ] **C.** from pandas import df

---

## MỤC 02/10: Cấu trúc 1 chiều: Series & Nhãn chỉ mục
> 📖 **Tham chiếu bài giảng:** PDF tr. 7–10 · **Trọng tâm:** *Hiểu mảng 1 chiều có gắn nhãn chỉ mục (Index) — viên gạch tạo nên mỗi cột của DataFrame*

Pandas có hai cấu trúc dữ liệu chính: **`Series`** (mảng 1 chiều) và **`DataFrame`** (mảng 2 chiều). Trong đó, **`Series`** là một dãy các giá trị đi kèm với một trục **nhãn chỉ mục (index)**.

### 1. So sánh list thuần và pd.Series (PDF tr. 9)

| Đặc điểm | list trong Python | pd.Series trong Pandas |
| :--- | :--- | :--- |
| Nhãn chỉ mục | Luôn là số nguyên 0, 1, 2,... | Mặc định là số 0, 1, 2... nhưng có thể tùy biến bằng chuỗi (tên món, mã SV). |
| Tính đồng nhất kiểu | Chứa lẫn lộn mọi kiểu tùy ý | Tối ưu kiểu dữ liệu (int64, float64, object) cho tính toán nhanh. |
| Tính toán vector hóa | Không thể lấy list * 0.9 trực tiếp | Cho phép tính hàng loạt: s * 0.9, s.mean(), s.sum(). |

#### 🧠 CẤU TRÚC HAI THÀNH PHẦN CỦA MỘT SERIES
- **s = pd.Series([20000, 25000, 30000], index=["Cà phê đen", "Cà phê sữa", "Bạc xỉu"]):**
  - index (nhãn) "Cà phê đen" "Cà phê sữa" "Bạc xỉu" · ◄── ánh xạ ──► · values (dữ liệu) 20000 25000 30000 · dtype int64

### 2. Khởi tạo Series từ list và từ dict (PDF tr. 10)

#### 🐼 PANDAS · Ví dụ 02 (PDF tr. 9–10)
```python
import pandas as pd

# Cách 1: Chỉ mục mặc định 0, 1, 2
doanh_thu = pd.Series([1200000, 1450000, 980000])
print("--- Series mặc định ---")
print(doanh_thu)

# Cách 2: Tùy biến chỉ mục bằng chuỗi hoặc truyền từ dict
gia_mon = pd.Series([20000, 25000, 30000], index=["Đen", "Sữa", "Bạc xỉu"])
print("\n--- Series có nhãn món ---")
print(gia_mon)
print("Giá Bạc xỉu:", gia_mon["Bạc xỉu"])
print("Giảm 10% toàn menu:\n", gia_mon * 0.9)
```
**Kết quả in ra (Output):**
```text
--- Series mặc định ---
0    1200000
1    1450000
2     980000
dtype: int64

--- Series có nhãn món ---
Đen        20000
Sữa        25000
Bạc xỉu    30000
dtype: int64
Giá Bạc xỉu: 30000
Giảm 10% toàn menu:
 Đen        18000.0
Sữa        22500.0
Bạc xỉu    27000.0
dtype: float64
```

#### ✍️ 🎯 THỰC HÀNH 01 · Tạo Series bảng giá với nhãn tên món
```python
import pandas as pd

mon = ["Cà phê sữa", "Trà đào", "Matcha"]
gia = [25000, 35000, 45000]

# Thay ... để tạo Series có index là danh sách mon:
menu = pd.Series(..., index=...)
print("Giá Trà đào:", menu["Trà đào"])
print("Giá cao nhất:", menu.max())
# Kết quả mong đợi: Giá Trà đào: 35000 | Giá cao nhất: 45000
```

> 💡 **Xem lời giải mẫu Thực hành 01:**
```python
menu = pd.Series(gia, index=mon)
```

> **💡 Mối liên hệ với DataFrame:** Khi bạn lấy 1 cột bất kỳ từ DataFrame (ví dụ `df["Gia"]`), đối tượng nhận được chính là một `Series`!

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Đặc điểm nào mô tả đúng cấu trúc dữ liệu Series trong Pandas?

- [ ] **A.** Bảng 2 chiều gồm nhiều hàng và nhiều cột
- [ ] **B.** Mảng 1 chiều có gắn nhãn chỉ mục (mặc định là số hoặc tùy biến bằng chuỗi)
- [ ] **C.** Tập hợp không có thứ tự và không cho trùng lặp giá trị

---

## MỤC 03/10: Cấu trúc 2 chiều: DataFrame & Ba thành phần cốt lõi
> 📖 **Tham chiếu bài giảng:** PDF tr. 8, 11–12 · **Trọng tâm:** *Hiểu giải phẫu bảng dữ liệu 2D (columns, index, values) và khởi tạo từ dict*

**`DataFrame`** là cấu trúc dữ liệu trung tâm của Pandas: một bảng 2 chiều gồm các hàng và các cột, có nhãn chỉ mục ở cả hai trục. Hãy hình dung: **DataFrame là tập hợp các `Series` (cột) xếp cạnh nhau và dùng chung một trục chỉ mục hàng (`index`).**

### 1. Ba thành phần cốt lõi của DataFrame (PDF tr. 11)

#### 🧭 GIẢI PHẪU 3 THUỘC TÍNH CẤU THÀNH DATAFRAME
- **TRỤC CỘT · df.columns:** Danh sách tên các cột (biến/đặc trưng), ví dụ: ['Mon', 'Gia', 'So_ly'].
- **TRỤC HÀNG · df.index:** Nhãn chỉ mục từng dòng (mặc định 0, 1, 2... hoặc mã đơn hàng).
- **PHẦN THÂN · df.values:** Mảng dữ liệu 2 chiều (NumPy array) nằm bên trong các ô của bảng.

### 2. Khởi tạo DataFrame từ dict (PDF tr. 12)

Cách tạo DataFrame phổ biến nhất khi thử nghiệm trong code là truyền một từ điển Python: mỗi **Key** trở thành **tên cột**, còn **Value** là một `list` chứa các giá trị của cột đó.

#### 🐼 PANDAS · Ví dụ 03 (PDF tr. 11–12)
```python
import pandas as pd

du_lieu = {
    "Mon": ["Cà phê sữa", "Trà đào", "Bạc xỉu"],
    "Gia": [25000, 35000, 30000],
    "So_ly": [3, 2, 4]
}
df = pd.DataFrame(du_lieu)
print(df)
print("\nTên cột:", list(df.columns))
print("Chỉ mục hàng:", list(df.index))
print("Mảng giá trị:\n", df.values)
```
**Kết quả in ra (Output):**
```text
          Mon    Gia  So_ly
0  Cà phê sữa  25000      3
1     Trà đào  35000      2
2     Bạc xỉu  30000      4

Tên cột: ['Mon', 'Gia', 'So_ly']
Chỉ mục hàng: [0, 1, 2]
Mảng giá trị:
 [['Cà phê sữa' 25000 3]
 ['Trà đào' 35000 2]
 ['Bạc xỉu' 30000 4]]
```

> **Cạm bẫy ValueError Độ dài các cột không bằng nhau!**
> Khi tạo DataFrame từ `dict`, mọi danh sách (list) ở các cột bắt buộc phải có **cùng số phần tử**. Nếu cột `"Mon"` có 3 phần tử mà cột `"Gia"` chỉ có 2 phần tử, Pandas sẽ báo lỗi `ValueError: All arrays must be of the same length`.

#### ✍️ 🎯 THỰC HÀNH 02 · Tạo DataFrame đơn hàng & kiểm tra 3 thành phần
```python
import pandas as pd

du_lieu = {
    "Chi_nhanh": ["Cầu Giấy", "Hai Bà Trưng", "Đống Đa"],
    "Doanh_thu": [125, 160, 140]
}
df = pd.DataFrame(...)
print("Số cột:", len(df. ...))
print("Số hàng:", len(df. ...))
# Kết quả mong đợi: Số cột: 2 | Số hàng: 3
```

> 💡 **Xem lời giải mẫu Thực hành 02:**
```python
df = pd.DataFrame(du_lieu)
print("Số cột:", len(df.columns))
print("Số hàng:", len(df.index))
```

> **💡 Phân biệt nhanh:** `df.columns`, `df.index`, `df.values` là **thuộc tính** nên viết **không có dấu ngoặc đơn `()`** ở cuối.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Ba thuộc tính cốt lõi tương ứng với tên cột, nhãn hàng và dữ liệu của một DataFrame df là gì?

- [ ] **A.** df.keys, df.rows, df.data
- [ ] **B.** df.columns, df.index, df.values
- [ ] **C.** df.header, df.id, df.body

---

## MỤC 04/10: Xem trước mẫu dữ liệu: head(), tail(), sample()
> 📖 **Tham chiếu bài giảng:** PDF tr. 13–14 · **Trọng tâm:** *Kiểm tra nhanh dữ liệu nạp vào, cấu trúc cột và định dạng mà không cần in toàn bộ bảng*

Trong thực tế, bảng dữ liệu kinh doanh thường có hàng trăm nghìn dòng. Ta **không bao giờ in toàn bộ bảng** ra màn hình vì vừa làm chậm trình duyệt vừa khó đọc. Thay vào đó, hãy xem trước một số dòng mẫu để kiểm tra 3 điều: (1) dữ liệu nạp vào đúng chưa, (2) cấu trúc các cột, (3) định dạng giá trị.

### 1. So sánh 3 hàm xem mẫu dữ liệu (PDF tr. 14)

| Phương thức | Mặc định | Công dụng | Khi nào đặc biệt hữu ích? |
| :--- | :--- | :--- | :--- |
| df.head(n) | n = 5 | Xem n dòng đầu tiên của bảng. | Kiểm tra ngay sau khi đọc file CSV/Excel xem tên cột có bị lệch không. |
| df.tail(n) | n = 5 | Xem n dòng cuối cùng của bảng. | Phát hiện các dòng "Tổng cộng" hoặc ghi chú thừa ở cuối file kế toán! |
| df.sample(n) | n = 1 | Lấy ngẫu nhiên n dòng bất kỳ. | Kiểm tra khách quan khi dữ liệu bị sắp xếp theo ngày hoặc theo khu vực. |

#### 🐼 PANDAS · Ví dụ 04 (PDF tr. 14)
```python
import pandas as pd

df = pd.DataFrame({
    "Ma_don": ["D01", "D02", "D03", "D04", "D05", "D06", "D07"],
    "Mon": ["Đen", "Sữa", "Bạc xỉu", "Trà đào", "Matcha", "Latte", "Trà vải"],
    "Tong": [20000, 50000, 30000, 70000, 45000, 42000, 36000]
})
print("--- 3 dòng đầu: head(3) ---")
print(df.head(3))
print("\n--- 2 dòng cuối: tail(2) ---")
print(df.tail(2))
print("\n--- 2 dòng ngẫu nhiên cố định: sample(2, random_state=42) ---")
print(df.sample(2, random_state=42))
```
**Kết quả in ra (Output):**
```text
--- 3 dòng đầu: head(3) ---
  Ma_don      Mon   Tong
0    D01      Đen  20000
1    D02      Sữa  50000
2    D03  Bạc xỉu  30000

--- 2 dòng cuối: tail(2) ---
  Ma_don      Mon   Tong
5    D06    Latte  42000
6    D07  Trà vải  36000

--- 2 dòng ngẫu nhiên cố định: sample(2, random_state=42) ---
  Ma_don  Mon   Tong
0    D01  Đen  20000
1    D02  Sữa  50000
```

> **Mẹo kiểm toán dữ liệu thực tế Tại sao phải xem cả `tail()`?**
> Nhiều file báo cáo bán hàng xuất từ phần mềm Excel có thêm 1 dòng *"Tổng cộng doanh thu tháng"* nằm ở đáy bảng. Nếu chỉ xem `head()` mà bỏ qua `tail()`, bạn rất dễ cộng nhầm dòng tổng vào phép tính trung bình làm sai lệch gấp đôi kết quả!

#### ✍️ 🎯 THỰC HÀNH 03 · Xem 2 dòng đầu và 2 dòng cuối của bảng
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Đen", "Sữa", "Bạc xỉu", "Trà đào", "Matcha"],
    "Gia": [20000, 25000, 30000, 35000, 45000]
})
dau = df. ...(2)
cuoi = df. ...(2)
print("2 dòng đầu:\n", dau)
print("\n2 dòng cuối:\n", cuoi)
```

> 💡 **Xem lời giải mẫu Thực hành 03:**
```python
dau = df.head(2)
cuoi = df.tail(2)
```

> **💡 Tham số `random_state` trong `sample()`:** Khi viết báo cáo hoặc gửi code cho giảng viên, thêm `df.sample(5, random_state=42)` giúp mỗi lần chạy đều rút ra đúng cùng một mẫu ngẫu nhiên để dễ đối chiếu kết quả.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Hàm nào dùng để xem ngẫu nhiên n dòng bất kỳ trong bảng dữ liệu df?

- [ ] **A.** df.head(n)
- [ ] **B.** df.sample(n)
- [ ] **C.** df.tail(n)

---

## MỤC 05/10: Kiểm tra kích thước & cấu trúc bảng: shape và info()
> 📖 **Tham chiếu bài giảng:** PDF tr. 15 · **Trọng tâm:** *Đo đếm số hàng/cột, phát hiện giá trị bị thiếu (Non-Null) và kiểm tra kiểu dữ liệu từng cột*

Sau khi xem vài dòng mẫu, bước tiếp theo là kiểm tra "hồ sơ sức khỏe" tổng thể của toàn bộ bảng dữ liệu thông qua hai công cụ trọng tâm: **`df.shape`** và **`df.info()`**.

### 1. Giải mã thông tin từ df.shape và df.info() (PDF tr. 15)

| Lệnh | Loại | Thông tin trả về |
| :--- | :--- | :--- |
| df.shape | Thuộc tính (không có ()) | Một tuple 2 số: (số_hàng, số_cột). Ví dụ (1200, 8) nghĩa là 1.200 dòng, 8 cột. |
| df.info() | Phương thức (có ()) | In tổng quan: số hàng, số cột, tên cột, Non-Null Count (số ô không trống), Dtype (kiểu dữ liệu) và mức tiêu hao RAM. |

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⛔ GỌI NHẦM NHƯ HÀM** — `print(df.shape())` → **TypeError: 'tuple' object is not callable** (df.shape là thuộc tính chứa sẵn một tuple, không phải hàm nên không được viết thêm cặp ngoặc tròn ()!)
- **✅ DÙNG ĐÚNG THUỘC TÍNH** — `hang, cot = df.shape` → **Giải nén được ngay số hàng & số cột** (Viết df.shape không có () và có thể giải nén trực tiếp vào 2 biến hang, cot.)

#### 🐼 PANDAS · Ví dụ 05 (PDF tr. 15)
```python
import pandas as pd

df = pd.DataFrame({
    "Khach": ["An", "Bình", "Chi", "Dũng"],
    "Tuoi": ["22", "25", "Chưa rõ", "30"],
    "Chi_tieu": [85000, None, 120000, 60000]
})
hang, cot = df.shape
print(f"Kích thước: {hang} hàng x {cot} cột\n")
df.info()
```
**Kết quả in ra (Output):**
```text
Kích thước: 4 hàng x 3 cột

<class 'pandas.DataFrame'>
RangeIndex: 4 entries, 0 to 3
Data columns (total 3 columns):
 #   Column    Non-Null Count  Dtype  
---  ------    --------------  -----  
 0   Khach     4 non-null      str    
 1   Tuoi      4 non-null      str    
 2   Chi_tieu  3 non-null      float64
dtypes: float64(1), str(2)
memory usage: 228.0 bytes
```

> **Đọc vị kết quả df.info()** Hãy quan sát hai dấu hiệu cảnh báo trong kết quả Ví dụ 05 trên:
> 1. Cột `Chi_tieu` chỉ có **`3 non-null`** trên tổng số **4 hàng** → Có 1 giá trị bị thiếu (`NaN`)!
> 2. Cột `Tuoi` mang kiểu **`object`** (chuỗi/hỗn hợp) thay vì `int64` → Vì có ô chứa chữ `"Chưa rõ"`, cần làm sạch trước khi tính tuổi trung bình!

#### ✍️ 🎯 THỰC HÀNH 04 · Lấy kích thước bảng và xem info()
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Đen", "Sữa", "Bạc xỉu"],
    "Gia": [20000, 25000, 30000],
    "Ton": [40, 25, None]
})
so_hang, so_cot = df. ...
print(f"Bảng có {so_hang} dòng và {so_cot} cột")
df. ...()
```

> 💡 **Xem lời giải mẫu Thực hành 04:**
```python
so_hang, so_cot = df.shape
print(f"Bảng có {so_hang} dòng và {so_cot} cột")
df.info()
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Khi chạy df.info() trên bảng có 100 hàng, cột "Email" ghi 92 non-null và cột "Do_tuoi" ghi kiểu object. Điều đó cho biết điều gì?

- [ ] **A.** Bảng không có dữ liệu thiếu nào
- [ ] **B.** Cột Email bị thiếu 8 giá trị và cột Do_tuoi đang chứa giá trị không thuần số cần làm sạch
- [ ] **C.** Cột Do_tuoi có 92 số nguyên hợp lệ

---

## MỤC 06/10: Thống kê mô tả (describe()) & Tư duy phát hiện bất thường
> 📖 **Tham chiếu bài giảng:** PDF tr. 16–17 · **Trọng tâm:** *Tóm tắt 8 chỉ số định lượng và phát hiện giá trị ngoại lai (outlier) vô lý trong dữ liệu*

Hàm **`df.describe()`** tính toán một lượt các đại lượng thống kê mô tả cho toàn bộ các cột chứa số. Tuy nhiên, như slide bài giảng (PDF tr. 17) nhấn mạnh: *"Phân tích dữ liệu không chỉ gõ code thành công, mà cần hiểu ý nghĩa của kết quả!"*

### 1. Ý nghĩa 8 chỉ số của df.describe() (PDF tr. 16)

| Chỉ số | Ý nghĩa thống kê | Cách đọc nhanh trong kinh doanh |
| :--- | :--- | :--- |
| count | Số dòng hợp lệ (không trống / không NaN) | So với tổng số hàng để biết có thiếu dữ liệu không. |
| mean & std | Trung bình cộng & Độ lệch chuẩn | std càng lớn, mức biến động giữa các đơn hàng càng mạnh. |
| min & max | Giá trị nhỏ nhất & lớn nhất | Cửa sổ phát hiện lỗi nhập liệu! (ví dụ tuổi = 200 hoặc giá = -5000). |
| 25%, 50%, 75% | Các điểm tứ phân vị (50% là trung vị) | 50% ít bị nhiễu bởi giá trị cực lớn so với mean. |

### 2. Tư duy phân tích dữ liệu (PDF tr. 17): Bắt lỗi bằng info() & describe()

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⚠️ BẤT THƯỜNG 1: Sai kiểu ở df.info()** — `Tuoi 100 non-null object` → **Dấu hiệu: Có chuỗi ký tự lẫn trong cột số!** (Cột tuổi lẽ ra phải là int64/float64. Nếu là object nghĩa là có dòng nhập chữ như "25 tuổi" hoặc "N/A", cần dọn sạch rồi mới ép kiểu số.)
- **⛔ BẤT THƯỜNG 2: Ngoại lai ở df.describe()** — `min: -5.0 | max: 200.0` → **Dấu hiệu: Con số hợp lệ về máy tính nhưng vô lý về thực tế!** (Tuổi khách hàng không thể bằng -5 hay 200. Nếu không lọc bỏ trước, giá trị 200 sẽ kéo sai lệch tuổi trung bình của cả tập dữ liệu!)

#### 🐼 PANDAS · Ví dụ 06 (PDF tr. 16–17)
```python
import pandas as pd

df = pd.DataFrame({
    "Khach": ["An", "Bình", "Chi", "Dũng", "Em"],
    "Tuoi": [22, 24, 200, 26, 28],
    "Chi_tieu": [50000, 65000, 70000, 80000, 95000]
})
print(df.describe().round(1))
print("\nThống kê cả cột chữ với include='all':")
print(df.describe(include="all").round(1))
```
**Kết quả in ra (Output):**
```text
        Tuoi  Chi_tieu
count    5.0       5.0
mean    60.0   72000.0
std     78.3   16807.7
min     22.0   50000.0
25%     24.0   65000.0
50%     26.0   70000.0
75%     28.0   80000.0
max    200.0   95000.0

Thống kê cả cột chữ với include='all':
       Khach   Tuoi  Chi_tieu
count      5    5.0       5.0
unique     5    NaN       NaN
top       An    NaN       NaN
freq       1    NaN       NaN
mean     NaN   60.0   72000.0
std      NaN   78.3   16807.7
min      NaN   22.0   50000.0
25%      NaN   24.0   65000.0
50%      NaN   26.0   70000.0
75%      NaN   28.0   80000.0
max      NaN  200.0   95000.0
```

#### ✍️ 🎯 THỰC HÀNH 05 · Phân tích thống kê describe() & đọc chỉ số
```python
import pandas as pd

df = pd.DataFrame({"Doanh_thu": [100, 120, 140, 160, 180]})
tk = df. ...()
print(tk)
print("Trung bình (mean):", tk.loc["...", "Doanh_thu"])
print("Trung vị (50%):", tk.loc["...", "Doanh_thu"])
# Kết quả mong đợi: mean: 140.0 | 50%: 140.0
```

> 💡 **Xem lời giải mẫu Thực hành 05:**
```python
tk = df.describe()
print(tk)
print("Trung bình (mean):", tk.loc["mean", "Doanh_thu"])
print("Trung vị (50%):", tk.loc["50%", "Doanh_thu"])
```

> **💡 Quan sát thú vị từ Ví dụ 06:** Chỉ cần một khách nhập nhầm tuổi là `200`, giá trị trung bình (`mean = 60.0`) bị kéo vọt lên gấp đôi trung vị (`50% = 26.0`)! Do đó luôn so sánh `mean` với `50%` và kiểm tra `min` / `max`.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Khi chạy df.describe(), thấy cột "Độ tuổi" có max = 200. Hành động chuyên nghiệp đầu tiên là gì?

- [ ] **A.** Chấp nhận luôn vì phần mềm tự tính đúng
- [ ] **B.** Nhận diện đây là giá trị ngoại lai bất thường, kiểm tra lại dòng dữ liệu đó để làm sạch
- [ ] **C.** Xóa toàn bộ cột Độ tuổi khỏi bảng

---

## MỤC 07/10: Chỉ mục (Index) & Truy xuất dữ liệu theo cột
> 📖 **Tham chiếu bài giảng:** PDF tr. 18–20 · **Trọng tâm:** *Phân biệt hai trục chỉ mục của DataFrame và sự khác nhau giữa df['Cột'] vs df[['Cột']]*

**Chỉ mục (Index)** là nhãn gắn dọc theo các trục dữ liệu. Nếu `Series` chỉ có 1 trục, thì `DataFrame` có **2 trục**: trục hàng (`df.index`) và trục cột (`df.columns`).

### 1. Lấy 1 cột vs. Lấy nhiều cột (PDF tr. 20)

| Cú pháp | Kiểu dữ liệu trả về | Khi nào sử dụng? |
| :--- | :--- | :--- |
| df["Cột_1"] | Series (1 chiều) | Khi cần tính toán thống kê trên 1 cột (.mean(),.sum()) hoặc tạo mặt nạ lọc. |
| df[["Cột_1"]] | DataFrame (2 chiều) | Khi muốn giữ cấu trúc bảng 2D cho dù chỉ chọn 1 cột. |
| df[["Cột_1", "Cột_2"]] | DataFrame (2 chiều) | Khi trích xuất bảng con gồm nhiều cột nghiệp vụ cùng lúc (bắt buộc 2 cặp ngoặc vuông [[]]!). |

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⛔ CHỈ DÙNG 1 CẶP NGOẶC df[...]** — `df["Mon", "Gia"]` → **KeyError: ('Mon', 'Gia')** (Pandas hiểu nhầm bạn đang tìm một cột duy nhất có tên là tuple ('Mon', 'Gia') và báo lỗi không tìm thấy!)
- **✅ DÙNG 2 CẶP NGOẶC df[[...]]** — `df[["Mon", "Gia"]]` → **Trả về bảng DataFrame gồm 2 cột** (Ngoặc ngoài là thao tác chọn của df[...]; ngoặc trong là một list chứa danh sách tên cột ["Mon", "Gia"].)

#### 🐼 PANDAS · Ví dụ 07 (PDF tr. 19–20)
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Cà phê đen", "Cà phê sữa", "Trà đào"],
    "Gia": [20000, 25000, 35000],
    "So_ly": [10, 15, 8]
})
cot_gia = df["Gia"]
bang_1_cot = df[["Gia"]]
bang_2_cot = df[["Mon", "So_ly"]]

print("Kiểu df['Gia']:", type(cot_gia).__name__)
print("Kiểu df[['Gia']]:", type(bang_1_cot).__name__)
print("\nBảng con 2 cột:\n", bang_2_cot)
```
**Kết quả in ra (Output):**
```text
Kiểu df['Gia']: Series
Kiểu df[['Gia']]: DataFrame

Bảng con 2 cột:
           Mon  So_ly
0  Cà phê đen     10
1  Cà phê sữa     15
2     Trà đào      8
```

#### ✍️ 🎯 THỰC HÀNH 06 · Trích xuất cột & bảng con 2 cột
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Đen", "Sữa", "Bạc xỉu"],
    "Gia": [20000, 25000, 30000],
    "Doanh_thu": [200000, 375000, 300000]
})
# Lấy bảng con gồm 2 cột "Mon" và "Doanh_thu":
bang_con = df[...]
tong_dt = df[...].sum()
print(bang_con)
print("Tổng doanh thu:", tong_dt)
# Kết quả mong đợi: Tổng doanh thu: 875000
```

> 💡 **Xem lời giải mẫu Thực hành 06:**
```python
bang_con = df[["Mon", "Doanh_thu"]]
tong_dt = df["Doanh_thu"].sum()
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Câu lệnh nào trích xuất đúng hai cột "Mon" và "Gia" thành một DataFrame mới?

- [ ] **A.** df["Mon", "Gia"]
- [ ] **B.** df[["Mon", "Gia"]]
- [ ] **C.** df("Mon", "Gia")

---

## MỤC 08/10: Truy xuất theo hàng & cột: df.loc vs df.iloc
> 📖 **Tham chiếu bài giảng:** PDF tr. 21 · **Trọng tâm:** *Phân biệt rõ truy xuất theo nhãn tên (loc) và truy xuất theo vị trí số nguyên (iloc)*

Để chọn đồng thời cả **hàng** và **cột** theo tọa độ 2 chiều `[chọn_hàng, chọn_cột]`, Pandas cung cấp cặp công cụ quyền năng **`.loc`** (location — theo nhãn) và **`.iloc`** (integer location — theo chỉ số nguyên).

### 1. Bảng so sánh trực diện.loc và.iloc (PDF tr. 21)

| Tiêu chí | df.loc[hàng, cột] | df.iloc[hàng, cột] |
| :--- | :--- | :--- |
| Cách xác định | Theo tên nhãn ("M2", "Gia") | Theo vị trí số nguyên bắt đầu từ 0 (1, 1) |
| Cắt lát (Slicing) | Bao gồm cả điểm cuối (loc['M1':'M2'] lấy cả M1 và M2) | Không gồm điểm cuối (iloc[0:2] chỉ lấy 0 và 1) |
| Điều kiện lọc | Hỗ trợ truyền thẳng mặt nạ Boolean df.loc[mask, cols] | Không nhận trực tiếp tên cột dạng chuỗi |

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **📌 df.loc[0:2, ["Mon", "Gia"]]** — `Lấy các nhãn từ 0 ĐẾN 2` → **Trả về 3 dòng (0, 1, 2)** (.loc xem 0 và 2 là tên nhãn nên tính cả điểm cuối 2.)
- **📌 df.iloc[0:2, 0:2]** — `Lấy vị trí 0 ĐẾN TRƯỚC 2` → **Trả về 2 dòng (0, 1) & 2 cột (0, 1)** (.iloc tuân theo quy tắc slicing chuẩn của Python: start lấy, stop bỏ!)

#### 🐼 PANDAS · Ví dụ 08 (PDF tr. 21)
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Cà phê đen", "Cà phê sữa", "Bạc xỉu", "Trà đào"],
    "Gia": [20000, 25000, 30000, 35000],
    "So_ly": [10, 15, 12, 8]
}, index=["M1", "M2", "M3", "M4"])

print("1 ô bằng loc:", df.loc["M2", "Gia"])
print("1 ô bằng iloc:", df.iloc[1, 1])
print("\nCắt lát loc['M1':'M3'] (lấy cả M3):")
print(df.loc["M1":"M3", ["Mon", "Gia"]])
print("\nCắt lát iloc[0:2, 0:2] (chỉ lấy dòng 0, 1):")
print(df.iloc[0:2, 0:2])
```
**Kết quả in ra (Output):**
```text
1 ô bằng loc: 25000
1 ô bằng iloc: 25000

Cắt lát loc['M1':'M3'] (lấy cả M3):
           Mon    Gia
M1  Cà phê đen  20000
M2  Cà phê sữa  25000
M3     Bạc xỉu  30000

Cắt lát iloc[0:2, 0:2] (chỉ lấy dòng 0, 1):
           Mon    Gia
M1  Cà phê đen  20000
M2  Cà phê sữa  25000
```

#### ✍️ 🎯 THỰC HÀNH 07 · Truy xuất chính xác bằng loc và iloc
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Đen", "Sữa", "Trà đào"],
    "Gia": [20000, 25000, 35000]
}, index=["A", "B", "C"])

gia_c = df.loc[..., "Gia"]
mon_dau = df.iloc[..., ...]
print(f"Giá C: {gia_c} | Món đầu: {mon_dau}")
# Kết quả mong đợi: Giá C: 35000 | Món đầu: Đen
```

> 💡 **Xem lời giải mẫu Thực hành 07:**
```python
gia_c = df.loc["C", "Gia"]
mon_dau = df.iloc[0, 0]
```

> **💡 Mẹo ghi nhớ nhanh:** Chữ **`i`** trong `iloc` là viết tắt của **Integer** (số nguyên) — chỉ làm việc với vị trí `0, 1, 2...`. Không có chữ `i` (`loc`) là làm việc với **nhãn tên**!

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Với bảng df có chỉ mục mặc định 0, 1, 2, 3, biểu thức df.iloc[0:2] trả về bao nhiêu dòng?

- [ ] **A.** 3 dòng (vị trí 0, 1, 2)
- [ ] **B.** 2 dòng (vị trí 0 và 1)
- [ ] **C.** 1 dòng (chỉ vị trí 2)

---

## MỤC 09/10: Lọc dữ liệu với Mặt nạ Boolean (&, |, ~)
> 📖 **Tham chiếu bài giảng:** PDF tr. 22–24 · **Trọng tâm:** *Cơ chế 2 bước tạo mặt nạ True/False và quy tắc ngoặc đơn khi lọc nhiều điều kiện*

Trong thực tế phân tích, ta liên tục đặt câu hỏi kiểu: *"Tìm các đơn hàng Trà đào có số ly ≥ 3 ở khu vực Nội thành"*. Pandas thực hiện điều này bằng cơ chế **Mặt nạ Boolean (Boolean Masking)**.

### 1. Nguyên tắc lọc 2 bước trong Pandas (PDF tr. 23)

#### 🔄 CƠ CHẾ LỌC DỮ LIỆU 2 BƯỚC (BOOLEAN MASKING)
1. **Bảng gốc df** — Tất cả các dòng
2. **Bước 1: Tạo mặt nạ** — [False, False, True, True]
3. **Bước 2: Ốp mặt nạ** — Chỉ giữ lại các dòng True

#### 🐼 PANDAS · Ví dụ 09 (PDF tr. 23)
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Cà phê đen", "Cà phê sữa", "Bạc xỉu", "Trà đào"],
    "Gia": [20000, 25000, 30000, 35000]
})
# Bước 1: Tạo mặt nạ True/False
mat_na = df["Gia"] >= 30000
print("--- Mặt nạ Boolean ---")
print(mat_na)

# Bước 2: Ốp mặt nạ lên DataFrame
print("\n--- Kết quả lọc ---")
print(df[mat_na])
```
**Kết quả in ra (Output):**
```text
--- Mặt nạ Boolean ---
0    False
1    False
2     True
3     True
Name: Gia, dtype: bool

--- Kết quả lọc ---
       Mon    Gia
2  Bạc xỉu  30000
3  Trà đào  35000
```

### 2. Lọc nhiều điều kiện với &, |, ~ (PDF tr. 24)

#### 🧱 BA TOÁN TỬ KẾT HỢP MẶT NẠ TRONG PANDAS
- **[VÀ (AND)] `(đk1) & (đk2)`:** Chỉ giữ dòng thỏa mãn đồng thời cả hai điều kiện. Không dùng từ khóa and!
- **[HOẶC (OR)] `(đk1) | (đk2)`:** Giữ dòng thỏa mãn ít nhất một trong các điều kiện. Không dùng từ khóa or!
- **[PHỦ ĐỊNH (NOT)] `~(đk1)`:** Đảo ngược True ↔ False (giữ các dòng không thỏa điều kiện). Không dùng not!

#### ⚖️ So sánh trường hợp đúng & lỗi thường gặp
- **⛔ QUÊN NGOẶC ĐƠN HOẶC DÙNG and** — `df[df['Gia'] >= 25000 & df['So_ly'] >= 3]` → **TypeError / ValueError** (Toán tử & có độ ưu tiên cao hơn >= nên Python tính 25000 & df['So_ly'] trước và gây lỗi ngay!)
- **✅ BỌC NGOẶC ĐƠN TỪNG ĐIỀU KIỆN** — `df[(df['Gia'] >= 25000) & (df['So_ly'] >= 3)]` → **Lọc chính xác các dòng thỏa cả 2** (Luôn nhớ: Mỗi điều kiện bắt buộc bọc trong cặp ngoặc đơn ()!)

#### 🐼 PANDAS · Ví dụ 10 (PDF tr. 24)
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Cà phê đen", "Cà phê sữa", "Trà đào", "Bạc xỉu"],
    "Danh_muc": ["Cà phê", "Cà phê", "Trà", "Cà phê"],
    "Gia": [20000, 25000, 35000, 30000],
    "Trang_thai": ["Hoàn tất", "Hoàn tất", "Hủy", "Hoàn tất"]
})
# Điều kiện: (Danh mục là Cà phê VÀ Giá >= 25000) VÀ (KHÔNG bị Hủy)
kq = df[(df["Danh_muc"] == "Cà phê") & (df["Gia"] >= 25000) & ~(df["Trang_thai"] == "Hủy")]
print(kq)
```
**Kết quả in ra (Output):**
```text
          Mon Danh_muc    Gia Trang_thai
1  Cà phê sữa   Cà phê  25000   Hoàn tất
3     Bạc xỉu   Cà phê  30000   Hoàn tất
```

#### ✍️ 🎯 THỰC HÀNH 08 · Lọc nhiều điều kiện bằng & và |
```python
import pandas as pd

df = pd.DataFrame({
    "Mon": ["Đen", "Sữa", "Trà đào", "Matcha"],
    "Khu_vuc": ["Nội thành", "Ngoại thành", "Nội thành", "Ngoại thành"],
    "Thanh_toan": [60000, 120000, 40000, 80000]
})
# Lọc đơn (ở Nội thành HOẶC Thanh_toan >= 100000):
uu_tien = df[(df["Khu_vuc"] == "Nội thành") ... (df["Thanh_toan"] >= ...)]
print(uu_tien)
# Kết quả mong đợi: 3 dòng (Đen, Sữa, Trà đào)
```

> 💡 **Xem lời giải mẫu Thực hành 08:**
```python
uu_tien = df[(df["Khu_vuc"] == "Nội thành") | (df["Thanh_toan"] >= 100000)]
```

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Cách viết nào lọc đúng các dòng có Gia >= 25000 VÀ So_ly > 2 trong Pandas?

- [ ] **A.** df[df['Gia'] >= 25000 and df['So_ly'] > 2]
- [ ] **B.** df[(df['Gia'] >= 25000) & (df['So_ly'] > 2)]
- [ ] **C.** df[df['Gia'] >= 25000 & df['So_ly'] > 2]

---

## MỤC 10/10: Case study tổng hợp Pandas & Tổng kết Buổi 4
> 📖 **Tham chiếu bài giảng:** PDF tr. 25 · **Trọng tâm:** *Kết hợp khám phá, phát hiện ngoại lai, truy xuất và lọc đa điều kiện trên dữ liệu NeuTech Coffee*

Mục cuối cùng kết nối toàn bộ hộp đồ nghề Pandas của Buổi 4 trên một tập dữ liệu khách hàng & giao dịch giả lập tại NeuTech Coffee có chứa cả giá trị thiếu (`None`) và tuổi ngoại lai (`200`).

### 1. Thực hành quy trình phân tích hoàn chỉnh từ đầu đến cuối

#### 🐼 PANDAS · Ví dụ 11 (Case study tổng hợp)
```python
import pandas as pd

df = pd.DataFrame({
    "Khach": ["An", "Bình", "Chi", "Dũng", "Em", "Giang"],
    "Tuoi": [21, 200, 25, 29, -3, 24],
    "Chi_tieu": [150000, 90000, 220000, None, 110000, 180000],
    "VIP": [True, False, True, False, False, True]
})

print("1. Kích thước gốc:", df.shape)
print("\n2. Phát hiện bất thường qua describe():")
print(df.describe().round(1))

# 3. Lọc giữ lại khách có tuổi hợp lệ (0 < Tuoi <= 100) và không thiếu Chi_tieu
df_sach = df[(df["Tuoi"] > 0) & (df["Tuoi"] <= 100) & (df["Chi_tieu"].notna())]
print("\n3. Bảng sạch (VIP & hợp lệ):")
print(df_sach.loc[df_sach["VIP"] == True, ["Khach", "Tuoi", "Chi_tieu"]])
print("Tổng chi tiêu khách VIP hợp lệ:", int(df_sach.loc[df_sach["VIP"], "Chi_tieu"].sum()))
```
**Kết quả in ra (Output):**
```text
1. Kích thước gốc: (6, 4)

2. Phát hiện bất thường qua describe():
        Tuoi  Chi_tieu
count    6.0       5.0
mean    49.3  150000.0
std     74.7   52440.4
min     -3.0   90000.0
25%     21.8  110000.0
50%     24.5  150000.0
75%     28.0  180000.0
max    200.0  220000.0

3. Bảng sạch (VIP & hợp lệ):
   Khach  Tuoi  Chi_tieu
0     An    21  150000.0
2    Chi    25  220000.0
5  Giang    24  180000.0
Tổng chi tiêu khách VIP hợp lệ: 550000
```

### 2. Tổng kết hộp đồ nghề Pandas Buổi 4 (PDF tr. 25)

| Chuyên đề | Công cụ cốt lõi | Ghi nhớ vàng |
| :--- | :--- | :--- |
| Cấu trúc dữ liệu | Series (1D), DataFrame (2D: columns, index, values) | Mỗi cột của DataFrame là một Series dùng chung Index. |
| Khám phá dữ liệu | head(), tail(), sample(), shape, info(), describe() | Dùng info() bắt lỗi kiểu object/thiếu dữ liệu; dùng describe() bắt ngoại lai. |
| Truy xuất | df[col], df[[c1, c2]], loc, iloc | loc dùng nhãn (tính điểm cuối); iloc dùng số nguyên (bỏ điểm cuối). |
| Lọc dữ liệu | Mặt nạ Boolean + &, \|, ~ | Bắt buộc bọc từng điều kiện trong dấu ngoặc đơn ()! |

> **Bước tiếp theo Kết nối sang Buổi 5 & Buổi 6:** Khi đã thành thạo thao tác trên `DataFrame`, ở các buổi tiếp theo bạn sẽ học cách đọc/ghi hàng trăm nghìn dòng dữ liệu từ file `CSV`, `Excel`, làm sạch dữ liệu thiếu (`fillna`, `dropna`) và biến đổi/nhóm dữ liệu (`groupby`, `sort_values`).

> **🎉 Chúc mừng bạn đã hoàn thành 10 mục lý thuyết của Buổi 4!** Trả lời câu kiểm tra cuối để mở khóa bài tổng kết 8 câu và nhận **Chứng nhận Hoàn thành Buổi 4**.

### 🛡️ Câu hỏi chốt chặn qua bài (Kiểm tra trước khi qua mục tiếp theo):
**Câu hỏi:** Trong một quy trình phân tích bảng dữ liệu mới bằng Pandas, thứ tự thao tác hợp lý nhất là gì?

- [ ] **A.** Lọc xóa dữ liệu ngay lập tức trước khi xem bảng có những cột nào
- [ ] **B.** Xem mẫu (head/tail) → Kiểm tra cấu trúc & kiểu (shape/info) → Thống kê bắt ngoại lai (describe) → Truy xuất và lọc
- [ ] **C.** In toàn bộ 1 triệu dòng ra màn hình bằng print(df)

---

## ĐÁNH GIÁ CUỐI BÀI: Kiểm tra tổng kết & Chứng nhận hoàn thành
> Để nhận chứng nhận hoàn thành bài học, người học cần hoàn thành **10/10 mục học** và trả lời đúng **tối thiểu 7/8 câu hỏi tổng kết**.

### Câu 1. Hai cấu trúc dữ liệu chính của thư viện Pandas là gì?
- [ ] **A.** list và dict
- [ ] **B.** Series (1 chiều) và DataFrame (2 chiều)
- [ ] **C.** tuple và set

### Câu 2. Ba thuộc tính cốt lõi của DataFrame df gồm những gì?
- [ ] **A.** df.columns, df.index, df.values
- [ ] **B.** df.head(), df.tail(), df.sample()
- [ ] **C.** df.loc, df.iloc, df.shape

### Câu 3. Lệnh nào trả về kích thước (số hàng, số cột) của DataFrame df?
- [ ] **A.** df.shape()
- [ ] **B.** df.shape
- [ ] **C.** df.info

### Câu 4. Cột "Độ tuổi" khi chạy df.info() có dtype là object nghĩa là gì?
- [ ] **A.** Dữ liệu cột đó thuần số nguyên
- [ ] **B.** Có chứa giá trị không phải số (như chuỗi), cần làm sạch và chuyển kiểu
- [ ] **C.** Cột đó không có dữ liệu nào

### Câu 5. Khi lấy một cột bằng df["Gia"] vs df[["Gia"]], kiểu trả về lần lượt là gì?
- [ ] **A.** Series và DataFrame
- [ ] **B.** DataFrame và Series
- [ ] **C.** Cả hai đều là list

### Câu 6. Sự khác biệt giữa df.loc và df.iloc là gì?
- [ ] **A.** loc truy xuất theo nhãn tên; iloc truy xuất theo vị trí số nguyên
- [ ] **B.** loc chỉ dùng cho Series; iloc chỉ dùng cho DataFrame
- [ ] **C.** Không có sự khác biệt nào

### Câu 7. Lọc đa điều kiện trong Pandas sử dụng các toán tử nào?
- [ ] **A.** and, or, not
- [ ] **B.** &, |, ~ (và mỗi điều kiện phải bọc trong ngoặc đơn)
- [ ] **C.** +, -, *

### Câu 8. Hàm nào giúp xem ngẫu nhiên n dòng dữ liệu để kiểm tra khách quan?
- [ ] **A.** df.head(n)
- [ ] **B.** df.tail(n)
- [ ] **C.** df.sample(n)

---

## 🎓 Mẫu chứng nhận hoàn thành bài học (Certificate Format)
Khi sinh viên đạt từ 7/8 câu trở lên và hoàn thành đầy đủ 10 mục học, hệ thống sẽ cấp mã chứng nhận offline và cho phép xuất ảnh PNG chứng nhận (`CHỨNG NHẬN HOÀN THÀNH BÀI HỌC`) theo mẫu:
```text
CHỨNG NHẬN HOÀN THÀNH BÀI HỌC
Bài 4: Giới thiệu thư viện Pandas
Họ và tên: [Họ tên học viên]
Mã học viên: [Mã sinh viên]   |   Lớp / Khóa: [Mã lớp]
Hoàn thành: 10/10 mục học và [Điểm]/8 câu kiểm tra cuối bài
Mã chứng nhận: B4-[Năm]-[MãHexNgẫuNhiên]
Hình thức: tự đánh giá offline trong trình duyệt; hoàn thành lộ trình bài học.
```

---

## 🔑 Bảng đáp án & Giải thích (Answer Key)

### 1. Đáp án câu hỏi chốt chặn từng mục (10 Checkpoints)
| Mục | Tiêu đề chuyên đề | Đáp án | Giải thích ngắn gọn |
| :---: | :--- | :---: | :--- |
| **01** | Thư viện Pandas là gì & Tại sao cần Pandas? | **B** | Quy ước chuẩn quốc tế để nạp thư viện Pandas là import pandas as pd. |
| **02** | Cấu trúc 1 chiều: Series & Nhãn chỉ mục | **B** | Series là mảng 1 chiều có gắn nhãn chỉ mục (mặc định là số hoặc tùy biến bằng chuỗi). |
| **03** | Cấu trúc 2 chiều: DataFrame & Ba thành phần cốt lõi | **B** | Ba thành phần cốt lõi của DataFrame là df.columns, df.index và df.values. |
| **04** | Xem trước mẫu dữ liệu: head(), tail(), sample() | **B** | df.sample(n) dùng để trích ngẫu nhiên n dòng dữ liệu bất kỳ. |
| **05** | Kiểm tra kích thước & cấu trúc bảng: shape và info() | **B** | 92 non-null trên 100 hàng nghĩa là thiếu 8 giá trị; dtype object cho cột tuổi báo hiệu có dữ liệu không thuần số. |
| **06** | Thống kê mô tả (describe()) & Tư duy phát hiện bất thường | **B** | Tuổi max = 200 là giá trị ngoại lai vô lý cần kiểm tra và làm sạch trước khi phân tích. |
| **07** | Chỉ mục (Index) & Truy xuất dữ liệu theo cột | **B** | Chọn nhiều cột bắt buộc truyền danh sách tên cột vào 2 cặp ngoặc vuông: df[['Mon', 'Gia']]. |
| **08** | Truy xuất theo hàng & cột: df.loc vs df.iloc | **B** | df.iloc[0:2] cắt theo vị trí số nguyên nên không lấy điểm cuối (chỉ lấy dòng 0 và 1). |
| **09** | Lọc dữ liệu với Mặt nạ Boolean (&, \|, ~) | **B** | Trong Pandas dùng &, \|, ~ và bắt buộc bọc từng điều kiện trong dấu ngoặc đơn (). |
| **10** | Case study tổng hợp Pandas & Tổng kết Buổi 4 | **B** | Cần xem mẫu (head/tail) → kiểm tra cấu trúc (shape/info) → thống kê (describe) → truy xuất & lọc. |

### 2. Tổng hợp lời giải 8 bài thực hành điền chỗ trống trong bài giảng
#### Bài thực hành 01 (Mục 02)
```python
menu = pd.Series(gia, index=mon)
```

#### Bài thực hành 02 (Mục 03)
```python
df = pd.DataFrame(du_lieu)
print("Số cột:", len(df.columns))
print("Số hàng:", len(df.index))
```

#### Bài thực hành 03 (Mục 04)
```python
dau = df.head(2)
cuoi = df.tail(2)
```

#### Bài thực hành 04 (Mục 05)
```python
so_hang, so_cot = df.shape
print(f"Bảng có {so_hang} dòng và {so_cot} cột")
df.info()
```

#### Bài thực hành 05 (Mục 06)
```python
tk = df.describe()
print(tk)
print("Trung bình (mean):", tk.loc["mean", "Doanh_thu"])
print("Trung vị (50%):", tk.loc["50%", "Doanh_thu"])
```

#### Bài thực hành 06 (Mục 07)
```python
bang_con = df[["Mon", "Doanh_thu"]]
tong_dt = df["Doanh_thu"].sum()
```

#### Bài thực hành 07 (Mục 08)
```python
gia_c = df.loc["C", "Gia"]
mon_dau = df.iloc[0, 0]
```

#### Bài thực hành 08 (Mục 09)
```python
uu_tien = df[(df["Khu_vuc"] == "Nội thành") | (df["Thanh_toan"] >= 100000)]
```

### 3. Đáp án bài kiểm tra tổng kết cuối bài (8 câu Quiz)
| Câu | Đáp án đúng | Chi tiết phương án |
| :---: | :---: | :--- |
| **1** | **B** | Series (1 chiều) và DataFrame (2 chiều) |
| **2** | **A** | df.columns, df.index, df.values |
| **3** | **B** | df.shape |
| **4** | **B** | Có chứa giá trị không phải số (như chuỗi), cần làm sạch và chuyển kiểu |
| **5** | **A** | Series và DataFrame |
| **6** | **A** | loc truy xuất theo nhãn tên; iloc truy xuất theo vị trí số nguyên |
| **7** | **B** | &, \|, ~ (và mỗi điều kiện phải bọc trong ngoặc đơn) |
| **8** | **C** | df.sample(n) |
