"""python review.py HUST-OBC.zip X1850.csv  · 仅本机生成核对图版"""
import base64,csv,hashlib,html,sys,zipfile,pathlib
def make(z,rows):
    out=['''<!doctype html><meta charset="utf-8"><title>X/1850 | 逐图校勘</title>
<style>body{background:#faf7ee;color:#233f39;margin:4%;font:16px/1.6 system-ui}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px}article{break-inside:avoid;background:white;padding:16px;border-top:3px solid #39665e;overflow-wrap:anywhere}img{object-fit:contain;width:48%;height:160px}small{display:block;color:#834a32}input{width:90%;padding:8px}</style>
<h1>X / 1850　逐图校勘</h1><p>左侧为待核图，右侧为已释区最近邻首例。按距组中心从近到远排序。并列时首例无优先权。先检查裁边、残缺和方向，再比构件，最后回查著录。图片仅供本地查阅。</p>
<p>来源 Wang 等，HUST-OBC v3，doi:10.6084/m9.figshare.25040543.v3，CC BY-NC 4.0。图片未改动，浏览器等比显示。</p><main>''']
    assert len(rows)==61
    for r in sorted(rows,key=lambda r:int(r['距中心'])):
        p='HUST-OBC/undeciphered/X/1850/'+r['图名']
        b=z.read(p)
        if hashlib.sha256(b).hexdigest()!=r['SHA256']:raise ValueError(p)
        q=r['首例路径']
        if not q.startswith('HUST-OBC/deciphered/'):raise ValueError(q)
        out.append('<article><b>'+html.escape(r['图名'])+'</b><br>')
        for raw in (b,z.read(q)):
            mime='png' if raw.startswith(b'\\x89PNG') else 'jpeg'
            out.append('<img src="data:image/'+mime+';base64,'+base64.b64encode(raw).decode()+'">')
        out.append('<small>距中心 %d · 距右图 %d / 256 · 并列 %d</small>'%tuple(int(r[k]) for k in ('距中心','已释最近距离','并列数'))+html.escape(q)+'</article>')
    return ''.join(out)+'</main>'
if __name__=='__main__':
    with zipfile.ZipFile(sys.argv[1]) as z,open(sys.argv[2],encoding='utf-8-sig') as f:
        pathlib.Path('X1850-local.html').write_text(make(z,list(csv.DictReader(f))),encoding='utf-8')
