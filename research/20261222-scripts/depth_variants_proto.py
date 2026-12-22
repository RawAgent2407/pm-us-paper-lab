# Researcher prototype 20261222e: base arm with (a) vol-scaled bid depth, (b) two-level depth ladder, vs fixed depth 0.03. qc=1 (no queue haircut) AND qc=0.25 (crude).
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ARMS=[a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json')) if a['name']=='base']
MODE=('fix',0.0); QC=1.0
EMA={}; LAST={}
def on_trade(s, slug, price, qty):
    for o in list(s.rest):
        if o.slug != slug or qty <= 0: continue
        if o.side=="BUY_LONG" and price<=o.price:
            take=min(o.qty, qty if price<o.price-0.0015 else qty*QC)
        elif o.side=="SELL_LONG" and price>=o.price:
            take=min(o.qty, qty if price>o.price+0.0015 else qty*QC, s.pos.get(slug,0))
        else: continue
        if take<=1e-9: continue
        s._fill(o,take); qty-=take; o.qty-=take
        if o.qty<=1e-9: s.rest.remove(o)
bot.Paper.on_trade=on_trade
orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    mid=(s.bid+s.ask)/2; e=EMA.get(s.slug,0.0)
    if s.slug in LAST: e=0.9*e+0.1*abs(mid-LAST[s.slug])
    EMA[s.slug]=e; LAST[s.slug]=mid
    out=orig(cfg,s,pos,expo,allowed)
    kind,a=MODE[0],MODE[1:]
    new=[]
    for o in out:
        if o.side!="BUY_LONG": new.append(o); continue
        if kind=='fix':
            d=a[0]; levels=[(d,1.0)]
        elif kind=='vol':      # depth = clip(vk*ema_abs_dmid_per_snap, dmin, dmax)
            vk,dmin,dmax=a; d=min(dmax,max(dmin,vk*e)); levels=[(d,1.0)]
        elif kind=='lad':
            levels=[(a[0],0.5),(a[1],0.5)]
        for d,w in levels:
            p=round(o.price-d,3)
            if p<=0.01: continue
            new.append(bot.Order(o.slug,o.side,p,max(1,int(w*cfg["order_usd"]/p))))
    return new
bot.strategy=strat
def run(f):
    EMA.clear(); LAST.clear(); eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e['k']=='meta': eng=bot.Engine(ARMS,e['m'])
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()['base']
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
V=[('fix',0.03),('fix',0.02),('vol',50,0.01,0.05),('vol',100,0.01,0.05),('vol',200,0.01,0.05),('lad',0.02,0.04),('lad',0.01,0.03)]
for qc in (1.0,0.25):
    QC=qc
    for m in V:
        MODE=m; out=[run(f) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"qc {qc} {str(m):28s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)}",flush=True)
