import sys,glob,json
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot, replay
files=[f for f in sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz')) if '1797504921' not in f]
E_cls=[v for v in vars(bot).values() if isinstance(v,type) and hasattr(v,'allowed')][0]
orig=E_cls.allowed
H=[0]
def al(s,cfg,slug,now,n=None):
    if not orig(s,cfg,slug,now,n): return False
    if H[0]>0 and bot.category(slug)!="sports":
        ev=s.meta.get(slug)
        if ev and 0<ev-now<H[0]*3600: return False
    return True
E_cls.allowed=al
ARMS=('active_only','x_ao_sz2','champion','base','x_fav80')
h=len(files)//2
for hh in (0,6,24,72):
    H[0]=hh; pf=[]
    for f in files:
        res=replay.replay([f],'/home/user/pm-us-paper-lab/arms.json').results()
        pf.append({k:res[k]['pnl'] for k in ARMS if k in res})
    for a in ARMS:
        x=[p.get(a,0) for p in pf]
        print(hh,a,'ALL %.1f TRAIN %.1f TEST %.1f worst %.1f'%(sum(x),sum(x[:h]),sum(x[h:]),min(x)),flush=True)
