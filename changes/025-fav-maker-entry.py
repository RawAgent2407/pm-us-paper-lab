import sys,glob,json
sys.path.insert(0,'.')
from importlib.machinery import SourceFileLoader as _L; _m=_L("fm","changes/025-fav-maker-entry-harness.py").load_module(); from fm import *
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
arms=[{"name":"x_fav85","params":{"mode":"fav","fav_th":0.85,"max_daily_loss_usd":15.0}},
{"name":"x_fav80","params":{"mode":"fav","fav_th":0.80,"max_daily_loss_usd":15.0}},
{"name":"x_fav90","params":{"mode":"fav","fav_th":0.90,"max_daily_loss_usd":15.0}}]
for th in (0.75,0.80,0.85,0.90):
    arms.append({"name":f"fm{int(th*100)}","params":{"mode":"fav","fav_th":th,"max_daily_loss_usd":15.0,"fav_maker":True}})
R={}
for f in files:
    e=mk(arms,f)
    if e: R[f.split('/')[-1]]={n:(v['pnl'],v['fills'],v['volume']) for n,v in e.results().items()}
json.dump(R,open('R1.json','w'))
names=[a['name'] for a in arms]; ks=sorted(R); h=len(ks)//2
for nm,sub in (('TRAIN',ks[:h]),('TEST',ks[h:])):
    print(nm,len(sub))
    for n in names:
        p=[R[k][n][0] for k in sub]; print(' ',n,round(sum(p),2),'fills',sum(R[k][n][1] for k in sub),'worst',round(min(p),2))
