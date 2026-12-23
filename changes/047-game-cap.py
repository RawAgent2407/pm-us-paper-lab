import sys, json, gzip, glob, random, re
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob(sys.argv[2]+'/rec/*.jsonl.gz'))
_orig=bot.strategy
bot.BASE["game_cap_usd"]=0
def gkey(slug):
    m=re.match(r'^[a-z]+-(.*?\d{4}-\d{2}-\d{2})',slug)
    return m.group(1) if m else None
def strat(cfg,s,pos,expo,allowed):
    out=_orig(cfg,s,pos,expo,allowed)
    cap=cfg.get("game_cap_usd",0)
    if cap and any(o.side=="BUY_LONG" for o in out):
        g=gkey(s.slug)
        if g is not None:
            cost=0.0
            for k,q in pos.items():
                if q>0 and k!=s.slug and gkey(k)==g: cost+=q*LB.get(k,0)
            cost+=pos.get(s.slug,0)*s.bid
            if cost>=cap: out=[o for o in out if o.side!="BUY_LONG"]
    return out
LB={}
bot.strategy=strat
class P(bot.Paper):
    pen=0
    def _fill(s,o,q):
        if s.pen and o.side=="BUY_LONG": o=bot.Order(o.slug,o.side,round(o.price+.01,3),o.qty)
        super()._fill(o,q)
BASES={"ao":dict(min_recent_trades=3),"base":{}}
V={}
for b,p in BASES.items():
    V[b]=dict(p)
    for c in (5,7.5,10,12.5,15): V[f"{b}_c{c}"]=dict(p,game_cap_usd=c)
arms=[{"name":k,"params":v} for k,v in V.items()]
def run(f):
    out={}
    for pen in (0,1):
        eng=None;last=0
        with gzip.open(f,'rt') as fh:
          try:
            for line in fh:
                try:e=json.loads(line)
                except Exception:break
                if e["k"]=="meta":
                    if eng is None:
                        eng=bot.Engine(arms,e["m"])
                        for a in arms:
                            p=P();p.pen=pen;eng.b[a["name"]]=p;p.fill_cb=(lambda o,q,_n=a["name"]:eng._on_fill(_n,o,q))
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b":
                    LB.update({}) 
                    eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                    LB[e["s"]]=e["b"]
                    if e["t"]-last>=30:last=e["t"];eng.tick()
                elif e["k"]=="t":eng.trade(e["s"],e["p"],e["q"],e["t"])
          except EOFError: pass
        r=eng.results()
        for k in V: out[(pen,k)]=(r[k]["pnl"],r[k]["fills"],r[k]["fees"],r[k]["per_market"],r[k]["halted"])
    return out
if __name__=="__main__":
    with Pool(4) as p: R=p.map(run,files)
    h=len(files)//2; random.seed(1)
    print("files",len(files),"train",h)
    for pen in (0,1):
        print("PENALTY" if pen else "NO PENALTY")
        for k in V:
            b=k.split("_c")[0]
            P_=[r[(pen,k)][0] for r in R]; c=[r[(pen,b)][0] for r in R]
            d=[x-y for x,y in zip(P_[h:],c[h:])]
            bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
            pm={}
            for r in R[h:]:
                for m,v in r[(pen,k)][3].items(): pm[m]=pm.get(m,0)+v
                for m,v in r[(pen,b)][3].items(): pm[m]=pm.get(m,0)-v
            top=sorted(pm.values())
            print(f"{k:10s} TRAIN {sum(P_[:h]):+7.2f} TEST {sum(P_[h:]):+7.2f} worst {min(P_[h:]):+.2f} fills {sum(r[(pen,k)][1] for r in R[h:])} dTEST {sum(d):+.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}] exbest {sum(d)-top[-1]:+.2f}")
