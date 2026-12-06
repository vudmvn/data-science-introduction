# Phiếu Bài Tập Tự Làm & Vận Dụng — Bài 4: Giới thiệu thư viện Pandas
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Thời gian làm bài gợi ý:** 60 – 90 phút  
> **Quy mô:** 10 bài tập lập trình Pandas (5 bài điền chỗ trống `...` + 5 bài tự viết mã) · **Tổng điểm:** 100 điểm (10 điểm/bài)  
> **Tệp giao diện tự chấm trực tuyến:** [`bai-4-bai-tap-tu-lam.html`](./bai-4-bai-tap-tu-lam.html)  
> **Tài liệu học tập nguồn:** `Bài 4_Giới thiệu thư viện Pandas.pdf` (25 trang)  
> **Quy ước chấm tự động:** Giữ nguyên dòng `# === KẾT THÚC DỮ LIỆU MẪU ===` và tên các biến kết quả theo yêu cầu để hệ thống chấm tự động trên 3 bộ kiểm thử bằng Pyodide + Pandas.

---

## 📊 Cấu trúc ma trận bài tập thực hành (10 bài - 100 điểm)

| STT | Mã bài | Tên bài tập | Nhóm nghiệp vụ | Hình thức | Thang điểm | Nội dung kỹ thuật trọng tâm |
| :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | `p01` | **Khởi tạo Series bảng giá có nhãn tên món** | Cấu trúc Series | Điền chỗ trống (`...`) | **10 điểm** | `pd.Series(data, index=...)`, tra cứu theo nhãn |
| 2 | `p02` | **Tạo DataFrame từ dict & kiểm tra shape, columns** | Cấu trúc DataFrame | Điền chỗ trống (`...`) | **10 điểm** | `pd.DataFrame(dict)`, `df.shape`, `df.columns` |
| 3 | `p03` | **Xem trước dòng đầu/cuối với head() và tail()** | Khám phá dữ liệu | Điền chỗ trống (`...`) | **10 điểm** | `df.head(2)`, `df.tail(2)`, tổng cột |
| 4 | `p04` | **Đọc bảng thống kê mô tả describe()** | Thống kê mô tả | Điền chỗ trống (`...`) | **10 điểm** | `df.describe()`, trích xuất `mean`, `50%`, `max` |
| 5 | `p05` | **Phân biệt trích xuất 1 cột (Series) và bảng con (DataFrame)** | Truy xuất cột | Điền chỗ trống (`...`) | **10 điểm** | `df['Col']` vs `df[['Col1', 'Col2']]` |
| 6 | `p06` | **Truy xuất theo nhãn (loc) và vị trí số (iloc)** | Truy xuất loc & iloc | Tự viết mã | **10 điểm** | `df.loc[nhãn, cột]`, `df.iloc[0:2, :]` |
| 7 | `p07` | **Tạo mặt nạ Boolean lọc món theo ngưỡng giá** | Lọc dữ liệu 1 điều kiện | Tự viết mã | **10 điểm** | `mat_na = df['Gia'] >= ...`, `df[mat_na]` |
| 8 | `p08` | **Lọc kết hợp nhiều điều kiện bằng toán tử &** | Lọc đa điều kiện | Tự viết mã | **10 điểm** | `(đk1) & (đk2)` với ngoặc đơn bắt buộc |
| 9 | `p09` | **Lọc phức hợp dùng \| (HOẶC), ~ (PHỦ ĐỊNH) & .loc** | Lọc đa điều kiện | Tự viết mã | **10 điểm** | Kết hợp `~`, `&`, `\|` và chọn cột bằng `.loc` |
| 10 | `p10` | **Làm sạch ngoại lai tuổi & thống kê chi tiêu VIP** | Tư duy phân tích tổng hợp | Tự viết mã | **10 điểm** | Lọc ngoại lai `(0 < Tuoi <= 100)`, tính mean và sum VIP |
| | | **TỔNG CỘNG** | | | **100 điểm** | **10 bài thực hành xử lý dữ liệu kinh doanh bằng Pandas** |

---

## 📝 Chi tiết 10 bài tập tự làm

## Bài 01. Khởi tạo Series bảng giá có nhãn tên món
- **Mã bài tập:** `p01` | **Nhóm chuyên môn:** `Cấu trúc Series` | **Hình thức:** `Điền chỗ trống (...)` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> NeuTech Coffee muốn lưu bảng giá bằng cấu trúc 1 chiều Series với nhãn chỉ mục là tên món để tra cứu nhanh theo tên.

