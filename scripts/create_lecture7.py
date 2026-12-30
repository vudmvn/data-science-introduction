"""Generate lecture 7 teaching materials from one content bank."""
from pathlib import Path
import contextlib, html, io, json, re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'lectures/lecture-7'
BASE = ROOT / 'lectures/lecture-6'
PDF = 'Bài 7_SapXep_BienDoiDuLieu.pdf'
INTRO = ('NeuTech Coffee tổng hợp dữ liệu từ nhiều cửa hàng, bảng khách hàng và chiến dịch marketing. '
         'Hãy dùng MultiIndex, merge/concat và stack/unstack để sắp xếp, ghép nối và tái cấu trúc bảng dữ liệu.')

# Each lesson dict contains:
# title, pages, theory (list of 3+ paragraphs), syntax_table (headers, rows),
# flow (title, desc), business (text), ex1, ex2, practice (starter with ___),
# solution, q, opts, ans, why, note.
LESSONS = [
{
 'title': 'Chỉ số phân cấp (MultiIndex) là gì?',
 'pages': '1–4',
 'theory': [
  'Trong Pandas, chỉ số phân cấp (MultiIndex) cho phép một trục (thường là trục hàng) có từ 2 cấp nhãn trở lên, thay vì chỉ một cột chỉ số phẳng duy nhất.',
  'Khi dữ liệu có cấu trúc lồng nhau tự nhiên — chẳng hạn Quốc gia → Thành phố, Kênh → Chiến dịch, hoặc Khu vực → Cửa hàng — MultiIndex giúp biểu diễn mối quan hệ cha–con trực tiếp trên chỉ số của DataFrame hoặc Series.',
  'Bốn thao tác nền tảng làm việc với MultiIndex gồm: set_index() để tạo chỉ số phân cấp, sort_index() để sắp xếp theo cấp, groupby(level=...) để tổng hợp theo cấp, và reset_index() để đưa chỉ số về lại thành cột thường.'
 ],
 'syntax_table': (
  ['Thao tác', 'Cú pháp mẫu', 'Công dụng chính'],
  [
   ['Tạo MultiIndex', "df.set_index(['Country', 'City'])", 'Chuyển các cột phân cấp thành chỉ số nhiều tầng'],
   ['Sắp xếp theo cấp', 'df_multi.sort_index()', 'Sắp xếp tăng dần từ cấp ngoài vào cấp trong'],
   ['Tổng hợp theo cấp', "df_multi.groupby(level='Country').sum()", 'Tính thống kê theo một cấp chỉ số cụ thể'],
   ['Làm phẳng chỉ số', 'df_multi.reset_index()', 'Đưa các cấp chỉ số trở lại thành cột bình thường'],
  ]
 ),
 'flow': ('Cấu trúc phân cấp: Cột phẳng → MultiIndex → Truy xuất & Tổng hợp',
          'Chuyển cột cha–con thành MultiIndex bằng set_index(), dùng loc/xs để lọc nhanh theo nhóm, rồi reset_index() khi cần xuất bảng.'),
 'business': 'NeuTech Coffee quản lý doanh thu theo Khu vực (Bắc, Trung, Nam) và Mã cửa hàng (HN01, SG01...). Dùng MultiIndex giúp xem ngay tổng doanh thu từng khu vực mà vẫn giữ chi tiết từng cửa hàng.',
 'ex1': "import pandas as pd\ndf = pd.DataFrame({'Country':['UK','UK','USA','Vietnam'],'City':['London','Manchester','Los Angeles','Hanoi'],'Sales':[1300,1100,1800,1000]})\ndf_multi = df.set_index(['Country','City'])\nprint('Tên các cấp:', df_multi.index.names)\nprint('Số cấp chỉ số:', df_multi.index.nlevels)",
 'ex2': "import pandas as pd\ndf = pd.DataFrame({'Khu':['Bắc','Bắc','Nam'],'CuaHang':['HN01','HN02','SG01'],'DoanhThu':[45,38,62]})\nm = df.set_index(['Khu','CuaHang'])\nprint('Cửa hàng miền Bắc:', m.loc['Bắc']['DoanhThu'].to_dict())",
 'practice': "import pandas as pd\ndf = pd.DataFrame({'Khu':['Bắc','Nam','Bắc'],'CuaHang':['HN01','SG01','HN02'],'DoanhThu':[45,62,38]})\n# Điền danh sách 2 cột ['Khu', 'CuaHang'] vào set_index\nm = df.set_index(___)\nprint(list(m.index.names))",
 'solution': "import pandas as pd\ndf = pd.DataFrame({'Khu':['Bắc','Nam','Bắc'],'CuaHang':['HN01','SG01','HN02'],'DoanhThu':[45,62,38]})\nm = df.set_index(['Khu','CuaHang'])\nprint(list(m.index.names))",
 'q': 'Khi nào nên dùng MultiIndex trong Pandas?',
 'opts': ['Khi dữ liệu có cấu trúc phân cấp nhiều chiều', 'Chỉ khi bảng có đúng 1 cột', 'Khi muốn xóa toàn bộ chỉ số'],
 'ans': 0,
 'why': 'MultiIndex phù hợp cho dữ liệu phân cấp như Quốc gia → Thành phố hoặc Kênh → Chiến dịch.',
 'note': 'Không nên tạo MultiIndex quá nhiều cấp (3–4 cấp trở lên) nếu chỉ cần lọc đơn giản bằng cột thông thường.'
},
{
 'title': 'Tạo và sắp xếp MultiIndex',
 'pages': '5',
 'theory': [
  'Gọi df.set_index([\'Country\', \'City\']) để chuyển hai cột thành hai cấp chỉ số. Thứ tự trong danh sách rất quan trọng: cột đứng trước là cấp ngoài (level 0), cột đứng sau là cấp trong (level 1).',
  'Sau khi tạo MultiIndex, các dòng vẫn giữ nguyên thứ tự gốc. Gọi sort_index() sẽ sắp xếp dữ liệu theo thứ tự tăng dần (alphabet hoặc số) từ cấp 0 trước rồi đến cấp 1.',
  'Sắp xếp MultiIndex không chỉ giúp bảng trình bày gọn gàng theo nhóm mà còn là điều kiện bắt buộc nếu bạn muốn cắt lát (slice) theo khoảng nhãn bằng loc (ví dụ loc[\'UK\':\'USA\']).'
 ],
 'syntax_table': (
  ['Tham số / Lệnh', 'Ý nghĩa', 'Ví dụ'],
  [
   ['set_index([c1, c2])', 'Đặt c1 làm level 0, c2 làm level 1', "df.set_index(['Country', 'City'])"],
   ['sort_index()', 'Sắp xếp tăng dần tất cả các cấp', 'df_multi.sort_index()'],
   ['sort_index(level=...)', 'Chỉ sắp xếp theo một cấp chỉ định', "df_multi.sort_index(level='City')"],
   ['sort_index(ascending=False)', 'Sắp xếp giảm dần theo chỉ số', 'df_multi.sort_index(ascending=False)'],
  ]
 ),
 'flow': ('Bảng lộn xộn → set_index([cấp 0, cấp 1]) → sort_index()',
          'Nhờ sort_index(), các thành phố cùng quốc gia được gom liền kề nhau theo thứ tự alphabet.'),
 'business': 'Khi gộp dữ liệu bán hàng từ nhiều chi nhánh NeuTech Coffee, thứ tự dòng thường bị xáo trộn. Đặt MultiIndex (Kênh, Chiến dịch) rồi sort_index() giúp kiểm tra nhanh từng nhóm chiến dịch.',
 'ex1': "import pandas as pd\ndf = pd.DataFrame({'Country':['Vietnam','UK','USA','UK'],'City':['Hanoi','Manchester','Los Angeles','London'],'Sales':[1000,1100,1800,1300]})\ndf_sorted = df.set_index(['Country','City']).sort_index()\nprint(df_sorted.index.tolist())",
 'ex2': "import pandas as pd\ndf = pd.DataFrame({'Kenh':['Google','Email','Facebook'],'ChienDich':['Tet','He','Tet'],'ChiPhi':[1100,300,800]})\ndf_sorted = df.set_index(['Kenh','ChienDich']).sort_index()\nprint(df_sorted['ChiPhi'].to_dict())",
 'practice': "import pandas as pd\ndf = pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})\n# Tạo MultiIndex ['Country','City'] rồi gọi sort_index()\ndf_sorted = df.set_index(['Country','City']).___()\nprint(df_sorted.index.tolist())",
 'solution': "import pandas as pd\ndf = pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})\ndf_sorted = df.set_index(['Country','City']).sort_index()\nprint(df_sorted.index.tolist())",
 'q': 'Hàm sort_index() trên MultiIndex mặc định làm gì?',
 'opts': ['Sắp xếp theo thứ tự tăng dần ở từng cấp chỉ số', 'Xóa cấp chỉ số thứ hai', 'Chuyển chỉ số thành cột'],
 'ans': 0,
 'why': 'sort_index() sắp xếp từ cấp ngoài vào cấp trong theo thứ tự tăng dần.',
 'note': 'Nếu MultiIndex chưa sắp xếp, thao tác cắt lát theo khoảng nhãn bằng loc có thể phát sinh lỗi UnsortedIndexError.'
},
{
 'title': 'Thống kê tóm tắt theo cấp & reset_index',
 'pages': '6',
 'theory': [
  'Với DataFrame có MultiIndex, lệnh df.groupby(level=\'Channel\').sum() cho phép cộng dồn trực tiếp theo một cấp chỉ số mà không cần đưa cấp đó trở lại thành cột.',
  'Bạn có thể truyền tên cấp (level=\'Channel\') hoặc số thứ tự cấp (level=0). Để trích xuất nhanh một nhãn ở cấp bên trong mà không cần chỉ định cấp ngoài, dùng phương thức df.xs(key, level=...).',
  'Trước khi nối bảng (merge) hoặc xuất dữ liệu ra CSV/Excel cho báo cáo phẳng, hãy gọi reset_index() để biến toàn bộ các cấp MultiIndex trở lại thành các cột bình thường.'
 ],
 'syntax_table': (
  ['Lệnh', 'Tác dụng', 'Khi nào dùng'],
  [
   ["df.groupby(level='Channel').sum()", 'Tính tổng các cột số theo cấp Channel', 'Tổng hợp doanh thu/chi phí theo nhóm cấp cao'],
   ["df.xs('London', level='City')", 'Lấy dữ liệu có City = London ở bất kỳ Country nào', 'Truy xuất nhanh theo cấp bên trong'],
   ['df.reset_index()', 'Chuyển mọi cấp index về cột thường', 'Trước khi pd.merge() hoặc xuất file báo cáo'],
  ]
 ),
 'flow': ('MultiIndex (Channel, Campaign) → groupby(level="Channel").sum() → reset_index()',
          'Tính tổng nhanh theo từng kênh, sau đó làm phẳng bảng để dễ ghép nối hoặc lưu trữ.'),
 'business': 'Bộ phận Marketing của NeuTech Coffee theo dõi chi phí và lượt hiển thị ở cấp Chiến dịch. Nhờ groupby(level="Channel").sum(), quản lý thấy ngay tổng chi phí của Email (300), Facebook (800) và Google (1100).',
 'ex1': "import pandas as pd\nidx = pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Facebook','C3'),('Google','C4')], names=['Channel','Campaign'])\ndf = pd.DataFrame({'Spend':[100,200,800,1100],'Impressions':[3000,5000,18000,27000]}, index=idx)\nsummary = df.groupby(level='Channel').sum()\nprint(summary['Spend'].to_dict())",
 'ex2': "import pandas as pd\nidx = pd.MultiIndex.from_tuples([('Email','C1'),('Facebook','C2'),('Google','C3')], names=['Channel','Campaign'])\ndf = pd.DataFrame({'Spend':[300,800,1100]}, index=idx)\nprint(df.reset_index().columns.tolist())",
 'practice': "import pandas as pd\nidx = pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')], names=['Channel','Campaign'])\ndf = pd.DataFrame({'Spend':[120,180,900]}, index=idx)\n# Điền tên cấp 'Channel' vào tham số level\nsum_df = df.groupby(level=___)['Spend'].sum()\nprint(sum_df.to_dict())",
 'solution': "import pandas as pd\nidx = pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')], names=['Channel','Campaign'])\ndf = pd.DataFrame({'Spend':[120,180,900]}, index=idx)\nsum_df = df.groupby(level='Channel')['Spend'].sum()\nprint(sum_df.to_dict())",
 'q': 'Lệnh nào chuyển các cấp MultiIndex về lại thành cột thường?',
 'opts': ['reset_index()', 'sort_index()', 'set_index()'],
 'ans': 0,
 'why': 'reset_index() đưa các cấp chỉ số trở lại thành cột dữ liệu.',
 'note': 'Nhớ reset_index() trước khi xuất bảng tổng hợp sang hệ thống khác hoặc merge theo cột.'
},
{
 'title': 'Kết hợp bảng với pd.merge() — 4 kiểu nối',
 'pages': '7–8',
 'theory': [
  'pd.merge() kết hợp hai DataFrame theo một hoặc nhiều cột khóa chung, hoạt động tương tự phép JOIN trong SQL. Tham số how quyết định các dòng nào được giữ lại trong bảng kết quả.',
  'Có 4 kiểu nối: inner (mặc định — chỉ giữ key xuất hiện ở cả hai bảng), left (giữ toàn bộ bảng trái, điền NaN nếu bảng phải không khớp), right (giữ toàn bộ bảng phải) và outer (giữ tất cả dòng của cả hai bảng).',
  'Nếu cột khóa ở hai bảng có tên khác nhau, truyền left_on=\'ten_cot_trai\' và right_on=\'ten_cot_phai\'. Trong phân tích thực tế, ưu tiên left join từ bảng giao dịch chính để không làm mất dữ liệu.'
 ],
 'syntax_table': (
  ['Kiểu nối (how)', 'Dòng được giữ lại', 'Giá trị khi không khớp'],
  [
   ["how='inner' (mặc định)", 'Chỉ key có mặt ở CẢ hai bảng', 'Bị loại bỏ'],
   ["how='left'", 'Toàn bộ dòng của bảng TRÁI', 'Cột bảng phải điền NaN'],
   ["how='right'", 'Toàn bộ dòng của bảng PHẢI', 'Cột bảng trái điền NaN'],
   ["how='outer'", 'Tất cả dòng của CẢ HAI bảng', 'Ô thiếu ở mỗi bên điền NaN'],
  ]
 ),
 'flow': ('Bảng trái (left) + Bảng phải (right) → pd.merge(..., on=khóa, how=kiểu)',
          'Chọn how="left" khi muốn bảo toàn 100% số dòng của bảng giao dịch chính.'),
 'business': 'Tại NeuTech Coffee, bảng Đơn hàng là bảng chính. Khi ghép thêm bảng Mã giảm giá bằng left join, các đơn hàng không dùng mã vẫn được giữ nguyên với mức giảm là NaN.',
 'ex1': "import pandas as pd\nleft = pd.DataFrame({'key':['K1','K2','K3'],'gia':[30,45,50]})\nright = pd.DataFrame({'key':['K2','K3','K4'],'giam':[5,10,15]})\nprint('inner:', pd.merge(left, right, on='key', how='inner')['key'].tolist())\nprint('left:', pd.merge(left, right, on='key', how='left')['key'].tolist())",
 'ex2': "import pandas as pd\nkhach = pd.DataFrame({'id':[1,2],'ten':['An','Bình']})\ndon = pd.DataFrame({'cust_id':[2,3],'tien':[50,70]})\nm = pd.merge(don, khach, left_on='cust_id', right_on='id', how='left')\nprint(m[['cust_id','ten']].to_dict(orient='records'))",
 'practice': "import pandas as pd\nleft = pd.DataFrame({'key':['A','B','C'],'val':[1,2,3]})\nright = pd.DataFrame({'key':['B','D'],'tag':['x','y']})\n# Điền kiểu nối 'outer' để giữ tất cả key từ cả hai bảng\nm = pd.merge(left, right, on='key', how=___)\nprint(len(m))",
 'solution': "import pandas as pd\nleft = pd.DataFrame({'key':['A','B','C'],'val':[1,2,3]})\nright = pd.DataFrame({'key':['B','D'],'tag':['x','y']})\nm = pd.merge(left, right, on='key', how='outer')\nprint(len(m))",
 'q': 'Kiểu nối nào giữ toàn bộ dòng của bảng trái và điền NaN nếu bảng phải không khớp?',
 'opts': ['left', 'inner', 'right'],
 'ans': 0,
 'why': 'left join giữ nguyên mọi dòng của bảng trái.',
 'note': 'Kiểm tra xem khóa ở bảng phải có bị trùng lặp không trước khi merge; nếu trùng, số dòng bảng trái có thể bị nhân bản gây sai tổng doanh thu.'
},
{
 'title': 'Nối 3 bảng: Khách hàng, Giao dịch, Chiến dịch',
 'pages': '9',
 'theory': [
  'Trong hệ thống dữ liệu kinh doanh, thông tin thường được chuẩn hóa thành nhiều bảng riêng: Giao dịch (transactions), Khách hàng (customers) và Chiến dịch (campaigns).',
  'Để phân tích doanh thu theo kênh chiến dịch, ta nối theo 2 bước: Bước 1 ghép transactions với customers qua customer_id (how=\'left\'); Bước 2 ghép kết quả với campaigns qua campaign_id (how=\'left\').',
  'Việc dùng how=\'left\' ở cả hai bước đảm bảo toàn bộ 6 giao dịch ban đầu đều được giữ lại — kể cả các giao dịch tự nhiên không gắn campaign_id — giúp tổng doanh thu không bị thất thoát.'
 ],
 'syntax_table': (
  ['Bước', 'Lệnh thực hiện', 'Mục đích'],
  [
   ['Bước 1', "df1 = pd.merge(transactions, customers, on='customer_id', how='left')", 'Gắn thông tin khách hàng vào từng giao dịch'],
   ['Bước 2', "df2 = pd.merge(df1, campaigns, on='campaign_id', how='left')", 'Gắn kênh chiến dịch, giữ cả giao dịch không có campaign'],
   ['Bước 3', "df2.groupby('channel')['amount'].sum()", 'Tính tổng doanh thu theo từng kênh chiến dịch'],
  ]
 ),
 'flow': ('transactions ──(customer_id)──▶ customers ──(campaign_id)──▶ campaigns',
          'Luôn xuất phát từ bảng sự kiện/giao dịch làm bảng trái và dùng left join để bảo toàn doanh thu.'),
 'business': 'Nếu dùng inner join khi nối với bảng Chiến dịch, các đơn khách tự đến quán NeuTech Coffee (campaign_id = NaN) sẽ bị loại bỏ, làm báo cáo tổng doanh thu bị thiếu hụt nghiêm trọng.',
 'ex1': "import pandas as pd\ntransactions = pd.DataFrame({'tx_id':[1,2,3,4,5,6],'customer_id':[101,102,101,103,102,104],'campaign_id':['C1',None,'C2','C1',None,'C2'],'amount':[50,40,60,70,30,80]})\ncustomers = pd.DataFrame({'customer_id':[101,102,103,104],'tier':['Gold','Silver','Gold','New']})\ncampaigns = pd.DataFrame({'campaign_id':['C1','C2'],'channel':['Email','Facebook']})\ndf1 = pd.merge(transactions, customers, on='customer_id', how='left')\ndf2 = pd.merge(df1, campaigns, on='campaign_id', how='left')\nprint('Số giao dịch:', len(df2), '| Tổng doanh thu:', int(df2['amount'].sum()))",
 'ex2': "import pandas as pd\ndf2 = pd.DataFrame({'channel':['Email',None,'Facebook','Email',None,'Facebook'],'amount':[50,40,60,70,30,80]})\nprint('Theo kênh (bỏ NaN):', df2.groupby('channel')['amount'].sum().to_dict())\nprint('Tổng toàn bộ bảng:', int(df2['amount'].sum()))",
 'practice': "import pandas as pd\ntx = pd.DataFrame({'id':[1,2,3],'cid':['C1',None,'C2'],'amt':[50,40,60]})\ncmp = pd.DataFrame({'cid':['C1','C2'],'ch':['Email','FB']})\n# Điền kiểu nối 'left' để giữ đủ 3 giao dịch\nres = pd.merge(tx, cmp, on='cid', how=___)\nprint(len(res), int(res['amt'].sum()))",
 'solution': "import pandas as pd\ntx = pd.DataFrame({'id':[1,2,3],'cid':['C1',None,'C2'],'amt':[50,40,60]})\ncmp = pd.DataFrame({'cid':['C1','C2'],'ch':['Email','FB']})\nres = pd.merge(tx, cmp, on='cid', how='left')\nprint(len(res), int(res['amt'].sum()))",
 'q': 'Vì sao ví dụ nối 3 bảng ưu tiên how="left" khi ghép chiến dịch vào giao dịch?',
 'opts': ['Để không mất các giao dịch không thuộc chiến dịch nào', 'Để tự động xóa giao dịch có NaN', 'Để sắp xếp bảng theo alphabet'],
 'ans': 0,
 'why': 'inner join sẽ làm rơi giao dịch có campaign_id là NaN và làm hụt doanh thu.',
 'note': 'Lưu ý groupby("channel") mặc định bỏ qua nhóm NaN; dùng dropna=False nếu muốn hiển thị riêng phần doanh thu không gắn chiến dịch.'
},
{
 'title': 'Nối dữ liệu theo trục với pd.concat()',
 'pages': '10',
 'theory': [
  'Khác với pd.merge() nối theo giá trị cột khóa, pd.concat() xếp chồng các bảng theo trục: axis=0 nối dọc theo hàng (dùng cho nhiều bảng cùng cấu trúc cột), còn axis=1 nối ngang theo cột (dựa trên chỉ số dòng).',
  'Khi nối dọc nhiều nguồn dữ liệu, tham số keys=[...] kết hợp với names=[...] tự động tạo thêm một cấp MultiIndex ở ngoài cùng giúp phân biệt rõ từng dòng đến từ bảng nào.',
  'Tham số join=\'outer\' (mặc định) giữ lại tất cả các cột có ở ít nhất một bảng và điền NaN vào cột thiếu; ngược lại, join=\'inner\' chỉ giữ lại các cột chung có mặt ở mọi bảng.'
 ],
 'syntax_table': (
  ['Tham số pd.concat()', 'Giá trị thường dùng', 'Tác dụng'],
  [
   ['objs', '[df1, df2, df3]', 'Danh sách các DataFrame/Series cần ghép'],
   ['axis', '0 (dọc) hoặc 1 (ngang)', '0: ghép thêm hàng; 1: ghép thêm cột'],
   ['join', "'outer' (mặc định) / 'inner'", 'outer giữ mọi cột; inner chỉ giữ cột chung'],
   ['keys & names', "keys=['N1','N2'], names=['Nguon']", 'Tạo MultiIndex đánh dấu nguồn gốc dữ liệu'],
  ]
 ),
 'flow': ('[df_dn, df_hd, df_bs] ──(axis=0, keys=...)──▶ 1 DataFrame có MultiIndex nguồn',
          'concat ghép bảng cùng cấu trúc theo trục; merge nối bảng khác cấu trúc theo cột khóa chung.'),
 'business': 'NeuTech Coffee có 3 tệp khách hàng từ các nguồn khác nhau (Doanh nghiệp, Hợp đồng, Bổ sung). Dùng pd.concat(..., axis=0, keys=[...]) giúp gộp thành một danh sách chung mà vẫn truy vết được nguồn.',
 'ex1': "import pandas as pd\ndf_dn = pd.DataFrame({'Khach':['A','B'],'GiaTri':[100,200]})\ndf_hd = pd.DataFrame({'Khach':['C'],'GiaTri':[150]})\ndf_bs = pd.DataFrame({'Khach':['D'],'GiaTri':[90],'GhiChu':['Moi']})\nout = pd.concat([df_dn, df_hd, df_bs], axis=0, join='outer', keys=['Doanh nghiep','Hop dong','Bo sung'], names=['Nguon du lieu'])\nprint('Nguồn:', out.index.get_level_values('Nguon du lieu').tolist())\nprint('Cột:', out.columns.tolist())",
 'ex2': "import pandas as pd\na = pd.DataFrame({'DoanhThu':[100,120]}, index=['T1','T2'])\nb = pd.DataFrame({'ChiPhi':[40,50]}, index=['T1','T2'])\nprint(pd.concat([a, b], axis=1).to_dict())",
 'practice': "import pandas as pd\na = pd.DataFrame({'Ten':['An']})\nb = pd.DataFrame({'Ten':['Bình']})\n# Điền axis=0 để nối dọc 2 bảng\nc = pd.concat([a, b], axis=___, keys=['N1','N2'], names=['Nguon'])\nprint(c.index.get_level_values('Nguon').tolist())",
 'solution': "import pandas as pd\na = pd.DataFrame({'Ten':['An']})\nb = pd.DataFrame({'Ten':['Bình']})\nc = pd.concat([a, b], axis=0, keys=['N1','N2'], names=['Nguon'])\nprint(c.index.get_level_values('Nguon').tolist())",
 'q': 'Sự khác biệt chính giữa pd.concat() và pd.merge() là gì?',
 'opts': ['concat ghép theo trục hàng/cột; merge nối theo cột khóa chung', 'concat chỉ dùng cho 2 bảng; merge dùng cho 1 bảng', 'merge không hỗ trợ left join'],
 'ans': 0,
 'why': 'concat xếp chồng các bảng cùng cấu trúc, còn merge đối chiếu khóa giữa các bảng.',
 'note': 'Khi nối dọc nhiều bảng bằng concat(axis=0) mà không dùng keys, nên truyền ignore_index=True để đánh lại số thứ tự 0, 1, 2... tránh trùng index.'
},
{
 'title': 'Xoay trục dữ liệu với stack() và unstack()',
 'pages': '11–12',
 'theory': [
  'stack() xoay các cột thành hàng — chuyển bảng từ dạng Rộng (Wide) sang dạng Dài (Long). Kết quả trả về là một Series có chỉ số phân cấp MultiIndex (với chỉ số dòng cũ ở cấp 0 và tên cột cũ ở cấp 1).',
  'Sau khi gọi stack(), ta nên đặt tên rõ ràng cho các cấp chỉ số bằng index.set_names([\'Linh_vuc\', \'Nam\']) và đặt tên cho Series giá trị bằng df_long.name = \'So_vu_xu_phat\'.',
  'unstack() thực hiện phép xoay ngược lại: đưa cấp chỉ số trong cùng lên thành các cột, khôi phục dữ liệu từ dạng Dài trở về dạng Rộng ban đầu.'
 ],
 'syntax_table': (
  ['Lệnh', 'Chiều biến đổi', 'Kết quả'],
  [
   ['df.stack()', 'Rộng (cột) → Dài (hàng)', 'Series có MultiIndex (index cũ, tên cột cũ)'],
   ["s.index.set_names(['Linh_vuc','Nam'])", 'Đặt tên cho 2 cấp chỉ số', 'Giúp gọi groupby(level="Nam") dễ dàng'],
   ["s.name = 'So_vu_xu_phat'", 'Đặt tên cho cột giá trị của Series', 'Hữu ích khi reset_index() thành DataFrame'],
   ['s.unstack()', 'Dài (hàng) → Rộng (cột)', 'DataFrame dạng bảng chéo ban đầu'],
  ]
 ),
 'flow': ('Dạng Rộng (nhiều cột năm) ──stack()──▶ Dạng Dài (MultiIndex) ──unstack()──▶ Dạng Rộng',
          'Trước khi stack(), nhớ đặt cột định danh làm index bằng set_index() để giữ nguyên khóa dòng.'),
 'business': 'Bảng doanh thu NeuTech Coffee theo từng quý (Q1, Q2, Q3, Q4 nằm ngang) rất dễ đọc, nhưng để vẽ biểu đồ xu hướng theo thời gian ta cần stack() thành 1 cột Quy và 1 cột DoanhThu.',
 'ex1': "import pandas as pd\ndf = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[120,80],'2022':[140,95]}).set_index('Linh_vuc')\ndf_long = df.stack()\ndf_long.index = df_long.index.set_names(['Linh_vuc','Nam'])\ndf_long.name = 'So_vu_xu_phat'\nprint('2 dòng đầu:', df_long.head(2).to_dict())\nprint('Tên Series:', df_long.name)",
 'ex2': "import pandas as pd\ndf = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[120,80],'2022':[140,95]}).set_index('Linh_vuc')\ndf_wide = df.stack().unstack()\nprint('Khớp bảng gốc:', df_wide.equals(df))",
 'practice': "import pandas as pd\ndf = pd.DataFrame({'Mon':['Trà','Cà phê'],'T1':[10,20],'T2':[15,25]}).set_index('Mon')\n# Gọi phương thức stack() để xoay các cột T1, T2 thành hàng\nlong_s = df.___()\nprint(len(long_s))",
 'solution': "import pandas as pd\ndf = pd.DataFrame({'Mon':['Trà','Cà phê'],'T1':[10,20],'T2':[15,25]}).set_index('Mon')\nlong_s = df.stack()\nprint(len(long_s))",
 'q': 'stack() chuyển dữ liệu theo hướng nào?',
 'opts': ['Từ dạng rộng (Wide) sang dạng dài (Long)', 'Từ dạng dài sang dạng rộng', 'Xóa toàn bộ cột số'],
 'ans': 0,
 'why': 'stack() nén các cột vào chỉ số hàng, tạo cấu trúc dài.',
 'note': 'Nếu quên set_index() cột định danh trước khi stack(), cả cột định danh cũng bị xoay vào cùng giá trị số!'
},
{
 'title': 'Dạng Rộng (Wide) và Dạng Dài (Long) — Khi nào dùng?',
 'pages': '13',
 'theory': [
  'Dạng Rộng (Wide Format) trình bày mỗi đối tượng trên một hàng và các mốc thời gian/biến số nằm trên nhiều cột. Ưu điểm là dễ đọc bằng mắt thường, phù hợp làm báo cáo, bảng Excel, pivot table; thường tạo bằng unstack() hoặc pivot_table().',
  'Dạng Dài (Long / Tidy Format) tuân thủ nguyên tắc: mỗi hàng là một quan sát duy nhất, mỗi cột là một thuộc tính. Đây là định dạng chuẩn mà groupby(), seaborn và plotly yêu cầu; thường tạo bằng stack() hoặc melt().',
  'Nguyên tắc thực hành trong Khoa học Dữ liệu: luôn lưu trữ và xử lý dữ liệu ở dạng Dài (tidy), chỉ xoay sang dạng Rộng ở bước cuối cùng khi cần xuất báo cáo hoặc so sánh ngang theo thời gian.'
 ],
 'syntax_table': (
  ['Tiêu chí', 'Dạng Rộng (Wide)', 'Dạng Dài (Long / Tidy)'],
  [
   ['Cấu trúc', 'Nhiều cột cùng loại (2021, 2022, 2023)', '1 cột phân loại (Nam) + 1 cột giá trị'],
   ['Hàm tạo trong Pandas', 'unstack(), pivot_table()', 'stack(), melt()'],
   ['Phù hợp cho', 'Báo cáo, Excel, đọc bằng mắt', 'groupby(), seaborn, plotly, lưu trữ lâu dài'],
  ]
 ),
 'flow': ('Lưu trữ & Phân tích (Dạng Dài / Tidy) ──unstack()──▶ Trình bày Báo cáo (Dạng Rộng)',
          'Giữ dữ liệu ở dạng Tidy giúp pipeline phân tích ổn định khi có thêm năm hoặc danh mục mới.'),
 'business': 'Nếu NeuTech Coffee lưu bảng doanh thu theo từng cột tháng (T1..T12), sang năm mới phải sửa cấu trúc bảng. Lưu dạng Dài (CuaHang, Thang, DoanhThu) giúp thêm tháng mới mà không đổi schema.',
 'ex1': "import pandas as pd\nwide = pd.DataFrame({'CuaHang':['HN01','SG01'],'2022':[500,650],'2023':[540,720]}).set_index('CuaHang')\ntidy = wide.stack().rename_axis(['CuaHang','Nam']).reset_index(name='DoanhThu')\nprint(tidy.to_dict(orient='records'))",
 'ex2': "import pandas as pd\ntidy = pd.DataFrame({'CuaHang':['HN01','HN01','SG01','SG01'],'Nam':['2022','2023','2022','2023'],'DoanhThu':[500,540,650,720]})\nprint('TB theo năm:', tidy.groupby('Nam')['DoanhThu'].mean().to_dict())\nprint('Dạng rộng:', tidy.set_index(['CuaHang','Nam'])['DoanhThu'].unstack().to_dict())",
 'practice': "import pandas as pd\ntidy = pd.DataFrame({'Khu':['Bắc','Bắc','Nam','Nam'],'Nam':['2022','2023','2022','2023'],'SoDon':[10,14,12,18]})\n# Xoay từ dạng dài về dạng rộng bằng unstack()\nwide = tidy.set_index(['Khu','Nam'])['SoDon'].___()\nprint(wide.columns.tolist())",
 'solution': "import pandas as pd\ntidy = pd.DataFrame({'Khu':['Bắc','Bắc','Nam','Nam'],'Nam':['2022','2023','2022','2023'],'SoDon':[10,14,12,18]})\nwide = tidy.set_index(['Khu','Nam'])['SoDon'].unstack()\nprint(wide.columns.tolist())",
 'q': 'Theo nguyên tắc thực hành, dữ liệu nên được lưu trữ lâu dài ở dạng nào?',
 'opts': ['Dạng Dài (Long / Tidy)', 'Dạng Rộng (Wide)', 'Dạng ảnh PNG'],
 'ans': 0,
 'why': 'Dạng Dài giúp groupby, lọc và vẽ biểu đồ nhất quán; chỉ xoay sang Rộng khi trình bày báo cáo.',
 'note': 'Khi unstack() nếu bảng có nhiều kiểu dữ liệu hỗn hợp (chữ và số), cột kết quả có thể bị ép về kiểu object.'
},
{
 'title': 'Thực hành tổng hợp: Báo cáo vi phạm hành chính',
 'pages': '14',
 'theory': [
  'Bài thực hành trang 14 sử dụng dữ liệu Báo cáo vi phạm hành chính gồm 3 lĩnh vực (Thương mại, Tài chính, Lao động) qua 3 năm 2021–2023.',
  'Quy trình 4 bước cơ bản gồm: (1) gọi set_index(\'Linh_vuc\'), (2) gọi stack() chuyển sang dạng dài, đặt tên cấp [\'Linh_vuc\', \'Nam\'] và tên Series là So_vu_xu_phat, (3) gọi groupby(level=\'Nam\').mean() tính trung bình số vụ mỗi năm, (4) gọi unstack() đưa về dạng rộng.',
  'Cuối cùng, dùng phương thức df_wide.equals(df) để kiểm chứng quá trình xoay từ Rộng → Dài → Rộng bảo toàn nguyên vẹn giá trị và cấu trúc bảng ban đầu.'
 ],
 'syntax_table': (
  ['Bước', 'Yêu cầu bài tập (PDF tr. 14)', 'Lệnh Pandas tương ứng'],
  [
   ['1', 'Đặt Linh_vuc làm chỉ số', "df = df.set_index('Linh_vuc')"],
   ['2', 'Xoay sang dạng dài & đặt tên', "df_long = df.stack(); df_long.name = 'So_vu_xu_phat'"],
   ['3', 'Tính trung bình số vụ mỗi năm', "df_long.groupby(level='Nam').mean()"],
   ['4', 'Xoay về dạng rộng & đối chiếu', 'df_wide = df_long.unstack(); df_wide.equals(df)'],
  ]
 ),
 'flow': ('Bước 1: set_index → Bước 2: stack() → Bước 3: groupby(level="Nam").mean() → Bước 4: unstack()',
          'Kiểm tra đối soát bằng equals() sau bước 4 để chắc chắn không có sai lệch dữ liệu.'),
 'business': 'Quy trình 4 bước này áp dụng trực tiếp khi xử lý bảng báo cáo nhiều năm từ Tổng cục Thống kê hoặc Sở Công Thương trước khi đưa vào mô hình dự báo.',
 'ex1': "import pandas as pd\ndf = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính','Lao động'],'2021':[120,80,60],'2022':[140,95,75],'2023':[150,105,85]}).set_index('Linh_vuc')\ndf_long = df.stack()\ndf_long.index = df_long.index.set_names(['Linh_vuc','Nam'])\ndf_long.name = 'So_vu_xu_phat'\nprint('TB mỗi năm:', df_long.groupby(level='Nam').mean().round(2).to_dict())",
 'ex2': "import pandas as pd\ndf = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính','Lao động'],'2021':[120,80,60],'2022':[140,95,75],'2023':[150,105,85]}).set_index('Linh_vuc')\ndf_long = df.stack()\ndf_long.index = df_long.index.set_names(['Linh_vuc','Nam'])\ndf_wide = df_long.unstack()\nprint('Khớp dữ liệu gốc:', df_wide.equals(df))",
 'practice': "import pandas as pd\ndf = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[100,80],'2022':[120,100]}).set_index('Linh_vuc')\ndf_long = df.stack()\ndf_long.index = df_long.index.set_names(['Linh_vuc','Nam'])\n# Điền tên cấp 'Nam' vào groupby(level=...)\nprint(df_long.groupby(level=___).mean().to_dict())",
 'solution': "import pandas as pd\ndf = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[100,80],'2022':[120,100]}).set_index('Linh_vuc')\ndf_long = df.stack()\ndf_long.index = df_long.index.set_names(['Linh_vuc','Nam'])\nprint(df_long.groupby(level='Nam').mean().to_dict())",
 'q': 'Sau khi stack() bảng có chỉ số Linh_vuc và các cột năm, lệnh nào tính trung bình số vụ mỗi năm?',
 'opts': ['groupby(level="Nam").mean()', 'groupby(level="Linh_vuc").mean()', 'unstack().sum()'],
 'ans': 0,
 'why': 'Đặt tên cấp chỉ số là Nam rồi groupby theo level="Nam".',
 'note': 'Kiểm tra tên cấp chỉ số bằng df_long.index.names trước khi gọi groupby(level=...) để tránh lỗi KeyError.'
},
{
 'title': 'Nâng cao & Tổng kết quy trình biến đổi dữ liệu',
 'pages': '14–15',
 'theory': [
  'Phần nâng cao ở trang 14 yêu cầu tạo thêm 2 bảng (vi phạm Dân sự và vi phạm Hình sự) rồi dùng pd.concat() ghép cả 3 bảng với keys=[\'Hanh chinh\', \'Dan su\', \'Hinh su\'] để quản lý tập trung trên một DataFrame MultiIndex.',
  'Nhờ MultiIndex từ tham số keys, ta có thể tính tổng số vụ theo từng nhóm vi phạm bằng groupby(level=\'Nhom_vi_pham\').sum() hoặc đưa về bảng phẳng bằng reset_index() để xuất báo cáo.',
  'Tổng kết 3 trụ cột của Bài 7 (trang 15): (1) MultiIndex (set_index, sort_index, groupby theo level, reset_index); (2) Kết hợp bảng (pd.merge và pd.concat); (3) Xoay trục giữa dạng rộng và dạng dài (stack và unstack).'
 ],
 'syntax_table': (
  ['Trụ cột Bài 7', 'Hàm cốt lõi', 'Mục tiêu sử dụng'],
  [
   ['1. Chỉ số phân cấp', 'set_index, sort_index, groupby(level=...), reset_index', 'Tổ chức và tổng hợp dữ liệu đa tầng'],
   ['2. Kết hợp tập dữ liệu', 'pd.merge(..., how=...), pd.concat(..., axis=..., keys=...)', 'Ghép bảng theo khóa chung hoặc theo trục'],
   ['3. Tái cấu trúc bảng', 'stack(), unstack()', 'Xoay trục giữa dạng Rộng (Wide) và Dài (Long)'],
  ]
 ),
 'flow': ('3 bảng (Hành chính, Dân sự, Hình sự) ──concat(keys=...)──▶ MultiIndex ──groupby(level=...)──▶ Báo cáo tổng hợp',
          'Kết hợp cả 3 trụ cột của Bài 7 tạo thành quy trình chuẩn bị dữ liệu hoàn chỉnh trước khi trực quan hóa ở Bài 8.'),
 'business': 'Tại NeuTech Coffee, kết hợp concat (gộp nhiều cửa hàng) → merge (gắn thông tin khách/chiến dịch) → stack/unstack (chuẩn hóa dạng tidy) là quy trình chuẩn cho mọi báo cáo quản trị.',
 'ex1': "import pandas as pd\nhc = pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2022':[140,95],'2023':[150,105]}).set_index('Linh_vuc')\nds = pd.DataFrame({'Linh_vuc':['Hợp đồng','Đất đai'],'2022':[60,40],'2023':[70,45]}).set_index('Linh_vuc')\nhs = pd.DataFrame({'Linh_vuc':['Kinh tế'],'2022':[25],'2023':[30]}).set_index('Linh_vuc')\nall_vp = pd.concat([hc, ds, hs], keys=['Hanh chinh','Dan su','Hinh su'], names=['Nhom_vi_pham','Linh_vuc'])\nprint('Tổng năm 2023 theo nhóm:', all_vp.groupby(level='Nhom_vi_pham')['2023'].sum().to_dict())",
 'ex2': "import pandas as pd\nhc = pd.DataFrame({'2022':[140,95],'2023':[150,105]}, index=['Thương mại','Tài chính'])\nds = pd.DataFrame({'2022':[60,40],'2023':[70,45]}, index=['Hợp đồng','Đất đai'])\nall_vp = pd.concat([hc, ds], keys=['Hanh chinh','Dan su'], names=['Nhom_vi_pham','Linh_vuc'])\nprint('Kích thước sau reset_index:', all_vp.reset_index().shape)",
 'practice': "import pandas as pd\na = pd.DataFrame({'2023':[10]}, index=['X'])\nb = pd.DataFrame({'2023':[20]}, index=['Y'])\n# Điền tham số keys=['N1','N2'] vào pd.concat\nc = pd.concat([a, b], keys=___, names=['Nhom','Muc'])\nprint(c.groupby(level='Nhom')['2023'].sum().to_dict())",
 'solution': "import pandas as pd\na = pd.DataFrame({'2023':[10]}, index=['X'])\nb = pd.DataFrame({'2023':[20]}, index=['Y'])\nc = pd.concat([a, b], keys=['N1','N2'], names=['Nhom','Muc'])\nprint(c.groupby(level='Nhom')['2023'].sum().to_dict())",
 'q': 'Tham số keys trong pd.concat() tạo ra cấu trúc gì?',
 'opts': ['Một cấp MultiIndex phân biệt nguồn dữ liệu', 'Một file CSV mới', 'Một phép inner join'],
 'ans': 0,
 'why': 'keys gắn nhãn nguồn cho từng bảng con trong MultiIndex kết quả.',
 'note': 'Đặt tên cấp chỉ số rõ ràng bằng names=[...] để thuận tiện khi gọi groupby(level=...) hoặc reset_index() về sau.'
},
]

