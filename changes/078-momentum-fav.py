import sys,glob,json,gzip
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
from collections import defaultdict
class E2(bot.Engine):
    def _fav(s,n,c,b,sn,now):
        if c.get("surge_n",0)==0: return super()._fav(n,c,b,sn,now)
        op=s.sw[n].get(sn.slug)
        if op and not op.get("done") and (sn.bid>=0.98 or sn.ask<=0.02): return super()._fav(n,c,b,sn,now)
        if n in s.halted or op or not sn.slug.startswith(c["fav_prefix"]): return
        ev=s.meta.get(sn.slug)
        if not ev or now<ev or not s.allowed(c,sn.slug,now,n): return
        if b.exposure()+c["order_usd"]>c["max_exposure_usd"]: return
        cut=now-c["surge_win"]*60
        if sum(1 for t in s.tr[sn.slug] if t>=cut)<c["surge_n"]: return
        old=[v for t,v in s.mids[sn.slug] if t<=now-c["surge_mv_min"]*60]
        if not old: return
        for key,p,sgn in ((sn.slug,sn.ask+c["sw_slip"],1),(sn.slug+"#NO",1-sn.bid+c["sw_slip"],-1)):
            mid=(sn.bid+sn.ask)/2
            mv=sgn*(mid-old[-1])
            if c["surge_lo"]<=p<=c["fav_max"] and mv>=c["surge_mv"]:
                b.taker(key,"BUY_LONG",round(p,4),c["order_usd"]/p); s.sw[n][sn.slug]=dict(t=now,side=key); s.quoted[n].add(sn.slug); return
bot.BASE.update(surge_n=0,surge_win=10,surge_mv_min=10,surge_mv=0.03,surge_lo=0.65)
def arms(v):
    a=[dict(name="x_fav80",params=dict(mode="fav",fav_th=0.8,max_daily_loss_usd=15.0))]
    for i,p in enumerate(v): a.append(dict(name=f"s{i}",params=dict(mode="fav",max_daily_loss_usd=15.0,**p)))
    return a
V=[dict(surge_n=5,surge_lo=0.65,surge_mv=0.03),dict(surge_n=10,surge_lo=0.65,surge_mv=0.03),dict(surge_n=5,surge_lo=0.60,surge_mv=0.05),dict(surge_n=5,surge_lo=0.70,surge_mv=0.02)]
files=sorted(glob.glob('databranch/rec/*.gz'))
res=[]
for f in files:
    try:
        eng=None
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e["k"]=="meta":
                if eng is None: eng=E2(arms(V),e["m"])
                else: eng.meta.update(e["m"])
            elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
            elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        r=eng.results(); res.append((f,{k:(v["pnl"],v["fills"]) for k,v in r.items()}))
    except Exception as ex: print("skip",f,ex)
json.dump(res,open('/tmp/claude-0/x/res.json','w'))
h=len(res)//2
for nm,part in (("TRAIN",res[:h]),("TEST",res[h:])):
    print(nm)
    for k in res[0][1]:
        print(k,round(sum(r[1][k][0] for _,r in part),2),sum(r[1][k][1] for _,r in part),round(min(r[1][k][0] for _,r in part),2))
