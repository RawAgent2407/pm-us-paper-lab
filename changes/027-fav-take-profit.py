# replay: fav_take (sell fav once its bid >= fav_take, taker, slip+fee). Usage: python3 027-fav-take-profit.py OUT.json
import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
bot.BASE["fav_take"]=0.0
class E(bot.Engine):
    def _fav(s, n, c, b, sn, now):
        take=c.get("fav_take",0)
        op = s.sw[n].get(sn.slug)
        if take and op and not op.get("done"):
            k=op["side"]; q=b.pos.get(k,0)
            bk = sn.bid if k==sn.slug else 1-sn.ask
            if q>1e-9 and bk>=take and bk<0.98:
                b.taker(k,"SELL_LONG",round(max(0.001,bk-c["sw_slip"]),4),q); op["done"]=True; return
        return super()._fav(n,c,b,sn,now)
arms=[]
for th in (0.8,0.85,0.9):
    arms.append({"name":f"f{th}","params":{"mode":"fav","fav_th":th,"max_daily_loss_usd":15.0}})
    for tk in (0.93,0.96,0.98):
        if tk>th: arms.append({"name":f"f{th}_t{tk}","params":{"mode":"fav","fav_th":th,"max_daily_loss_usd":15.0,"fav_take":tk}})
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
