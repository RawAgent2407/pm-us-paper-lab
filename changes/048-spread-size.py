import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob(sys.argv[2]+'/rec/*.jsonl.gz'))
_orig=bot.strategy
bot.BASE["spread_size_s0"]=0
def strat(cfg,s,pos,expo,allowed):
    out=_orig(cfg,s,pos,expo,allowed)
    s0=cfg.get("spread_size_s0",0)
    if s0:
        m=min(1.0,(s.ask-s.bid)/s0)
        out=[bot.Order(o.slug,o.side,o.price,max(1,int(o.qty*m))) if o.side=="BUY_LONG" else o for o in out]
    return out
bot.strategy=strat
class P(bot.Paper):
    pen=0
    def _fill(s,o,q):
        if s.pen and o.side=="BUY_LONG": o=bot.Order(o.slug,o.side,round(o.price+.01,3),o.qty)
        super()._fill(o,q)
C=dict(skip_live=True,min_spread=0.02)
V={"ctl":{},"s03":dict(spread_size_s0=.03),"s05":dict(spread_size_s0=.05),"s08":dict(spread_size_s0=.08)}
arms=[{"name":k,"params":dict(C,**v)} for k,v in V.items()]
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
    for pen in (0,1):
        print("PENALTY" if pen else "NO PENALTY")
        for k in V:
            P_=[r[(pen,k)][0] for r in R]; c=[r[(pen,'ctl')][0] for r in R]
            d=[a-b for a,b in zip(P_[h:],c[h:])]
            bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
            # leave-one-market-out on TEST: drop top market contribution of diff
            pm={}
            for r in R[h:]:
                for m,v in r[(pen,k)][3].items(): pm[m]=pm.get(m,0)+v
                for m,v in r[(pen,'ctl')][3].items(): pm[m]=pm.get(m,0)-v
            top=sorted(pm.values())
            wr=min(P_[h:])
            print(f"{k:11s} TRAIN {sum(P_[:h]):+7.2f} TEST {sum(P_[h:]):+7.2f} worstrun {wr:+.2f} fills {sum(r[(pen,k)][1] for r in R[h:])} fees {sum(r[(pen,k)][2] for r in R[h:]):.1f} dTEST {sum(d):+.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}] ex-best-mkt-diff {sum(d)-top[-1]:+.2f}")
