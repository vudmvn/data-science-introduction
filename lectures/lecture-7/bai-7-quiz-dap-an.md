# Bài 7 · Quiz và đáp án

[Đề tự luyện](bai-7-quiz-tu-cham.md)

## Câu 01 · Chỉ số phân cấp · Nhận biết · 2đ

Cấu trúc chỉ số nhiều cấp trong Pandas gọi là gì?

- [ ] **A.** SingleIndex
- [ ] **B.** FlatTable
- [ ] **C.** MultiIndex
**Đáp án: C.** MultiIndex cho phép tổ chức dữ liệu theo nhiều cấp độ.

## Câu 02 · Chỉ số phân cấp · Nhận biết · 2đ

Phương thức nào chuyển 2 cột thành MultiIndex?

- [ ] **A.** set_index(["Country","City"])
- [ ] **B.** reset_index()
- [ ] **C.** sort_values()
**Đáp án: A.** set_index nhận danh sách tên cột để tạo chỉ số phân cấp.

## Câu 03 · Thống kê theo cấp · Nhận biết · 2đ

Tham số nào trong groupby dùng để nhóm theo một cấp chỉ số?

- [ ] **A.** how=...
- [ ] **B.** level=...
- [ ] **C.** on=...
**Đáp án: B.** groupby(level=...) tính thống kê trực tiếp theo cấp MultiIndex.

## Câu 04 · Thống kê theo cấp · Nhận biết · 2đ

Hàm nào chuyển các cấp chỉ số về lại thành cột thường?

- [ ] **A.** sort_index()
- [ ] **B.** stack()
- [ ] **C.** reset_index()
**Đáp án: C.** reset_index() làm phẳng chỉ số thành các cột dữ liệu.

## Câu 05 · Nối bảng merge · Nhận biết · 2đ

Kiểu nối mặc định của pd.merge() là gì?

- [ ] **A.** inner
- [ ] **B.** left
- [ ] **C.** outer
**Đáp án: A.** Mặc định how="inner", chỉ giữ key xuất hiện ở cả hai bảng.

## Câu 06 · Nối bảng merge · Nhận biết · 2đ

Kiểu nối nào giữ toàn bộ dòng của bảng bên trái?

- [ ] **A.** inner
- [ ] **B.** left
- [ ] **C.** right
**Đáp án: B.** left join giữ toàn bộ bảng trái và điền NaN nếu bảng phải không khớp.

## Câu 07 · Ghép bảng concat · Nhận biết · 2đ

pd.concat(..., axis=0) ghép các bảng theo chiều nào?

- [ ] **A.** Theo cột (ngang)
- [ ] **B.** Theo khóa ngoại
- [ ] **C.** Theo hàng (dọc)
**Đáp án: C.** axis=0 nối tiếp các hàng theo chiều dọc.

## Câu 08 · Ghép bảng concat · Nhận biết · 2đ

pd.concat(..., axis=1) ghép các bảng theo chiều nào?

- [ ] **A.** Theo cột (ngang)
- [ ] **B.** Theo hàng (dọc)
- [ ] **C.** Xóa cột trùng
**Đáp án: A.** axis=1 ghép các bảng cạnh nhau theo chiều ngang.

## Câu 09 · Xoay trục stack/unstack · Nhận biết · 2đ

Hàm nào chuyển cột thành hàng (từ dạng rộng sang dạng dài)?

- [ ] **A.** merge()
- [ ] **B.** stack()
- [ ] **C.** unstack()
**Đáp án: B.** stack() nén các cột thành một cấp chỉ số hàng.

## Câu 10 · Dạng rộng và dài · Nhận biết · 2đ

Hàm nào xoay dữ liệu từ dạng dài trở lại dạng rộng?

- [ ] **A.** stack()
- [ ] **B.** concat()
- [ ] **C.** unstack()
**Đáp án: C.** unstack() đưa cấp chỉ số trong cùng lên thành cột.

## Câu 11 · Chỉ số phân cấp · Thông hiểu · 3đ

Vì sao nên gọi sort_index() sau khi tạo MultiIndex?

- [ ] **A.** Sắp xếp các cấp tăng dần và hỗ trợ slice bằng loc
- [ ] **B.** Để xóa các giá trị NaN
- [ ] **C.** Để đổi tên cột
**Đáp án: A.** sort_index() giúp dữ liệu có thứ tự và tránh lỗi khi cắt lát theo khoảng.

## Câu 12 · Chỉ số phân cấp · Thông hiểu · 3đ

