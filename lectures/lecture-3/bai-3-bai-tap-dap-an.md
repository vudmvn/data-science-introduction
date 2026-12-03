# Ngân hàng Bài Tập & Đáp Án Chi Tiết — Bài 3: Lập trình Python Cơ bản (Phần 2)
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Đề bài tự luyện không đáp án:** [`bai-3-bai-tap-tu-lam.md`](./bai-3-bai-tap-tu-lam.md)  
> **Tệp giao diện tự chấm trực tuyến:** [`bai-3-bai-tap-tu-lam.html`](./bai-3-bai-tap-tu-lam.html)  
> **Quy mô:** 10 bài tập lớn · **Thang điểm:** 100 điểm

---

## 📋 Bảng tra cứu kết quả mẫu chuẩn (Quick Answer Key)

| Bài | Tên bài tập | Nhóm | Điểm | Kết quả in ra mẫu (Output chuẩn) |
| :---: | :--- | :---: | :---: | :--- |
| **Bài 1** | Chuẩn hóa tên món & in phiếu f-string | Bán hàng | 10đ | `Khách Nguyễn Văn An mua 2 ly trà đào, tổng 70000đ` |
| **Bài 2** | Tra cứu và cập nhật bảng giá từ điển | Bán hàng | 10đ | `Số món: 4 | Giá mới: 32000đ` |
| **Bài 3** | Phân loại ưu đãi khách hàng | Khuyến mãi | 10đ | `Ưu đãi: Tặng nước | Thanh toán: 120000` |
| **Bài 4** | Tính tổng hóa đơn bằng vòng lặp for | Bán hàng | 10đ | `Đơn 3 ly - Tổng: 85000đ` |
| **Bài 5** | Kiểm soát pha chế theo tồn kho với while | Tồn kho | 10đ | `Pha được: 3 ly | Còn dư: 10g` |
| **Bài 6** | Viết hàm tính hóa đơn có tham số mặc định | Bán hàng | 10đ | `Mặc định: 100000 | Ưu đãi: 90000.0` |
| **Bài 7** | Hàm tính hóa đơn hoàn chỉnh từ giỏ hàng | Bán hàng | 10đ | `Tổng hóa đơn: 76500.0đ` |
| **Bài 8** | Hàm thống kê đơn hàng trả về nhiều giá trị | Phân tích | 10đ | `Đơn có 3 ly, tổng 85000đ` |
| **Bài 9** | Tách chuỗi đơn hàng & đếm tần suất theo món | Marketing | 10đ | `Số món: 4 | Doanh thu: 105000đ` |
| **Bài 10** | Phân tích và tổng hợp ca bán hàng | Quản trị | 10đ | `Doanh thu: 400000đ | Freeship: 2 đơn | Cao nhất: 150000đ` |

---

## 📝 Lời giải và hướng dẫn chi tiết từng bài

