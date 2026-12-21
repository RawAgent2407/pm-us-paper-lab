import sys, json, gzip, glob
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1])
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
B={"x_fav80":dict(fav_th=0.8),"x_fav85":dict(fav_th=0.85),"x_fav90":dict(fav_th=0.9),"x_fav_dip":dict(dip_pk=0.85,dip_lo=0.70,dip_hi=0.85)}
arms=[]
for n,p in B.items():
    base=dict(mode="fav",max_daily_loss_usd=15.0,**p); k=n.replace("x_","")
    arms.append({"name":f"{k}_ctl","params":dict(base)})
    if "fav_th" in p:
        for kk in (0.5,1.0,2.0): arms.append({"name":f"{k}_k{kk}","params":dict(base,fav_size_k=kk)})
def run(f):
    eng=None
    try:
        with gzip.open(f,'rt') as fh:
            for line in fh:
                try: e=json.loads(line)
                except Exception: break
                if e["k"]=="meta":
                    if eng is None: eng=bot.Engine(arms,e["m"])
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
    except EOFError: pass
    r=eng.results() if eng else None
    return f.split('/')[-1], ({n:dict(pnl=v['pnl'],fills=v['fills']) for n,v in r.items()} if r else None)
if __name__=="__main__":
    with Pool(4) as p: out=p.map(run,files)
    R={k:v for k,v in out if v}; json.dump(R,open(sys.argv[2],'w')); print(len(R))