FINAL = [
 ('Phương thức nào tạo MultiIndex từ hai cột Country và City?',['set_index(["Country","City"])','reset_index(["Country","City"])','sort_values(["Country","City"])'],0),
 ('Hàm nào sắp xếp các cấp của MultiIndex theo thứ tự tăng dần?',['sort_index()','stack()','unstack()'],0),
 ('Trước khi merge hoặc xuất CSV từ bảng có MultiIndex, nên gọi gì để đưa chỉ số về cột?',['reset_index()','groupby(level=0)','dropna()'],0),
 ('Kiểu nối nào của pd.merge() giữ toàn bộ dòng của bảng trái?',['left','inner','right'],0),
 ('Khi tên cột khóa ở hai bảng khác nhau (id và cust_id), dùng tham số nào trong pd.merge()?',['left_on và right_on','axis=1','keys'],0),
 ('Để nối dọc nhiều bảng cùng cấu trúc và đánh dấu nguồn dữ liệu, dùng hàm và tham số nào?',['pd.concat(..., axis=0, keys=[...])','pd.merge(..., how="outer")','stack()'],0),
 ('Hàm nào xoay cột thành hàng, chuyển bảng từ dạng Rộng (Wide) sang dạng Dài (Long)?',['stack()','unstack()','reset_index()'],0),
 ('Định dạng nào yêu cầu mỗi hàng là một quan sát duy nhất, phù hợp cho groupby() và seaborn?',['Dạng Dài (Long / Tidy)','Dạng Rộng (Wide)','Bảng nhiều tiêu đề gộp ô'],0),
]

