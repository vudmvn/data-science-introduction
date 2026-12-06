# Giáo Trình Bài Giảng Tương Tác — Bài 4: Giới thiệu thư viện Pandas
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Giao diện bài giảng tương tác trực tuyến:** [`bai-4-bai-giang-tuong-tac.html`](./bai-4-bai-giang-tuong-tac.html)  
> **Tài liệu học tập nguồn:** `Bài 4_Giới thiệu thư viện Pandas.pdf` (25 trang)  
> **Bộ đề trắc nghiệm tự chấm:** [`bai-4-quiz-tu-cham.md`](./bai-4-quiz-tu-cham.md) · [`bai-4-quiz-dap-an.md`](./bai-4-quiz-dap-an.md)  
> **Bộ 10 bài tập tự làm thực hành:** [`bai-4-bai-tap-tu-lam.md`](./bai-4-bai-tap-tu-lam.md) · [`bai-4-bai-tap-dap-an.md`](./bai-4-bai-tap-dap-an.md)  
> **Bối cảnh kinh doanh xuyên suốt:** Chuỗi cửa hàng cà phê giả định **NeuTech Coffee**

---

## 📌 Tổng quan lộ trình học tập tuần tự (10 mục học)

| Mục | Tiêu đề chuyên đề | Trang PDF | Khái niệm cốt lõi |
| :---: | :--- | :---: | :--- |
| **01** | **Thư viện Pandas là gì & Tại sao cần Pandas?** | tr. 1–6 | `import pandas as pd`, ưu thế xử lý dữ liệu bảng lớn |
| **02** | **Cấu trúc 1 chiều: `Series` & Nhãn chỉ mục** | tr. 7–10 | Mảng 1D có `index` mặc định hoặc tùy biến bằng chuỗi |
| **03** | **Cấu trúc 2 chiều: `DataFrame` & 3 thành phần cốt lõi** | tr. 8, 11–12 | `df.columns`, `df.index`, `df.values`, khởi tạo từ `dict` |
| **04** | **Xem trước mẫu dữ liệu: `head()`, `tail()`, `sample()`** | tr. 13–14 | Xem dòng đầu, cuối và mẫu ngẫu nhiên `random_state` |
| **05** | **Kiểm tra kích thước & cấu trúc: `shape` và `info()`** | tr. 15 | `(số_hàng, số_cột)`, `Non-Null Count`, `Dtype`, RAM |
| **06** | **Thống kê mô tả (`describe()`) & Phát hiện bất thường** | tr. 16–17 | `count, mean, std, min, 25%, 50%, 75%, max`; bắt lỗi kiểu `object` và ngoại lai |
| **07** | **Chỉ mục (`Index`) & Truy xuất theo cột** | tr. 18–20 | Hai trục dữ liệu; `df['Col']` (`Series`) vs `df[['Col']]` (`DataFrame`) |
| **08** | **Truy xuất hàng & cột: `df.loc` vs `df.iloc`** | tr. 21 | Nhãn tên (`loc` tính điểm cuối) vs vị trí số (`iloc` bỏ điểm cuối) |
| **09** | **Lọc dữ liệu với Mặt nạ Boolean (`&`, `|`, `~`)** | tr. 22–24 | Mặt nạ `True/False`, bắt buộc bọc ngoặc đơn `( )` cho từng điều kiện |
| **10** | **Case study tổng hợp Pandas & Tổng kết Buổi 4** | tr. 25 | Quy trình EDA chuẩn kết hợp phát hiện ngoại lai và lọc dữ liệu |

---

## MỤC 01/10: Thư viện Pandas là gì & Tại sao cần Pandas?
> 📖 **Tham chiếu:** PDF tr. 1–6

- **Pandas** (phát triển từ năm 2008) là thư viện Python mã nguồn mở chuyên để xử lý, phân tích và thao tác dữ liệu bảng.
- **Ưu điểm nổi bật:** Xử lý hàng triệu dòng, cú pháp ngắn gọn, nhiều công cụ làm sạch/biến đổi, tích hợp mượt mà với `NumPy`, `Matplotlib`, `Scikit-learn`.
- **Quy ước nhập thư viện:** `import pandas as pd` (và `df` thường dùng để đặt tên cho biến `DataFrame`).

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

---

## MỤC 02/10: Cấu trúc 1 chiều — `Series` & Nhãn chỉ mục
> 📖 **Tham chiếu:** PDF tr. 7–10

- **`Series`** là cấu trúc dữ liệu mảng 1 chiều đi kèm nhãn chỉ mục (`index`).
- Nhãn chỉ mục mặc định là số nguyên `0, 1, 2...` (tương tự `list`), hoặc có thể tùy biến bằng chuỗi ký tự (`index=["Đen", "Sữa", "Bạc xỉu"]`).

```python
import pandas as pd

gia_mon = pd.Series([20000, 25000, 30000], index=["Đen", "Sữa", "Bạc xỉu"])
print(gia_mon["Bạc xỉu"])  # 30000
print(gia_mon * 0.9)       # Giảm 10% hàng loạt
```

---

## MỤC 03/10: Cấu trúc 2 chiều — `DataFrame` & 3 thành phần cốt lõi
> 📖 **Tham chiếu:** PDF tr. 8, 11–12

