# Ngân hàng Câu hỏi & Đáp án Chi tiết Quiz — Bài 3: Giới thiệu ngôn ngữ lập trình Python (Phần 2)
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Đề bài tự luyện không đáp án:** [`bai-3-quiz-tu-cham.md`](./bai-3-quiz-tu-cham.md)  
> **Giao diện làm bài trực tuyến:** [`bai-3-quiz-tu-cham.html`](./bai-3-quiz-tu-cham.html)  
> **Quy mô:** 30 câu hỏi trắc nghiệm · Thang điểm: 100 điểm

---

## 📋 Bảng tra cứu đáp án nhanh (Quick Answer Key)

| Câu | Chủ đề | Mức độ | Điểm | Đáp án | Câu | Chủ đề | Mức độ | Điểm | Đáp án |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **1** | Phương thức chuỗi | Nhận biết | 2đ | **C** | **16** | Vòng lặp for | Thông hiểu | 3đ | **C** |
| **2** | Phương thức chuỗi | Nhận biết | 2đ | **B** | **17** | Vòng lặp while | Thông hiểu | 3đ | **B** |
| **3** | F-string | Nhận biết | 2đ | **B** | **18** | Hàm & tham số | Thông hiểu | 3đ | **C** |
| **4** | Từ điển (dict) | Nhận biết | 2đ | **B** | **19** | Hàm & tham số | Thông hiểu | 3đ | **B** |
| **5** | Câu lệnh điều kiện | Nhận biết | 2đ | **C** | **20** | Giá trị trả về & tổng hợp | Thông hiểu | 3đ | **A** |
| **6** | Vòng lặp for | Nhận biết | 2đ | **B** | **21** | Phương thức chuỗi | Vận dụng | 5đ | **B** |
| **7** | Vòng lặp for | Nhận biết | 2đ | **C** | **22** | F-string | Vận dụng | 5đ | **B** |
| **8** | Vòng lặp while | Nhận biết | 2đ | **C** | **23** | Từ điển (dict) | Vận dụng | 5đ | **B** |
| **9** | Hàm & tham số | Nhận biết | 2đ | **C** | **24** | Câu lệnh điều kiện | Vận dụng | 5đ | **C** |
| **10** | Giá trị trả về & tổng hợp | Nhận biết | 2đ | **B** | **25** | Câu lệnh điều kiện | Vận dụng | 5đ | **B** |
| **11** | Phương thức chuỗi | Thông hiểu | 3đ | **B** | **26** | Vòng lặp for | Vận dụng | 5đ | **B** |
| **12** | F-string | Thông hiểu | 3đ | **C** | **27** | Vòng lặp while | Vận dụng | 5đ | **A** |
| **13** | Từ điển (dict) | Thông hiểu | 3đ | **B** | **28** | Hàm & tham số | Vận dụng | 5đ | **C** |
| **14** | Từ điển (dict) | Thông hiểu | 3đ | **B** | **29** | Giá trị trả về & tổng hợp | Vận dụng | 5đ | **A** |
| **15** | Câu lệnh điều kiện | Thông hiểu | 3đ | **B** | **30** | Giá trị trả về & tổng hợp | Vận dụng | 5đ | **B** |

---

## 📝 Danh sách câu hỏi & Lời giải chi tiết

### Câu 1. Phương thức nào đổi toàn bộ chuỗi thành chữ thường?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** upper()
- [ ] **B.** split()
- [x] **C.** lower()
- [ ] **D.** strip()

> **Đáp án đúng:** **C. lower()**  
> **Giải thích:** `lower()` chuyển toàn bộ ký tự chữ cái trong chuỗi về chữ thường.

---

### Câu 2. Phương thức `strip()` dùng để làm gì với chuỗi?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Đổi chữ hoa
- [x] **B.** Bỏ khoảng trắng ở hai đầu
- [ ] **C.** Tách chuỗi thành list
- [ ] **D.** Ghép list thành chuỗi

> **Đáp án đúng:** **B. Bỏ khoảng trắng ở hai đầu**  
> **Giải thích:** `strip()` xóa khoảng trắng thừa ở đầu và cuối chuỗi, không xóa khoảng trắng ở giữa.

