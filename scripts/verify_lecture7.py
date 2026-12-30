"""Check lecture 7 content counts, Python results, and local links."""
from collections import Counter
from pathlib import Path
import json, re
import create_lecture7 as c

root=Path(__file__).resolve().parents[1]
folder=root/'lectures/lecture-7'
names=[
 'bai-giang-tuong-tac.html','bai-giang-tuong-tac.md',
 'quiz-tu-cham.html','quiz-tu-cham.md','quiz-dap-an.md',
 'bai-tap-tu-lam.html','bai-tap-tu-lam.md','bai-tap-dap-an.md']
assert all((folder/('bai-7-'+name)).is_file() for name in names)
lecture=(folder/'bai-7-bai-giang-tuong-tac.html').read_text(encoding='utf-8')
lecture_md=(folder/'bai-7-bai-giang-tuong-tac.md').read_text(encoding='utf-8')
quiz=(folder/'bai-7-quiz-tu-cham.html').read_text(encoding='utf-8')
practice=(folder/'bai-7-bai-tap-tu-lam.html').read_text(encoding='utf-8')
bank=json.loads(re.search(r'const BANK = (\[.*\]);',quiz).group(1))
tasks=json.loads(re.search(r'const TASKS = (\[.*\]);',practice).group(1))
assert len(bank)==30 and sum(q['points'] for q in bank)==100
assert Counter(q['points'] for q in bank)=={2:10,3:10,5:10}
assert all(0<=q['answer']<len(q['options']) for q in bank)
assert Counter(q['topic'] for q in bank)=={t:5 for t in c.TOPICS}
assert len(re.findall(r'id="lesson\d+"',lecture))==10
assert len(re.findall(r'class="checkpoint gate-box"',lecture))==10
assert len(re.findall(r'<fieldset class="final-item"',lecture))==8
assert len(re.findall(r'class="py-playground"',lecture))==20
assert len(re.findall(r'class="py-playground practice"',lecture))==10
assert lecture_md.count('## MỤC ')==10
assert len(tasks)==10 and [t['id'] for t in tasks]==[f'p{i:02d}' for i in range(1,11)]
assert all(sum(x['points'] for x in t['criteria'])==10 for t in tasks)
assert all(len(t['testcases'])==3 for t in tasks)

examples=0
for x in c.LESSONS:
    for code in [x['ex1'], x['ex2']]:
        expected=c.run(code)
        assert f'```text\n{expected}\n```' in lecture_md
        examples+=1
assert len(re.findall(r'class="py-playground practice"[^>]+data-expected="',lecture))==10
checks=0
for task in tasks:
    for case in task['testcases']:
        scope={}
        exec(case['setup'],scope)
        from contextlib import redirect_stdout
        from io import StringIO
        output=StringIO()
        with redirect_stdout(output): exec(task['solution'],scope)
        assert scope['kq']==case['expected']['kq']
        assert output.getvalue().rstrip('\n')==case['expected']['__output__']
        checks+=1

index=(root/'index.html').read_text(encoding='utf-8')
for rel in re.findall(r"url: '(lectures/lecture-7/[^']+)'",index):
    assert (root/rel).is_file(),rel
assert 'hasMaterials: true' in index[index.index('week: 7,'):index.index('week: 8,')]
assert 'Đã có học liệu (7)' in index
assert 'BÀI 06' not in lecture
assert all('bai6' not in s and 'bai_6' not in s and 'ds6_' not in s for s in [lecture,quiz,practice])
print(f'OK: {examples}/20 runnable examples, {checks}/30 practice assertions, 30 quiz questions, 10 lessons, 8 links')