## Bài 01. Chuẩn hóa tên món & in phiếu bằng f-string
- **Mã bài tập:** `p01` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
ten_khach = ten_khach_tho.strip().title()
ten_mon = ten_mon_tho.strip().lower()
tong_tien = so_ly * don_gia
print(f"Khách {ten_khach} mua {so_ly} ly {ten_mon}, tổng {tong_tien}đ")
```

> 💡 **Hướng dẫn giải chi tiết:** `.strip()` bỏ khoảng trắng 2 đầu, `.title()` viết hoa đầu mỗi từ, `.lower()` đưa về chữ thường; `f-string` chèn trực tiếp giá trị biến vào `{}`.

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `ten_khach_tho = "  nguyễn văn an  " | ten_mon_tho = "  TRÀ ĐÀO  " | so_ly = 2 | don_gia = 35000` → `__output__: Khách Nguyễn Văn An mua 2 ly trà đào, tổng 70000đ`
- **Testcase 2:** `ten_khach_tho = " trần bình " | ten_mon_tho = "BẠC XỈU " | so_ly = 3 | don_gia = 30000` → `__output__: Khách Trần Bình mua 3 ly bạc xỉu, tổng 90000đ`
- **Testcase 3:** `ten_khach_tho = "lê mai" | ten_mon_tho = " Cà Phê Sữa " | so_ly = 1 | don_gia = 25000` → `__output__: Khách Lê Mai mua 1 ly cà phê sữa, tổng 25000đ`

---

## Bài 02. Tra cứu và cập nhật bảng giá từ điển
- **Mã bài tập:** `p02` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
gia_cu = bang_gia[mon_can_tra]
bang_gia[mon_can_tra] = gia_moi
bang_gia[mon_them] = gia_mon_them
gia_matcha = bang_gia.get("Matcha", 0)
print(f"Số món: {len(bang_gia)} | Giá mới: {bang_gia[mon_can_tra]}đ")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `bang_gia = {"Cà phê đen": 20000, "Cà phê sữa": 25000, "Bạc xỉu": 30000} | mon_can_tra = "Bạc xỉu" | gia_moi = 32000 | mon_them = "Cà phê muối" | gia_mon_them = 28000` → `gia_cu: 30000, gia_matcha: 0, __output__: Số món: 4 | Giá mới: 32000đ`
- **Testcase 2:** `bang_gia = {"Trà đào": 35000, "Matcha": 40000} | mon_can_tra = "Trà đào" | gia_moi = 38000 | mon_them = "Trà vải" | gia_mon_them = 36000` → `gia_cu: 35000, gia_matcha: 40000, __output__: Số món: 3 | Giá mới: 38000đ`
- **Testcase 3:** `bang_gia = {"Đen": 18000} | mon_can_tra = "Đen" | gia_moi = 20000 | mon_them = "Sữa" | gia_mon_them = 25000` → `gia_cu: 18000, gia_matcha: 0, __output__: Số món: 2 | Giá mới: 20000đ`

---

## Bài 03. Phân loại ưu đãi khách hàng
- **Mã bài tập:** `p03` | **Nhóm chuyên môn:** `Khuyến mãi` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
if la_thanh_vien:
    uu_dai = "Giảm 10%"
    thanh_toan = tong_goc * 0.9
elif tong_goc >= 100000:
    uu_dai = "Tặng nước"
    thanh_toan = tong_goc
else:
    uu_dai = "Giá thường"
    thanh_toan = tong_goc

print(f"Ưu đãi: {uu_dai} | Thanh toán: {int(thanh_toan)}")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `la_thanh_vien = False | tong_goc = 120000` → `uu_dai: Tặng nước, thanh_toan: 120000, __output__: Ưu đãi: Tặng nước | Thanh toán: 120000`
- **Testcase 2:** `la_thanh_vien = True | tong_goc = 150000` → `uu_dai: Giảm 10%, thanh_toan: 135000.0, __output__: Ưu đãi: Giảm 10% | Thanh toán: 135000`
- **Testcase 3:** `la_thanh_vien = False | tong_goc = 80000` → `uu_dai: Giá thường, thanh_toan: 80000, __output__: Ưu đãi: Giá thường | Thanh toán: 80000`

---

## Bài 04. Tính tổng hóa đơn bằng vòng lặp for
- **Mã bài tập:** `p04` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
tong_tien = 0
so_ly = 0
for mon in don_hang:
    tong_tien += bang_gia[mon]
    so_ly += 1

print(f"Đơn {so_ly} ly - Tổng: {tong_tien}đ")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]` → `tong_tien: 85000, so_ly: 3, __output__: Đơn 3 ly - Tổng: 85000đ`
- **Testcase 2:** `don_hang = ["Cà phê đen", "Cà phê đen"]` → `tong_tien: 40000, so_ly: 2, __output__: Đơn 2 ly - Tổng: 40000đ`
- **Testcase 3:** `don_hang = ["Trà đào", "Cà phê sữa", "Cà phê đen", "Trà đào"]` → `tong_tien: 115000, so_ly: 4, __output__: Đơn 4 ly - Tổng: 115000đ`

