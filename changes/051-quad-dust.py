import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob(sys.argv[2]+'/rec/*.jsonl.gz'))
_orig=bot.strategy
bot.BASE["ssz_s0"]=0;bot.BASE["ssz_pow"]=1;bot.BASE["tag"]=None
def strat(cfg,s,pos,expo,allowed):
    out=_orig(cfg,s,pos,expo,allowed)
    s0=cfg.get("ssz_s0",0)
    if s0:
        m=min(1.0,(s.ask-s.bid)/s0)**cfg["ssz_pow"]; r=[]
        for o in out:
            if o.side=="BUY_LONG":
                q=int(o.qty*m)
                if q<1: continue
                o=bot.Order(o.slug,o.side,o.price,q)
            r.append(o)
        out=r
    return out
bot.strategy=strat
class P(bot.Paper):
    pen=0
    def _fill(s,o,q):
        if s.pen and o.side=="BUY_LONG": o=bot.Order(o.slug,o.side,round(o.price+.01,3),o.qty)
        super()._fill(o,q)
BASES={"champ":dict(skip_live=True,min_spread=.02),"ao":dict(min_recent_trades=3),"base":{}}
VAR={"ctl":{},"p2s05":dict(ssz_s0=.05,ssz_pow=2),"p2s08":dict(ssz_s0=.08,ssz_pow=2),"p3s05":dict(ssz_s0=.05,ssz_pow=3),"p2s04":dict(ssz_s0=.04,ssz_pow=2),"p2s06":dict(ssz_s0=.06,ssz_pow=2)}
V={f"{b}_{v}":dict(p,**q) for b,p in BASES.items() for v,q in VAR.items()}
arms=[{"name":k,"params":dict(v,tag=k)} for k,v in V.items()]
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
                    eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                    if e["t"]-last>=30:last=e["t"];eng.tick()
                elif e["k"]=="t":eng.trade(e["s"],e["p"],e["q"],e["t"])
          except EOFError: pass
        r=eng.results()
        for k in V: out[(pen,k)]=(r[k]["pnl"],r[k]["fills"],r[k]["fees"],r[k]["per_market"])
    return out
if __name__=="__main__":
    with Pool(4) as p: R=p.map(run,files)
    h=len(files)//2; random.seed(1)
    print("files",len(files),"train",h,"test",len(files)-h)
    for pen in (0,1):
        print("PENALTY +1tick" if pen else "NO PENALTY")
        for k in V:
            b=k.split("_")[0]; P_=[r[(pen,k)][0] for r in R]; c=[r[(pen,b+"_ctl")][0] for r in R]
            d=[a-x for a,x in zip(P_[h:],c[h:])]
            bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
            pm={}
            for r in R[h:]:
                for m,v in r[(pen,k)][3].items(): pm[m]=pm.get(m,0)+v
                for m,v in r[(pen,b+"_ctl")][3].items(): pm[m]=pm.get(m,0)-v
            top=sorted(pm.values())
            print(f"{k:12s} TRAIN {sum(P_[:h]):+8.2f} TEST {sum(P_[h:]):+8.2f} worst {min(P_[h:]):+7.2f}/{min(P_[:h]):+7.2f} fills {sum(r[(pen,k)][1] for r in R[h:])} fees {sum(r[(pen,k)][2] for r in R[h:]):.1f} dTEST {sum(d):+8.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}] exbest {sum(d)-top[-1]:+.2f}")
