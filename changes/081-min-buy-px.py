import sys,glob,json,gzip
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
A=[("no_live",dict(skip_live=True)),("champion",dict(skip_live=True,min_spread=0.02)),("active_only",dict(min_recent_trades=3)),("nla",dict(skip_live=True,min_recent_trades=3))]
arms=[]
for n,p in A:
    arms.append(dict(name=n,params=dict(p)))
    for mb in (0.20,0.35): arms.append(dict(name=f"{n}_mb{mb}",params=dict(p,min_bid=mb)))
res=[]
for f in sorted(glob.glob('databranch/rec/*.gz')):
    try:
        eng=None
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e["k"]=="meta":
                if eng is None: eng=bot.Engine(arms,e["m"])
                else: eng.meta.update(e["m"])
            elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
            elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        r=eng.results(); res.append({k:(v["pnl"],v["fills"],v["per_market"]) for k,v in r.items()})
    except Exception as ex: print("skip",f,ex)
import random
random.seed(1)
h=len(res)//2; print(len(res),"files split",h)
for n,_ in A:
  for mb in (0.20,0.35):
    v=f"{n}_mb{mb}"
    for nm,part in (("TRAIN",res[:h]),("TEST",res[h:])):
        d=[r[v][0]-r[n][0] for r in part]
        bs=sorted(sum(random.choice(d) for _ in d) for _ in range(2000))
        print(f"{v:22s} {nm} base {sum(r[n][0] for r in part):+8.2f}({sum(r[n][1] for r in part)}f) var {sum(r[v][0] for r in part):+8.2f}({sum(r[v][1] for r in part)}f) diff {sum(d):+7.2f} CI90[{bs[100]:+.1f},{bs[1900]:+.1f}] worst run base {min(r[n][0] for r in part):+.2f} var {min(r[v][0] for r in part):+.2f} runs_better {sum(x>0 for x in d)}/{sum(x!=0 for x in d)}")