---

### Câu 3. Cách viết nào tạo `f-string` chèn biến `ten` đúng?
- **Chủ đề:** `F-string` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** "Khách {ten}"
- [x] **B.** f"Khách {ten}"
- [ ] **C.** f"Khách ten"
- [ ] **D.** "Khách ten"

> **Đáp án đúng:** **B. f"Khách {ten}"**  
> **Giải thích:** Cần chữ `f` trước dấu nháy mở và đặt tên biến trong cặp `{ }`.

---

### Câu 4. Cho `bang_gia = {"Bạc xỉu": 30000, ...}`, cách lấy giá `"Bạc xỉu"` là:
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** bang_gia(0)
- [x] **B.** bang_gia["Bạc xỉu"]
- [ ] **C.** bang_gia.get(0)
- [ ] **D.** bang_gia[0]

> **Đáp án đúng:** **B. bang_gia["Bạc xỉu"]**  
> **Giải thích:** Từ điển tra cứu giá trị theo tên khóa trong cặp ngoặc vuông `[ ]`.

---

### Câu 5. Khối lệnh bên trong `if` được xác định bằng:
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Dấu {}
- [ ] **B.** Dấu ;
- [x] **C.** Việc lùi đầu dòng (thụt lề)
- [ ] **D.** Dấu ()

> **Đáp án đúng:** **C. Việc lùi đầu dòng (thụt lề)**  
> **Giải thích:** Python dùng dấu `:` cuối dòng điều kiện và thụt lề (indentation) để xác định phạm vi khối lệnh.

---

### Câu 6. Cho đoạn mã: `tong = 0; for ly in don_hang: tong += bang_gia[ly]` (`don_hang` 3 món: sữa 25k + đào 35k + sữa 25k). Kết quả `print(tong)` là?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** 60000
- [x] **B.** 85000
- [ ] **C.** 95000
- [ ] **D.** 25000

> **Đáp án đúng:** **B. 85000**  
> **Giải thích:** Cộng dồn qua 3 món: 25000 + 35000 + 25000 = 85000.

---

### Câu 7. Đối tượng nào KHÔNG thể duyệt trực tiếp bằng vòng lặp `for`?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** list
- [ ] **B.** chuỗi (str)
- [x] **C.** số nguyên (int)
- [ ] **D.** tuple

> **Đáp án đúng:** **C. số nguyên (int)**  
> **Giải thích:** Số nguyên `int` là giá trị đơn, không phải đối tượng có thể duyệt (iterable).

---

### Câu 8. Trong vòng lặp `while`, nếu thiếu dòng làm điều kiện tiến tới sai thì:
- **Chủ đề:** `Vòng lặp while` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Chạy đúng 1 lần
- [ ] **B.** Không chạy
- [x] **C.** Lặp mãi mãi (vô hạn)
- [ ] **D.** Báo lỗi cú pháp

> **Đáp án đúng:** **C. Lặp mãi mãi (vô hạn)**  
> **Giải thích:** Điều kiện luôn đúng khiến vòng lặp không bao giờ dừng.

---

### Câu 9. Cho hàm `def tinh_hoa_don(tong, giam_gia=0):`. Phát biểu nào đúng?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** Tham số giam_gia là bắt buộc
- [ ] **B.** Tham số tong là tuỳ chọn
- [x] **C.** Không truyền biến giam_gia → dùng mặc định 0
- [ ] **D.** Tham số tuỳ chọn đứng trước tham số bắt buộc

> **Đáp án đúng:** **C. Không truyền biến giam_gia → dùng mặc định 0**  
> **Giải thích:** `giam_gia=0` là tham số tùy chọn có giá trị mặc định 0.

---

### Câu 10. Khi hàm viết `return so_ly, tong` (trả về hai giá trị), Python thực chất trả về kiểu gì?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Nhận biết` | **Thang điểm:** `2 điểm`  

- [ ] **A.** list
- [x] **B.** tuple
- [ ] **C.** dict
- [ ] **D.** set

> **Đáp án đúng:** **B. tuple**  
> **Giải thích:** Trả về nhiều biểu thức cách nhau bằng dấu phẩy sẽ được Python đóng gói thành một `tuple`.

