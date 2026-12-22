import sys, json, gzip, glob, random
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
bot.BASE["bq"]=0; bot.BASE["bp"]=0
class E(bot.Engine):
    def __init__(s,*a,**k): super().__init__(*a,**k); s.blk={}
    def allowed(s,cfg,slug,now,n=None):
        if cfg.get("bq",0) and now<s.blk.get((n,slug),0): return False
        return super().allowed(cfg,slug,now,n)
    def trade(s,slug,price,qty,now):
        bk=s.book.get(slug)
        if bk:
            for n,c in s.cfg.items():
                if c.get("bq",0) and qty>=c["bq"] and price<=bk[0]+1e-9: s.blk[(n,slug)]=now+c["bp"]
        super().trade(slug,price,qty,now)
B={"champ":dict(skip_live=True,min_spread=0.02),"nla":dict(skip_live=True,min_recent_trades=3),"base":{},"ao":dict(min_recent_trades=3)}
arms=[]
for k,p in B.items():
    arms.append({"name":k+"_ctl","params":dict(p)})
    for q in (100,300):
        for T in (300,900): arms.append({"name":f"{k}_q{q}_p{T}","params":dict(p,bq=q,bp=T)})
def run(f):
    out={}
    for mode in ("nohalt","halt"):
        eng=None; last=0
        try:
            with gzip.open(f,'rt') as fh:
                for line in fh:
                    try: e=json.loads(line)
                    except Exception: break
                    if e["k"]=="meta":
                        if eng is None: eng=E(arms,e["m"])
                        else: eng.meta.update(e["m"])
                    elif e["k"]=="b":
                        eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                        if mode=="halt" and e["t"]-last>=30: last=e["t"]; eng.tick()
                    elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        except EOFError: pass
        r=eng.results() if eng else {}
        out[mode]={n:dict(pnl=v['pnl'],fills=v['fills']) for n,v in r.items()}
    return f.split('/')[-1],out
if __name__=="__main__":
    with Pool(4) as p: res=p.map(run,files)
    N=dict(res); json.dump(N,open(sys.argv[2],'w'))
    fs=sorted(N);h=len(fs)//2;random.seed(1)
    def boot(d):
        ms=sorted(sum(random.choices(d,k=len(d))) for _ in range(2000)); return ms[100],ms[1900]
    for m in("nohalt","halt"):
        print("==",m,len(fs),"files")
        for k in B:
            for t in ["ctl"]+[f"q{q}_p{T}" for q in(100,300) for T in(300,900)]:
                n=f"{k}_{t}";r=f"{n:14s}"
                for lab,F in(("TRAIN",fs[:h]),("TEST",fs[h:])):
                    p=sum(N[f][m][n]['pnl'] for f in F);w=min(N[f][m][n]['pnl'] for f in F);fl=sum(N[f][m][n]['fills'] for f in F)
                    r+=f" {lab} {p:+8.2f} f{fl:5d} w{w:+7.2f}"
                    if t!="ctl":
                        d=[N[f][m][n]['pnl']-N[f][m][k+'_ctl']['pnl'] for f in F];lo,hi=boot(d);r+=f" d{sum(d):+7.2f}[{lo:+.1f},{hi:+.1f}] |"
                print(r)