def esc(x): return html.escape(str(x),quote=True)
def run(code):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(code,{})
    return b.getvalue().rstrip('\n')
def dump(x): return json.dumps(x,ensure_ascii=False)

def playground(code,caption,num,practice=False,expected=None):
    css='py-playground practice' if practice else 'py-playground'
    exp_attr=f' data-expected="{esc(expected)}"' if practice and expected is not None else ''
    return (f'<div class="{css}" data-playground="{num}"{exp_attr}><div class="py-toolbar"><span class="py-caption">PANDAS · {esc(caption)}</span>'
            '<div class="py-actions"><button type="button" class="btn py-run">▶ Run</button><button type="button" class="btn py-edit">✎ Sửa code</button>'
            '<button type="button" class="btn py-reset">↺ Khôi phục</button><button type="button" class="btn py-copy">⧉ Copy</button></div></div>'
            f'<pre class="py-preview"><code class="py-highlight">{esc(code)}</code></pre>'
            f'<textarea class="py-editor" aria-label="{esc(caption)}" spellcheck="false" hidden>{esc(code)}</textarea>'
            '<div class="py-output"><div class="py-out-title">Kết quả chạy <span class="py-state">· chưa chạy</span></div>'
            '<pre class="py-result" aria-live="polite">Bấm Run để chạy Pandas trực tiếp.</pre></div></div>')

