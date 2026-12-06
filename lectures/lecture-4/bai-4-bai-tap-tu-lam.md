# Phiếu Bài Tập Tự Làm & Vận Dụng — Bài 4: Giới thiệu thư viện Pandas
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Thời gian làm bài gợi ý:** 60 – 90 phút  
> **Quy mô:** 10 bài tập lập trình Pandas · **Tổng điểm:** 100 điểm (10 điểm/bài)  
> **Tệp giao diện tự chấm trực tuyến:** [`bai-4-bai-tap-tu-lam.html`](./bai-4-bai-tap-tu-lam.html)  
> **Tài liệu học tập nguồn:** `Bài 4_Giới thiệu thư viện Pandas.pdf` (25 trang)

---

## 📊 Cấu trúc ma trận bài tập thực hành (10 bài - 100 điểm)

| STT | Mã bài | Tên bài tập | Nhóm nghiệp vụ | Thang điểm | Nội dung kỹ thuật trọng tâm |
| :---: | :---: | :--- | :---: | :---: | :--- |
| 1 | `p01` | **Khởi tạo Series bảng giá có nhãn tên món** | Cấu trúc Series | **10 điểm** | `pd.Series(data, index=...)`, tra cứu theo nhãn |
| 2 | `p02` | **Tạo DataFrame từ dict & kiểm tra shape, columns** | Cấu trúc DataFrame | **10 điểm** | `pd.DataFrame(dict)`, `df.shape`, `df.columns` |
| 3 | `p03` | **Xem trước dòng đầu/cuối với head() và tail()** | Khám phá dữ liệu | **10 điểm** | `df.head(2)`, `df.tail(2)`, tổng cột |
| 4 | `p04` | **Đọc bảng thống kê mô tả describe()** | Thống kê mô tả | **10 điểm** | `df.describe()`, trích xuất `mean`, `50%`, `max` |
| 5 | `p05` | **Phân biệt trích xuất 1 cột (Series) và bảng con (DataFrame)** | Truy xuất cột | **10 điểm** | `df['Col']` vs `df[['Col1', 'Col2']]` |
| 6 | `p06` | **Truy xuất theo nhãn (loc) và vị trí số (iloc)** | Truy xuất loc & iloc | **10 điểm** | `df.loc[nhãn, cột]`, `df.iloc[0:2, :]` |
| 7 | `p07` | **Tạo mặt nạ Boolean lọc món theo ngưỡng giá** | Lọc 1 điều kiện | **10 điểm** | `mask = df['Gia'] >= ...`, `df[mask]` |
| 8 | `p08` | **Lọc kết hợp nhiều điều kiện bằng toán tử &** | Lọc đa điều kiện | **10 điểm** | `(đk1) & (đk2)` với ngoặc đơn bắt buộc |
| 9 | `p09` | **Lọc phức hợp dùng \| (HOẶC), ~ (PHỦ ĐỊNH) & .loc** | Lọc đa điều kiện | **10 điểm** | Kết hợp `~`, `&`, `\|` và chọn cột bằng `.loc` |
| 10 | `p10` | **Làm sạch ngoại lai tuổi & thống kê chi tiêu VIP** | Tư duy phân tích | **10 điểm** | Lọc ngoại lai `(0 < Tuoi <= 100)`, tính mean và sum VIP |

---

## 📝 Chi tiết 10 bài tập tự làm

### Bài 01 (`p01`). Khởi tạo Series bảng giá có nhãn tên món (10 điểm)
- **Dữ liệu mẫu:** `ten_mon = ['Cà phê đen', 'Cà phê sữa', 'Bạc xỉu', 'Trà đào']`, `gia_list = [20000, 25000, 30000, 35000]`, `mon_can_tra = 'Bạc xỉu'`
- **Yêu cầu:**
  1. Tạo `gia_series` bằng `pd.Series(gia_list, index=ten_mon)`.
  2. Tra giá của `mon_can_tra` ép sang `int` lưu vào `gia_bac_xiu`.
  3. In đúng mẫu: `Số món: 4 | Giá Bạc xỉu: 30000đ`.