### Yêu cầu thực hiện:
1. Tạo Series `gia_series` từ `gia_list` với `index=ten_mon`.
2. Tra giá của `mon_can_tra` và ép sang `int` lưu vào `gia_bac_xiu`.
3. In đúng mẫu: `Số món: 4 | Giá Bạc xỉu: 30000đ`.

### Đầu ra mẫu cần đạt:
```text
Số món: 4 | Giá Bạc xỉu: 30000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Giá tra được** (`gia_bac_xiu`): `5 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `5 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
ten_mon = ['Cà phê đen', 'Cà phê sữa', 'Bạc xỉu', 'Trà đào']
gia_list = [20000, 25000, 30000, 35000]
mon_can_tra = 'Bạc xỉu'
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
gia_series = pd.Series(..., index=...)
gia_bac_xiu = int(gia_series[...])
print(f"Số món: {len(gia_series)} | Giá {mon_can_tra}: {gia_bac_xiu}đ")
```

> 💡 **Gợi ý phương pháp:** Dùng `pd.Series(gia_list, index=ten_mon)` và truy cập `gia_series[mon_can_tra]`.

---

## Bài 02. Tạo DataFrame từ dict & kiểm tra shape, columns
- **Mã bài tập:** `p02` | **Nhóm chuyên môn:** `Cấu trúc DataFrame` | **Hình thức:** `Điền chỗ trống (...)` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Chuyển đổi từ điển dữ liệu bán hàng thành bảng DataFrame, sau đó giải nén kích thước và lấy danh sách tên cột.

### Yêu cầu thực hiện:
1. Tạo `df = pd.DataFrame(du_lieu)`.
2. Giải nén `df.shape` vào `so_hang, so_cot`.
3. Lưu `list(df.columns)` vào biến `ten_cac_cot`.
4. In đúng mẫu: `Kích thước: 3 hàng x 3 cột | Cột: ['Mon', 'Gia', 'So_ly']`.

### Đầu ra mẫu cần đạt:
```text
Kích thước: 3 hàng x 3 cột | Cột: ['Mon', 'Gia', 'So_ly']
```

### Tiêu chí chấm điểm (10 điểm):
- **Số hàng** (`so_hang`): `2 điểm`
- **Số cột** (`so_cot`): `2 điểm`
- **Danh sách cột** (`ten_cac_cot`): `3 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
du_lieu = {'Mon': ['Cà phê sữa', 'Trà đào', 'Bạc xỉu'], 'Gia': [25000, 35000, 30000], 'So_ly': [4, 2, 3]}
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
df = pd.DataFrame(...)
so_hang, so_cot = df. ...
ten_cac_cot = list(df. ...)
print(f"Kích thước: {so_hang} hàng x {so_cot} cột | Cột: {ten_cac_cot}")
```

> 💡 **Gợi ý phương pháp:** Nhớ `df.shape` và `df.columns` là thuộc tính nên viết không có dấu `()`.

---

## Bài 03. Xem trước dòng đầu/cuối với head() và tail()
- **Mã bài tập:** `p03` | **Nhóm chuyên môn:** `Khám phá dữ liệu` | **Hình thức:** `Điền chỗ trống (...)` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Trích xuất 2 dòng đầu tiên và 2 dòng cuối cùng của bảng thực đơn để kiểm tra tính toàn vẹn của dữ liệu.

### Yêu cầu thực hiện:
1. Dùng `df.head(2)` lưu vào `dau_bang` và `df.tail(2)` lưu vào `cuoi_bang`.
2. Tính `so_dong_dau = len(dau_bang)` và `tong_gia_cuoi = int(cuoi_bang["Gia"].sum())`.
3. In đúng mẫu: `Đầu: 2 dòng | Tổng giá 2 dòng cuối: 80000đ`.