---

## Bài 05. Kiểm soát pha chế theo tồn kho với while
- **Mã bài tập:** `p05` | **Nhóm chuyên môn:** `Tồn kho` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
so_ly_pha = 0
while bot_ton >= dinh_muc:
    bot_ton -= dinh_muc
    so_ly_pha += 1

bot_con = bot_ton
print(f"Pha được: {so_ly_pha} ly | Còn dư: {bot_con}g")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `bot_ton = 100 | dinh_muc = 30` → `so_ly_pha: 3, bot_con: 10, __output__: Pha được: 3 ly | Còn dư: 10g`
- **Testcase 2:** `bot_ton = 150 | dinh_muc = 25` → `so_ly_pha: 6, bot_con: 0, __output__: Pha được: 6 ly | Còn dư: 0g`
- **Testcase 3:** `bot_ton = 20 | dinh_muc = 30` → `so_ly_pha: 0, bot_con: 20, __output__: Pha được: 0 ly | Còn dư: 20g`

---

## Bài 06. Viết hàm tính hóa đơn có tham số mặc định
- **Mã bài tập:** `p06` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
def tinh_hoa_don(tong, giam_gia=0):
    return tong * (1 - giam_gia)

gia_mac_dinh = tinh_hoa_don(tong_don)
gia_uu_dai = tinh_hoa_don(tong_don, ty_le_giam)
print(f"Mặc định: {gia_mac_dinh} | Ưu đãi: {gia_uu_dai}")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `tong_don = 100000 | ty_le_giam = 0.1` → `gia_mac_dinh: 100000, gia_uu_dai: 90000.0, __output__: Mặc định: 100000 | Ưu đãi: 90000.0`
- **Testcase 2:** `tong_don = 250000 | ty_le_giam = 0.2` → `gia_mac_dinh: 250000, gia_uu_dai: 200000.0, __output__: Mặc định: 250000 | Ưu đãi: 200000.0`
- **Testcase 3:** `tong_don = 80000 | ty_le_giam = 0.05` → `gia_mac_dinh: 80000, gia_uu_dai: 76000.0, __output__: Mặc định: 80000 | Ưu đãi: 76000.0`

---

## Bài 07. Hàm tính hóa đơn hoàn chỉnh từ giỏ hàng
- **Mã bài tập:** `p07` | **Nhóm chuyên môn:** `Bán hàng` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
def tinh_don_hang(don_hang, bang_gia, la_thanh_vien=False):
    tong = 0
    for mon in don_hang:
        tong += bang_gia[mon]
    if la_thanh_vien:
        tong = tong * 0.9
    return tong

tong_thanh_toan = tinh_don_hang(don_hang, bang_gia, la_thanh_vien)
print(f"Tổng hóa đơn: {tong_thanh_toan}đ")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"] | la_thanh_vien = True` → `tong_thanh_toan: 76500.0, __output__: Tổng hóa đơn: 76500.0đ`
- **Testcase 2:** `don_hang = ["Bạc xỉu", "Trà đào"] | la_thanh_vien = False` → `tong_thanh_toan: 65000, __output__: Tổng hóa đơn: 65000đ`
- **Testcase 3:** `don_hang = ["Bạc xỉu", "Cà phê sữa", "Cà phê sữa"] | la_thanh_vien = True` → `tong_thanh_toan: 72000.0, __output__: Tổng hóa đơn: 72000.0đ`

---

## Bài 08. Hàm thống kê đơn hàng trả về nhiều giá trị
- **Mã bài tập:** `p08` | **Nhóm chuyên môn:** `Phân tích` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
def thong_ke_don(don, bang_gia):
    so_ly = len(don)
    tong = sum(bang_gia[ly] for ly in don)
    return so_ly, tong

