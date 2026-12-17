"""Python 3.10+ · python study.py [inventory.sqlite]"""
import sqlite3,sys,collections,pathlib
db=sqlite3.connect(':memory:')
db.executescript(pathlib.Path(__file__).with_name('oracle.sql').read_text(encoding='utf8'))
rows=db.execute('select id,plate,excerpt from examples order by id').fetchall()
# A 为对贞练习，B 为有意选择的卬相关语料。仅测未标补的片段末字。
cases=[(i,p,t[:-1],t[-1]) for i,p,t in rows if '[' not in t and len(t)>1]
def predict(values):
    top=collections.Counter(values).most_common(2)
    if not top or len(top)==2 and top[0][1]==top[1][1]:
        return None
    return top[0][0]
for mode in ('全局众数','同前字','同前两字'):
    hits=skips=0
    for i,p,prefix,answer in cases:
        k={'全局众数':0,'同前字':1,'同前两字':2}[mode]
        # 同一著录全部剔除，缀合号按组合处理。未知重出未核。
        votes=[b for j,q,x,b in cases if q!=p and (not k or len(prefix)>=k and x.endswith(prefix[-k:]))]
        guess=predict(votes)
        print(mode,i,p,prefix+'□',guess or '弃答',answer)
        hits+=guess==answer
        skips+=guess is None
    print('汇总',mode,'样本',len(cases),'著录',len(set(r[1] for r in cases)),'命中',hits,'误答',len(cases)-hits-skips,'弃答',skips)
if len(sys.argv)>1:
    a=sqlite3.connect(pathlib.Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True)
    print('两区共享的不同文件哈希数',a.execute("""select count(*) from
    (select sha256 from images where status='deciphered' intersect
     select sha256 from images where status='undeciphered')""").fetchone()[0])
    print('未释区与已释区字节完全相同的例子，优先排查标签冲突，不作释读结论')
    for r in a.execute("""select u.path,d.path from images u join images d on u.sha256=d.sha256
        where u.status='undeciphered' and d.status='deciphered' order by u.path,d.path limit 20"""):
        print(*r)
