# replay: fav_dip = in-game side whose in-game peak >= pk and now trades in [lo,hi]: buy taker, hold to result. python3 031-fav-dip.py OUT.json
import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
class E(bot.Engine):
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.pk={}
    def snap(s,sn,now):
        ev=s.meta.get(sn.slug)
        if ev and now>=ev:
            for key,p in ((sn.slug,(sn.bid+sn.ask)/2),(sn.slug+"#NO",1-(sn.bid+sn.ask)/2)):
                if p>s.pk.get(key,0): s.pk[key]=p
        super().snap(sn,now)
    def _fav(s,n,c,b,sn,now):
        if c.get("dip_pk",0)<=0: return super()._fav(n,c,b,sn,now)
        op=s.sw[n].get(sn.slug)
        if op and not op.get("done") and (sn.bid>=0.98 or sn.ask<=0.02):
            yes=sn.bid>=0.98; k=op["side"]; q=b.pos.get(k,0); pay=1.0 if yes==(k==sn.slug) else 0.0
            b.cash+=q*pay; b.mcash[k]=b.mcash.get(k,0)+q*pay; b.pos[k]=0; op["done"]=True
        if n in s.halted or op or not sn.slug.startswith(c["fav_prefix"]): return
        ev=s.meta.get(sn.slug)
        if not ev or now<ev: return
        if b.exposure()+c["order_usd"]>c["max_exposure_usd"]: return
        for key,p in ((sn.slug,sn.ask+c["sw_slip"]),(sn.slug+"#NO",1-sn.bid+c["sw_slip"])):
            if c["dip_lo"]<=p<=c["dip_hi"] and s.pk.get(key,0)>=c["dip_pk"]:
                b.taker(key,"BUY_LONG",round(p,4),c["order_usd"]/p); s.sw[n][sn.slug]=dict(t=now,side=key); s.quoted[n].add(sn.slug); return
for k,v in (("dip_pk",0),("dip_lo",0),("dip_hi",0)): bot.BASE[k]=v
arms=[{"name":"ctl_fav85","params":{"mode":"fav","fav_th":0.85,"max_daily_loss_usd":15.0}},
      {"name":"ctl_fav80","params":{"mode":"fav","fav_th":0.80,"max_daily_loss_usd":15.0}}]
for pk in (0.85,0.90):
    for lo,hi in ((0.60,0.80),(0.65,0.80),(0.70,0.80),(0.50,0.70),(0.70,0.85)):
        arms.append({"name":f"pk{pk}_{lo}_{hi}","params":{"mode":"fav","max_daily_loss_usd":15.0,"dip_pk":pk,"dip_lo":lo,"dip_hi":hi}})
def run(f):
    eng=None
    try:
        with gzip.open(f,'rt') as fh:
            for line in fh:
                try: e=json.loads(line)
                except Exception: break
                if e["k"]=="meta":
                    if eng is None: eng=E(arms,e["m"])
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
    except EOFError: pass
    return eng.results() if eng else None
R={}
for f in files:
    r=run(f)
    if r: R[f.split('/')[-1]]={n:dict(pnl=v['pnl'],fills=v['fills'],per=v['per_market']) for n,v in r.items()}
json.dump(R,open(sys.argv[1],'w')); print(len(R))