so_ly, tong_tien = thong_ke_don(don_hang, bang_gia)
print(f"Đơn có {so_ly} ly, tổng {tong_tien}đ")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]` → `so_ly: 3, tong_tien: 85000, __output__: Đơn có 3 ly, tổng 85000đ`
- **Testcase 2:** `don_hang = ["Cà phê đen", "Cà phê đen"]` → `so_ly: 2, tong_tien: 40000, __output__: Đơn có 2 ly, tổng 40000đ`
- **Testcase 3:** `don_hang = ["Trà đào", "Cà phê sữa", "Cà phê đen", "Trà đào"]` → `so_ly: 4, tong_tien: 115000, __output__: Đơn có 4 ly, tổng 115000đ`

---

## Bài 09. Tách chuỗi đơn hàng & đếm tần suất theo món
- **Mã bài tập:** `p09` | **Nhóm chuyên môn:** `Marketing` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
ds_mon_sach = [m.strip().lower() for m in chuoi_don.split(",")]
thong_ke_so_luong = {}
tong_doanh_thu = 0
for mon in ds_mon_sach:
    thong_ke_so_luong[mon] = thong_ke_so_luong.get(mon, 0) + 1
    tong_doanh_thu += bang_gia[mon]

print(f"Số món: {len(ds_mon_sach)} | Doanh thu: {tong_doanh_thu}đ")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `chuoi_don = "Cà phê sữa, Trà đào,  cà phê sữa , Cà phê đen"` → `ds_mon_sach: ['cà phê sữa', 'trà đào', 'cà phê sữa', 'cà phê đen'], tong_doanh_thu: 105000, __output__: Số món: 4 | Doanh thu: 105000đ`
- **Testcase 2:** `chuoi_don = "Trà đào , TRÀ ĐÀO"` → `ds_mon_sach: ['trà đào', 'trà đào'], tong_doanh_thu: 70000, __output__: Số món: 2 | Doanh thu: 70000đ`
- **Testcase 3:** `chuoi_don = " Cà phê đen , cà phê sữa , Trà đào "` → `ds_mon_sach: ['cà phê đen', 'cà phê sữa', 'trà đào'], tong_doanh_thu: 80000, __output__: Số món: 3 | Doanh thu: 80000đ`

---

## Bài 10. Phân tích và tổng hợp ca bán hàng
- **Mã bài tập:** `p10` | **Nhóm chuyên môn:** `Quản trị` | **Thang điểm:** `10 điểm`  

### Lời giải mẫu hoàn chỉnh (Python):
```python
def phan_tich_ca(ds_don, nguong):
    tong_dt = 0
    so_don_freeship = 0
    don_lon_nhat = 0
    for d in ds_don:
        tong_dt += d
        if d >= nguong:
            so_don_freeship += 1
        if d > don_lon_nhat:
            don_lon_nhat = d
    return tong_dt, so_don_freeship, don_lon_nhat

tong_dt, so_don_freeship, don_lon_nhat = phan_tich_ca(ds_don_hang, nguong_freeship)
print(f"Doanh thu: {tong_dt}đ | Freeship: {so_don_freeship} đơn | Cao nhất: {don_lon_nhat}đ")
```

### Các bộ testcase kiểm thử tự động:
- **Testcase 1:** `ds_don_hang = [85000, 120000, 45000, 150000] | nguong_freeship = 100000` → `tong_dt: 400000, so_don_freeship: 2, don_lon_nhat: 150000, __output__: Doanh thu: 400000đ | Freeship: 2 đơn | Cao nhất: 150000đ`
- **Testcase 2:** `ds_don_hang = [50000, 60000, 75000] | nguong_freeship = 80000` → `tong_dt: 185000, so_don_freeship: 0, don_lon_nhat: 75000, __output__: Doanh thu: 185000đ | Freeship: 0 đơn | Cao nhất: 75000đ`
- **Testcase 3:** `ds_don_hang = [100000, 220000, 95000] | nguong_freeship = 100000` → `tong_dt: 415000, so_don_freeship: 2, don_lon_nhat: 220000, __output__: Doanh thu: 415000đ | Freeship: 2 đơn | Cao nhất: 220000đ`

---
