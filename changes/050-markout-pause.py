import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob(sys.argv[2]+'/rec/*.jsonl.gz'))
_orig=bot.strategy
bot.BASE["mo_th"]=0;bot.BASE["mo_pause_s"]=0;bot.BASE["tag"]=None
G={}   # per-process: eng, fills{(tag,slug):[[t,price,done]]}, pause{(tag,slug):until}
def strat(cfg,s,pos,expo,allowed):
    out=_orig(cfg,s,pos,expo,allowed)
    th=cfg.get("mo_th",0)
    if th:
        now=G["eng"].now; k=(cfg["tag"],s.slug)
        for f in G["fills"].get(k,[]):
            if not f[2] and now>=f[0]+60:
                f[2]=True
                if s.bid<f[1]-th: G["pause"][k]=max(G["pause"].get(k,0),now+cfg["mo_pause_s"])
        if now<G["pause"].get(k,0): out=[o for o in out if o.side!="BUY_LONG"]
    return out
bot.strategy=strat
class P(bot.Paper):
    pen=0; tag=None
    def _fill(s,o,q):
        if o.side=="BUY_LONG":
            if s.pen: o=bot.Order(o.slug,o.side,round(o.price+.01,3),o.qty)
            G["fills"].setdefault((s.tag,o.slug),[]).append([G["eng"].now,o.price,False])
        super()._fill(o,q)
BASES={"champ":dict(min_spread=.02),"ao":dict(min_recent_trades=3),"base":{}}
V={}
for b,p in BASES.items():
    V[b]=dict(p)
    for th in (.01,.02):
        for ps in (300,900,3600): V[f"{b}_t{th}_p{ps}"]=dict(p,mo_th=th,mo_pause_s=ps)
arms=[{"name":k,"params":dict(v,tag=k)} for k,v in V.items()]
def run(f):
    out={}
    for pen in (0,1):
        eng=None;last=0;G["fills"]={};G["pause"]={}
        with gzip.open(f,'rt') as fh:
          try:
            for line in fh:
                try:e=json.loads(line)
                except Exception:break
                if e["k"]=="meta":
                    if eng is None:
                        eng=bot.Engine(arms,e["m"]);G["eng"]=eng
                        for a in arms:
                            p=P();p.pen=pen;p.tag=a["name"];eng.b[a["name"]]=p;p.fill_cb=(lambda o,q,_n=a["name"]:eng._on_fill(_n,o,q))
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b":
                    eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                    if e["t"]-last>=30:last=e["t"];eng.tick()
                elif e["k"]=="t":eng.trade(e["s"],e["p"],e["q"],e["t"])
          except EOFError: pass
        r=eng.results()
        for k in V: out[(pen,k)]=(r[k]["pnl"],r[k]["fills"],r[k]["fees"])
    return out
if __name__=="__main__":
    with Pool(4) as p: R=p.map(run,files)
    h=len(files)//2; random.seed(1)
    for pen in (0,1):
        print("PENALTY" if pen else "NO PENALTY")
        for k in V:
            b=k.split("_")[0]; P_=[r[(pen,k)][0] for r in R]; c=[r[(pen,b)][0] for r in R]
            d=[x-y for x,y in zip(P_[h:],c[h:])]
            bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
            print(f"{k:16s} TRAIN {sum(P_[:h]):+8.2f} TEST {sum(P_[h:]):+8.2f} worst {min(P_[h:]):+7.2f} fills {sum(r[(pen,k)][1] for r in R[h:])} dTEST {sum(d):+7.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}]")