---

### Câu 11. Kết quả của biểu thức `", ".join(["Đen", "Sữa", "Đào"])` là gì?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** ["Đen, Sữa, Đào"]
- [x] **B.** "Đen, Sữa, Đào"
- [ ] **C.** "ĐenSữaĐào"
- [ ] **D.** ", Đen, Sữa, Đào"

> **Đáp án đúng:** **B. "Đen, Sữa, Đào"**  
> **Giải thích:** `join()` nối các phần tử chuỗi trong list bằng chuỗi phân cách `", "`.

---

### Câu 12. Với `so_ly = 4` và `don_gia = 25000`, kết quả của `f"Tổng: {so_ly * don_gia}đ"` là gì?
- **Chủ đề:** `F-string` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** "Tổng: {so_ly * don_gia}đ"
- [ ] **B.** "Tổng: 4 * 25000đ"
- [x] **C.** "Tổng: 100000đ"
- [ ] **D.** Lỗi cú pháp

> **Đáp án đúng:** **C. "Tổng: 100000đ"**  
> **Giải thích:** `f-string` tính biểu thức `4 * 25000 = 100000` bên trong `{ }` rồi chèn vào chuỗi.

---

### Câu 13. Cho `bang_gia = {"Cà phê đen": 20000}`. Sau lệnh `bang_gia["Trà đào"] = 35000`, `len(bang_gia)` bằng bao nhiêu?
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** 1
- [x] **B.** 2
- [ ] **C.** 3
- [ ] **D.** Lỗi KeyError

> **Đáp án đúng:** **B. 2**  
> **Giải thích:** Khóa `"Trà đào"` chưa có trong từ điển nên được thêm mới, nâng tổng số cặp khóa–giá trị lên 2.

---

### Câu 14. Phương thức nào dùng để tra cứu khóa trong `dict` mà không gây `KeyError` nếu khóa không tồn tại?
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** bang_gia["Matcha"]
- [x] **B.** bang_gia.get("Matcha", 0)
- [ ] **C.** bang_gia.split("Matcha")
- [ ] **D.** bang_gia.join("Matcha")

> **Đáp án đúng:** **B. bang_gia.get("Matcha", 0)**  
> **Giải thích:** `.get(key, default)` trả về giá trị mặc định (ở đây là `0`) nếu không tìm thấy khóa.

---

### Câu 15. Với `so_ly = 8`, giá trị của `loai_don = "đơn lớn" if so_ly > 10 else "đơn nhỏ"` là gì?
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** "đơn lớn"
- [x] **B.** "đơn nhỏ"
- [ ] **C.** True
- [ ] **D.** False

> **Đáp án đúng:** **B. "đơn nhỏ"**  
> **Giải thích:** `8 > 10` là `False` nên biểu thức điều kiện một dòng trả về nhánh `else`.

---

### Câu 16. Vòng lặp `for i in range(1, 5):` sẽ cho `i` nhận lần lượt các giá trị nào?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** 1, 2, 3, 4, 5
- [ ] **B.** 0, 1, 2, 3, 4
- [x] **C.** 1, 2, 3, 4
- [ ] **D.** 1, 5

> **Đáp án đúng:** **C. 1, 2, 3, 4**  
> **Giải thích:** `range(start, stop)` bắt đầu từ `start` (1) và dừng trước `stop` (5).

---

### Câu 17. Đoạn mã `n = 3; while n > 0: print(n); n -= 1` in ra bao nhiêu dòng?
- **Chủ đề:** `Vòng lặp while` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** 2 dòng
- [x] **B.** 3 dòng
- [ ] **C.** 4 dòng
- [ ] **D.** Vô hạn dòng

> **Đáp án đúng:** **B. 3 dòng**  
> **Giải thích:** `n` lần lượt là 3, 2, 1 đều thỏa mãn `n > 0`; khi `n` giảm xuống 0 thì dừng.

---

### Câu 18. Khai báo hàm nào dưới đây gây lỗi cú pháp (`SyntaxError`) trong Python?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** def f(a, b=0): return a + b
- [ ] **B.** def f(a=1, b=2): return a + b
- [x] **C.** def f(a=0, b): return a + b
- [ ] **D.** def f(a, b): return a + b

