# Ngân hàng Câu hỏi & Đáp án Chi tiết Quiz — Bài 4: Giới thiệu thư viện Pandas
## Học phần: Khoa học Dữ liệu Cơ bản trong Kinh tế & Kinh doanh (FDA.6.1.2.01.V) — NEU

> **Đề bài tự luyện không đáp án:** [`bai-4-quiz-tu-cham.md`](./bai-4-quiz-tu-cham.md)  
> **Giao diện làm bài trực tuyến:** [`bai-4-quiz-tu-cham.html`](./bai-4-quiz-tu-cham.html)  
> **Quy mô:** 30 câu hỏi trắc nghiệm · Thang điểm: 100 điểm

---

## 📋 Bảng tra cứu đáp án nhanh (Quick Answer Key)

| Câu | Chủ đề | Mức độ | Điểm | Đáp án | Câu | Chủ đề | Mức độ | Điểm | Đáp án |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **1** | Giới thiệu & Series | Nhận biết | 2đ | **B** | **16** | Thống kê describe() & Bất thường | Thông hiểu | 3đ | **B** |
| **2** | Giới thiệu & Series | Nhận biết | 2đ | **B** | **17** | Thống kê describe() & Bất thường | Thông hiểu | 3đ | **B** |
| **3** | Cấu trúc DataFrame | Nhận biết | 2đ | **B** | **18** | Truy xuất cột & loc/iloc | Thông hiểu | 3đ | **B** |
| **4** | Cấu trúc DataFrame | Nhận biết | 2đ | **B** | **19** | Lọc dữ liệu & Mặt nạ Boolean | Thông hiểu | 3đ | **B** |
| **5** | Xem mẫu (head/tail/sample) | Nhận biết | 2đ | **B** | **20** | Lọc dữ liệu & Mặt nạ Boolean | Thông hiểu | 3đ | **B** |
| **6** | Kích thước & info() | Nhận biết | 2đ | **B** | **21** | Giới thiệu & Series | Vận dụng | 5đ | **A** |
| **7** | Thống kê describe() & Bất thường | Nhận biết | 2đ | **B** | **22** | Cấu trúc DataFrame | Vận dụng | 5đ | **B** |
| **8** | Truy xuất cột & loc/iloc | Nhận biết | 2đ | **A** | **23** | Xem mẫu (head/tail/sample) | Vận dụng | 5đ | **B** |
| **9** | Truy xuất cột & loc/iloc | Nhận biết | 2đ | **B** | **24** | Kích thước & info() | Vận dụng | 5đ | **A** |
| **10** | Lọc dữ liệu & Mặt nạ Boolean | Nhận biết | 2đ | **B** | **25** | Thống kê describe() & Bất thường | Vận dụng | 5đ | **B** |
| **11** | Giới thiệu & Series | Thông hiểu | 3đ | **B** | **26** | Thống kê describe() & Bất thường | Vận dụng | 5đ | **B** |
| **12** | Cấu trúc DataFrame | Thông hiểu | 3đ | **B** | **27** | Truy xuất cột & loc/iloc | Vận dụng | 5đ | **A** |
| **13** | Xem mẫu (head/tail/sample) | Thông hiểu | 3đ | **B** | **28** | Truy xuất cột & loc/iloc | Vận dụng | 5đ | **A** |
| **14** | Kích thước & info() | Thông hiểu | 3đ | **B** | **29** | Lọc dữ liệu & Mặt nạ Boolean | Vận dụng | 5đ | **C** |
| **15** | Kích thước & info() | Thông hiểu | 3đ | **C** | **30** | Lọc dữ liệu & Mặt nạ Boolean | Vận dụng | 5đ | **A** |

---

## 📝 Lời giải chi tiết các câu hỏi