- **`DataFrame`** là cấu trúc dữ liệu dạng bảng 2 chiều (hàng và cột). Mỗi cột của `DataFrame` thực chất là một `Series` dùng chung trục chỉ mục hàng.
- **Ba thành phần cốt lõi (thuộc tính, không dùng `()`):**
  - `df.columns`: Nhãn tên các cột.
  - `df.index`: Nhãn chỉ mục các hàng.
  - `df.values`: Mảng dữ liệu 2 chiều bên trong bảng.
- **Lưu ý khi khởi tạo từ `dict`:** Mọi danh sách giá trị của các cột phải có **cùng độ dài**.

---

## MỤC 04/10: Xem trước mẫu dữ liệu — `head()`, `tail()`, `sample()`
> 📖 **Tham chiếu:** PDF tr. 13–14

- Không in toàn bộ bảng lớn ra màn hình; chỉ xem trước mẫu để kiểm tra: dữ liệu nạp vào đúng chưa, cấu trúc các cột, và định dạng dữ liệu.
- `df.head(n=5)`: xem `n` dòng đầu tiên.
- `df.tail(n=5)`: xem `n` dòng cuối cùng (giúp phát hiện dòng tổng cộng thừa ở cuối file Excel).
- `df.sample(n)`: lấy ngẫu nhiên `n` dòng (nên truyền thêm `random_state=42` để lặp lại cùng kết quả).

---

## MỤC 05/10: Kiểm tra kích thước & cấu trúc — `shape` và `info()`
> 📖 **Tham chiếu:** PDF tr. 15

- `df.shape`: Thuộc tính (không có `()`) trả về tuple `(số_hàng, số_cột)`.
- `df.info()`: Phương thức (có `()`) in tóm tắt số hàng, số cột, kiểu dữ liệu (`Dtype`), số lượng giá trị không trống (`Non-Null Count`) và mức tiêu hao bộ nhớ.

---

## MỤC 06/10: Thống kê mô tả (`describe()`) & Tư duy phát hiện bất thường
> 📖 **Tham chiếu:** PDF tr. 16–17

- `df.describe()` tính 8 đại lượng cho các cột số: `count`, `mean`, `std`, `min`, `25%`, `50%` (trung vị), `75%`, `max`.
- **Tư duy phân tích dữ liệu (PDF tr. 17):**
  - Nhìn `df.info()` thấy cột `"Độ tuổi"` có kiểu `object` → chứa chuỗi không thuần số → cần làm sạch và ép kiểu.
  - Nhìn `df.describe()` thấy cột `"Độ tuổi"` có `max = 200` (hoặc `min < 0`) → giá trị ngoại lai bất thường cần kiểm tra lại dòng gốc.

---

## MỤC 07/10: Chỉ mục (`Index`) & Truy xuất theo cột
> 📖 **Tham chiếu:** PDF tr. 18–20

- `DataFrame` có chỉ mục trên 2 trục: hàng (`df.index`) và cột (`df.columns`).
- `df["Cột_1"]`: trả về `Series` (1 chiều).
- `df[["Cột_1"]]` hoặc `df[["Cột_1", "Cột_2"]]`: trả về `DataFrame` (2 chiều). Lưu ý bắt buộc dùng **2 cặp ngoặc vuông `[[ ]]`** khi chọn danh sách cột.

---

## MỤC 08/10: Truy xuất hàng & cột — `df.loc` vs `df.iloc`
> 📖 **Tham chiếu:** PDF tr. 21

| Tiêu chí | `df.loc[hàng, cột]` | `df.iloc[hàng, cột]` |
| :--- | :--- | :--- |
| **Tham chiếu theo** | Nhãn tên (`"M2"`, `"Gia"`) | Vị trí số nguyên từ `0` (`1`, `1`) |
| **Cắt lát (Slicing)** | **Tính cả điểm cuối** (`'M1':'M3'`) | **Không tính điểm cuối** (`0:2` chỉ lấy `0, 1`) |

---

## MỤC 09/10: Lọc dữ liệu với Mặt nạ Boolean (`&`, `|`, `~`)
> 📖 **Tham chiếu:** PDF tr. 22–24

- **Nguyên tắc 2 bước:**
  1. Tạo mặt nạ `True/False`: `mask = df["Gia"] >= 30000`
  2. Ốp mặt nạ lên bảng: `df[mask]`
- **Lọc nhiều điều kiện:** Dùng `&` (VÀ), `|` (HOẶC), `~` (PHỦ ĐỊNH). **Không dùng `and/or/not`** và **bắt buộc bọc từng điều kiện trong dấu ngoặc đơn `(...)`**:
  ```python
  df[(df["Danh_muc"] == "Cà phê") & (df["Gia"] >= 25000) & ~(df["Trang_thai"] == "Hủy")]
  ```

---

## MỤC 10/10: Case study tổng hợp & Tổng kết Buổi 4
> 📖 **Tham chiếu:** PDF tr. 25

```python
import pandas as pd

df = pd.DataFrame({
    "Khach": ["An", "Bình", "Chi", "Dũng", "Em", "Giang"],
    "Tuoi": [21, 200, 25, 29, -3, 24],
    "Chi_tieu": [150000, 90000, 220000, None, 110000, 180000],
    "VIP": [True, False, True, False, False, True]
})

df_sach = df[(df["Tuoi"] > 0) & (df["Tuoi"] <= 100) & (df["Chi_tieu"].notna())]
print(df_sach.loc[df_sach["VIP"] == True, ["Khach", "Tuoi", "Chi_tieu"]])
```