> **Đáp án đúng:** **C. def f(a=0, b): return a + b**  
> **Giải thích:** Mọi tham số tùy chọn (`a=0`) phải đứng sau tham số bắt buộc (`b`).

---

### Câu 19. Điểm khác biệt chính giữa `return x` và `print(x)` bên trong một hàm là gì?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [ ] **A.** print(x) trả về giá trị để tính tiếp, return x chỉ hiển thị
- [x] **B.** return x trả giá trị về nơi gọi hàm; hàm chỉ dùng print(x) sẽ trả về None
- [ ] **C.** Cả hai đều giống hệt nhau
- [ ] **D.** return x không dùng được với số nguyên

> **Đáp án đúng:** **B. return x trả giá trị về nơi gọi hàm; hàm chỉ dùng print(x) sẽ trả về None**  
> **Giải thích:** `return` giao kết quả cho biến bên ngoài; `print()` chỉ hiển thị ra màn hình.

---

### Câu 20. Với hàm `def tinh(a, b): return a + b, a * b`, lệnh nào giải nén kết quả đúng?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Thông hiểu` | **Thang điểm:** `3 điểm`  

- [x] **A.** tong, tich = tinh(3, 4)
- [ ] **B.** tong = tinh[3, 4]
- [ ] **C.** return tong, tich = tinh(3, 4)
- [ ] **D.** tinh(3, 4) -> tong, tich

> **Đáp án đúng:** **A. tong, tich = tinh(3, 4)**  
> **Giải thích:** Python hỗ trợ giải nén tuple 2 phần tử trực tiếp vào 2 biến `tong, tich`.

---

### Câu 21. Cho `s = "  CÀ phê SỮA  "`. Giá trị của `s.strip().lower().replace("sữa", "đen")` là gì?
- **Chủ đề:** `Phương thức chuỗi` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** "  cà phê đen  "
- [x] **B.** "cà phê đen"
- [ ] **C.** "CÀ phê đen"
- [ ] **D.** "cà phê sữa"

> **Đáp án đúng:** **B. "cà phê đen"**  
> **Giải thích:** `strip()` bỏ khoảng trắng 2 đầu → `"CÀ phê SỮA"`; `lower()` → `"cà phê sữa"`; `replace("sữa", "đen")` → `"cà phê đen"`.

---

### Câu 22. Cho `ten = "An"`, `sl = 2`, `gia = 35000`. Lệnh nào in đúng `"Khách An: 70000đ"`?
- **Chủ đề:** `F-string` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** print("Khách {ten}: {sl * gia}đ")
- [x] **B.** print(f"Khách {ten}: {sl * gia}đ")
- [ ] **C.** print(f"Khách ten: sl * gia đ")
- [ ] **D.** print("Khách " + ten + ": " + (sl * gia) + "đ")

> **Đáp án đúng:** **B. print(f"Khách {ten}: {sl * gia}đ")**  
> **Giải thích:** Đáp án A thiếu `f`, C thiếu `{ }`, D lỗi `TypeError` khi cộng chuỗi với số nguyên.

---

### Câu 23. Cho `bang_gia = {"Cà phê đen": 20000, "Bạc xỉu": 30000}`. Sau lệnh `bang_gia["Bạc xỉu"] = 32000`, biểu thức `bang_gia["Bạc xỉu"] + bang_gia.get("Trà xanh", 0)` bằng bao nhiêu?
- **Chủ đề:** `Từ điển (dict)` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 30000
- [x] **B.** 32000
- [ ] **C.** 62000
- [ ] **D.** Lỗi KeyError

> **Đáp án đúng:** **B. 32000**  
> **Giải thích:** `bang_gia["Bạc xỉu"]` đã được cập nhật thành `32000`, còn `.get("Trà xanh", 0)` trả về `0` nên tổng là `32000`.

---

### Câu 24. Chính sách: Thành viên giảm 10%; không phải thành viên nhưng tổng ≥ 100.000đ thì tặng nước; còn lại giá thường. Với `la_thanh_vien = True` và `tong_tien = 150000`, đoạn `if / elif / else` in ra gì?
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** Tặng nước
- [ ] **B.** Giảm 10% và Tặng nước
- [x] **C.** Giảm 10%
- [ ] **D.** Giá thường

