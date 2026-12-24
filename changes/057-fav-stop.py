# usage: python3 057-fav-stop.py main_repo databranch_dir ; fav stop-loss prototype by wrapping Engine._fav (no bot.py change)
import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob(sys.argv[2]+'/rec/*.jsonl.gz'))
STOP={}   # arm -> stop distance (0 = off)
PEN=[0]
_orig=bot.Engine._fav
def _fav(s,n,c,b,sn,now):
    _orig(s,n,c,b,sn,now)
    st=STOP.get(n,0); op=s.sw[n].get(sn.slug)
    if st and op and not op.get("done") and not op.get("stopped") and "side" in op:
        k=op["side"]; q=b.pos.get(k,0)
        if q<=0: return
        if "e" not in op: op["e"]=b.mcash.get(k,0)/-q if q else 0   # avg entry incl fee approx
        bid=sn.bid if k==sn.slug else 1-sn.ask
        if bid>=0.98 or bid<=0.02 and False: return
        if bid<=op["e"]-st:
            p=max(0.01,bid-c["sw_slip"]-0.01*PEN[0]); b.taker(k,"SELL_LONG",round(p,4),q); op["stopped"]=True
bot.Engine._fav=_fav
V={"f85_ctl":("x_fav85",0),"f80_ctl":("x_fav80",0),"dip_ctl":("x_fav_dip",0)}
for s_ in (0.10,0.15,0.20,0.30):
    for a,t in (("f85","x_fav85"),("f80","x_fav80"),("dip","x_fav_dip")): V[f"{a}_st{int(s_*100)}"]=(t,s_)
A={a["name"]:a for a in bot.load_arms("%s/arms.json"%sys.argv[1])}
arms=[]
for k,(t,s_) in V.items(): arms.append({"name":k,"params":dict(A[t]["params"])})
def run(f):
    out={}
    for pen in (0,1):
        PEN[0]=pen; eng=None
        for k,(t,s_) in V.items(): STOP[k]=s_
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
        if eng is None: continue
        r=eng.results()
        for k in V: out[(pen,k)]=(r[k]["pnl"],r[k]["fills"],r[k]["fees"],r[k]["per_market"])
    return out
if __name__=="__main__":
    with Pool(4) as p: R=p.map(run,files)
    R=[r for r in R if r]
    h=len(R)//2; random.seed(1)
    print("files",len(R),"train",h,"test",len(R)-h)
    for pen in (0,1):
        print("PENALTY +1tick on stop" if pen else "NO PENALTY")
        for k in V:
            b=k.split("_")[0]; P_=[r[(pen,k)][0] for r in R]; c=[r[(pen,b+"_ctl")][0] for r in R]
            d=[a-x for a,x in zip(P_[h:],c[h:])]
            bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
            print(f"{k:9s} TRAIN {sum(P_[:h]):+7.2f} TEST {sum(P_[h:]):+7.2f} worstTEST {min(P_[h:]):+6.2f} fills {sum(r[(pen,k)][1] for r in R[h:])} dTEST {sum(d):+7.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}]")