### Bài 02 (`p02`). Tạo DataFrame từ dict & kiểm tra shape, columns (10 điểm)
- **Dữ liệu mẫu:** `du_lieu = {'Mon': ['Cà phê sữa', 'Trà đào', 'Bạc xỉu'], 'Gia': [25000, 35000, 30000], 'So_ly': [4, 2, 3]}`
- **Yêu cầu:**
  1. Tạo `df = pd.DataFrame(du_lieu)`.
  2. Giải nén `df.shape` vào `so_hang, so_cot` và lưu `list(df.columns)` vào `ten_cac_cot`.
  3. In đúng mẫu: `Kích thước: 3 hàng x 3 cột | Cột: ['Mon', 'Gia', 'So_ly']`.

### Bài 03 (`p03`). Xem trước dòng đầu/cuối với head() và tail() (10 điểm)
- **Yêu cầu:** Lấy 2 dòng đầu (`dau_bang = df.head(2)`), 2 dòng cuối (`cuoi_bang = df.tail(2)`), tính `so_dong_dau` và `tong_gia_cuoi = int(cuoi_bang['Gia'].sum())`, in `Đầu: 2 dòng | Tổng giá 2 dòng cuối: 80000đ`.

### Bài 04 (`p04`). Đọc bảng thống kê mô tả describe() (10 điểm)
- **Yêu cầu:** Gọi `bang_thong_ke = df.describe()`, lấy `gia_trung_binh` (`mean` làm tròn 1 chữ số), `trung_vi` (`50%`) và `gia_lon_nhat` (`max`) cho cột `Doanh_thu`.

### Bài 05 (`p05`). Phân biệt trích xuất 1 cột (Series) và bảng con (DataFrame) (10 điểm)
- **Yêu cầu:** Lấy `cot_gia = df['Gia']`, `bang_con = df[['Mon', 'Doanh_thu']]`, tính `tong_doanh_thu` và in `Kiểu 1 cột: Series | Kiểu bảng con: DataFrame | Tổng DT: 855000đ`.

### Bài 06 (`p06`). Truy xuất theo nhãn (loc) và vị trí số (iloc) (10 điểm)
- **Yêu cầu:** Lấy `gia_loc = int(df.loc[nhan_hang, 'Gia'])`, `ten_iloc = str(df.iloc[0, 0])`, cắt 2 dòng đầu `lat_cat_iloc = df.iloc[0:2, :]` và tính `so_hang_cat = len(lat_cat_iloc)`.

### Bài 07 (`p07`). Tạo mặt nạ Boolean lọc món theo ngưỡng giá (10 điểm)
- **Yêu cầu:** Tạo `mat_na = df['Gia'] >= nguong_gia`, lọc `df_cao_cap = df[mat_na]`, tính `so_mon_loc` và `tong_gia_loc`.

### Bài 08 (`p08`). Lọc kết hợp nhiều điều kiện bằng toán tử `&` (10 điểm)
- **Yêu cầu:** Lọc `(df['Danh_muc'] == muc_chon) & (df['So_ly'] >= min_ly)`, tính `so_don_dat` và `tong_ly_dat`.

### Bài 09 (`p09`). Lọc phức hợp dùng `|` (HOẶC), `~` (PHỦ ĐỊNH) & `.loc` (10 điểm)
- **Yêu cầu:** Lọc các đơn KHÔNG phải `'Hủy'`, đồng thời ở `'Nội thành'` HOẶC `Thanh_toan >= 100000`, chọn 2 cột `['Ma_don', 'Thanh_toan']`, tính `so_don_hop_le` và `tong_tien_hop_le`.

### Bài 10 (`p10`). Làm sạch ngoại lai tuổi & thống kê chi tiêu VIP (10 điểm)
- **Yêu cầu:** Lọc `df_sach = df[(df['Tuoi'] > 0) & (df['Tuoi'] <= 100)]`, tính `so_dong_sach`, `tuoi_tb = round(float(df_sach['Tuoi'].mean()), 1)` và `tong_chi_tieu_vip` cho khách `La_VIP == True`.
