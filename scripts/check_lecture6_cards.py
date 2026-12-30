"""Render lecture 6's three PNG layouts in headless Chrome for visual review."""
from pathlib import Path
import base64, re, subprocess, tempfile

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'lectures/lecture-6'
CHROME=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
DEST=Path(tempfile.gettempdir())/'lecture6-card-check'
DEST.mkdir(exist_ok=True)

PROOFS={
 'lecture': (DIR/'bai-6-bai-giang-tuong-tac.html',
    "renderCertificate({fullName:'Nguyễn Văn An',studentId:'112600001',classCode:'KHDL_01',date:new Date().toISOString(),score:8,id:'B6-2026-A1B2C3'}); window.__proof=document.getElementById('certCanvas').toDataURL('image/png');"),
 'quiz': (DIR/'bai-6-quiz-tu-cham.html',
    "answers=Object.fromEntries(BANK.map((q,i)=>[i,q.answer])); gradedTopics=Object.fromEntries(ALL_TOPICS.map(t=>[t,true])); student={fullName:'Nguyễn Văn An',studentId:'112600001',classCode:'KHDL_01'}; HTMLAnchorElement.prototype.click=function(){window.__proof=this.href}; downloadImageReport();"),
 'practice': (DIR/'bai-6-bai-tap-tu-lam.html',
    "state=Object.fromEntries(TASKS.map(t=>[t.id,{code:t.starter,grade:{signature:t.starter,points:10}}])); profile={fullName:'Nguyễn Văn An',studentId:'112600001',classCode:'KHDL_01'}; HTMLCanvasElement.prototype.toBlob=function(cb){window.__proof=this.toDataURL('image/png');cb(null)}; exportPNG();"),
}

for name,(source,setup) in PROOFS.items():
    page=source.read_text(encoding='utf-8')
    proof=("\ntry {"+setup+";const im=document.createElement('img');im.id='card-proof';im.src=window.__proof;document.body.appendChild(im)}"
           "catch(e){document.body.setAttribute('data-card-error',String(e))}\n")
    if name=='practice':
        page=page.replace('})();\n</script>',proof+'})();\n</script>')
    else:
        page=page.replace('</script>',proof+'</script>')
    temp=DIR/f'.card-check-{name}.html'
    temp.write_text(page,encoding='utf-8')
    try:
        with tempfile.TemporaryDirectory(prefix='lecture6_chrome_') as profile_dir:
            assert Path(profile_dir).resolve().parent==Path(tempfile.gettempdir()).resolve()
            result=subprocess.run([str(CHROME),'--headless=new','--disable-gpu','--no-sandbox','--disable-extensions',
                '--user-data-dir='+profile_dir,'--virtual-time-budget=3000','--dump-dom',temp.as_uri()],
                capture_output=True,timeout=35)
        dom=result.stdout.decode('utf-8',errors='replace')
        error=re.search(r'data-card-error="([^"]+)',dom)
        if error: raise RuntimeError(f'{name}: {error.group(1)}')
        match=re.search(r'<img id="card-proof" src="data:image/png;base64,([A-Za-z0-9+/=]+)"',dom)
        if not match: raise RuntimeError(f'{name}: PNG data not found in rendered page ({result.returncode})')
        target=DEST/f'{name}.png'
        target.write_bytes(base64.b64decode(match.group(1)))
        print(name,target,len(match.group(1)))
    finally:
        temp.unlink(missing_ok=True)
