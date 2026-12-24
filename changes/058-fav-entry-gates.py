# usage: python3 058-fav-entry-gates.py main_repo databranch_dir ; fav entry gates: fav_max cap (existing param) + spread gate (wrapper, no bot.py change)
import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob(sys.argv[2]+'/rec/*.jsonl.gz'))
SPR={}
_orig=bot.Engine._fav
def _fav(s,n,c,b,sn,now):
    g=SPR.get(n,0)
    if g and sn.slug not in s.sw[n] and (sn.ask-sn.bid)>g: return
    _orig(s,n,c,b,sn,now)
bot.Engine._fav=_fav
A={a["name"]:a for a in bot.load_arms("%s/arms.json"%sys.argv[1])}
V={}
for a,t in (("f85","x_fav85"),("f80","x_fav80"),("dip","x_fav_dip")):
    V[a+"_ctl"]=(t,{},0)
    for m in (0.90,0.93,0.95,0.97): V[f"{a}_max{int(m*100)}"]=(t,{"fav_max":m},0)
    for g in (0.02,0.03,0.05): V[f"{a}_spr{int(g*100)}"]=(t,{},g)
arms=[]
for k,(t,pp,g) in V.items():
    p=dict(A[t]["params"]); p.update(pp); arms.append({"name":k,"params":p}); SPR[k]=g
def run(f):
    eng=None
    with gzip.open(f,'rt') as fh:
        try:
            for line in fh:
                try:e=json.loads(line)
                except Exception:break
                if e["k"]=="meta":
                    if eng is None: eng=bot.Engine(arms,e["m"])
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        except EOFError: pass
    if eng is None: return None
    r=eng.results(); return {k:(r[k]["pnl"],r[k]["fills"],r[k]["fees"]) for k in V}
if __name__=="__main__":
    with Pool(4) as p: R=p.map(run,files)
    R=[r for r in R if r]; h=len(R)//2; random.seed(1)
    print("files",len(R),"train",h,"test",len(R)-h)
    for k in V:
        b=k.split("_")[0]; P_=[r[k][0] for r in R]; c=[r[b+"_ctl"][0] for r in R]
        d=[a-x for a,x in zip(P_[h:],c[h:])]
        bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
        print(f"{k:9s} TRAIN {sum(P_[:h]):+7.2f} TEST {sum(P_[h:]):+7.2f} worstTEST {min(P_[h:]):+6.2f} fillsTEST {sum(r[k][1] for r in R[h:])} dTEST {sum(d):+7.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}]")
