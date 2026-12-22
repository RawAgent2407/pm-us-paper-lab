import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
class P(bot.Paper):
    """fill model for depth arms. mode sim: unchanged. thru: BUY fills only if print < price (strictly through) / ask < price.
    thru_pen: thru + buy fill price +0.01 (one adverse tick)."""
    mode="sim"; deep=False
    def on_snap(s,snap):
        if s.deep and s.mode!="sim":
            s.last_bid[snap.slug]=snap.bid; s.last_ask[snap.slug]=snap.ask
            s.last_bid[snap.slug+"#NO"]=round(1-snap.ask,4); s.last_ask[snap.slug+"#NO"]=round(1-snap.bid,4)
            for o in list(s.rest):
                if o.slug!=snap.slug: continue
                if o.side=="BUY_LONG" and snap.ask<o.price-1e-9: s._f(o,o.qty); s.rest.remove(o)
                elif o.side=="SELL_LONG" and snap.bid>=o.price:
                    q=min(o.qty,s.pos.get(o.slug,0))
                    if q>0: s._fill(o,q)
                    s.rest.remove(o)
        else: super().on_snap(snap)
    def on_trade(s,slug,price,qty):
        if s.deep and s.mode!="sim":
            for o in list(s.rest):
                if o.slug!=slug or qty<=0: continue
                if o.side=="BUY_LONG" and price<o.price-1e-9: take=min(o.qty,qty)
                elif o.side=="SELL_LONG" and price>=o.price: take=min(o.qty,qty,s.pos.get(slug,0))
                else: continue
                if take<=0: continue
                (s._f if o.side=="BUY_LONG" else s._fill)(o,take); qty-=take; o.qty-=take
                if o.qty<=1e-9: s.rest.remove(o)
        else: super().on_trade(slug,price,qty)
    def _f(s,o,q):
        if s.mode=="thru_pen":
            o2=bot.Order(o.slug,o.side,round(o.price+0.01,3),o.qty); s._fill(o2,q)
        else: s._fill(o,q)
B={"champ":dict(min_spread=0.02),"nla":dict(skip_live=True,min_recent_trades=3),"base":{},"ao":dict(min_recent_trades=3)}
V={"d005":dict(bid_depth=0.005),"d01":dict(bid_depth=0.01),"d02":dict(bid_depth=0.02),"d03":dict(bid_depth=0.03),"k50":dict(bid_depth_k=0.5),"k75":dict(bid_depth_k=0.75)}
arms=[]
for k,p in B.items():
    arms.append({"name":k+"_ctl","params":dict(p)})
    for v,vp in V.items(): arms.append({"name":f"{k}_{v}","params":dict(p,**vp)})
def run(f):
    out={}
    for mode,halt in (("sim",0),("sim",1),("thru",1),("thru_pen",1)):
        eng=None; last=0
        try:
            with gzip.open(f,'rt') as fh:
                for line in fh:
                    try: e=json.loads(line)
                    except Exception: break
                    if e["k"]=="meta":
                        if eng is None:
                            eng=bot.Engine(arms,e["m"])
                            for a in arms:
                                p=P(); p.mode=mode; p.deep=("_ctl" not in a["name"]); eng.b[a["name"]]=p
                        else: eng.meta.update(e["m"])
                    elif e["k"]=="b":
                        eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                        if halt and e["t"]-last>=30: last=e["t"]; eng.tick()
                    elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        except EOFError: pass
        r=eng.results() if eng else {}
        out[f"{mode}{'H' if halt else 'N'}"]={n:dict(pnl=v['pnl'],fills=v['fills'],per=v.get('per_market',{})) for n,v in r.items()}
    return f.split('/')[-1],out
if __name__=="__main__":
    with Pool(4) as p: res=p.map(run,files)
    N=dict(res); json.dump(N,open(sys.argv[2],'w'))
    fs=sorted(N);h=len(fs)//2;random.seed(1)
    def boot(d):
        ms=sorted(sum(random.choices(d,k=len(d))) for _ in range(2000)); return ms[100],ms[1900]
    for m in ("simN","simH","thruH","thru_penH"):
        print("==",m,len(fs),"files")
        for k in B:
            for t in ["ctl"]+list(V):
                n=f"{k}_{t}";r=f"{n:11s}"
                for lab,F in(("TRAIN",fs[:h]),("TEST",fs[h:])):
                    p=sum(N[f][m][n]['pnl'] for f in F);w=min(N[f][m][n]['pnl'] for f in F);fl=sum(N[f][m][n]['fills'] for f in F)
                    r+=f" {lab} {p:+8.2f} f{fl:5d} w{w:+7.2f}"
                    if t!="ctl":
                        d=[N[f][m][n]['pnl']-N[f][m][k+'_ctl']['pnl'] for f in F];lo,hi=boot(d);r+=f" d{sum(d):+7.2f}[{lo:+.1f},{hi:+.1f}] |"
                print(r)
