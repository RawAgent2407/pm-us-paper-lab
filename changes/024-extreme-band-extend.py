import sys, json, gzip, glob, random, itertools
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
arms=[{"name":"base","params":{}},{"name":"active_only","params":{"min_recent_trades":3}}]
for lo,hi in itertools.product((0.10,0.05,0.03),(0.90,0.95,0.97)):
    if (lo,hi)==(0.10,0.90): continue
    arms.append({"name":f"ao_{lo}_{hi}","params":{"min_recent_trades":3,"min_bid":lo,"max_bid":hi}})
    arms.append({"name":f"b_{lo}_{hi}","params":{"min_bid":lo,"max_bid":hi}})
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
    return eng.results() if eng else None
R={}
for f in files:
    r=run(f)
    if r: R[f]=r
json.dump({f.split('/')[-1]:{n:dict(pnl=v['pnl'],fills=v['fills'],per=v['per_market']) for n,v in r.items()} for f,r in R.items()},open('/tmp/claude-0/s/R.json','w'))
print(len(R))