- **Câu 1 (B):** `import pandas as pd` là quy ước chuẩn quốc tế.
- **Câu 2 (B):** Hai cấu trúc cốt lõi của Pandas là `Series` (1 chiều) và `DataFrame` (2 chiều).
- **Câu 3 (B):** Ba thuộc tính cốt lõi của `DataFrame` là `df.columns`, `df.index`, `df.values`.
- **Câu 4 (B):** `DataFrame` gồm tập các cột và mỗi cột là một `Series` dùng chung chỉ mục hàng.
- **Câu 5 (B):** `df.head()` mặc định trả về 5 dòng đầu tiên.
- **Câu 6 (B):** `df.shape` là thuộc tính (không dùng `()`) trả về tuple `(số_hàng, số_cột)`.
- **Câu 7 (B):** `df.describe()` mặc định thống kê các cột chứa dữ liệu số.
- **Câu 8 (A):** Trục hàng là `df.index` và trục cột là `df.columns`.
- **Câu 9 (B):** `loc` truy xuất theo nhãn tên; `iloc` truy xuất theo vị trí số nguyên từ `0`.
- **Câu 10 (B):** Lọc đa điều kiện trong Pandas sử dụng `&` (VÀ), `|` (HOẶC), `~` (PHỦ ĐỊNH).
- **Câu 11 (B):** Nhãn `'Sữa'` tương ứng phần tử thứ hai có giá trị `25000`.
- **Câu 12 (B):** Các danh sách cột trong `dict` phải có cùng độ dài, nếu không sẽ báo `ValueError`.
- **Câu 13 (B):** `df.tail()` giúp kiểm tra các dòng tổng cộng hoặc ghi chú thừa ở cuối file Excel.
- **Câu 14 (B):** Tổng 200 dòng trừ 185 dòng không trống bằng 15 giá trị bị thiếu (`Null/NaN`).
- **Câu 15 (C):** `df.shape` là `tuple`, không phải hàm nên gọi `df.shape()` gây `TypeError`.
- **Câu 16 (B):** Kiểu `object` trong cột số cho biết có lẫn chuỗi ký tự cần làm sạch.
- **Câu 17 (B):** `50%` trong `describe()` là trung vị (median).
- **Câu 18 (B):** `df['Gia']` trả về `Series` (1D); `df[['Gia']]` trả về `DataFrame` (2D).
- **Câu 19 (B):** Bước 1 tạo mặt nạ là một `Series` gồm `True/False` cho từng dòng.
- **Câu 20 (B):** Toán tử `&` có độ ưu tiên cao hơn `>` nên bắt buộc bọc từng điều kiện trong dấu ngoặc đơn `( )`.
- **Câu 21 (A):** `35000 * 0.8 = 28000.0` tại nhãn `'Đào'`.
- **Câu 22 (B):** 3 hàng + 2 cột = `5`.
- **Câu 23 (B):** 2 dòng cuối có giá `90 + 100 = 190`.
- **Câu 24 (A):** Giữ nguyên 500 hàng và chọn 3 cột → `(500, 3)`.
- **Câu 25 (B):** `mean = (22+24+200+26+28)/5 = 60.0`; sau khi sắp xếp `[22, 24, 26, 28, 200]`, trung vị `50% = 26.0`.
- **Câu 26 (B):** Giá trị âm `-150000` là bất thường cần đối soát (lỗi nhập liệu hoặc đơn hoàn tiền).
- **Câu 27 (A):** `loc['M1':'M3']` tính cả điểm cuối (3 dòng); `iloc[0:2]` bỏ điểm cuối (2 dòng).
- **Câu 28 (A):** Nhãn hàng `'C'`, nhãn cột `'Gia'` dùng `df.loc['C', 'Gia']` cho ra `35000`.
- **Câu 29 (C):** Có 3 đơn thỏa điều kiện Nội thành HOẶC tổng >= 100000 (dòng 1, 2, 4).
- **Câu 30 (A):** Phủ định bằng `~`, kết hợp VÀ bằng `&` và bọc từng điều kiện trong `( )`.
