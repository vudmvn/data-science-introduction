# Ngân hàng Bài Tập & Đáp Án Chi Tiết — Bài 4: Giới thiệu thư viện Pandas
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Đề bài tự luyện không đáp án:** [`bai-4-bai-tap-tu-lam.md`](./bai-4-bai-tap-tu-lam.md)  
> **Tệp giao diện tự chấm trực tuyến:** [`bai-4-bai-tap-tu-lam.html`](./bai-4-bai-tap-tu-lam.html)  
> **Quy mô:** 10 bài tập lớn · **Thang điểm:** 100 điểm

---

## 📋 Bảng tra cứu kết quả mẫu chuẩn (Quick Answer Key)

| Bài | Tên bài tập | Nhóm | Điểm | Kết quả in ra mẫu (Output chuẩn) |
| :---: | :--- | :---: | :---: | :--- |
| **Bài 1** | Khởi tạo Series bảng giá có nhãn tên món | Cấu trúc Series | 10đ | `Số món: 4 \| Giá Bạc xỉu: 30000đ` |
| **Bài 2** | Tạo DataFrame từ dict & kiểm tra shape, columns | Cấu trúc DataFrame | 10đ | `Kích thước: 3 hàng x 3 cột \| Cột: ['Mon', 'Gia', 'So_ly']` |
| **Bài 3** | Xem trước dòng đầu/cuối với head() và tail() | Khám phá dữ liệu | 10đ | `Đầu: 2 dòng \| Tổng giá 2 dòng cuối: 80000đ` |
| **Bài 4** | Đọc bảng thống kê mô tả describe() | Thống kê mô tả | 10đ | `TB: 140.0 \| Trung vị: 140.0 \| Max: 180.0` |
| **Bài 5** | Phân biệt trích xuất 1 cột (Series) và bảng con (DataFrame) | Truy xuất cột | 10đ | `Kiểu 1 cột: Series \| Kiểu bảng con: DataFrame \| Tổng DT: 855000đ` |
| **Bài 6** | Truy xuất theo nhãn (loc) và vị trí số (iloc) | Truy xuất loc & iloc | 10đ | `loc: 25000đ \| iloc[0,0]: Cà phê đen \| Số dòng iloc[0:2]: 2` |
| **Bài 7** | Tạo mặt nạ Boolean lọc món theo ngưỡng giá | Lọc 1 điều kiện | 10đ | `Số món >= 30000đ: 3 \| Tổng giá: 110000đ` |
| **Bài 8** | Lọc kết hợp nhiều điều kiện bằng toán tử & | Lọc đa điều kiện | 10đ | `Đơn thỏa điều kiện: 1 \| Tổng số ly: 5` |
| **Bài 9** | Lọc phức hợp dùng \| (HOẶC), ~ (PHỦ ĐỊNH) & .loc | Lọc đa điều kiện | 10đ | `Hợp lệ: 2 đơn \| Tổng tiền: 180000đ` |
| **Bài 10** | Làm sạch ngoại lai tuổi & thống kê chi tiêu VIP | Tư duy phân tích | 10đ | `Hợp lệ: 3 KH \| Tuổi TB: 26.0 \| Chi tiêu VIP: 370000đ` |

---

## 📝 Lời giải mẫu cho từng bài

### Bài 01 (`p01`)
```python
gia_series = pd.Series(gia_list, index=ten_mon)
gia_bac_xiu = int(gia_series[mon_can_tra])
print(f"Số món: {len(gia_series)} | Giá {mon_can_tra}: {gia_bac_xiu}đ")
```

### Bài 02 (`p02`)
```python
df = pd.DataFrame(du_lieu)
so_hang, so_cot = df.shape
ten_cac_cot = list(df.columns)
print(f"Kích thước: {so_hang} hàng x {so_cot} cột | Cột: {ten_cac_cot}")
```

### Bài 03 (`p03`)
```python
dau_bang = df.head(2)
cuoi_bang = df.tail(2)
so_dong_dau = len(dau_bang)
tong_gia_cuoi = int(cuoi_bang['Gia'].sum())
print(f"Đầu: {so_dong_dau} dòng | Tổng giá 2 dòng cuối: {tong_gia_cuoi}đ")
```

### Bài 04 (`p04`)
```python
bang_thong_ke = df.describe()
gia_trung_binh = round(float(bang_thong_ke.loc['mean', 'Doanh_thu']), 1)
gia_lon_nhat = float(bang_thong_ke.loc['max', 'Doanh_thu'])
trung_vi = float(bang_thong_ke.loc['50%', 'Doanh_thu'])
print(f"TB: {gia_trung_binh} | Trung vị: {trung_vi} | Max: {gia_lon_nhat}")
```

### Bài 05 (`p05`)
```python
cot_gia = df['Gia']
bang_con = df[['Mon', 'Doanh_thu']]
tong_doanh_thu = int(bang_con['Doanh_thu'].sum())
print(f"Kiểu 1 cột: {type(cot_gia).__name__} | Kiểu bảng con: {type(bang_con).__name__} | Tổng DT: {tong_doanh_thu}đ")
```

### Bài 06 (`p06`)
```python
gia_loc = int(df.loc[nhan_hang, 'Gia'])
ten_iloc = str(df.iloc[0, 0])
lat_cat_iloc = df.iloc[0:2, :]
so_hang_cat = len(lat_cat_iloc)
print(f"loc: {gia_loc}đ | iloc[0,0]: {ten_iloc} | Số dòng iloc[0:2]: {so_hang_cat}")
```

### Bài 07 (`p07`)
```python
mat_na = df['Gia'] >= nguong_gia
df_cao_cap = df[mat_na]
so_mon_loc = len(df_cao_cap)
tong_gia_loc = int(df_cao_cap['Gia'].sum())
print(f"Số món >= {nguong_gia}đ: {so_mon_loc} | Tổng giá: {tong_gia_loc}đ")
```

### Bài 08 (`p08`)
```python
dieu_kien = (df['Danh_muc'] == muc_chon) & (df['So_ly'] >= min_ly)
ket_qua = df[dieu_kien]
so_don_dat = len(ket_qua)
tong_ly_dat = int(ket_qua['So_ly'].sum())
print(f"Đơn thỏa điều kiện: {so_don_dat} | Tổng số ly: {tong_ly_dat}")
```

### Bài 09 (`p09`)
```python
dieu_kien = (df['Khu_vuc'] == 'Nội thành') | (df['Thanh_toan'] >= 100000)
don_uu_tien = df.loc[~(df['Trang_thai'] == 'Hủy') & dieu_kien, ['Ma_don', 'Thanh_toan']]
so_don_hop_le = len(don_uu_tien)
tong_tien_hop_le = int(don_uu_tien['Thanh_toan'].sum())
print(f"Hợp lệ: {so_don_hop_le} đơn | Tổng tiền: {tong_tien_hop_le}đ")
```

### Bài 10 (`p10`)
```python
df_sach = df[(df['Tuoi'] > 0) & (df['Tuoi'] <= 100)]
tuoi_tb = round(float(df_sach['Tuoi'].mean()), 1)
so_dong_sach = len(df_sach)
tong_chi_tieu_vip = int(df_sach.loc[df_sach['La_VIP'] == True, 'Chi_tieu'].sum())
print(f"Hợp lệ: {so_dong_sach} KH | Tuổi TB: {tuoi_tb} | Chi tiêu VIP: {tong_chi_tieu_vip}đ")
```
