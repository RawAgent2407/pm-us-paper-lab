import sys, json, gzip, glob
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1])
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
base=[("base",{}),("active_only",{"min_recent_trades":3}),("champion",{"min_spread":0.02})]
arms=[{"name":n,"params":p} for n,p in base]
for w in (300,900):
  for r in (0.02,0.04,0.08):
    for n,p in base:
        arms.append({"name":f"{n}_rv{w}_{r}","params":{**p,"rv_win_s":w,"rv_max":r}})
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
    return f.split('/')[-1], ({n:dict(pnl=v['pnl'],fills=v['fills'],per=v['per_market']) for n,v in r.items()} if r else None)
if __name__=="__main__":
    with Pool(8) as p: out=p.map(run,files)
    R={k:v for k,v in out if v}
    json.dump(R,open(sys.argv[2],'w')); print(len(R))
