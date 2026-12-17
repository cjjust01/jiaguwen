"""python search.py inventory.sqlite [查询图像的完整库内路径]"""
import sqlite3,sys,pathlib,heapq
db=sqlite3.connect(pathlib.Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True)
view='select path,sha256,bits from images join features using(path) '
if len(sys.argv)>2:
    row=db.execute(view+'where path=?',(sys.argv[2],)).fetchone()
else:
    row=db.execute(view+"where status='undeciphered' and bits!=? order by path limit 1",('0'*64,)).fetchone()
if not row:
    sys.exit('未找到字形，请核对路径及数据库版本')
name,digest,code=row
print('查询',name)
print('距离 / 256 · 仅形似，排除同哈希，不代表释读概率')
def candidates():
    seen=set()
    for p,h,b in db.execute(view+"where status='deciphered' order by path"):
        if h==digest or h in seen or int(b,16)==0:
            continue
        seen.add(h)
        yield (int(code,16)^int(b,16)).bit_count(),p
for score,p in heapq.nsmallest(10,candidates()):
    print(score,p)
