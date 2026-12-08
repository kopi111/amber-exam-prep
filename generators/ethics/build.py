import json, random
from collections import Counter
exec(open('topics.py').read())
ns={}
src=''.join(open(f).read() for f in ['q1.py','q2.py','q3.py','q4.py','q5.py'])
exec(src, ns)
QS=ns['QS']
exec(open('patch.py').read())
for k,(nc,ws) in P.items():
    t,sc,q,c,w,e=QS[k]; w=list(w)
    for wi,txt in ws.items(): w[wi]=txt
    QS[k]=(t,sc,q,nc or c,w,e)
rng=random.Random(20261207)
pos=[i%4 for i in range(len(QS))]; rng.shuffle(pos)
out=[]
for i,(t,s,q,c,w,e) in enumerate(QS):
    wr=list(w); rng.shuffle(wr)
    opts=wr[:]; opts.insert(pos[i],c)
    out.append({"id":f"et-{i+1:03d}","topic":t,"scenario":s,"question":q,"options":opts,"answer":pos[i],"explanation":e})
bank={"id":"ethics","name":"AI Ethics & Responsible AI","examDate":"2026-12-07","examTime":"1:30 PM – 3:30 PM","topics":TOPICS,"questions":out}
json.dump(bank,open('/home/kopi/projects/amber-exam-prep/app/assets/banks/ethics.json','w'),ensure_ascii=False,indent=1)
