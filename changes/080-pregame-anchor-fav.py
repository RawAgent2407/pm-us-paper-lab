import sys,glob,json,gzip
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
class E2(bot.Engine):
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.anc={}
    def snap(s,sn,now):
        ev=s.meta.get(sn.slug)
        if ev and now<ev and sn.bid>0: s.anc[sn.slug]=(sn.bid+sn.ask)/2
        return super().snap(sn,now)
    def _fav(s,n,c,b,sn,now):
        lo,hi=c.get("anc_lo",0),c.get("anc_hi",1)
        if lo==0 and hi==1: return super()._fav(n,c,b,sn,now)
        op=s.sw[n].get(sn.slug)
        a=s.anc.get(sn.slug)
        if op or a is None:
            if op: return super()._fav(n,c,b,sn,now)
            return
        # only let the side whose pregame anchor lies in [lo,hi] be bought
        ok_yes=lo<=a<=hi; ok_no=lo<=1-a<=hi
        if not(ok_yes or ok_no): return
        orig=(sn.ask,sn.bid)
        class W: pass
        if ok_yes and not ok_no: # hide NO side: pretend bid=0 so NO price>1? make NO ineligible via bid=0 -> p=1+slip > fav_max
            sn2=bot.Snap(sn.slug,0.0,sn.ask)
        elif ok_no and not ok_yes: sn2=bot.Snap(sn.slug,sn.bid,1.0)
        else: sn2=sn
        return super()._fav(n,c,b,sn2,now)
bot.BASE.update(anc_lo=0,anc_hi=1)
V=[dict(anc_lo=0.5,anc_hi=1),dict(anc_lo=0.6,anc_hi=1),dict(anc_lo=0,anc_hi=0.5),dict(anc_lo=0,anc_hi=0.4)]
def arms():
    a=[dict(name="x_fav80",params=dict(mode="fav",fav_th=0.8,max_daily_loss_usd=15.0))]
    for i,p in enumerate(V): a.append(dict(name=f"a{i}_{p['anc_lo']}_{p['anc_hi']}",params=dict(mode="fav",fav_th=0.8,max_daily_loss_usd=15.0,**p)))
    return a
res=[]
for f in sorted(glob.glob('databranch/rec/*.gz')):
    try:
        eng=None
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e["k"]=="meta":
                if eng is None: eng=E2(arms(),e["m"])
                else: eng.meta.update(e["m"])
            elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
            elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        r=eng.results(); res.append((f,{k:(v["pnl"],v["fills"]) for k,v in r.items()}))
    except Exception as ex: print("skip",f,ex)
h=len(res)//2
print(len(res),"files")
for nm,part in (("TRAIN",res[:h]),("TEST",res[h:])):
    print(nm)
    for k in res[0][1]:
        print(" ",k,round(sum(r[k][0] for _,r in [(0,x[1]) for x in part]),2),sum(r[k][1] for _,r in [(0,x[1]) for x in part]),"worst",round(min(r[k][0] for _,r in [(0,x[1]) for x in part]),2))
