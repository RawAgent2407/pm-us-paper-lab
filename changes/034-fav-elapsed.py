# fav_max_elapsed_h: skip fav entries later than H hours after gameStartTime. python3 034-fav-elapsed.py SCRATCH_BOT_DIR OUT.json
import sys, json, gzip, glob
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1])
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
arms=[]
for th in (0.80,0.85,0.90):
    arms.append({"name":f"f{th}_ctl","params":{"mode":"fav","fav_th":th,"max_daily_loss_usd":15.0}})
    for h in (1.0,1.5,2.0,3.0):
        arms.append({"name":f"f{th}_h{h}","params":{"mode":"fav","fav_th":th,"max_daily_loss_usd":15.0,"fav_max_elapsed_h":h}})
arms.append({"name":"dip_ctl","params":{"mode":"fav","max_daily_loss_usd":15.0,"dip_pk":0.85,"dip_lo":0.70,"dip_hi":0.85}})
for h in (1.5,2.0,3.0):
    arms.append({"name":f"dip_h{h}","params":{"mode":"fav","max_daily_loss_usd":15.0,"dip_pk":0.85,"dip_lo":0.70,"dip_hi":0.85,"fav_max_elapsed_h":h}})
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
    with Pool(4) as p: out=p.map(run,files)
    R={k:v for k,v in out if v}
    json.dump(R,open(sys.argv[2],'w')); print(len(R))
