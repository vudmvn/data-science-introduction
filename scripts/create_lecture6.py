"""Generate lecture 6 teaching materials from one content bank."""
from pathlib import Path
import contextlib, html, io, json, re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'lectures/lecture-6'
BASE = ROOT / 'lectures/lecture-5'
PDF = 'Bài 6_Làm sạch và chuẩn bị dữ liệu.pdf'
INTRO = ('NeuTech Coffee gộp dữ liệu đơn hàng từ nhiều cửa hàng. Trước khi báo cáo doanh thu '
         'hoặc huấn luyện mô hình, hãy kiểm tra ô thiếu, bản ghi lặp và thang đo các cột số.')

# title, PDF pages, theory (three paragraphs), two runnable examples, practice starter,
# practice solution, checkpoint question, three options, correct index, explanation, warning.
LESSONS = [
('Nhận diện dữ liệu thiếu','1–5',[
 'Dữ liệu thiếu là giá trị không được ghi lại hoặc không tồn tại. Slide nêu NaN, NULL, None, chuỗi rỗng và mã sentinel như -999. Trong Pandas, None và NaN thường được isna() nhận diện; chuỗi rỗng và -999 cần quy tắc riêng.',
 'Nguồn thiếu có thể là biểu mẫu bỏ trống, lỗi thu thập, ghép bảng không khớp, cột mới không có dữ liệu lịch sử hoặc giá trị không áp dụng.',
 'Nếu bỏ dòng thiếu theo một quy luật, tập còn lại có thể thiên lệch. Điền sai cũng có thể làm méo phân phối và quan hệ giữa các biến.'],
 "import pandas as pd\ns = pd.Series([12, None, float('nan'), '', -999])\nprint(s.isna().tolist())\nprint(int(s.isna().sum()))",
 "import pandas as pd\ns = pd.Series([12, '', -999, None]).replace({'': pd.NA, -999: pd.NA})\nprint(int(s.isna().sum()))",
 "import pandas as pd\ns = pd.Series([5, '', None, -999])\ns = s.replace({'': pd.NA, -999: pd.NA})\nprint(int(s.isna().sum()))",
 "import pandas as pd\ns = pd.Series([5, '', None, -999])\ns = s.replace({'': pd.NA, -999: pd.NA})\nprint(int(s.isna().sum()))",
 'Giá trị nào phải quy đổi trước khi isna() nhận là thiếu?',['None','NaN','-999 theo quy ước'],2,'Sentinel chỉ là một số cho tới khi được định nghĩa là thiếu.','Không tự động coi 0 là thiếu: doanh thu 0 có thể hợp lệ.'),
('Kiểm kê ô thiếu','6–8',[
 'isna() hoặc isnull() trả bảng Boolean cùng kích thước; notna() đánh dấu giá trị có mặt. Tổng theo cột cho biết số ô thiếu của từng trường.',
 'Có thể chọn một số cột để kiểm tra, dùng info() xem số giá trị không thiếu, hoặc cộng hai lần để lấy tổng ô thiếu toàn bảng.',
 'Số ô thiếu và số dòng bị ảnh hưởng khác nhau: một dòng có thể thiếu nhiều ô. Nên lưu cả hai chỉ số để đối soát.'],
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khu':['Bắc',None,'Nam']})\nprint(df.isna().sum().to_dict())\nprint(int(df.isna().sum().sum()))",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khu':['Bắc',None,'Nam']})\nprint(int(df[['Gia','Khu']].isna().any(axis=1).sum()))",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})\nprint(int(df.isna().sum().sum()))",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})\nprint(int(df.isna().sum().sum()))",
 'df.isna().sum() mặc định trả gì?',['Số ô thiếu từng cột','Số dòng thiếu','Trung bình mỗi cột'],0,'True được cộng như 1 theo từng cột.','Đếm ô thiếu theo cột trước khi điền hay xóa.'),
('Loại bỏ có kiểm soát','9–11',[
 'dropna() mặc định xóa hàng có ít nhất một ô thiếu. how="all" chỉ xóa hàng thiếu toàn bộ; axis=1 đổi sang xóa cột.',
 'subset giới hạn cột dùng để quyết định. thresh đặt số ô có dữ liệu tối thiểu để giữ dòng; bảng 4 cột muốn loại dòng thiếu từ 2 ô trở lên dùng thresh=3.',
 'Mốc thiếu dưới 5% trên slide là gợi ý, không thay thế việc xem nhóm bị xóa có đại diện cho dữ liệu gốc hay không.'],
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khu':['Bắc','Nam',None]})\nprint(df.dropna(subset=['Ma','Gia'])['Ma'].tolist())\nprint(df.dropna(thresh=3)['Ma'].tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B',None],'Gia':[20,None,None],'Khu':['Bắc','Nam',None]})\nprint(len(df.dropna()))\nprint(len(df.dropna(how='all')))\nprint(len(df.dropna(thresh=2)))",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30]})\nprint(df.dropna(subset=['Ma'])['Ma'].tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30]})\nprint(df.dropna(subset=['Ma'])['Ma'].tolist())",
 'Bảng 4 cột; muốn giữ dòng có ít nhất 3 giá trị, dùng gì?',['thresh=2','thresh=3','how="all"'],1,'thresh là số giá trị không thiếu tối thiểu.','So sánh số hàng và phân phối khách trước và sau khi xóa.'),
('Điền bằng thống kê','12–14',[
 'fillna(value) điền hằng số; mean hợp với cột số tương đối cân đối, median bền hơn trước ngoại lệ, mode cho giá trị phổ biến nhất hoặc cột phân loại.',
 'Giá trị điền phải tính từ dữ liệu phù hợp. Với mô hình học máy, chỉ tính trên tập huấn luyện rồi áp dụng cho tập kiểm tra.',
 'Điền 0 chỉ đúng khi 0 có nghĩa nghiệp vụ rõ ràng, chẳng hạn mức giảm giá trống được quy ước là không giảm.'],
 "import pandas as pd\ns = pd.Series([20,22,100,None])\nprint(round(s.mean(),2))\nprint(s.median())\nprint(s.fillna(s.median()).tolist())",
 "import pandas as pd\ns = pd.Series(['Bắc','Nam','Bắc',None])\nprint(s.mode().iloc[0])\nprint(s.fillna(s.mode().iloc[0]).tolist())",
 "import pandas as pd\ns = pd.Series([20,30,None])\nprint(s.fillna(s.median()).tolist())",
 "import pandas as pd\ns = pd.Series([20,30,None])\nprint(s.fillna(s.median()).tolist())",
 'Dãy 20, 22, 100 có ngoại lệ lớn. Nên điền bằng gì?',['Mean','Median','Tổng'],1,'Median ít bị kéo bởi 100.','mode() có thể có nhiều giá trị cùng tần suất; cần quy tắc khi hòa.'),
