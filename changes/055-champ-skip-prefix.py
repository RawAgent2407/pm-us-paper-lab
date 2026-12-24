# usage: python3 055-champ-skip-prefix.py main_repo databranch_dir   (works on bot.py with or without allow_prefix: patched via Engine.allowed)
import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob(sys.argv[2]+'/rec/*.jsonl.gz'))
_al=bot.Engine.allowed
def allowed(s,cfg,slug,now,n=None):
    ap=cfg.get("ap")
    if cfg.get("sp") and slug.split("-")[0] in cfg["sp"]: return False
    return _al(s,cfg,slug,now,n)
bot.Engine.allowed=allowed
bot.BASE["sp"]=None;bot.BASE["ap"]=None;bot.BASE["tag"]=None
class P(bot.Paper):
    pen=0
    def _fill(s,o,q):
        if s.pen and o.side=="BUY_LONG": o=bot.Order(o.slug,o.side,round(o.price+.01,3),o.qty)
        super()._fill(o,q)
CH=dict(skip_live=True,min_spread=0.02)
V={"ch_ctl":dict(CH),"ch_tec":dict(CH,sp=["tec"]),"ch_tec_asc":dict(CH,sp=["tec","asc"]),"ch_aimrc":dict(CH,sp=["aimrc"])}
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
        for k in V: out[(pen,k)]=(r[k]["pnl"],r[k]["fills"],r[k]["fees"],r[k]["per_market"],r[k].get("halted"))
    return out
if __name__=="__main__":
    with Pool(4) as p: R=p.map(run,files)
    h=len(files)//2; random.seed(1)
    print("files",len(files),"train",h,"test",len(files)-h)
    for pen in (0,1):
        print("PENALTY +1tick" if pen else "NO PENALTY")
        for k in V:
            b="ch"; P_=[r[(pen,k)][0] for r in R]; c=[r[(pen,b+"_ctl")][0] for r in R]
            d=[a-x for a,x in zip(P_[h:],c[h:])]
            bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
            pm={}
            for r in R[h:]:
                for m,v in r[(pen,k)][3].items(): pm[m]=pm.get(m,0)+v
            lomo=[sum(pm.values())-v for v in pm.values()]
            nh=sum(1 for r in R[h:] if r[(pen,k)][4])
            print(f"{k:12s} TRAIN {sum(P_[:h]):+8.2f} TEST {sum(P_[h:]):+8.2f} worstTEST {min(P_[h:]):+7.2f} worstTRAIN {min(P_[:h]):+7.2f} fills {sum(r[(pen,k)][1] for r in R[h:])} fees {sum(r[(pen,k)][2] for r in R[h:]):.1f} dTEST {sum(d):+8.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}] LOMO-min {min(lomo):+.1f} haltedTEST {nh}")
