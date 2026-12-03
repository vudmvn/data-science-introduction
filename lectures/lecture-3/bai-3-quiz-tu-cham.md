# Đề Trắc nghiệm Tự luyện — Bài 3: Giới thiệu ngôn ngữ lập trình Python (Phần 2)
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Thời gian làm bài gợi ý:** 45 – 50 phút  
> **Quy mô:** 30 câu hỏi trắc nghiệm · **Tổng điểm:** 100 điểm  
> **Phân bổ thang điểm:** Nhận biết: 2 điểm/câu · Thông hiểu: 3 điểm/câu · Vận dụng: 5 điểm/câu  
> **Giao diện làm bài & chấm điểm trực tuyến:** [`bai-3-quiz-tu-cham.html`](./bai-3-quiz-tu-cham.html)

---

## 📊 Cấu trúc ma trận đề thi (30 câu - 100 điểm)

| STT | Chủ đề | Số câu | Nhận biết (2đ) | Thông hiểu (3đ) | Vận dụng (5đ) | Tổng điểm | Tỷ lệ (%) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **Phương thức chuỗi** | 4 | 2 câu (4đ) | 1 câu (3đ) | 1 câu (5đ) | **12đ** | 12% |
| 2 | **F-string** | 3 | 1 câu (2đ) | 1 câu (3đ) | 1 câu (5đ) | **10đ** | 10% |
| 3 | **Từ điển (dict)** | 4 | 1 câu (2đ) | 2 câu (6đ) | 1 câu (5đ) | **13đ** | 13% |
| 4 | **Câu lệnh điều kiện** | 4 | 1 câu (2đ) | 1 câu (3đ) | 2 câu (10đ) | **15đ** | 15% |
| 5 | **Vòng lặp for** | 4 | 2 câu (4đ) | 1 câu (3đ) | 1 câu (5đ) | **12đ** | 12% |
| 6 | **Vòng lặp while** | 3 | 1 câu (2đ) | 1 câu (3đ) | 1 câu (5đ) | **10đ** | 10% |
| 7 | **Hàm & tham số** | 4 | 1 câu (2đ) | 2 câu (6đ) | 1 câu (5đ) | **13đ** | 13% |
| 8 | **Giá trị trả về & tổng hợp** | 4 | 1 câu (2đ) | 1 câu (3đ) | 2 câu (10đ) | **15đ** | 15% |
| | **TỔNG CỘNG** | **30** | **10 câu (20đ)** | **10 câu (30đ)** | **10 câu (50đ)** | **100đ** | **100%** |

---

## 📝 Danh sách câu hỏi tự luyện

### Câu 1. Phương thức nào đổi toàn bộ chuỗi thành chữ thường?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** upper()
- [ ] **B.** split()
- [ ] **C.** lower()
- [ ] **D.** strip()

---

### Câu 2. Phương thức `strip()` dùng để làm gì với chuỗi?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Đổi chữ hoa
- [ ] **B.** Bỏ khoảng trắng ở hai đầu
- [ ] **C.** Tách chuỗi thành list
- [ ] **D.** Ghép list thành chuỗi

---

### Câu 3. Cách viết nào tạo `f-string` chèn biến `ten` đúng?
- **Chủ đề:** `F-string` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** "Khách {ten}"
- [ ] **B.** f"Khách {ten}"
- [ ] **C.** f"Khách ten"
- [ ] **D.** "Khách ten"

---

### Câu 4. Cho `bang_gia = {"Bạc xỉu": 30000, ...}`, cách lấy giá `"Bạc xỉu"` là:
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** bang_gia(0)
- [ ] **B.** bang_gia["Bạc xỉu"]
- [ ] **C.** bang_gia.get(0)
- [ ] **D.** bang_gia[0]

---

### Câu 5. Khối lệnh bên trong `if` được xác định bằng:
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Dấu {}
- [ ] **B.** Dấu ;
- [ ] **C.** Việc lùi đầu dòng (thụt lề)
- [ ] **D.** Dấu ()

---

### Câu 6. Cho đoạn mã: `tong = 0; for ly in don_hang: tong += bang_gia[ly]` (`don_hang` 3 món: sữa 25k + đào 35k + sữa 25k). Kết quả `print(tong)` là?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** 60000
- [ ] **B.** 85000
- [ ] **C.** 95000
- [ ] **D.** 25000

---

