import sys, json, gzip, glob
from multiprocessing import Pool
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
arms = bot.load_arms('/home/user/pm-us-paper-lab/arms.json')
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
    R=dict(res); json.dump(R,open(sys.argv[1],'w'))
    fs=sorted(R); h=len(fs)//2
    print("files",len(fs))
    for n in R[fs[0]]['nohalt']:
        r=f"{n:14s}"
        for k,F in (("TRAIN",fs[:h]),("TEST",fs[h:])):
            a=sum(R[f]['nohalt'][n]['pnl'] for f in F); b=sum(R[f]['halt'][n]['pnl'] for f in F)
            nh=sum(R[f]['halt'][n]['halted'] for f in F); wa=min(R[f]['nohalt'][n]['pnl'] for f in F); wb=min(R[f]['halt'][n]['pnl'] for f in F)
            r+=f" {k} nohalt {a:+8.2f} halt {b:+8.2f} nHalt {nh:2d} worst {wa:+6.2f}->{wb:+6.2f} |"
        print(r)