### Đầu ra mẫu cần đạt:
```text
Đầu: 2 dòng | Tổng giá 2 dòng cuối: 80000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Số dòng đầu** (`so_dong_dau`): `3 điểm`
- **Tổng giá 2 dòng cuối** (`tong_gia_cuoi`): `4 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({'Mon': ['Đen', 'Sữa', 'Bạc xỉu', 'Trà đào', 'Matcha'], 'Gia': [20000, 25000, 30000, 35000, 45000]})
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
dau_bang = df. ...(2)
cuoi_bang = df. ...(2)
so_dong_dau = len(dau_bang)
tong_gia_cuoi = int(cuoi_bang['Gia'].sum())
print(f"Đầu: {so_dong_dau} dòng | Tổng giá 2 dòng cuối: {tong_gia_cuoi}đ")
```

> 💡 **Gợi ý phương pháp:** `head(2)` lấy 2 dòng đầu, `tail(2)` lấy 2 dòng cuối.

---

## Bài 04. Đọc bảng thống kê mô tả describe()
- **Mã bài tập:** `p04` | **Nhóm chuyên môn:** `Thống kê mô tả` | **Hình thức:** `Điền chỗ trống (...)` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Sử dụng `df.describe()` để trích xuất nhanh giá trị trung bình (`mean`), trung vị (`50%`) và giá trị lớn nhất (`max`) của cột `Doanh_thu`.

### Yêu cầu thực hiện:
1. Gọi `df.describe()` lưu vào `bang_thong_ke`.
2. Lấy `mean` (làm tròn 1 chữ số), `max` và `50%` từ `bang_thong_ke`.
3. In đúng mẫu: `TB: 140.0 | Trung vị: 140.0 | Max: 180.0`.

### Đầu ra mẫu cần đạt:
```text
TB: 140.0 | Trung vị: 140.0 | Max: 180.0
```

### Tiêu chí chấm điểm (10 điểm):
- **Trung bình** (`gia_trung_binh`): `3 điểm`
- **Trung vị 50%** (`trung_vi`): `3 điểm`
- **Giá trị max** (`gia_lon_nhat`): `2 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `2 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({'Doanh_thu': [100.0, 120.0, 140.0, 160.0, 180.0]})
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
bang_thong_ke = df. ...()
gia_trung_binh = round(float(bang_thong_ke.loc['...', 'Doanh_thu']), 1)
gia_lon_nhat = float(bang_thong_ke.loc['...', 'Doanh_thu'])
trung_vi = float(bang_thong_ke.loc['...', 'Doanh_thu'])
print(f"TB: {gia_trung_binh} | Trung vị: {trung_vi} | Max: {gia_lon_nhat}")
```

> 💡 **Gợi ý phương pháp:** Truy xuất các hàng trong `bang_thong_ke` bằng `.loc['mean', 'Doanh_thu']`, `.loc['max', ...]`, `.loc['50%', ...]`.

---

## Bài 05. Phân biệt trích xuất 1 cột (Series) và bảng con (DataFrame)
- **Mã bài tập:** `p05` | **Nhóm chuyên môn:** `Truy xuất cột` | **Hình thức:** `Điền chỗ trống (...)` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Trích xuất riêng cột `Gia` dạng Series, bảng con 2 cột `Mon` & `Doanh_thu` dạng DataFrame, và tính tổng doanh thu.

### Yêu cầu thực hiện:
1. Lấy `cot_gia = df['Gia']`.
2. Lấy `bang_con = df[['Mon', 'Doanh_thu']]`.
3. Tính `tong_doanh_thu = int(bang_con['Doanh_thu'].sum())`.
4. In đúng mẫu: `Kiểu 1 cột: Series | Kiểu bảng con: DataFrame | Tổng DT: 855000đ`.

### Đầu ra mẫu cần đạt:
```text
Kiểu 1 cột: Series | Kiểu bảng con: DataFrame | Tổng DT: 855000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Tổng doanh thu** (`tong_doanh_thu`): `5 điểm`
- **Đầu ra & kiểu đối tượng đúng mẫu** (`__output__`): `5 điểm`

### Mã nguồn khởi đầu (Điền vào chỗ trống `...`):
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({'Mon': ['Đen', 'Sữa', 'Đào'], 'Gia': [20000, 25000, 35000], 'Doanh_thu': [200000, 375000, 280000]})
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP (ĐIỀN VÀO CHỖ TRỐNG ...)
cot_gia = df[...]
bang_con = df[...]
tong_doanh_thu = int(bang_con['Doanh_thu'].sum())
print(f"Kiểu 1 cột: {type(cot_gia).__name__} | Kiểu bảng con: {type(bang_con).__name__} | Tổng DT: {tong_doanh_thu}đ")
```

> 💡 **Gợi ý phương pháp:** Chọn nhiều cột bắt buộc dùng 2 cặp ngoặc vuông `df[['Mon', 'Doanh_thu']]`.

---

## Bài 06. Truy xuất theo nhãn (loc) và vị trí số (iloc)
- **Mã bài tập:** `p06` | **Nhóm chuyên môn:** `Truy xuất loc & iloc` | **Hình thức:** `Tự viết mã` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Bảng `df` có chỉ mục hàng dạng chuỗi (ví dụ `M1`, `M2`, `M3`). Hãy kết hợp `df.loc` và `df.iloc` để lấy giá trị ô và cắt lát 2 dòng đầu.

