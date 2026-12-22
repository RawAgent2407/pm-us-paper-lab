import sys, json, gzip, glob, collections
import bot
ARMS=[a for a in json.load(open('arms.json')) if a['name'] in ('base','active_only','no_live_active','champion','x_live_ms02')]
BQ=0;BT=300
class E(bot.Engine):
    blk={}
    def allowed(s,cfg,slug,now,n=None):
        if BQ and now<s.blk.get(slug,0): return False
        return super().allowed(cfg,slug,now,n)
    def trade(s,slug,price,qty,now):
        bk=s.book.get(slug)
        if BQ and bk and qty>=BQ and price<=bk[0]+1e-9: s.blk[slug]=now+BT
        super().trade(slug,price,qty,now)
    taper=None  # (start_frac, floor)
    def snap(s, sn, now):
        if s.taper:
            for n,b in s.b.items():
                lim=s.cfg[n]['max_daily_loss_usd']; eq=b.equity(); f=1.0
                st,fl=s.taper
                if eq< -st*lim: f=max(fl, 1-(-eq-st*lim)/((1-st)*lim))
                s.cfg[n]['order_usd']=s.base_ord[n]*f
        super().snap(sn, now)
def run(f, taper):
    eng=None; last=0; sizes=[]
    try:
        fh=gzip.open(f,'rt')
        for line in fh:
            e=json.loads(line)
            if e['k']=='meta':
                eng=E(ARMS,e['m']); eng.blk={}; eng.taper=taper; eng.base_ord={n:c['order_usd'] for n,c in eng.cfg.items()}
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()

files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
for bq,bt in ((0,300),(100,300),(300,300),(100,900)):
    BQ=bq;BT=bt; out=[run(f,None) for f in files]
    for arm in [a['name'] for a in ARMS]:
        tr=sum(r[arm]['pnl'] for r in out[:h]); te=sum(r[arm]['pnl'] for r in out[h:]); w=min(r[arm]['pnl'] for r in out)
        print(f"bq {bq:3d} bt {bt} {arm:15s} TRAIN {tr:+8.2f} TEST {te:+8.2f} worst {w:+6.2f} fills {sum(r[arm]['fills'] for r in out)}")