### Câu 7. Đối tượng nào KHÔNG thể duyệt trực tiếp bằng vòng lặp `for`?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** list
- [ ] **B.** chuỗi (str)
- [ ] **C.** số nguyên (int)
- [ ] **D.** tuple

---

### Câu 8. Trong vòng lặp `while`, nếu thiếu dòng làm điều kiện tiến tới sai thì:
- **Chủ đề:** `Vòng lặp while` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Chạy đúng 1 lần
- [ ] **B.** Không chạy
- [ ] **C.** Lặp mãi mãi (vô hạn)
- [ ] **D.** Báo lỗi cú pháp

---

### Câu 9. Cho hàm `def tinh_hoa_don(tong, giam_gia=0):`. Phát biểu nào đúng?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Tham số giam_gia là bắt buộc
- [ ] **B.** Tham số tong là tuỳ chọn
- [ ] **C.** Không truyền biến giam_gia → dùng mặc định 0
- [ ] **D.** Tham số tuỳ chọn đứng trước tham số bắt buộc

---

### Câu 10. Khi hàm viết `return so_ly, tong` (trả về hai giá trị), Python thực chất trả về kiểu gì?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** list
- [ ] **B.** tuple
- [ ] **C.** dict
- [ ] **D.** set

---

### Câu 11. Kết quả của biểu thức `", ".join(["Đen", "Sữa", "Đào"])` là gì?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** ["Đen, Sữa, Đào"]
- [ ] **B.** "Đen, Sữa, Đào"
- [ ] **C.** "ĐenSữaĐào"
- [ ] **D.** ", Đen, Sữa, Đào"

---

### Câu 12. Với `so_ly = 4` và `don_gia = 25000`, kết quả của `f"Tổng: {so_ly * don_gia}đ"` là gì?
- **Chủ đề:** `F-string` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** "Tổng: {so_ly * don_gia}đ"
- [ ] **B.** "Tổng: 4 * 25000đ"
- [ ] **C.** "Tổng: 100000đ"
- [ ] **D.** Lỗi cú pháp

---

### Câu 13. Cho `bang_gia = {"Cà phê đen": 20000}`. Sau lệnh `bang_gia["Trà đào"] = 35000`, `len(bang_gia)` bằng bao nhiêu?
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** 1
- [ ] **B.** 2
- [ ] **C.** 3
- [ ] **D.** Lỗi KeyError

---

### Câu 14. Phương thức nào dùng để tra cứu khóa trong `dict` mà không gây `KeyError` nếu khóa không tồn tại?
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** bang_gia["Matcha"]
- [ ] **B.** bang_gia.get("Matcha", 0)
- [ ] **C.** bang_gia.split("Matcha")
- [ ] **D.** bang_gia.join("Matcha")

---

### Câu 15. Với `so_ly = 8`, giá trị của `loai_don = "đơn lớn" if so_ly > 10 else "đơn nhỏ"` là gì?
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** "đơn lớn"
- [ ] **B.** "đơn nhỏ"
- [ ] **C.** True
- [ ] **D.** False

---

### Câu 16. Vòng lặp `for i in range(1, 5):` sẽ cho `i` nhận lần lượt các giá trị nào?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** 1, 2, 3, 4, 5
- [ ] **B.** 0, 1, 2, 3, 4
- [ ] **C.** 1, 2, 3, 4
- [ ] **D.** 1, 5

---

### Câu 17. Đoạn mã `n = 3; while n > 0: print(n); n -= 1` in ra bao nhiêu dòng?
- **Chủ đề:** `Vòng lặp while` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** 2 dòng
- [ ] **B.** 3 dòng
- [ ] **C.** 4 dòng
- [ ] **D.** Vô hạn dòng

---

### Câu 18. Khai báo hàm nào dưới đây gây lỗi cú pháp (`SyntaxError`) trong Python?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** def f(a, b=0): return a + b
- [ ] **B.** def f(a=1, b=2): return a + b
- [ ] **C.** def f(a=0, b): return a + b
- [ ] **D.** def f(a, b): return a + b

---

### Câu 19. Điểm khác biệt chính giữa `return x` và `print(x)` bên trong một hàm là gì?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** print(x) trả về giá trị để tính tiếp, return x chỉ hiển thị
- [ ] **B.** return x trả giá trị về nơi gọi hàm; hàm chỉ dùng print(x) sẽ trả về None
- [ ] **C.** Cả hai đều giống hệt nhau
- [ ] **D.** return x không dùng được với số nguyên