('Điền theo thứ tự thời gian','15',[
 'ffill() dùng giá trị gần nhất phía trước, bfill() dùng giá trị gần nhất phía sau. Cả hai phụ thuộc thứ tự dòng.',
 'Với doanh thu theo thời gian, cần sắp xếp theo thời điểm và nhóm cửa hàng. Không để giá trị cửa hàng này lan sang cửa hàng khác.',
 'Nếu ô thiếu ở đầu dãy, ffill không có nguồn; nếu ở cuối dãy, bfill cũng vậy. Các ô còn thiếu cần phương án riêng.'],
 "import pandas as pd\ns = pd.Series([10,None,None,40])\nprint(s.ffill().tolist())\nprint(s.bfill().tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'CuaHang':['A','A','B','B'],'Gia':[10,None,None,50]})\nprint(df.groupby('CuaHang')['Gia'].ffill().tolist())",
 "import pandas as pd\ns = pd.Series([10,None,30])\nprint(s.ffill().tolist())",
 "import pandas as pd\ns = pd.Series([10,None,30])\nprint(s.ffill().tolist())",
 'ffill() lấy giá trị ở đâu?',['Dòng trước gần nhất','Dòng sau gần nhất','Trung vị toàn cột'],0,'Forward fill truyền quan sát phía trước.','bfill có thể đưa thông tin tương lai về quá khứ.'),
('Phát hiện trùng lặp','16–20',[
 'Trùng chính xác là bản ghi giống nhau ở các trường xét. Trùng gần đúng có thể khác hoa thường, khoảng trắng, viết tắt hoặc lỗi chính tả.',
 'duplicated() mặc định đánh dấu lần xuất hiện thứ hai trở đi. subset chọn các cột xác định một bản ghi, nhất là khi mã đơn tự sinh khác nhau.',
 'Trùng có thể làm lệch thống kê, tăng chi phí và gây rò rỉ nếu cùng bản ghi xuất hiện ở cả tập huấn luyện và kiểm tra.'],
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A1','A2','A3'],'Khach':['Minh','Lan','Minh'],'Mon':['Trà','Cà phê','Trà']})\nprint(df.duplicated(subset=['Khach','Mon']).tolist())\nprint(int(df.duplicated(subset=['Khach','Mon']).sum()))",
 "import pandas as pd\ndf = pd.DataFrame({'Khach':['Minh','minh ','Lan'],'Mon':['Trà','Trà','Sữa']})\ndf['Key'] = df['Khach'].str.strip().str.casefold()\nprint(df.duplicated(subset=['Key','Mon']).tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B'],'Mon':['Trà','Trà']})\nprint(df.duplicated(subset=['Mon']).tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B'],'Mon':['Trà','Trà']})\nprint(df.duplicated(subset=['Mon']).tolist())",
 'duplicated() mặc định đánh dấu lần nào?',['Mọi lần','Lần thứ hai trở đi','Chỉ lần đầu'],1,'keep="first" là mặc định.','Cùng khách mua cùng món hai lần vẫn có thể là hai đơn thật.'),
('Loại trùng và giữ bản ghi','21',[
 'drop_duplicates() giữ bản ghi đầu theo mặc định. keep="last" giữ bản ghi cuối; keep=False loại mọi bản ghi trong nhóm trùng.',
 'Thứ tự quyết định bản ghi được giữ. Nếu muốn giữ bản cập nhật mới nhất, sắp xếp theo thời điểm cập nhật trước khi loại.',
 'Kiểm tra số dòng trước sau và lưu mã bản ghi bị loại. Có thể giữ mã đơn để truy vết dù so trùng bằng các cột nghiệp vụ.'],
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})\nprint(df.drop_duplicates(subset=['Mon'])['Ma'].tolist())\nprint(df.drop_duplicates(subset=['Mon'],keep='last')['Ma'].tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})\nprint(df.drop_duplicates(subset=['Mon'],keep=False)['Ma'].tolist())\nprint(len(df)-len(df.drop_duplicates(subset=['Mon'])))",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})\nprint(df.drop_duplicates(subset=['Mon'],keep='last')['Ma'].tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Mon':['Trà','Sữa','Trà']})\nprint(df.drop_duplicates(subset=['Mon'],keep='last')['Ma'].tolist())",
 'keep=False trong drop_duplicates() làm gì?',['Giữ đầu','Giữ cuối','Bỏ cả nhóm trùng'],2,'Mọi dòng có bản sao đều bị loại.','Không bỏ trùng trên cột món đơn lẻ trong dữ liệu thật.'),
('Min–Max Scaling','22–26',[
 'Min–Max đưa x về (x − min)/(max − min). Slide tính tay với D=[30,50,70,90,100]: 50 thành 20/70 ≈ 0,29.',
 'Phép biến đổi tuyến tính giữ thứ tự. Giá trị mới ngoài khoảng huấn luyện có thể nằm ngoài [0,1]; cột hằng cần xử lý mẫu số bằng 0.',
 'MinMaxScaler lưu min và max khi fit. Chỉ fit trên tập huấn luyện rồi transform dữ liệu mới bằng cùng tham số.'],
 "import pandas as pd\ns = pd.Series([30,50,70,90,100])\nz = (s-s.min())/(s.max()-s.min())\nprint(z.round(2).tolist())",
 "from sklearn.preprocessing import MinMaxScaler\nimport pandas as pd\ndf = pd.DataFrame({'Diem':[30,50,70,90,100]})\nprint(MinMaxScaler().fit_transform(df[['Diem']])[:,0].round(2).tolist())",
 "import pandas as pd\ns = pd.Series([30,50,70,90,100])\nprint(round(((s-s.min())/(s.max()-s.min())).iloc[1],2))",
 "import pandas as pd\ns = pd.Series([30,50,70,90,100])\nprint(round(((s-s.min())/(s.max()-s.min())).iloc[1],2))",
 'Min–Max của 50 khi min=30, max=100 gần bằng bao nhiêu?',['0,29','0,50','1,00'],0,'20/70 ≈ 0,29.','Giá trị mới ngoài khoảng fit có thể vượt [0,1].'),
