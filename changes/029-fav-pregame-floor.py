# replay: fav entry filters (pregame floor = YES mid at game start for the side bought; max_open). python3 029-fav-pregame-floor.py OUT.json
import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
bot.BASE["fav_floor"]=0.0; bot.BASE["fav_max_open"]=0
class E(bot.Engine):
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.sm={}
    def snap(s,sn,now):
        ev=s.meta.get(sn.slug)
        if ev and now>=ev and sn.slug not in s.sm: s.sm[sn.slug]=(sn.bid+sn.ask)/2
        super().snap(sn,now)
    def _fav(s,n,c,b,sn,now):
        if (c["fav_floor"]>0 or c["fav_max_open"]>0) and not s.sw[n].get(sn.slug) and n not in s.halted:
            m=s.sm.get(sn.slug)
            if m is not None:
                for key,p in ((sn.slug,sn.ask+c["sw_slip"]),(sn.slug+"#NO",1-sn.bid+c["sw_slip"])):
                    if c["fav_th"]<=p<=c["fav_max"]:
                        sidemid = m if key==sn.slug else 1-m
                        if c["fav_floor"]>0 and sidemid<c["fav_floor"]: s.quoted[n].add(sn.slug); s.sw[n][sn.slug]=dict(t=now,side=key,done=True); return
                        if c["fav_max_open"]>0:
                            op=sum(1 for v in s.sw[n].values() if not v.get("done"))
                            if op>=c["fav_max_open"]: return
                        break
        return super()._fav(n,c,b,sn,now)
arms=[]
for th in (0.80,0.85,0.90):
    for fl in (0,0.35,0.45,0.55):
        for mo in (0,3):
            arms.append({"name":f"th{th}_fl{fl}_mo{mo}","params":{"mode":"fav","fav_th":th,"max_daily_loss_usd":15.0,"fav_floor":fl,"fav_max_open":mo}})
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