### Yêu cầu thực hiện:
1. Dùng `df.loc[nhan_hang, 'Gia']` lấy giá trị số nguyên lưu vào `gia_loc`.
2. Dùng `df.iloc[0, 0]` lấy tên món ở dòng đầu lưu vào `ten_iloc`.
3. Dùng `df.iloc[0:2, :]` cắt 2 dòng đầu lưu vào `lat_cat_iloc` và lấy `len(...)` vào `so_hang_cat`.
4. In đúng mẫu: `loc: 25000đ | iloc[0,0]: Cà phê đen | Số dòng iloc[0:2]: 2`.

### Đầu ra mẫu cần đạt:
```text
loc: 25000đ | iloc[0,0]: Cà phê đen | Số dòng iloc[0:2]: 2
```

### Tiêu chí chấm điểm (10 điểm):
- **Giá lấy bằng loc** (`gia_loc`): `3 điểm`
- **Tên lấy bằng iloc** (`ten_iloc`): `2 điểm`
- **Số dòng cắt iloc[0:2]** (`so_hang_cat`): `2 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({'Mon': ['Cà phê đen', 'Cà phê sữa', 'Trà đào'], 'Gia': [20000, 25000, 35000]}, index=['M1', 'M2', 'M3'])
nhan_hang = 'M2'
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP

```

> 💡 **Gợi ý phương pháp:** `df.loc[nhãn_hàng, 'tên_cột']` còn `df.iloc[vị_trí_hàng, vị_trí_cột]`.

---

## Bài 07. Tạo mặt nạ Boolean lọc món theo ngưỡng giá
- **Mã bài tập:** `p07` | **Nhóm chuyên môn:** `Lọc dữ liệu 1 điều kiện` | **Hình thức:** `Tự viết mã` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Áp dụng quy trình lọc 2 bước: tạo mặt nạ `True/False` cho các món có giá `>= nguong_gia`, sau đó ốp lên `df` để thống kê.

### Yêu cầu thực hiện:
1. Tạo `mat_na = df['Gia'] >= nguong_gia` và lọc `df_cao_cap = df[mat_na]`.
2. Tính `so_mon_loc = len(df_cao_cap)` và `tong_gia_loc = int(df_cao_cap["Gia"].sum())`.
3. In đúng mẫu: `Số món >= 30000đ: 3 | Tổng giá: 110000đ`.

### Đầu ra mẫu cần đạt:
```text
Số món >= 30000đ: 3 | Tổng giá: 110000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Số món thỏa điều kiện** (`so_mon_loc`): `4 điểm`
- **Tổng giá các món lọc** (`tong_gia_loc`): `3 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({'Mon': ['Đen', 'Sữa', 'Bạc xỉu', 'Trà đào', 'Matcha'], 'Gia': [20000, 25000, 30000, 35000, 45000]})
nguong_gia = 30000
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP

```

> 💡 **Gợi ý phương pháp:** Bước 1: `mat_na = df['Gia'] >= nguong_gia`; Bước 2: `df_cao_cap = df[mat_na]`.

---

## Bài 08. Lọc kết hợp nhiều điều kiện bằng toán tử &
- **Mã bài tập:** `p08` | **Nhóm chuyên môn:** `Lọc đa điều kiện` | **Hình thức:** `Tự viết mã` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Tìm các đơn hàng thuộc danh mục `muc_chon` VÀ có số ly `>= min_ly` để thưởng cho ca bán hàng.

### Yêu cầu thực hiện:
1. Tạo điều kiện kết hợp `&` (bọc từng điều kiện trong dấu ngoặc đơn `()`).
2. Lọc `ket_qua = df[dieu_kien]`, tính `so_don_dat` và `tong_ly_dat`.
3. In đúng mẫu: `Đơn thỏa điều kiện: 1 | Tổng số ly: 5`.

### Đầu ra mẫu cần đạt:
```text
Đơn thỏa điều kiện: 1 | Tổng số ly: 5
```

### Tiêu chí chấm điểm (10 điểm):
- **Số đơn đạt điều kiện** (`so_don_dat`): `4 điểm`
- **Tổng số ly đạt** (`tong_ly_dat`): `3 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({'Danh_muc': ['Trà', 'Cà phê', 'Trà', 'Cà phê'], 'So_ly': [5, 8, 2, 3]})
muc_chon = 'Trà'
min_ly = 4
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP

