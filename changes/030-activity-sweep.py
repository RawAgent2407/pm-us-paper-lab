# replay: activity-gate sweep (min_recent_trades x window_min). python3 030-activity-sweep.py OUT.json  (arms only, no code change)
import sys, json, gzip, glob
from multiprocessing import Pool
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
arms=[{"name":"base","params":{}},{"name":"ao_3_30","params":{"min_recent_trades":3}}]
for n in (1,2,3,5,8):
    for w in (10,30,60,120):
        if (n,w)!=(3,30): arms.append({"name":f"ao_{n}_{w}","params":{"min_recent_trades":n,"window_min":w}})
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
    json.dump(R,open(sys.argv[1],'w')); print(len(R))