('Z-score Standardization','27–29',[
 'Z-score dùng (x − mean)/std. Trên tập dùng để fit, kết quả có mean 0 và độ lệch chuẩn tổng thể 1, không bị giới hạn [0,1].',
 'Với D=[30,50,70,90,100], mean=68 và std tổng thể xấp xỉ 25,61; điểm 30 thành khoảng −1,48. StandardScaler dùng ddof=0.',
 'Z-score không biến phân phối thành phân phối chuẩn; nó chỉ tịnh tiến và co giãn thang đo. Ngoại lệ vẫn ảnh hưởng mean và std.'],
 "import numpy as np\na = np.array([30,50,70,90,100])\nprint(round(float(a.mean()),2))\nprint(round(float(a.std(ddof=0)),2))\nprint(np.round((a-a.mean())/a.std(ddof=0),2).tolist())",
 "from sklearn.preprocessing import StandardScaler\nimport pandas as pd\nz = StandardScaler().fit_transform(pd.DataFrame({'Diem':[30,50,70,90,100]}))[:,0]\nprint(z.round(2).tolist())\nprint(round(float(z.std(ddof=0)),2))",
 "import numpy as np\na = np.array([30,50,70,90,100])\nprint(round(float((a[0]-a.mean())/a.std(ddof=0)),2))",
 "import numpy as np\na = np.array([30,50,70,90,100])\nprint(round(float((a[0]-a.mean())/a.std(ddof=0)),2))",
 'Z-score bằng 0 nghĩa là gì?',['Giá trị bằng mean','Giá trị nhỏ nhất','Giá trị thiếu'],0,'x−mean bằng 0.','Kiểm tra std=1 bằng ddof=0 để khớp StandardScaler.'),
('Quy trình chuẩn bị dữ liệu','30–34',[
 'Ba bài thực hành cuối slide yêu cầu xử lý thiếu bằng thresh/median/mode; chuẩn hóa tên khách rồi bỏ trùng; thêm bốn cột Min–Max/Z-score cho điểm và giờ học.',
 'Quy trình tái lập: kiểm kê, xác định khóa nghiệp vụ, xử lý thiếu, chuẩn hóa chuỗi, bỏ trùng có lưu dấu vết, rồi fit scaler trên tập huấn luyện.',
 'Đối soát sau mỗi bước: số dòng thay đổi bao nhiêu, còn ô thiếu không, nhóm nào bị ảnh hưởng và min/max/mean/std có đúng kỳ vọng.'],
 "import pandas as pd\ndf = pd.DataFrame({'Ma':['A','B','C'],'Gia':[20,None,30],'Khach':['Minh','minh','Lan']})\ndf['Gia'] = df['Gia'].fillna(df['Gia'].median())\ndf['Key'] = df['Khach'].str.strip().str.casefold()\nprint(int(df.isna().sum().sum()))\nprint(df.drop_duplicates(subset=['Key','Gia'])['Ma'].tolist())",
 "import pandas as pd\nfrom sklearn.preprocessing import MinMaxScaler,StandardScaler\ndf = pd.DataFrame({'DiemThi':[30,50,70,90,100],'SoGioHoc':[2,4,6,8,10]})\na = MinMaxScaler().fit_transform(df)\nz = StandardScaler().fit_transform(df)\nprint(a[0].round(2).tolist())\nprint(z.mean(axis=0).round(2).tolist())\nprint(z.std(axis=0,ddof=0).round(2).tolist())",
 "import pandas as pd\ndf = pd.DataFrame({'Gia':[20,None,30]})\ndf['Gia'] = df['Gia'].fillna(df['Gia'].median())\nprint(int(df.isna().sum().sum()))",
 "import pandas as pd\ndf = pd.DataFrame({'Gia':[20,None,30]})\ndf['Gia'] = df['Gia'].fillna(df['Gia'].median())\nprint(int(df.isna().sum().sum()))",
 'Tham số fit scaler nên lấy từ đâu?',['Cả tập test','Chỉ tập huấn luyện','Riêng tập test'],1,'Tập test chỉ được transform.','Lưu quy tắc và số bản ghi bị ảnh hưởng ở mỗi bước.')
]

FINAL = [
 ('-999 được quy ước là thiếu. Trước khi đếm isna() cần gì?',['Thay -999 bằng NA','Sắp xếp','Nhân -1'],0),
 ('df.isna().sum().sum() cho biết gì?',['Số cột','Tổng ô thiếu','Số dòng đủ'],1),
 ('Bảng 4 cột, giữ dòng có ít nhất 3 ô có dữ liệu?',['dropna(thresh=3)','dropna(how="all")','fillna(3)'],0),
 ('Cột giá có ngoại lệ rất lớn. Thống kê nào bền hơn để điền?',['Mean','Median','Max'],1),
 ('Nhận diện "Minh" và " minh " là cùng tên?',['strip và casefold','Chỉ sort','Đổi mã'],0),
 ('drop_duplicates(keep=False) xử lý nhóm trùng ra sao?',['Giữ đầu','Giữ cuối','Loại cả nhóm'],2),
 ('Min–Max của max trên tập fit là?',['0','1','Không xác định'],1),
 ('StandardScaler dùng std với quy ước nào?',['ddof=0','ddof=1','Không dùng std'],0),
]

def esc(x): return html.escape(str(x),quote=True)
def run(code):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(code,{})
    return b.getvalue().rstrip('\n')
def dump(x): return json.dumps(x,ensure_ascii=False)

def playground(code,caption,num,practice=False):
    css='py-playground practice' if practice else 'py-playground'
    return (f'<div class="{css}" data-playground="{num}"><div class="py-toolbar"><span class="py-caption">PANDAS · {esc(caption)}</span>'
            '<div class="py-actions"><button type="button" class="btn py-run">▶ Run</button><button type="button" class="btn py-edit">✎ Sửa code</button>'
            '<button type="button" class="btn py-reset">↺ Khôi phục</button><button type="button" class="btn py-copy">⧉ Copy</button></div></div>'
            f'<pre class="py-preview"><code class="py-highlight">{esc(code)}</code></pre>'
            f'<textarea class="py-editor" aria-label="{esc(caption)}" spellcheck="false" hidden>{esc(code)}</textarea>'
            '<div class="py-output"><div class="py-out-title">Kết quả chạy <span class="py-state">· chưa chạy</span></div>'
            '<pre class="py-result" aria-live="polite">Bấm Run để chạy Pandas trực tiếp.</pre></div></div>')