Cặp chỉ số nào phù hợp cho MultiIndex?

- [ ] **A.** Hai cột toàn NaN
- [ ] **B.** Quốc gia → Thành phố
- [ ] **C.** Số thứ tự ngẫu nhiên
**Đáp án: B.** Dữ liệu có quan hệ phân cấp tự nhiên rất phù hợp cho MultiIndex.

## Câu 13 · Thống kê theo cấp · Thông hiểu · 3đ

Khi nào cần reset_index() trước khi lưu hoặc merge?

- [ ] **A.** Khi muốn tạo thêm cấp chỉ số mới
- [ ] **B.** Khi muốn xóa cột dữ liệu
- [ ] **C.** Khi muốn các cấp chỉ số trở thành cột bình thường
**Đáp án: C.** reset_index() giúp bảng có cấu trúc phẳng dễ merge theo cột hoặc xuất file.

## Câu 14 · Thống kê theo cấp · Thông hiểu · 3đ

Với MultiIndex (Channel, Campaign), lệnh df.groupby(level="Channel").sum() làm gì?

- [ ] **A.** Tính tổng theo từng kênh
- [ ] **B.** Tính tổng theo từng dòng
- [ ] **C.** Xóa cấp Campaign vĩnh viễn
**Đáp án: A.** Nhóm theo cấp Channel và cộng các cột số.

## Câu 15 · Nối bảng merge · Thông hiểu · 3đ

Khi cột khóa ở bảng trái là id và bảng phải là cust_id, dùng gì?

- [ ] **A.** axis=1
- [ ] **B.** left_on="id", right_on="cust_id"
- [ ] **C.** on="id"
**Đáp án: B.** left_on và right_on chỉ định tên cột khóa tương ứng ở mỗi bảng.

## Câu 16 · Nối bảng merge · Thông hiểu · 3đ

Kiểu nối nào của pd.merge() giữ tất cả dòng của cả hai bảng?

- [ ] **A.** inner
- [ ] **B.** left
- [ ] **C.** outer
**Đáp án: C.** outer giữ toàn bộ khóa từ hai phía và điền NaN ở phần thiếu.

## Câu 17 · Ghép bảng concat · Thông hiểu · 3đ

Tham số keys=[...] trong pd.concat() có tác dụng gì?

- [ ] **A.** Tạo MultiIndex phân biệt nguồn dữ liệu
- [ ] **B.** Lọc bỏ các dòng trùng
- [ ] **C.** Sắp xếp giảm dần
**Đáp án: A.** keys gắn nhãn nguồn cho từng bảng được nối.

## Câu 18 · Ghép bảng concat · Thông hiểu · 3đ

join="outer" trong pd.concat(axis=0) xử lý cột không có ở một bảng ra sao?

- [ ] **A.** Báo lỗi ngay lập tức
- [ ] **B.** Giữ tất cả cột và điền NaN ở chỗ thiếu
- [ ] **C.** Xóa mọi cột không chung
**Đáp án: B.** outer giữ hợp của tất cả tên cột.

## Câu 19 · Xoay trục stack/unstack · Thông hiểu · 3đ

Lệnh nào đặt tên hai cấp chỉ số sau khi stack()?

- [ ] **A.** columns.drop()
- [ ] **B.** sort_values()
- [ ] **C.** index.set_names(["Linh_vuc","Nam"])
**Đáp án: C.** set_names đặt tên rõ ràng cho từng cấp của MultiIndex.

## Câu 20 · Dạng rộng và dài · Thông hiểu · 3đ

Thư viện nào yêu cầu dữ liệu đầu vào ở dạng Dài (Long/Tidy)?

- [ ] **A.** groupby(), seaborn, plotly
- [ ] **B.** Chỉ dùng cho Excel
- [ ] **C.** Chỉ dùng khi in giấy
**Đáp án: A.** Định dạng Tidy giúp các hàm nhóm và trực quan hóa hoạt động chuẩn xác.

## Câu 21 · Chỉ số phân cấp · Vận dụng · 5đ

Bảng có 4 dòng với UK-London, UK-Manchester, USA-LA, Vietnam-Hanoi. set_index(["Country","City"]).sort_index() đặt dòng nào đầu tiên?

- [ ] **A.** USA - LA
- [ ] **B.** UK - London
- [ ] **C.** Vietnam - Hanoi
**Đáp án: B.** Theo thứ tự alphabet: UK < USA < Vietnam và London < Manchester.