def html_table(headers, rows):
    th=''.join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    trs=''.join('<tr>'+''.join(f'<td>{esc(c)}</td>' for c in r)+'</tr>' for r in rows)
    return f'<div class="responsive-table"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def md_table(headers, rows):
    esc_cell=lambda s: str(s).replace('|','\\|')
    lines=['| '+' | '.join(esc_cell(h) for h in headers)+' |',
           '| '+' | '.join('---' for _ in headers)+' |']
    for r in rows:
        lines.append('| '+' | '.join(esc_cell(c) for c in r)+' |')
    return lines

AUTO_GRADE_JS = """
        if (r.ok && box.classList.contains('practice') && box.dataset.expected !== undefined) {
          const actual = (r.output || '').trimEnd();
          const expected = box.dataset.expected.trimEnd();
          if (actual === expected) {
            status.textContent = '· ✅ Đạt yêu cầu thực hành';
            res.textContent = actual + '\\n\\n✅ Chính xác! Kết quả khớp với đáp án chuẩn.';
          } else {
            out.classList.add('error');
            status.textContent = '· ⚠️ Chưa khớp đáp án';
            res.textContent = (actual || '(Chưa có output)') + '\\n\\n⚠️ Kết quả chưa khớp đáp án chuẩn. Hãy kiểm tra lại chỗ ___ hoặc mở Lời giải mẫu bên dưới.';
          }
        }"""