def build_lecture():
    src=(BASE/'bai-5-bai-giang-tuong-tac.html').read_text(encoding='utf-8')
    md=['# Bài 6 · Làm sạch và chuẩn bị dữ liệu','',f'[Bài giảng tương tác](bai-6-bai-giang-tuong-tac.html) · [Slide PDF](<{PDF}>) · [Quiz](bai-6-quiz-tu-cham.md) · [Bài tập](bai-6-bai-tap-tu-lam.md)','',INTRO,'',
        '| Mục | PDF tr. | Mã Python |','|---|---|---|']
    md += [f'|{i+1:02d}. {x[0]}|{x[1]}|2 ví dụ + 1 thực hành|' for i,x in enumerate(LESSONS)]
    md.append('')
    sections=[]
    for i,(title,pages,theory,ex1,ex2,practice,solution,q,opts,ans,why,note) in enumerate(LESSONS):
        section=[f'<section class="lesson card" id="lesson{i}" data-lesson="{i}"><div class="stephead"><span class="tag">MỤC {i+1:02d}/10</span><span class="pill">PDF tr. {esc(pages)}</span></div>',
            f'<h2>{esc(title)}</h2><p class="lead">{esc(q)}</p><div class="lesson-body">',
            f'<div class="concept-box"><p>{esc(theory[0])}</p></div>']
        section += [f'<p>{esc(p)}</p>' for p in theory[1:]]
        section.append('<div class="visual-flow"><b>Quan sát → quyết định → đối soát</b><p>Kiểm tra dữ liệu gốc, chọn quy tắc có lý do nghiệp vụ, rồi đo tác động sau xử lý.</p></div>')
        md += [f'## MỤC {i+1:02d}/10 · {title} (PDF tr. {pages})','',q,'',f'> 💡 {theory[0]}','']
        for p in theory[1:]: md += [p,'']
        md += ['1. Quan sát dữ liệu gốc.','2. Chọn quy tắc có lý do nghiệp vụ.','3. Đối soát tác động sau xử lý.','']
        for j,code in enumerate([ex1,ex2]):
            caption=f'Ví dụ {j+1:02d} (PDF tr. {pages})'
            out=run(code)
            section += [f'<h3>{esc(caption)}</h3>',playground(code,caption,i*3+j+1),
                f'<details class="hint"><summary>Đối chiếu kết quả {esc(caption)}</summary><pre>{esc(out)}</pre></details>']
            md += [f'### {caption}','','```python',code,'```','','**Kết quả in ra (Output):**','','```text',out,'```','']
        section += [f'<div class="pitfall-box"><b>Lưu ý khi áp dụng</b><p>{esc(note)}</p></div>',
            f'<div class="theory-tip"><b>Thực hành {i+1:02d}</b> · Chạy mã rồi giải thích kết quả.</div>',
            playground(practice,f'Thực hành {i+1:02d} (PDF tr. {pages})',i*3+3,True),
            f'<details class="hint"><summary>💡 Xem lời giải mẫu Thực hành {i+1:02d}</summary><pre><code>{esc(solution)}</code></pre></details>','</div>']
        choices=''.join(f'<label class="choice"><input type="radio" name="gate{i}" value="{j}"><span><b>{chr(65+j)}.</b> {esc(opt)}</span></label>' for j,opt in enumerate(opts))
        section += [f'<div class="checkpoint gate-box"><h3>Kiểm tra trước khi qua mục tiếp theo</h3><p>{esc(q)}</p><div class="choices">{choices}</div><button type="button" class="btn teal" data-check="{i}">✓ Kiểm tra câu trả lời</button><p class="check-result" id="gateMsg{i}" aria-live="polite"></p></div>',
            f'<div class="lesson-footer"><span class="small muted">Hoàn thành câu kiểm tra để mở mục tiếp theo.</span><button type="button" class="btn primary" data-next="{i}" disabled>Tiếp tục →</button></div></section>']
        sections.append('\n'.join(section))
        md += [f'> ⚠️ {note}','','### Thực hành '+f'{i+1:02d}','','```python',practice,'```','',f'> 💡 **Xem lời giải mẫu Thực hành {i+1:02d}:**','','```python',solution,'```','',f'### Kiểm tra mục {i+1:02d}','',q,'']
        md += [f'- [ ] **{chr(65+j)}.** {opt}' for j,opt in enumerate(opts)] + ['']
    finalhtml=''.join(f'<fieldset class="final-item"><legend>{i+1}. {esc(q)}</legend>'+''.join(f'<label class="choice"><input type="radio" name="final{i}" value="{j}"><span><b>{chr(65+j)}.</b> {esc(o)}</span></label>' for j,o in enumerate(opts))+'</fieldset>' for i,(q,opts,_) in enumerate(FINAL))
    src=re.sub(r'<section class="lesson card" id="lesson0".*?(?=<section id="finalLesson")','\n'.join(sections)+'\n',src,flags=re.S)
    src=re.sub(r'(<div id="finalQuestions">).*?(</div>\s*<button id="gradeFinal")',lambda m:m.group(1)+'\n'+finalhtml+'\n  '+m.group(2),src,flags=re.S)
    data=[dict(title=x[0],answer=x[9],why=x[10]) for x in LESSONS]
    src=re.sub(r'const LESSONS = .*?\nconst PROFILE_KEY',
               'const LESSONS = '+dump(data)+';\nconst FINAL = '+dump(FINAL)+';\n\nconst PROFILE_KEY',src,flags=re.S)
    src=src.replace('bai-5-','bai-6-').replace('ds5_','ds6_').replace('B5-','B6-').replace('bai_5_','bai_6_')
    src=src.replace('bai5','bai6')
    src=src.replace('BÀI 05','BÀI 06')
    for a,b in [('Bài 5','Bài 6'),('BÀI 5','BÀI 6'),('Buổi 5','Buổi 6'),('19 trang','34 trang'),('Nhập và lưu trữ dữ liệu với Python','Làm sạch và chuẩn bị dữ liệu')]: src=src.replace(a,b)
    src=re.sub(r'<p>Cuối ca, NeuTech Coffee.*?</p>',f'<p>{esc(INTRO)}</p>',src,count=1)
    src=src.replace("await py.loadPackage('pandas');","await py.loadPackage(['pandas','scikit-learn']);")
    src=src.replace('20 ví dụ có Run','20 ví dụ có Run').replace('10 bài thực hành điền chỗ trống','10 bài thực hành có Run')
    src=src.replace('Bài 6 · Nhập và lưu trữ dữ liệu | NeuTech Coffee','Bài 6 · Làm sạch và chuẩn bị dữ liệu | NeuTech Coffee')
    (OUT/'bai-6-bai-giang-tuong-tac.html').write_text(src,encoding='utf-8')
    md += ['## Kiểm tra tổng kết · 8 câu (đạt từ 7/8)','']
    for i,(q,opts,_) in enumerate(FINAL,1):
        md += [f'### Câu {i}. {q}','']+[f'- [ ] **{chr(65+j)}.** {o}' for j,o in enumerate(opts)]+['']
    md += ['## Chứng nhận','','Hoàn thành 10 mục và đạt ít nhất 7/8 câu tổng kết để cấp PNG. Mã chứng nhận: `B6-[Năm]-[MãHexNgẫuNhiên]`.','',
        '## Đáp án checkpoint','','| Mục | Đáp án | Giải thích |','|---|---|---|']
    md += [f'|{i+1:02d}|{chr(65+x[9])}|{x[10]}|' for i,x in enumerate(LESSONS)]
    md += ['','## Lời giải thực hành','']
    for i,x in enumerate(LESSONS,1): md += [f'### Thực hành {i:02d}','','```python',x[6],'```','']
    md += ['## Đáp án tổng kết','','| Câu | Đáp án |','|---|---|']+[f'|{i+1}|{chr(65+x[2])}|' for i,x in enumerate(FINAL)]
    (OUT/'bai-6-bai-giang-tuong-tac.md').write_text('\n'.join(md)+'\n',encoding='utf-8')

