import sys, json, gzip, glob
from multiprocessing import Pool
sys.path.insert(0,sys.argv[1]); import bot
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
B={"ao":dict(min_recent_trades=3),"base":{},"nla":dict(skip_live=True,min_recent_trades=3),"champ":dict(skip_live=True,min_spread=0.02)}
arms=[]
for k,p in B.items():
    arms.append({"name":k+"_ctl","params":dict(p)})
    if sys.argv[3]=="1":
        for t in (0.0,0.01,0.02,0.04): arms.append({"name":f"{k}_t{t}","params":dict(p,avg_down_tol=t)})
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
                        if eng is None: eng=bot.Engine(arms,e["m"])
                        else: eng.meta.update(e["m"])
                    elif e["k"]=="b":
                        eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                        if mode=="halt" and e["t"]-last>=30: last=e["t"]; eng.tick()
                    elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        except EOFError: pass
        r=eng.results() if eng else {}
        out[mode]={n:dict(pnl=v['pnl'],fills=v['fills'],halted=v['halted']) for n,v in r.items()}
    return f.split('/')[-1],out
if __name__=="__main__":
    with Pool(4) as p: res=p.map(run,files)
    json.dump(dict(res),open(sys.argv[2],'w'))