## Câu 22 · Thống kê theo cấp · Vận dụng · 5đ

Email có 2 chiến dịch chi 100 và 200; Google có 1 chiến dịch chi 1100. groupby(level="Channel")["Spend"].sum() trả về Email bằng bao nhiêu?

- [ ] **A.** 150
- [ ] **B.** 1100
- [ ] **C.** 300
**Đáp án: C.** 100 + 200 = 300.

## Câu 23 · Nối bảng merge · Vận dụng · 5đ

Bảng transactions có 6 giao dịch (2 giao dịch không có campaign_id). Nối campaigns bằng how="left" giữ lại bao nhiêu giao dịch?

- [ ] **A.** 6
- [ ] **B.** 4
- [ ] **C.** 2
**Đáp án: A.** left join giữ toàn bộ 6 giao dịch của bảng trái để không mất doanh thu.

## Câu 24 · Xoay trục stack/unstack · Vận dụng · 5đ

Cho df có index Linh_vuc gồm 2 dòng và 2 cột năm 2021, 2022. Sau df.stack(), kiểu kết quả là gì?

- [ ] **A.** Danh sách Python
- [ ] **B.** Series có MultiIndex 2 cấp
- [ ] **C.** DataFrame 4 cột
**Đáp án: B.** stack() trên DataFrame có index 1 cấp tạo ra Series với MultiIndex 2 cấp.

## Câu 25 · Ghép bảng concat · Vận dụng · 5đ

Ba bảng df_dn, df_hd, df_bs cùng cấu trúc cột, muốn ghép dọc và biết dòng nào thuộc bảng nào?

- [ ] **A.** pd.merge(df_dn, df_hd, how="inner")
- [ ] **B.** df_dn.stack()
- [ ] **C.** pd.concat([df_dn,df_hd,df_bs], axis=0, keys=[...])
**Đáp án: C.** concat theo axis=0 với keys tạo MultiIndex phân biệt nguồn.

## Câu 26 · Dạng rộng và dài · Vận dụng · 5đ

Vì sao không nên lưu dữ liệu gốc lâu dài ở dạng Rộng với nhiều cột năm tách rời?

- [ ] **A.** Khó nhóm (groupby), lọc và vẽ trực tiếp bằng seaborn/plotly
- [ ] **B.** Pandas không đọc được file dạng Rộng
- [ ] **C.** Dạng Rộng không tính được tổng
**Đáp án: A.** Dạng Dài (tidy) giúp mỗi hàng là một quan sát chuẩn cho phân tích và trực quan hóa.

## Câu 27 · Xoay trục stack/unstack · Vận dụng · 5đ

Bảng gốc có 3 lĩnh vực (index) và 3 cột năm (2021, 2022, 2023). Sau khi stack(), Series dài có bao nhiêu phần tử?

- [ ] **A.** 6
- [ ] **B.** 9
- [ ] **C.** 3
**Đáp án: B.** 3 lĩnh vực × 3 năm = 9 quan sát.

## Câu 28 · Xoay trục stack/unstack · Vận dụng · 5đ

Sau khi stack() và đổi tên cấp thành ["Linh_vuc","Nam"], muốn xoay ngược lại như bảng ban đầu dùng gì?

- [ ] **A.** reset_index()
- [ ] **B.** sort_index()
- [ ] **C.** unstack()
**Đáp án: C.** unstack() đảo ngược thao tác stack().

## Câu 29 · Dạng rộng và dài · Vận dụng · 5đ

Nên chọn dạng Rộng (Wide) khi nào?

- [ ] **A.** Khi trình bày báo cáo bảng tổng hợp hoặc xuất Excel
- [ ] **B.** Khi lưu trữ dữ liệu gốc lâu dài
- [ ] **C.** Khi truyền dữ liệu vào seaborn
**Đáp án: A.** Dạng Rộng dễ đọc cho người xem báo cáo; dạng Dài phù hợp lưu trữ và phân tích.

## Câu 30 · Dạng rộng và dài · Vận dụng · 5đ

Dữ liệu Tidy có cột Khu, Nam, SoDon. Muốn so sánh ngang các năm theo từng khu vực bằng unstack(), bước đầu là gì?

- [ ] **A.** Gọi concat(axis=0)
- [ ] **B.** set_index(["Khu","Nam"])["SoDon"].unstack()
- [ ] **C.** Gọi stack() trực tiếp
**Đáp án: B.** Đặt MultiIndex (Khu, Nam) rồi unstack() để đưa Nam lên thành cột.