TOPICS=['Nhận diện thiếu','Kiểm kê thiếu','Xử lý thiếu','Phát hiện trùng','Loại trùng','Chuẩn hóa số']
# Topic, question, options, answer, explanation. Ten rows per difficulty tier.
QUIZ=[
('Nhận diện thiếu','Giá trị nào Pandas thường nhận là thiếu?',['None','0','Chuỗi "0"'],0,'None được isna() nhận là thiếu.'),
('Nhận diện thiếu','Mã -999 trong slide là gì?',['Mã sentinel có thể báo thiếu','Luôn là số hợp lệ','Tên cột'],0,'Chỉ coi -999 là thiếu khi nguồn dữ liệu quy định.'),
('Kiểm kê thiếu','Phương thức đánh dấu ô thiếu?',['isna()','drop_duplicates()','std()'],0,'isna() trả Boolean theo ô.'),
('Kiểm kê thiếu','Phương thức đánh dấu ô có dữ liệu?',['notna()','fillna()','mean()'],0,'notna() là phủ định của isna().'),
('Xử lý thiếu','Hàm nào điền giá trị thiếu?',['fillna()','duplicated()','drop_duplicates()'],0,'fillna thay ô thiếu bằng giá trị chỉ định.'),
('Xử lý thiếu','Hàm nào loại hàng thiếu?',['dropna()','isna()','mode()'],0,'dropna loại hàng hoặc cột theo điều kiện.'),
('Phát hiện trùng','Phương thức đánh dấu bản ghi trùng?',['duplicated()','ffill()','min()'],0,'duplicated trả Boolean theo dòng.'),
('Loại trùng','Phương thức loại bản ghi trùng?',['drop_duplicates()','dropna()','fillna()'],0,'drop_duplicates loại theo cột xét.'),
('Chuẩn hóa số','Min–Max mặc định đưa tập fit về khoảng nào?',['[0,1]','[-1,1]','[0,100]'],0,'Min và max của tập fit lần lượt thành 0 và 1.'),
('Chuẩn hóa số','Z-score dùng thống kê nào?',['Mean và std','Min và max','Mode và median'],0,'Z-score=(x−mean)/std.'),
('Nhận diện thiếu','isna() với chuỗi rỗng thông thường cho gì?',['False','True','Lỗi'],0,'Chuỗi rỗng cần quy đổi riêng nếu mang nghĩa thiếu.'),
('Nhận diện thiếu','Vì sao không tự đổi mọi 0 thành NA?',['0 có thể có nghĩa nghiệp vụ','Pandas không hỗ trợ','NA chỉ dùng cho chữ'],0,'Doanh thu 0 có thể là quan sát hợp lệ.'),
('Kiểm kê thiếu','df.isna().sum() cho biết gì?',['Số ô thiếu từng cột','Số ô thiếu từng dòng','Số cột'],0,'sum mặc định theo cột.'),
('Kiểm kê thiếu','Một dòng thiếu 2 ô. Đếm ô thiếu và dòng thiếu lần lượt là?',['2 và 1','1 và 2','2 và 2'],0,'Một dòng có thể chứa nhiều ô thiếu.'),
('Xử lý thiếu','dropna(how="all") xóa dòng nào?',['Thiếu mọi ô','Thiếu ít nhất một ô','Không thiếu ô nào'],0,'how="all" yêu cầu toàn bộ ô thiếu.'),
('Loại trùng','drop_duplicates(keep=False) giữ bản nào trong nhóm trùng?',['Không bản nào','Bản đầu','Bản cuối'],0,'keep=False bỏ mọi bản trong nhóm trùng.'),
('Phát hiện trùng','duplicated() mặc định đánh dấu bản nào?',['Từ bản thứ hai','Bản đầu','Mọi bản'],0,'keep="first" giữ bản đầu.'),
('Phát hiện trùng','"Minh" và " minh " là dạng gì?',['Trùng gần đúng','Trùng chính xác','Ô thiếu'],0,'Cần chuẩn hóa hoa thường và khoảng trắng.'),
('Loại trùng','keep="last" giữ bản nào?',['Bản cuối','Bản đầu','Không bản nào'],0,'keep="last" giữ lần xuất hiện cuối.'),
('Chuẩn hóa số','Z-score có bị giới hạn trong [0,1]?',['Không','Có','Chỉ với số nguyên'],0,'Z-score không có khoảng cố định.'),
('Nhận diện thiếu','Cột Gia=[20,-999,30], -999 là thiếu. Đếm đúng thế nào?',['replace -999 bằng NA rồi isna','isna trực tiếp','Bỏ giá 20'],0,'Sentinel cần quy đổi.'),
('Kiểm kê thiếu','Gia và Khu cùng thiếu ở một dòng. df.isna().sum().sum() là?',['2','1','0'],0,'Đếm hai ô, dù cùng một dòng.'),
('Xử lý thiếu','Bảng 4 cột, muốn xóa dòng thiếu từ 2 ô trở lên?',['dropna(thresh=3)','dropna(thresh=2)','dropna(how="all")'],0,'Cần ít nhất 3 ô có dữ liệu để giữ.'),
('Xử lý thiếu','Giá trị [20,22,100,NA]. Điền bằng median cho giá trị nào?',['22','47,33','100'],0,'Median của ba số là 22.'),
('Phát hiện trùng','Hai dòng khác mã tự sinh nhưng cùng khách, món, ngày. Muốn kiểm tra trùng nên dùng gì?',['subset các cột nghiệp vụ','subset mã tự sinh','Chỉ so vị trí dòng'],0,'Mã tự sinh khác nhau che mất bản ghi trùng.'),
('Phát hiện trùng','Cột tên có "Minh" và " minh ". Bước đầu hợp lý?',['str.strip().str.casefold()','str.len()','sort_values()'],0,'Loại khoảng trắng và thống nhất hoa thường.'),
('Loại trùng','Có A, B, A theo khóa. keep=False còn bao nhiêu bản?',['1','2','3'],0,'Hai bản A đều bị loại, còn B.'),
('Loại trùng','Muốn giữ cập nhật mới nhất trước khi bỏ trùng?',['Sắp theo thời điểm rồi keep="last"','Chỉ dùng keep=False','Xóa cột thời gian'],0,'Thứ tự quyết định bản được giữ.'),
('Chuẩn hóa số','Với min=30,max=100, x=50; Min–Max gần bằng?',['0,29','0,50','0,70'],0,'(50−30)/70≈0,29.'),
('Chuẩn hóa số','StandardScaler kiểm tra std=1 bằng tham số nào?',['ddof=0','ddof=1','axis=1'],0,'Scaler dùng độ lệch chuẩn tổng thể.'),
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
    src=(BASE/'bai-5-quiz-tu-cham.html').read_text(encoding='utf-8')
    src=re.sub(r'const BANK = \[.*?\nconst STORE','const BANK = '+dump(bank)+';\n\nconst STORE',src,flags=re.S)
    src=re.sub(r'const ALL_TOPICS = .*?;','const ALL_TOPICS = '+dump(TOPICS)+';',src)
    options='\n'.join(f'<option value="{esc(t)}">{i+1}. {esc(t)} (5 câu)</option>' for i,t in enumerate(TOPICS))
    src=re.sub(r'(<option value="all">.*?</option>).*?(</select>)',lambda m:m.group(1)+'\n'+options+'\n'+m.group(2),src,count=1,flags=re.S)
    src=src.replace('bai-5-','bai-6-').replace('ds5_','ds6_').replace('bai_5_','bai_6_')
    for a,b in [('Bài 5','Bài 6'),('BÀI 5','BÀI 6'),('CSV và Excel','dữ liệu thiếu, trùng và chuẩn hóa'),('nhập và lưu trữ dữ liệu CSV, Excel','làm sạch và chuẩn bị dữ liệu')]: src=src.replace(a,b)
    src=re.sub(r'<p>Chọn cách đọc tệp,.*?</p>',f'<p>{esc(INTRO)}</p>',src,count=1)
    src=src.replace('Nhập và lưu trữ dữ liệu với Python','Làm sạch và chuẩn bị dữ liệu').replace('(19 trang)','(34 trang)')
    src=src.replace('Bạn đã nắm vững cách đọc và ghi CSV, Excel.','Bạn đã nắm vững các bước làm sạch và chuẩn hóa dữ liệu.')
    src=src.replace('bai_5','bai_6')
    (OUT/'bai-6-quiz-tu-cham.html').write_text(src,encoding='utf-8')
    plain=['# Bài 6 · Quiz tự luyện (30 câu · 100 điểm)','',
        '[Quiz tương tác](bai-6-quiz-tu-cham.html) · [Bài giảng](bai-6-bai-giang-tuong-tac.html)','',
        '10 câu nhận biết × 2đ, 10 câu thông hiểu × 3đ, 10 câu vận dụng × 5đ.','']
    key=['# Bài 6 · Quiz và đáp án','', '[Đề tự luyện](bai-6-quiz-tu-cham.md)','']
    for i,x in enumerate(bank,1):
        block=[f'## Câu {i:02d} · {x["topic"]} · {x["level"]} · {x["points"]}đ','',x['q'],'']
        block += [f'- [ ] **{chr(65+j)}.** {o}' for j,o in enumerate(x['options'])]
        plain += block+['']
        key += block+[f'**Đáp án: {chr(65+x["answer"])}.** {x["why"]}','']
    (OUT/'bai-6-quiz-tu-cham.md').write_text('\n'.join(plain)+'\n',encoding='utf-8')
    (OUT/'bai-6-quiz-dap-an.md').write_text('\n'.join(key)+'\n',encoding='utf-8')

# Each setup is a different hidden test. The solution must use the supplied data.
PRACTICE=[
('Quy đổi sentinel','Nhận diện thiếu','Quy đổi chuỗi rỗng và -999 thành NA rồi đếm ô thiếu.',
 ["s=pd.Series([5,'',None,-999])","s=pd.Series([0,1,-999])","s=pd.Series(['',None,7,''])"],
 "kq=int(s.replace({'':pd.NA,-999:pd.NA}).isna().sum())\nprint(kq)",
 "kq=int(s.replace({'':pd.NA,-999:pd.NA}).isna().sum())\nprint(kq)", 'Dùng replace trước isna().'),
('Đếm toàn bảng','Kiểm kê thiếu','Đếm tổng ô thiếu trong DataFrame.',
 ["df=pd.DataFrame({'Ma':['A','B'],'Gia':[20,None],'Khu':[None,None]})",
  "df=pd.DataFrame({'A':[1,2],'B':[3,4]})",
  "df=pd.DataFrame({'A':[None,None,1],'B':[None,2,3]})"],
 "kq=int(df.isna().sum().sum())\nprint(kq)","kq=int(df.isna().sum().sum())\nprint(kq)",'Cộng số thiếu theo cột rồi cộng lần nữa.'),
('Giữ dòng đủ thông tin','Loại bỏ thiếu','Bảng có ba cột. Đếm số dòng có ít nhất hai ô có dữ liệu.',
 ["df=pd.DataFrame({'A':[1,2,None],'B':[3,None,None],'C':[4,5,6]})",
  "df=pd.DataFrame({'A':[1,None],'B':[2,None],'C':[3,None]})",
  "df=pd.DataFrame({'A':[None,1,2],'B':[3,4,None],'C':[5,None,6]})"],
 "kq=len(df.dropna(thresh=2))\nprint(kq)","kq=len(df.dropna(thresh=2))\nprint(kq)",'thresh là số ô có dữ liệu tối thiểu.'),
('Điền trung vị','Thay thế thiếu','Điền ô thiếu trong cột số bằng trung vị, trả danh sách sau điền.',
 ["s=pd.Series([20,30,None])","s=pd.Series([10,None,100,30])","s=pd.Series([None,5,15])"],
 "kq=s.fillna(s.median()).tolist()\nprint(kq)","kq=s.fillna(s.median()).tolist()\nprint(kq)",'median bền trước ngoại lệ hơn mean.'),
('Điền nhóm phổ biến','Thay thế thiếu','Điền tên khu vực thiếu bằng mode rồi trả danh sách.',
 ["s=pd.Series(['Bắc','Nam','Bắc',None])","s=pd.Series(['Nam',None,'Nam','Bắc'])","s=pd.Series(['Huế','Huế',None])"],
 "kq=s.fillna(s.mode().iloc[0]).tolist()\nprint(kq)","kq=s.fillna(s.mode().iloc[0]).tolist()\nprint(kq)",'mode().iloc[0] lấy giá trị phổ biến đầu tiên.'),
('Điền theo phía trước','Điền theo thứ tự','Dùng giá trị có mặt gần nhất phía trước rồi trả danh sách.',
 ["s=pd.Series([10,None,30])","s=pd.Series([None,2,None,4])","s=pd.Series([1,None,None,5])"],
 "kq=[None if pd.isna(x) else int(x) for x in s.ffill().tolist()]\nprint(kq)",
 "kq=[None if pd.isna(x) else int(x) for x in s.ffill().tolist()]\nprint(kq)",'Giá trị đầu còn thiếu nếu không có phần tử trước.'),
('Đếm bản ghi trùng','Phát hiện trùng','Đếm bản ghi trùng theo Khach và Mon, bỏ qua mã tự sinh.',
 ["df=pd.DataFrame({'Khach':['Minh','Lan','Minh'],'Mon':['Trà','Sữa','Trà']})",
  "df=pd.DataFrame({'Khach':['A','B'],'Mon':['X','Y']})",
  "df=pd.DataFrame({'Khach':['A','A','A'],'Mon':['X','X','X']})"],
 "kq=int(df.duplicated(subset=['Khach','Mon']).sum())\nprint(kq)",
 "kq=int(df.duplicated(subset=['Khach','Mon']).sum())\nprint(kq)",'duplicated mặc định giữ bản đầu.'),
('Giữ bản ghi cuối','Loại trùng','Loại trùng theo Khach sau khi bỏ khoảng trắng và thống nhất hoa thường; giữ bản cuối, trả mã còn lại.',
 ["df=pd.DataFrame({'Ma':['A','B','C'],'Khach':['Minh','Lan',' minh ']})",
  "df=pd.DataFrame({'Ma':['X','Y'],'Khach':['A','a']})",
  "df=pd.DataFrame({'Ma':['P','Q','R'],'Khach':['An','Bình','Chi']})"],
 "df['Key']=df['Khach'].str.strip().str.casefold()\nkq=df.drop_duplicates(subset=['Key'],keep='last')['Ma'].tolist()\nprint(kq)",
 "df['Key']=df['Khach'].str.strip().str.casefold()\nkq=df.drop_duplicates(subset=['Key'],keep='last')['Ma'].tolist()\nprint(kq)",'Chuẩn hóa chuỗi trước khi xét trùng.'),
('Tính Min–Max','Chuẩn hóa số','Fit MinMaxScaler trên dãy điểm, trả giá trị tại vị trí idx làm tròn hai chữ số.',
 ["values=[30,50,70,90,100]; idx=1","values=[0,10,20]; idx=2","values=[5,15,25]; idx=0"],
 "z=MinMaxScaler().fit_transform(pd.DataFrame({'v':values}))[:,0]\nkq=round(float(z[idx]),2)\nprint(kq)",
 "z=MinMaxScaler().fit_transform(pd.DataFrame({'v':values}))[:,0]\nkq=round(float(z[idx]),2)\nprint(kq)",'Min và max được học từ dãy đã cho.'),
('Tính Z-score','Chuẩn hóa số','Fit StandardScaler trên dãy điểm, trả z-score tại idx làm tròn hai chữ số.',
 ["values=[30,50,70,90,100]; idx=0","values=[0,10,20]; idx=1","values=[10,20,30,40]; idx=3"],
 "z=StandardScaler().fit_transform(pd.DataFrame({'v':values}))[:,0]\nkq=round(float(z[idx]),2)\nprint(kq)",
 "z=StandardScaler().fit_transform(pd.DataFrame({'v':values}))[:,0]\nkq=round(float(z[idx]),2)\nprint(kq)",'StandardScaler dùng std với ddof=0.'),
]

IMPORTS='import pandas as pd\nfrom sklearn.preprocessing import MinMaxScaler, StandardScaler\n'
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
    plain=['# Bài 6 · Bài tập tự làm (10 bài · 100 điểm)','',
           '[Bài tập tương tác](bai-6-bai-tap-tu-lam.html) · [Bài giảng](bai-6-bai-giang-tuong-tac.html)','',
           'Mỗi bài 10 điểm. Dùng dữ liệu được cung cấp; không ghi cố định kết quả.','']
    key=['# Bài 6 · Bài tập và lời giải','', '[Đề tự luyện](bai-6-bai-tap-tu-lam.md)','']
    for i,(title,group,desc,setups,solution,starter,hint) in enumerate(PRACTICE,1):
        cases=[]
        for setup in setups:
            value,out=execute_task(setup,solution)
            cases.append({'setup':IMPORTS+setup,'verify':'','expected':{'kq':value,'__output__':out}})
        t={'id':f'p{i:02d}','title':title,'group':group,'mode':'Tự viết mã','desc':desc,
           'reqs':['Lưu kết quả vào kq và in bằng print(kq).','Dùng dữ liệu đã cho, không ghi cố định đáp án.'],
           'sampleOut':cases[0]['expected']['__output__'],'hint':hint,
           'starter':IMPORTS+setups[0]+'\n'+MARKER+'\n\n# Viết mã tại đây\n',
           'solution':solution,'criteria':[{'field':'kq','label':'Giá trị kq','points':6},
                                             {'field':'__output__','label':'Kết quả in','points':4}],
           'testcases':cases}
        tasks.append(t)
        plain += [f'## Bài {i:02d} · {title} (10 điểm)','',desc,'',
                  'Yêu cầu: lưu kết quả vào `kq`, in bằng `print(kq)`.','',
                  '**Dữ liệu mẫu:**','','```python',IMPORTS+setups[0],'```','']
        key += [f'## Bài {i:02d} · {title}','',desc,'',f'**Gợi ý:** {hint}','','```python',IMPORTS+setups[0]+'\n'+solution,'```','',
                f'**Đầu ra mẫu:** `{cases[0]["expected"]["__output__"]}`','']
    src=(BASE/'bai-5-bai-tap-tu-lam.html').read_text(encoding='utf-8')
    src=re.sub(r'const TASKS = \[.*?\nconst \$ =',
               lambda _:'const TASKS = '+dump(tasks)+';\n\nconst $ =',src,flags=re.S)
    src=src.replace('bai-5-','bai-6-').replace('ds5_','ds6_').replace('bai_5_','bai_6_')
    for a,b in [('Bài 5','Bài 6'),('BÀI 5','BÀI 6'),('bài 5','bài 6')]: src=src.replace(a,b)
    src=src.replace("await py.loadPackage('pandas');","await py.loadPackage(['pandas','scikit-learn']);")
    src=src.replace('HỌC LIỆU TƯƠNG TÁC · CSV VÀ EXCEL','HỌC LIỆU TƯƠNG TÁC · LÀM SẠCH DỮ LIỆU')
    src=src.replace('<p>5 bài điền mã và 5 bài tự viết cho NeuTech Coffee.</p>',f'<p>{esc(INTRO)}</p>')
    src=src.replace('5 bài điền chỗ trống (...)','10 bài tự viết mã').replace('5 bài tự viết theo yêu cầu','3 bộ kiểm thử mỗi bài')
    src=src.replace('Nhập và lưu trữ dữ liệu với Python','Làm sạch và chuẩn bị dữ liệu')
    src=src.replace('neu_bai5_','neu_bai6_').replace('bai_5','bai_6')
    src=src.replace('bai5','bai6')
    src=src.replace('Bộ học liệu CSV và Excel','Bộ học liệu làm sạch và chuẩn bị dữ liệu')
    (OUT/'bai-6-bai-tap-tu-lam.html').write_text(src,encoding='utf-8')
    (OUT/'bai-6-bai-tap-tu-lam.md').write_text('\n'.join(plain)+'\n',encoding='utf-8')
    (OUT/'bai-6-bai-tap-dap-an.md').write_text('\n'.join(key)+'\n',encoding='utf-8')
    return tasks

def update_portal():
    readme=ROOT/'README.md'
    s=readme.read_text(encoding='utf-8')
    links='\n'.join(f'    - [bai-6-{name}](lectures/lecture-6/bai-6-{name}) · {label}' for name,label in [
        ('bai-giang-tuong-tac.html','Bài giảng tương tác'),('bai-giang-tuong-tac.md','Bài giảng Markdown'),
        ('quiz-tu-cham.html','Quiz tự chấm'),('quiz-tu-cham.md','Đề quiz'),('quiz-dap-an.md','Đáp án quiz'),
        ('bai-tap-tu-lam.html','Bài tập tự chấm'),('bai-tap-tu-lam.md','Đề bài tập'),('bai-tap-dap-an.md','Lời giải bài tập')])
    if 'bai-6-bai-giang-tuong-tac.html' not in s:
        s=re.sub(r'(  - `lecture-6/`:[^\n]*)(\n)',lambda m:m.group(1)+m.group(2)+links+'\n',s,count=1)
    s=s.replace('`lecture-6/` (PDF)','`lecture-6/` (HTML, MD, PDF)')
    readme.write_text(s,encoding='utf-8')
    portal=ROOT/'index.html'
    s=portal.read_text(encoding='utf-8')
    start=s.index('          week: 6,')
    end=s.index('\n        },',start)
    block=s[start:end]
    block=block.replace("activity: 'Slide Bài 6 (PDF) & Luyện tập trắc nghiệm 6'","activity: 'Luyện tập trắc nghiệm 6 & 10 bài thực hành tự chấm'")
    block=re.sub(r"\n          statusLabel: .*?\n          hasMaterials: false", "\n          hasMaterials: true,\n          materials: [\n            { title: 'Bài giảng tương tác · Làm sạch dữ liệu', url: 'lectures/lecture-6/bai-6-bai-giang-tuong-tac.html', icon: '📖', primary: true },\n            { title: 'Bài tập tự làm (100đ)', url: 'lectures/lecture-6/bai-6-bai-tap-tu-lam.html', icon: '✍️' },\n            { title: 'Quiz tự chấm (100đ)', url: 'lectures/lecture-6/bai-6-quiz-tu-cham.html', icon: '📝' }\n          ]",block)
    s=s[:start]+block+s[end:]
    s=s.replace('Đã có học liệu (5)','Đã có học liệu (6)')
    portal.write_text(s,encoding='utf-8')

if __name__=='__main__':
    build_lecture()
    build_quiz()
    tasks=build_practice()
    update_portal()
    print(f'Generated 8 files; {len(LESSONS)} lessons, {len(QUIZ)} quiz items, {len(tasks)*3} practice testcases')

