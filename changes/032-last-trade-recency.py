# replay: last-trade recency gate. python3 032-last-trade-recency.py BOTDIR OUT.json  (BOTDIR holds scratch bot.py with last_trade_max_age_s)
import sys, json, gzip, glob
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1])
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
arms=[{"name":"base","params":{}},{"name":"active_only","params":{"min_recent_trades":3}},
      {"name":"champion","params":{"skip_live":True,"min_spread":0.02}},
      {"name":"x_fav85","params":{"mode":"fav","fav_th":0.85,"max_daily_loss_usd":15.0}}]
for a in (60,180,600):
    for b in ("base","active_only","champion"):
        p=dict(next(x for x in arms if x["name"]==b)["params"]); p["last_trade_max_age_s"]=a
        arms.append({"name":f"{b}_age{a}","params":p})
    arms.append({"name":f"x_fav85_age{a}","params":{"mode":"fav","fav_th":0.85,"max_daily_loss_usd":15.0,"last_trade_max_age_s":a}})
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