```

> 💡 **Gợi ý phương pháp:** Viết: `(df['Danh_muc'] == muc_chon) & (df['So_ly'] >= min_ly)`.

---

## Bài 09. Lọc phức hợp dùng | (HOẶC), ~ (PHỦ ĐỊNH) & .loc
- **Mã bài tập:** `p09` | **Nhóm chuyên môn:** `Lọc đa điều kiện` | **Hình thức:** `Tự viết mã` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> NeuTech Coffee cần lọc danh sách đơn hợp lệ: KHÔNG phải trạng thái `'Hủy'`, đồng thời ở `'Nội thành'` HOẶC có `Thanh_toan >= 100000`.

### Yêu cầu thực hiện:
1. Dùng `|` cho điều kiện `Khu_vuc == 'Nội thành'` hoặc `Thanh_toan >= 100000`.
2. Kết hợp `~(df['Trang_thai'] == 'Hủy') & (...)` và trích 2 cột `['Ma_don', 'Thanh_toan']` bằng `.loc`.
3. Tính `so_don_hop_le`, `tong_tien_hop_le` và in đúng mẫu: `Hợp lệ: 2 đơn | Tổng tiền: 180000đ`.

### Đầu ra mẫu cần đạt:
```text
Hợp lệ: 2 đơn | Tổng tiền: 180000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Số đơn hợp lệ** (`so_don_hop_le`): `4 điểm`
- **Tổng tiền hợp lệ** (`tong_tien_hop_le`): `3 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `3 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({
    'Ma_don': ['D1', 'D2', 'D3', 'D4'],
    'Khu_vuc': ['Nội thành', 'Ngoại thành', 'Ngoại thành', 'Nội thành'],
    'Thanh_toan': [60000, 120000, 50000, 80000],
    'Trang_thai': ['Hoàn tất', 'Hoàn tất', 'Hoàn tất', 'Hủy']
})
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP

```

> 💡 **Gợi ý phương pháp:** Dùng `df.loc[~(df['Trang_thai'] == 'Hủy') & ((df['Khu_vuc'] == 'Nội thành') | (df['Thanh_toan'] >= 100000)), ['Ma_don', 'Thanh_toan']]`.

---

## Bài 10. Làm sạch ngoại lai tuổi & thống kê chi tiêu VIP
- **Mã bài tập:** `p10` | **Nhóm chuyên môn:** `Tư duy phân tích tổng hợp` | **Hình thức:** `Tự viết mã` | **Thang điểm:** `10 điểm`  

> **Bối cảnh nghiệp vụ:**  
> Bảng khách hàng bị lẫn giá trị tuổi ngoại lai (`<= 0` hoặc `> 100`). Hãy lọc giữ lại các dòng tuổi hợp lệ (`0 < Tuoi <= 100`), tính tuổi trung bình và tổng chi tiêu của nhóm khách VIP.

### Yêu cầu thực hiện:
1. Lọc `df_sach` với điều kiện `(df['Tuoi'] > 0) & (df['Tuoi'] <= 100)`.
2. Tính `tuoi_tb = round(float(df_sach["Tuoi"].mean()), 1)` và `so_dong_sach = len(df_sach)`.
3. Tính `tong_chi_tieu_vip = int(df_sach.loc[df_sach['La_VIP'] == True, 'Chi_tieu'].sum())`.
4. In đúng mẫu: `Hợp lệ: 3 KH | Tuổi TB: 26.0 | Chi tiêu VIP: 370000đ`.

### Đầu ra mẫu cần đạt:
```text
Hợp lệ: 3 KH | Tuổi TB: 26.0 | Chi tiêu VIP: 370000đ
```

### Tiêu chí chấm điểm (10 điểm):
- **Số KH hợp lệ** (`so_dong_sach`): `2 điểm`
- **Tuổi trung bình** (`tuoi_tb`): `3 điểm`
- **Tổng chi tiêu VIP** (`tong_chi_tieu_vip`): `3 điểm`
- **Đầu ra đúng mẫu** (`__output__`): `2 điểm`

### Mã nguồn khởi đầu:
```python
# DỮ LIỆU ĐẦU VÀO MẪU (ĐÃ CHO)
import pandas as pd
df = pd.DataFrame({
    'Khach': ['An', 'Bình', 'Chi', 'Dũng', 'Em'],
    'Tuoi': [22, 200, 30, -5, 26],
    'Chi_tieu': [150000, 500000, 220000, 90000, 100000],
    'La_VIP': [True, True, True, False, False]
})
# === KẾT THÚC DỮ LIỆU MẪU ===

# PHẦN SINH VIÊN VIẾT TIẾP

```

> 💡 **Gợi ý phương pháp:** Lọc tuổi hợp lệ trước bằng `(df['Tuoi'] > 0) & (df['Tuoi'] <= 100)`, rồi tiếp tục dùng `.loc` trên `df_sach`.

---