def build_lecture():
    src=(BASE/'bai-6-bai-giang-tuong-tac.html').read_text(encoding='utf-8')
    md=['# Bài 7 · Sắp xếp và biến đổi dữ liệu','',f'[Bài giảng tương tác](bai-7-bai-giang-tuong-tac.html) · [Slide PDF](<{PDF}>) · [Quiz](bai-7-quiz-tu-cham.md) · [Bài tập](bai-7-bai-tap-tu-lam.md)','',INTRO,'',
        '| Mục | PDF tr. | Mã Python |','|---|---|---|']
    md += [f'|{i+1:02d}. {x["title"]}|{x["pages"]}|2 ví dụ + 1 thực hành tự chấm|' for i,x in enumerate(LESSONS)]
    md.append('')
    sections=[]
    for i,x in enumerate(LESSONS):
        title,pages,theory=x['title'],x['pages'],x['theory']
        headers,rows=x['syntax_table']
        flow_title,flow_desc=x['flow']
        expected_practice=run(x['solution'])
        section=[f'<section class="lesson card" id="lesson{i}" data-lesson="{i}"><div class="stephead"><span class="tag">MỤC {i+1:02d}/10</span><span class="pill">PDF tr. {esc(pages)}</span></div>',
            f'<h2>{esc(title)}</h2><p class="lead">{esc(x["q"])}</p><div class="lesson-body">',
            f'<div class="concept-box"><p>{esc(theory[0])}</p></div>']
        section += [f'<p>{esc(p)}</p>' for p in theory[1:]]
        section.append(html_table(headers, rows))
        section.append(f'<div class="visual-flow"><b>{esc(flow_title)}</b><p>{esc(flow_desc)}</p></div>')
        section.append(f'<div class="business-box"><p>💼 <strong>NeuTech Coffee</strong> · {esc(x["business"])}</p></div>')

        md += [f'## MỤC {i+1:02d}/10 · {title} (PDF tr. {pages})','',x['q'],'',f'> 💡 {theory[0]}','']
        for p in theory[1:]: md += [p,'']
        md += md_table(headers, rows) + ['']
        md += [f'1. **{flow_title}:** {flow_desc}','']
        md += [f'> 💼 **NeuTech Coffee:** {x["business"]}','']

        for j,code in enumerate([x['ex1'],x['ex2']]):
            caption=f'Ví dụ {j+1:02d} (PDF tr. {pages})'
            out=run(code)
            section += [f'<h3>{esc(caption)}</h3>',playground(code,caption,i*3+j+1),
                f'<details class="hint"><summary>Đối chiếu kết quả {esc(caption)}</summary><pre>{esc(out)}</pre></details>']
            md += [f'### {caption}','','```python',code,'```','','**Kết quả in ra (Output):**','','```text',out,'```','']

        section += [f'<div class="pitfall-box"><b>Lưu ý khi áp dụng</b><p>{esc(x["note"])}</p></div>',
            f'<div class="theory-tip"><b>Thực hành {i+1:02d} (Tự chấm)</b> · Sửa mã (thay phần <code>___</code>), bấm <b>▶ Run</b> để tự động đối chiếu kết quả.</div>',
            playground(x['practice'],f'Thực hành {i+1:02d} (PDF tr. {pages})',i*3+3,True,expected_practice),
            f'<details class="hint"><summary>💡 Xem lời giải mẫu Thực hành {i+1:02d}</summary><pre><code>{esc(x["solution"])}</code></pre></details>','</div>']
        choices=''.join(f'<label class="choice"><input type="radio" name="gate{i}" value="{j}"><span><b>{chr(65+j)}.</b> {esc(opt)}</span></label>' for j,opt in enumerate(x['opts']))
        section += [f'<div class="checkpoint gate-box"><h3>Kiểm tra trước khi qua mục tiếp theo</h3><p>{esc(x["q"])}</p><div class="choices">{choices}</div><button type="button" class="btn teal" data-check="{i}">✓ Kiểm tra câu trả lời</button><p class="check-result" id="gateMsg{i}" aria-live="polite"></p></div>',
            f'<div class="lesson-footer"><span class="small muted">Hoàn thành câu kiểm tra để mở mục tiếp theo.</span><button type="button" class="btn primary" data-next="{i}" disabled>Tiếp tục →</button></div></section>']
        sections.append('\n'.join(section))
        md += [f'> ⚠️ {x["note"]}','','### Thực hành '+f'{i+1:02d}','','```python',x['practice'],'```','',f'> 💡 **Xem lời giải mẫu Thực hành {i+1:02d}:**','','```python',x['solution'],'```','','**Kết quả chuẩn (Output):**','','```text',expected_practice,'```','',f'### Kiểm tra mục {i+1:02d}','',x['q'],'']
        md += [f'- [ ] **{chr(65+j)}.** {opt}' for j,opt in enumerate(x['opts'])] + ['']

    finalhtml=''.join(f'<fieldset class="final-item"><legend>{i+1}. {esc(q)}</legend>'+''.join(f'<label class="choice"><input type="radio" name="final{i}" value="{j}"><span><b>{chr(65+j)}.</b> {esc(o)}</span></label>' for j,o in enumerate(opts))+'</fieldset>' for i,(q,opts,_) in enumerate(FINAL))
    src=re.sub(r'<section class="lesson card" id="lesson0".*?(?=<section id="finalLesson")','\n'.join(sections)+'\n',src,flags=re.S)
    src=re.sub(r'(<div id="finalQuestions">).*?(</div>\s*<button id="gradeFinal")',lambda m:m.group(1)+'\n'+finalhtml+'\n  '+m.group(2),src,flags=re.S)
    data=[dict(title=x['title'],answer=x['ans'],why=x['why']) for x in LESSONS]
    src=re.sub(r'const LESSONS = .*?\nconst PROFILE_KEY',
               'const LESSONS = '+dump(data)+';\nconst FINAL = '+dump(FINAL)+';\n\nconst PROFILE_KEY',src,flags=re.S)
    src=src.replace("status.textContent = '· đã chạy Pandas';","status.textContent = '· đã chạy Pandas';" + AUTO_GRADE_JS)
    src=src.replace('bai-6-','bai-7-').replace('ds6_','ds7_').replace('B6-','B7-').replace('bai_6_','bai_7_')
    src=src.replace('bai6','bai7')
    src=src.replace('BÀI 06','BÀI 07')
    for a,b in [('Bài 6','Bài 7'),('BÀI 6','BÀI 7'),('Buổi 6','Buổi 7'),('34 trang','15 trang'),('Làm sạch và chuẩn bị dữ liệu','Sắp xếp và biến đổi dữ liệu')]: src=src.replace(a,b)
    src=re.sub(r'<p>NeuTech Coffee gộp dữ liệu.*?</p>',f'<p>{esc(INTRO)}</p>',src,count=1)
    src=src.replace("await py.loadPackage(['pandas','scikit-learn']);","await py.loadPackage('pandas');")
    (OUT/'bai-7-bai-giang-tuong-tac.html').write_text(src,encoding='utf-8')
    md += ['## Kiểm tra tổng kết · 8 câu (đạt từ 7/8)','']
    for i,(q,opts,_) in enumerate(FINAL,1):
        md += [f'### Câu {i}. {q}','']+[f'- [ ] **{chr(65+j)}.** {o}' for j,o in enumerate(opts)]+['']
    md += ['## Chứng nhận','','Hoàn thành 10 mục và đạt ít nhất 7/8 câu tổng kết để cấp PNG. Mã chứng nhận: `B7-[Năm]-[MãHexNgẫuNhiên]`.','',
        '## Đáp án checkpoint','','| Mục | Đáp án | Giải thích |','|---|---|---|']
    md += [f'|{i+1:02d}|{chr(65+x["ans"])}|{x["why"]}|' for i,x in enumerate(LESSONS)]
    md += ['','## Lời giải thực hành','']
    for i,x in enumerate(LESSONS,1): md += [f'### Thực hành {i:02d}','','```python',x['solution'],'```','']
    md += ['## Đáp án tổng kết','','| Câu | Đáp án |','|---|---|']+[f'|{i+1}|{chr(65+x[2])}|' for i,x in enumerate(FINAL)]
    (OUT/'bai-7-bai-giang-tuong-tac.md').write_text('\n'.join(md)+'\n',encoding='utf-8')