---

### Câu 20. Với hàm `def tinh(a, b): return a + b, a * b`, lệnh nào giải nén kết quả đúng?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** tong, tich = tinh(3, 4)
- [ ] **B.** tong = tinh[3, 4]
- [ ] **C.** return tong, tich = tinh(3, 4)
- [ ] **D.** tinh(3, 4) -> tong, tich

---

### Câu 21. Cho `s = "  CÀ phê SỮA  "`. Giá trị của `s.strip().lower().replace("sữa", "đen")` là gì?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** "  cà phê đen  "
- [ ] **B.** "cà phê đen"
- [ ] **C.** "CÀ phê đen"
- [ ] **D.** "cà phê sữa"

---

### Câu 22. Cho `ten = "An"`, `sl = 2`, `gia = 35000`. Lệnh nào in đúng `"Khách An: 70000đ"`?
- **Chủ đề:** `F-string` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** print("Khách {ten}: {sl * gia}đ")
- [ ] **B.** print(f"Khách {ten}: {sl * gia}đ")
- [ ] **C.** print(f"Khách ten: sl * gia đ")
- [ ] **D.** print("Khách " + ten + ": " + (sl * gia) + "đ")

---

### Câu 23. Cho `bang_gia = {"Cà phê đen": 20000, "Bạc xỉu": 30000}`. Sau lệnh `bang_gia["Bạc xỉu"] = 32000`, biểu thức `bang_gia["Bạc xỉu"] + bang_gia.get("Trà xanh", 0)` bằng bao nhiêu?
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 30000
- [ ] **B.** 32000
- [ ] **C.** 62000
- [ ] **D.** Lỗi KeyError

---

### Câu 24. Chính sách: Thành viên giảm 10%; không phải thành viên nhưng tổng ≥ 100.000đ thì tặng nước; còn lại giá thường. Với `la_thanh_vien = True` và `tong_tien = 150000`, đoạn `if / elif / else` in ra gì?
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** Tặng nước
- [ ] **B.** Giảm 10% và Tặng nước
- [ ] **C.** Giảm 10%
- [ ] **D.** Giá thường

---

### Câu 25. Với `diem = 75`, đoạn mã sau in ra gì?
```python
if diem >= 90:
    print("A")
elif diem >= 70:
    print("B")
elif diem >= 50:
    print("C")
else:
    print("D")
```
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** A
- [ ] **B.** B
- [ ] **C.** B và C
- [ ] **D.** C

---

### Câu 26. Cho `don = ["Đen", "Sữa", "Đen"]` và `gia = {"Đen": 20000, "Sữa": 25000}`. Sau khi chạy `tong = 0; for m in don: tong += gia[m]`, `tong` bằng bao nhiêu?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 45000
- [ ] **B.** 65000
- [ ] **C.** 70000
- [ ] **D.** 60000

---

### Câu 27. Cho `bot = 100; dem = 0; while bot >= 30: bot -= 30; dem += 1`. Sau vòng lặp, `(dem, bot)` là bao nhiêu?
- **Chủ đề:** `Vòng lặp while` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** (3, 10)
- [ ] **B.** (4, -20)
- [ ] **C.** (3, 30)
- [ ] **D.** (2, 40)

---

### Câu 28. Cho `def tinh_hoa_don(tong, giam_gia=0): return tong * (1 - giam_gia)`. Kết quả của `tinh_hoa_don(200000) + tinh_hoa_don(100000, 0.1)` là bao nhiêu?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 300000.0
- [ ] **B.** 270000.0
- [ ] **C.** 290000.0
- [ ] **D.** 190000.0

---

### Câu 29. Cho hàm `def xu_ly(ds): return len(ds), sum(ds)`. Sau lệnh `so_luong, tong = xu_ly([10, 20, 30])`, giá trị của `tong / so_luong` là bao nhiêu?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 20.0
- [ ] **B.** 60
- [ ] **C.** 3
- [ ] **D.** (3, 60)

---

### Câu 30. Cho `bang_gia = {"Sữa": 25000, "Đào": 35000}` và hàm `def tinh(don, vip=False): t = sum(bang_gia[m] for m in don); return t * 0.9 if vip else t`. Kết quả `tinh(["Sữa", "Đào"], True)` là bao nhiêu?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 60000
- [ ] **B.** 54000.0
- [ ] **C.** 55000.0
- [ ] **D.** 45000.0

---