> **Đáp án đúng:** **C. Giảm 10%**  
> **Giải thích:** Nhánh `if la_thanh_vien:` đúng đầu tiên nên được chạy, các nhánh `elif`/`else` phía sau bị bỏ qua.

---

### Câu 25. Với `diem = 75`, đoạn mã `if/elif/else` trên in ra gì?
- **Chủ đề:** `Câu lệnh điều kiện` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** A
- [x] **B.** B
- [ ] **C.** B và C
- [ ] **D.** C

> **Đáp án đúng:** **B. B**  
> **Giải thích:** `75 >= 90` sai, sang `elif diem >= 70` đúng → in `"B"` và thoát khỏi khối điều kiện.

---

### Câu 26. Cho `don = ["Đen", "Sữa", "Đen"]` và `gia = {"Đen": 20000, "Sữa": 25000}`. Sau khi chạy `tong = 0; for m in don: tong += gia[m]`, `tong` bằng bao nhiêu?
- **Chủ đề:** `Vòng lặp for` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 45000
- [x] **B.** 65000
- [ ] **C.** 70000
- [ ] **D.** 60000

> **Đáp án đúng:** **B. 65000**  
> **Giải thích:** 20000 + 25000 + 20000 = 65000.

---

### Câu 27. Cho `bot = 100; dem = 0; while bot >= 30: bot -= 30; dem += 1`. Sau vòng lặp, `(dem, bot)` là bao nhiêu?
- **Chủ đề:** `Vòng lặp while` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [x] **A.** (3, 10)
- [ ] **B.** (4, -20)
- [ ] **C.** (3, 30)
- [ ] **D.** (2, 40)

> **Đáp án đúng:** **A. (3, 10)**  
> **Giải thích:** Trừ 30 ba lần (100 → 70 → 40 → 10), `dem` tăng lên 3; khi `bot = 10 < 30` thì vòng lặp dừng.

---

### Câu 28. Cho `def tinh_hoa_don(tong, giam_gia=0): return tong * (1 - giam_gia)`. Kết quả của `tinh_hoa_don(200000) + tinh_hoa_don(100000, 0.1)` là bao nhiêu?
- **Chủ đề:** `Hàm & tham số` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 300000.0
- [ ] **B.** 270000.0
- [x] **C.** 290000.0
- [ ] **D.** 190000.0

> **Đáp án đúng:** **C. 290000.0**  
> **Giải thích:** `tinh_hoa_don(200000)` dùng `giam_gia=0` cho `200000`; `tinh_hoa_don(100000, 0.1)` cho `90000.0`; tổng là `290000.0`.

---

### Câu 29. Cho hàm `def xu_ly(ds): return len(ds), sum(ds)`. Sau lệnh `so_luong, tong = xu_ly([10, 20, 30])`, giá trị của `tong / so_luong` là bao nhiêu?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [x] **A.** 20.0
- [ ] **B.** 60
- [ ] **C.** 3
- [ ] **D.** (3, 60)

> **Đáp án đúng:** **A. 20.0**  
> **Giải thích:** `so_luong = 3`, `tong = 60`, phép chia thực `60 / 3 = 20.0`.

---

### Câu 30. Cho `bang_gia = {"Sữa": 25000, "Đào": 35000}` và hàm `def tinh(don, vip=False): t = sum(bang_gia[m] for m in don); return t * 0.9 if vip else t`. Kết quả `tinh(["Sữa", "Đào"], True)` là bao nhiêu?
- **Chủ đề:** `Giá trị trả về & tổng hợp` | **Cấp độ:** `Vận dụng` | **Thang điểm:** `5 điểm`  

- [ ] **A.** 60000
- [x] **B.** 54000.0
- [ ] **C.** 55000.0
- [ ] **D.** 45000.0

> **Đáp án đúng:** **B. 54000.0**  
> **Giải thích:** `t = 25000 + 35000 = 60000`; vì `vip = True` nên trả về `60000 * 0.9 = 54000.0`.

---