TOPICS=['Chỉ số phân cấp','Thống kê theo cấp','Nối bảng merge','Ghép bảng concat','Xoay trục stack/unstack','Dạng rộng và dài']
QUIZ=[
('Chỉ số phân cấp','Cấu trúc chỉ số nhiều cấp trong Pandas gọi là gì?',['MultiIndex','SingleIndex','FlatTable'],0,'MultiIndex cho phép tổ chức dữ liệu theo nhiều cấp độ.'),
('Chỉ số phân cấp','Phương thức nào chuyển 2 cột thành MultiIndex?',['set_index(["Country","City"])','reset_index()','sort_values()'],0,'set_index nhận danh sách tên cột để tạo chỉ số phân cấp.'),
('Thống kê theo cấp','Tham số nào trong groupby dùng để nhóm theo một cấp chỉ số?',['level=...','on=...','how=...'],0,'groupby(level=...) tính thống kê trực tiếp theo cấp MultiIndex.'),
('Thống kê theo cấp','Hàm nào chuyển các cấp chỉ số về lại thành cột thường?',['reset_index()','sort_index()','stack()'],0,'reset_index() làm phẳng chỉ số thành các cột dữ liệu.'),
('Nối bảng merge','Kiểu nối mặc định của pd.merge() là gì?',['inner','left','outer'],0,'Mặc định how="inner", chỉ giữ key xuất hiện ở cả hai bảng.'),
('Nối bảng merge','Kiểu nối nào giữ toàn bộ dòng của bảng bên trái?',['left','right','inner'],0,'left join giữ toàn bộ bảng trái và điền NaN nếu bảng phải không khớp.'),
('Ghép bảng concat','pd.concat(..., axis=0) ghép các bảng theo chiều nào?',['Theo hàng (dọc)','Theo cột (ngang)','Theo khóa ngoại'],0,'axis=0 nối tiếp các hàng theo chiều dọc.'),
('Ghép bảng concat','pd.concat(..., axis=1) ghép các bảng theo chiều nào?',['Theo cột (ngang)','Theo hàng (dọc)','Xóa cột trùng'],0,'axis=1 ghép các bảng cạnh nhau theo chiều ngang.'),
('Xoay trục stack/unstack','Hàm nào chuyển cột thành hàng (từ dạng rộng sang dạng dài)?',['stack()','unstack()','merge()'],0,'stack() nén các cột thành một cấp chỉ số hàng.'),
('Dạng rộng và dài','Hàm nào xoay dữ liệu từ dạng dài trở lại dạng rộng?',['unstack()','stack()','concat()'],0,'unstack() đưa cấp chỉ số trong cùng lên thành cột.'),
('Chỉ số phân cấp','Vì sao nên gọi sort_index() sau khi tạo MultiIndex?',['Sắp xếp các cấp tăng dần và hỗ trợ slice bằng loc','Để xóa các giá trị NaN','Để đổi tên cột'],0,'sort_index() giúp dữ liệu có thứ tự và tránh lỗi khi cắt lát theo khoảng.'),
('Chỉ số phân cấp','Cặp chỉ số nào phù hợp cho MultiIndex?',['Quốc gia → Thành phố','Số thứ tự ngẫu nhiên','Hai cột toàn NaN'],0,'Dữ liệu có quan hệ phân cấp tự nhiên rất phù hợp cho MultiIndex.'),
('Thống kê theo cấp','Khi nào cần reset_index() trước khi lưu hoặc merge?',['Khi muốn các cấp chỉ số trở thành cột bình thường','Khi muốn tạo thêm cấp chỉ số mới','Khi muốn xóa cột dữ liệu'],0,'reset_index() giúp bảng có cấu trúc phẳng dễ merge theo cột hoặc xuất file.'),
('Thống kê theo cấp','Với MultiIndex (Channel, Campaign), lệnh df.groupby(level="Channel").sum() làm gì?',['Tính tổng theo từng kênh','Tính tổng theo từng dòng','Xóa cấp Campaign vĩnh viễn'],0,'Nhóm theo cấp Channel và cộng các cột số.'),
('Nối bảng merge','Khi cột khóa ở bảng trái là id và bảng phải là cust_id, dùng gì?',['left_on="id", right_on="cust_id"','on="id"','axis=1'],0,'left_on và right_on chỉ định tên cột khóa tương ứng ở mỗi bảng.'),
('Nối bảng merge','Kiểu nối nào của pd.merge() giữ tất cả dòng của cả hai bảng?',['outer','inner','left'],0,'outer giữ toàn bộ khóa từ hai phía và điền NaN ở phần thiếu.'),
('Ghép bảng concat','Tham số keys=[...] trong pd.concat() có tác dụng gì?',['Tạo MultiIndex phân biệt nguồn dữ liệu','Lọc bỏ các dòng trùng','Sắp xếp giảm dần'],0,'keys gắn nhãn nguồn cho từng bảng được nối.'),
('Ghép bảng concat','join="outer" trong pd.concat(axis=0) xử lý cột không có ở một bảng ra sao?',['Giữ tất cả cột và điền NaN ở chỗ thiếu','Xóa mọi cột không chung','Báo lỗi ngay lập tức'],0,'outer giữ hợp của tất cả tên cột.'),
('Xoay trục stack/unstack','Lệnh nào đặt tên hai cấp chỉ số sau khi stack()?',['index.set_names(["Linh_vuc","Nam"])','columns.drop()','sort_values()'],0,'set_names đặt tên rõ ràng cho từng cấp của MultiIndex.'),
('Dạng rộng và dài','Thư viện nào yêu cầu dữ liệu đầu vào ở dạng Dài (Long/Tidy)?',['groupby(), seaborn, plotly','Chỉ dùng cho Excel','Chỉ dùng khi in giấy'],0,'Định dạng Tidy giúp các hàm nhóm và trực quan hóa hoạt động chuẩn xác.'),
('Chỉ số phân cấp','Bảng có 4 dòng với UK-London, UK-Manchester, USA-LA, Vietnam-Hanoi. set_index(["Country","City"]).sort_index() đặt dòng nào đầu tiên?',['UK - London','Vietnam - Hanoi','USA - LA'],0,'Theo thứ tự alphabet: UK < USA < Vietnam và London < Manchester.'),
('Thống kê theo cấp','Email có 2 chiến dịch chi 100 và 200; Google có 1 chiến dịch chi 1100. groupby(level="Channel")["Spend"].sum() trả về Email bằng bao nhiêu?',['300','150','1100'],0,'100 + 200 = 300.'),
('Nối bảng merge','Bảng transactions có 6 giao dịch (2 giao dịch không có campaign_id). Nối campaigns bằng how="left" giữ lại bao nhiêu giao dịch?',['6','4','2'],0,'left join giữ toàn bộ 6 giao dịch của bảng trái để không mất doanh thu.'),
('Xoay trục stack/unstack','Cho df có index Linh_vuc gồm 2 dòng và 2 cột năm 2021, 2022. Sau df.stack(), kiểu kết quả là gì?',['Series có MultiIndex 2 cấp','DataFrame 4 cột','Danh sách Python'],0,'stack() trên DataFrame có index 1 cấp tạo ra Series với MultiIndex 2 cấp.'),
('Ghép bảng concat','Ba bảng df_dn, df_hd, df_bs cùng cấu trúc cột, muốn ghép dọc và biết dòng nào thuộc bảng nào?',['pd.concat([df_dn,df_hd,df_bs], axis=0, keys=[...])','pd.merge(df_dn, df_hd, how="inner")','df_dn.stack()'],0,'concat theo axis=0 với keys tạo MultiIndex phân biệt nguồn.'),
('Dạng rộng và dài','Vì sao không nên lưu dữ liệu gốc lâu dài ở dạng Rộng với nhiều cột năm tách rời?',['Khó nhóm (groupby), lọc và vẽ trực tiếp bằng seaborn/plotly','Pandas không đọc được file dạng Rộng','Dạng Rộng không tính được tổng'],0,'Dạng Dài (tidy) giúp mỗi hàng là một quan sát chuẩn cho phân tích và trực quan hóa.'),
('Xoay trục stack/unstack','Bảng gốc có 3 lĩnh vực (index) và 3 cột năm (2021, 2022, 2023). Sau khi stack(), Series dài có bao nhiêu phần tử?',['9','3','6'],0,'3 lĩnh vực × 3 năm = 9 quan sát.'),
('Xoay trục stack/unstack','Sau khi stack() và đổi tên cấp thành ["Linh_vuc","Nam"], muốn xoay ngược lại như bảng ban đầu dùng gì?',['unstack()','reset_index()','sort_index()'],0,'unstack() đảo ngược thao tác stack().'),
('Dạng rộng và dài','Nên chọn dạng Rộng (Wide) khi nào?',['Khi trình bày báo cáo bảng tổng hợp hoặc xuất Excel','Khi lưu trữ dữ liệu gốc lâu dài','Khi truyền dữ liệu vào seaborn'],0,'Dạng Rộng dễ đọc cho người xem báo cáo; dạng Dài phù hợp lưu trữ và phân tích.'),
('Dạng rộng và dài','Dữ liệu Tidy có cột Khu, Nam, SoDon. Muốn so sánh ngang các năm theo từng khu vực bằng unstack(), bước đầu là gì?',['set_index(["Khu","Nam"])["SoDon"].unstack()','Gọi stack() trực tiếp','Gọi concat(axis=0)'],0,'Đặt MultiIndex (Khu, Nam) rồi unstack() để đưa Nam lên thành cột.'),
]

def build_quiz():
    assert len(QUIZ)==30
    bank=[]
    for i,(topic,q,opts,ans,why) in enumerate(QUIZ):
        points=[2,3,5][i//10]
        shift=(i*2+1)%len(opts)
        opts=opts[shift:]+opts[:shift]
        ans=(ans-shift)%len(opts)
        bank.append(dict(q=q,options=opts,answer=ans,why=why,topic=topic,points=points,
                         level=['Nhận biết','Thông hiểu','Vận dụng'][i//10]))
    assert sum(x['points'] for x in bank)==100
    assert all(sum(x['topic']==topic for x in bank)==5 for topic in TOPICS)
    src=(BASE/'bai-6-quiz-tu-cham.html').read_text(encoding='utf-8')
    src=re.sub(r'const BANK = \[.*?\nconst STORE','const BANK = '+dump(bank)+';\n\nconst STORE',src,flags=re.S)
    src=re.sub(r'const ALL_TOPICS = .*?;','const ALL_TOPICS = '+dump(TOPICS)+';',src)
    options='\n'.join(f'<option value="{esc(t)}">{i+1}. {esc(t)} (5 câu)</option>' for i,t in enumerate(TOPICS))
    src=re.sub(r'(<option value="all">.*?</option>).*?(</select>)',lambda m:m.group(1)+'\n'+options+'\n'+m.group(2),src,count=1,flags=re.S)
    src=src.replace('bai-6-','bai-7-').replace('ds6_','ds7_').replace('bai_6_','bai_7_')
    for a,b in [('Bài 6','Bài 7'),('BÀI 6','BÀI 7'),('dữ liệu thiếu, trùng và chuẩn hóa','MultiIndex, merge/concat và stack/unstack'),('làm sạch và chuẩn bị dữ liệu','sắp xếp và biến đổi dữ liệu')]: src=src.replace(a,b)
    src=re.sub(r'<p>NeuTech Coffee gộp dữ liệu.*?</p>',f'<p>{esc(INTRO)}</p>',src,count=1)
    src=src.replace('Làm sạch và chuẩn bị dữ liệu','Sắp xếp và biến đổi dữ liệu').replace('(34 trang)','(15 trang)')
    src=src.replace('Bạn đã nắm vững các bước làm sạch và chuẩn hóa dữ liệu.','Bạn đã nắm vững kỹ thuật MultiIndex, ghép bảng và xoay trục dữ liệu.')
    src=src.replace('bai_6','bai_7')
    (OUT/'bai-7-quiz-tu-cham.html').write_text(src,encoding='utf-8')
    plain=['# Bài 7 · Quiz tự luyện (30 câu · 100 điểm)','',
        '[Quiz tương tác](bai-7-quiz-tu-cham.html) · [Bài giảng](bai-7-bai-giang-tuong-tac.html)','',
        '10 câu nhận biết × 2đ, 10 câu thông hiểu × 3đ, 10 câu vận dụng × 5đ.','']
    key=['# Bài 7 · Quiz và đáp án','', '[Đề tự luyện](bai-7-quiz-tu-cham.md)','']
    for i,x in enumerate(bank,1):
        block=[f'## Câu {i:02d} · {x["topic"]} · {x["level"]} · {x["points"]}đ','',x['q'],'']
        block += [f'- [ ] **{chr(65+j)}.** {o}' for j,o in enumerate(x['options'])]
        plain += block+['']
        key += block+[f'**Đáp án: {chr(65+x["answer"])}.** {x["why"]}','']
    (OUT/'bai-7-quiz-tu-cham.md').write_text('\n'.join(plain)+'\n',encoding='utf-8')
    (OUT/'bai-7-quiz-dap-an.md').write_text('\n'.join(key)+'\n',encoding='utf-8')

PRACTICE=[
('Tạo và sắp xếp MultiIndex','Chỉ số phân cấp','Đặt MultiIndex từ [\'Country\', \'City\'], gọi sort_index(), trả về danh sách các cặp index.',
 ["df=pd.DataFrame({'Country':['Vietnam','UK','UK'],'City':['Hanoi','Manchester','London'],'Sales':[1000,1100,1300]})",
  "df=pd.DataFrame({'Country':['USA','Japan','Japan'],'City':['NY','Tokyo','Osaka'],'Sales':[900,800,700]})",
  "df=pd.DataFrame({'Country':['B','A'],'City':['Y','X'],'Sales':[10,20]})"],
 "kq=[list(x) for x in df.set_index(['Country','City']).sort_index().index.tolist()]\nprint(kq)",
 "df_sorted = df.set_index([...]).sort_index()\nkq = [list(x) for x in df_sorted.index.tolist()]\nprint(kq)",'Dùng set_index rồi sort_index().'),
('Tổng hợp theo cấp Channel','Thống kê theo cấp','Tính tổng cột Spend theo cấp chỉ số Channel bằng groupby(level=\'Channel\') và trả về dict.',
 ["df=pd.DataFrame({'Spend':[100,200,800]},index=pd.MultiIndex.from_tuples([('Email','C1'),('Email','C2'),('Google','C3')],names=['Channel','Campaign']))",
  "df=pd.DataFrame({'Spend':[300,500,100]},index=pd.MultiIndex.from_tuples([('FB','A'),('FB','B'),('Email','C')],names=['Channel','Campaign']))",
  "df=pd.DataFrame({'Spend':[50,70]},index=pd.MultiIndex.from_tuples([('TikTok','T1'),('Email','E1')],names=['Channel','Campaign']))"],
 "kq=df.groupby(level='Channel')['Spend'].sum().to_dict()\nprint(kq)",
 "kq = df.groupby(level=...)['Spend'].sum().to_dict()\nprint(kq)",'Truyền level="Channel" vào groupby().'),
('Làm phẳng chỉ số','Thống kê theo cấp','Dùng reset_index() trên bảng có MultiIndex và trả về danh sách tên cột.',
 ["df=pd.DataFrame({'Spend':[100]},index=pd.MultiIndex.from_tuples([('Email','C1')],names=['Channel','Campaign']))",
  "df=pd.DataFrame({'Sales':[50]},index=pd.MultiIndex.from_tuples([('UK','London')],names=['Country','City']))",
  "df=pd.DataFrame({'Val':[10]},index=pd.MultiIndex.from_tuples([('A','B')],names=['Cap1','Cap2']))"],
 "kq=df.reset_index().columns.tolist()\nprint(kq)",
 "kq = df....().columns.tolist()\nprint(kq)",'reset_index() đưa toàn bộ cấp chỉ số thành cột.'),
('Nối bảng inner join','Nối bảng merge','Nối left và right theo cột key bằng how=\'inner\', trả về danh sách key khớp theo thứ tự.',
 ["left=pd.DataFrame({'key':['K1','K2','K3'],'a':[1,2,3]}); right=pd.DataFrame({'key':['K2','K3','K4'],'b':[4,5,6]})",
  "left=pd.DataFrame({'key':['A','B'],'a':[10,20]}); right=pd.DataFrame({'key':['B','C'],'b':[30,40]})",
  "left=pd.DataFrame({'key':['X','Y','Z'],'a':[1,2,3]}); right=pd.DataFrame({'key':['Z','X'],'b':[8,9]})"],
 "kq=pd.merge(left,right,on='key',how='inner')['key'].tolist()\nprint(kq)",
 "kq = pd.merge(left, right, on=..., how='inner')['key'].tolist()\nprint(kq)",'how="inner" chỉ giữ các key có ở cả hai bảng.'),
('Nối bảng khác tên khóa','Nối bảng merge','Left join bảng don với bảng khach theo left_on=\'cust_id\', right_on=\'id\', trả về số dòng kết quả.',
 ["don=pd.DataFrame({'cust_id':[1,2,3],'amt':[50,60,70]}); khach=pd.DataFrame({'id':[1,2],'ten':['An','Bình']})",
  "don=pd.DataFrame({'cust_id':[10,20],'amt':[100,200]}); khach=pd.DataFrame({'id':[10],'ten':['Lan']})",
  "don=pd.DataFrame({'cust_id':[1,1,2,3],'amt':[10,20,30,40]}); khach=pd.DataFrame({'id':[1,3],'ten':['A','C']})"],
 "kq=len(pd.merge(don,khach,left_on='cust_id',right_on='id',how='left'))\nprint(kq)",
 "m = pd.merge(don, khach, left_on=..., right_on='id', how='left')\nkq = len(m)\nprint(kq)",'left join giữ toàn bộ số dòng của bảng trái.'),
('Nối 3 bảng không mất doanh thu','Nối bảng merge','Nối tx với cust theo customer_id (left), rồi nối với cmp theo campaign_id (left), trả về tổng cột amount dạng int.',
 ["tx=pd.DataFrame({'customer_id':[1,2,3],'campaign_id':['C1',None,'C2'],'amount':[50,40,60]}); cust=pd.DataFrame({'customer_id':[1,2,3],'tier':['G','S','G']}); cmp=pd.DataFrame({'campaign_id':['C1','C2'],'ch':['Email','FB']})",
  "tx=pd.DataFrame({'customer_id':[1,2],'campaign_id':[None,None],'amount':[100,200]}); cust=pd.DataFrame({'customer_id':[1,2],'tier':['G','S']}); cmp=pd.DataFrame({'campaign_id':['C1'],'ch':['Email']})",
  "tx=pd.DataFrame({'customer_id':[1,2,3,4],'campaign_id':['C1','C2',None,'C1'],'amount':[25,35,40,50]}); cust=pd.DataFrame({'customer_id':[1,2,3],'tier':['G','S','N']}); cmp=pd.DataFrame({'campaign_id':['C1'],'ch':['Email']})"],
 "df1=pd.merge(tx,cust,on='customer_id',how='left')\ndf2=pd.merge(df1,cmp,on='campaign_id',how='left')\nkq=int(df2['amount'].sum())\nprint(kq)",
 "df1=pd.merge(tx,cust,on='customer_id',how='left')\ndf2=pd.merge(df1,cmp,on='campaign_id',how='left')\nkq=int(df2['amount'].sum())\nprint(kq)",'Hai bước left join giữ nguyên mọi giao dịch.'),
('Ghép dọc có đánh dấu nguồn','Ghép bảng concat','Dùng pd.concat nối dọc df1 và df2 với keys=[\'N1\', \'N2\'], names=[\'Nguon\'], trả về danh sách nhãn cấp Nguon.',
 ["df1=pd.DataFrame({'v':[10,20]}); df2=pd.DataFrame({'v':[30]})",
  "df1=pd.DataFrame({'v':[1]}); df2=pd.DataFrame({'v':[2,3]})",
  "df1=pd.DataFrame({'v':[5,6]}); df2=pd.DataFrame({'v':[7,8]})"],
 "out=pd.concat([df1,df2],axis=0,keys=['N1','N2'],names=['Nguon'])\nkq=out.index.get_level_values('Nguon').tolist()\nprint(kq)",
 "out=pd.concat([df1,df2],axis=0,keys=['N1','N2'],names=['Nguon'])\nkq=out.index.get_level_values('Nguon').tolist()\nprint(kq)",'get_level_values("Nguon") lấy nhãn nguồn của từng dòng.'),
('Ghép ngang theo cột','Ghép bảng concat','Dùng pd.concat([a, b], axis=1) rồi trả về danh sách tên cột.',
 ["a=pd.DataFrame({'DoanhThu':[100,120]},index=['T1','T2']); b=pd.DataFrame({'ChiPhi':[40,50]},index=['T1','T2'])",
  "a=pd.DataFrame({'A':[1]}); b=pd.DataFrame({'B':[2]})",
  "a=pd.DataFrame({'X':[1,2],'Y':[3,4]}); b=pd.DataFrame({'Z':[5,6]})"],
 "kq=pd.concat([a,b],axis=1).columns.tolist()\nprint(kq)",
 "kq=pd.concat([a,b],axis=1).columns.tolist()\nprint(kq)",'axis=1 ghép hai bảng cạnh nhau theo cột.'),
('Xoay sang dạng dài với stack()','Xoay trục stack/unstack','Đặt Linh_vuc làm index, gọi stack(), đặt tên cấp là [\'Linh_vuc\', \'Nam\'], trả về số phần tử của Series.',
 ["df=pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính','Lao động'],'2021':[120,80,60],'2022':[140,95,75]})",
  "df=pd.DataFrame({'Linh_vuc':['Thương mại','Tài chính'],'2021':[100,80],'2022':[110,90],'2023':[120,100]})",
  "df=pd.DataFrame({'Linh_vuc':['Lao động'],'2021':[50],'2022':[60]})"],
 "s=df.set_index('Linh_vuc').stack()\ns.index=s.index.set_names(['Linh_vuc','Nam'])\nkq=len(s)\nprint(kq)",
 "s=df.set_index('Linh_vuc').stack()\ns.index=s.index.set_names(['Linh_vuc','Nam'])\nkq=len(s)\nprint(kq)",'Số phần tử bằng số dòng × số cột năm.'),
('Tính trung bình theo năm sau stack()','Dạng rộng và dài','Từ bảng rộng df (đã có index Linh_vuc), stack(), đặt tên cấp [\'Linh_vuc\', \'Nam\'], tính trung bình theo cấp Nam làm tròn 1 chữ số và trả về dict.',
 ["df=pd.DataFrame({'2021':[120,80,60],'2022':[140,95,75]},index=pd.Index(['Thương mại','Tài chính','Lao động'],name='Linh_vuc'))",
  "df=pd.DataFrame({'2021':[100,80],'2022':[120,100]},index=pd.Index(['Thương mại','Tài chính'],name='Linh_vuc'))",
  "df=pd.DataFrame({'2022':[10,20,30],'2023':[20,40,60]},index=pd.Index(['A','B','C'],name='Linh_vuc'))"],
 "s=df.stack()\ns.index=s.index.set_names(['Linh_vuc','Nam'])\nkq=s.groupby(level='Nam').mean().round(1).to_dict()\nprint(kq)",
 "s=df.stack()\ns.index=s.index.set_names(['Linh_vuc','Nam'])\nkq=s.groupby(level='Nam').mean().round(1).to_dict()\nprint(kq)",'Xoay sang dạng dài giúp groupby(level="Nam").mean() rất gọn.'),
]

IMPORTS='import pandas as pd\n'
MARKER='# === KẾT THÚC DỮ LIỆU MẪU ==='
def execute_task(setup,body):
    scope={}
    exec(IMPORTS+setup,scope)
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): exec(body,scope)
    return scope['kq'],buf.getvalue().rstrip('\n')

def build_practice():
    assert len(PRACTICE)==10
    tasks=[]
    plain=['# Bài 7 · Bài tập tự làm (10 bài · 100 điểm)','',
           '[Bài tập tương tác](bai-7-bai-tap-tu-lam.html) · [Bài giảng](bai-7-bai-giang-tuong-tac.html)','',
           '5 bài điền chỗ trống (`...`) + 5 bài tự viết mã hoàn toàn. Mỗi bài 10 điểm (3 bộ kiểm thử). Dùng dữ liệu được cung cấp; không ghi cố định kết quả.','']
    key=['# Bài 7 · Bài tập và lời giải','', '[Đề tự luyện](bai-7-bai-tap-tu-lam.md)','']
    for i,(title,group,desc,setups,solution,starter_tpl,hint) in enumerate(PRACTICE,1):
        cases=[]
        for setup in setups:
            value,out=execute_task(setup,solution)
            cases.append({'setup':IMPORTS+setup,'verify':'','expected':{'kq':value,'__output__':out}})
        is_fill = i <= 5
        mode = 'Điền chỗ trống (...)' if is_fill else 'Tự viết mã'
        reqs = (['Thay các chỗ ... bằng mã hợp lệ, giữ nguyên cấu trúc.','Lưu kết quả vào kq và in bằng print(kq).']
                if is_fill else ['Lưu kết quả vào kq và in bằng print(kq).','Dùng dữ liệu đã cho, không ghi cố định đáp án.'])
        starter_body = starter_tpl if is_fill else '# Viết mã tại đây\n'
        t={'id':f'p{i:02d}','title':title,'group':group,'mode':mode,'desc':desc,
           'reqs':reqs,
           'sampleOut':cases[0]['expected']['__output__'],'hint':hint,
           'starter':IMPORTS+setups[0]+'\n'+MARKER+'\n\n'+starter_body,
           'solution':solution,'criteria':[{'field':'kq','label':'Giá trị kq','points':6},
                                             {'field':'__output__','label':'Kết quả in','points':4}],
           'testcases':cases}
        tasks.append(t)
        plain += [f'## Bài {i:02d} · {title} · {mode} (10 điểm)','',desc,'',
                  'Yêu cầu: ' + ' '.join(reqs),'',
                  '**Khung mã mẫu:**' if is_fill else '**Dữ liệu mẫu:**','','```python',
                  (IMPORTS+setups[0]+'\n'+starter_tpl) if is_fill else (IMPORTS+setups[0]),'```','']
        key += [f'## Bài {i:02d} · {title}','',desc,'',f'**Gợi ý:** {hint}','','```python',IMPORTS+setups[0]+'\n'+solution,'```','',
                f'**Đầu ra mẫu:** `{cases[0]["expected"]["__output__"]}`','']
    src=(BASE/'bai-6-bai-tap-tu-lam.html').read_text(encoding='utf-8')
    src=re.sub(r'const TASKS = \[.*?\nconst \$ =',
               lambda _:'const TASKS = '+dump(tasks)+';\n\nconst $ =',src,flags=re.S)
    src=src.replace('bai-6-','bai-7-').replace('ds6_','ds7_').replace('bai_6_','bai_7_')
    for a,b in [('Bài 6','Bài 7'),('BÀI 6','BÀI 7'),('bài 6','bài 7')]: src=src.replace(a,b)
    src=src.replace("await py.loadPackage(['pandas','scikit-learn']);","await py.loadPackage('pandas');")
    src=src.replace('HỌC LIỆU TƯƠNG TÁC · LÀM SẠCH DỮ LIỆU','HỌC LIỆU TƯƠNG TÁC · SẮP XẾP & BIẾN ĐỔI')
    src=src.replace('<p>NeuTech Coffee gộp dữ liệu đơn hàng từ nhiều cửa hàng. Trước khi báo cáo doanh thu hoặc huấn luyện mô hình, hãy kiểm tra ô thiếu, bản ghi lặp và thang đo các cột số.</p>',f'<p>{esc(INTRO)}</p>')
    src=src.replace('Làm sạch và chuẩn bị dữ liệu','Sắp xếp và biến đổi dữ liệu')
    src=src.replace('neu_bai6_','neu_bai7_').replace('bai_6','bai_7')
    src=src.replace('bai6','bai7')
    src=src.replace('Bộ học liệu làm sạch và chuẩn bị dữ liệu','Bộ học liệu sắp xếp và biến đổi dữ liệu')
    (OUT/'bai-7-bai-tap-tu-lam.html').write_text(src,encoding='utf-8')
    (OUT/'bai-7-bai-tap-tu-lam.md').write_text('\n'.join(plain)+'\n',encoding='utf-8')
    (OUT/'bai-7-bai-tap-dap-an.md').write_text('\n'.join(key)+'\n',encoding='utf-8')
    return tasks

def update_portal():
    readme=ROOT/'README.md'
    s=readme.read_text(encoding='utf-8')
    links='\n'.join(f'    - [bai-7-{name}](lectures/lecture-7/bai-7-{name}) · {label}' for name,label in [
        ('bai-giang-tuong-tac.html','Bài giảng tương tác'),('bai-giang-tuong-tac.md','Bài giảng Markdown'),
        ('quiz-tu-cham.html','Quiz tự chấm'),('quiz-tu-cham.md','Đề quiz'),('quiz-dap-an.md','Đáp án quiz'),
        ('bai-tap-tu-lam.html','Bài tập tự chấm'),('bai-tap-tu-lam.md','Đề bài tập'),('bai-tap-dap-an.md','Lời giải bài tập')])
    if 'bai-7-bai-giang-tuong-tac.html' not in s:
        s=re.sub(r'(  - `lecture-7/`:[^\n]*)(\n)',lambda m:m.group(1)+m.group(2)+links+'\n',s,count=1)
    s=s.replace('`lecture-7/` (PDF)','`lecture-7/` (HTML, MD, PDF)')
    readme.write_text(s,encoding='utf-8')
    portal=ROOT/'index.html'
    s=portal.read_text(encoding='utf-8')
    start=s.index('          week: 7,')
    end=s.index('\n        },',start)
    block=s[start:end]
    block=block.replace("activity: 'Slide Bài 7 (PDF) & Luyện tập trắc nghiệm 7'","activity: 'Luyện tập trắc nghiệm 7 & 10 bài thực hành tự chấm'")
    block=re.sub(r"\n          statusLabel: .*?\n          hasMaterials: false", "\n          hasMaterials: true,\n          materials: [\n            { title: 'Bài giảng tương tác · Sắp xếp & biến đổi dữ liệu', url: 'lectures/lecture-7/bai-7-bai-giang-tuong-tac.html', icon: '📖', primary: true },\n            { title: 'Bài tập tự làm (100đ)', url: 'lectures/lecture-7/bai-7-bai-tap-tu-lam.html', icon: '✍️' },\n            { title: 'Quiz tự chấm (100đ)', url: 'lectures/lecture-7/bai-7-quiz-tu-cham.html', icon: '📝' }\n          ]",block)
    s=s[:start]+block+s[end:]
    s=s.replace('Đã có học liệu (6)','Đã có học liệu (7)')
    portal.write_text(s,encoding='utf-8')

if __name__=='__main__':
    build_lecture()
    build_quiz()
    tasks=build_practice()
    update_portal()
    print(f'Generated 8 files; {len(LESSONS)} lessons, {len(QUIZ)} quiz items, {len(tasks)*3} practice testcases')
