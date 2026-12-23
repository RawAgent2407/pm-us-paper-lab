# Researcher prototype 20261223b (pass 25): (A) pre-start buy stop, (B) spread-scaled buy size, (C) live buy-size multiplier.
# Own replay, halting 30s tick, halves by file order, NO CIs. qc = crude queue haircut for prints AT our price. Main bot.py/arms.json (cwd-independent paths).
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
QC=1.0; V=('none',); NOW=[0.0]; META={}
def on_trade(s, slug, price, qty):
    for o in list(s.rest):
        if o.slug != slug or qty <= 0: continue
        if o.side=="BUY_LONG" and price<=o.price: take=min(o.qty, qty if price<o.price-0.0015 else qty*QC)
        elif o.side=="SELL_LONG" and price>=o.price: take=min(o.qty, qty if price>o.price+0.0015 else qty*QC, s.pos.get(slug,0))
        else: continue
        if take<=1e-9: continue
        s._fill(o,take); qty-=take; o.qty-=take
        if o.qty<=1e-9: s.rest.remove(o)
bot.Paper.on_trade=on_trade
orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    out=orig(cfg,s,pos,expo,allowed); k=V[0]; t=NOW[0]
    if k=='none': return out
    ev=META.get(s.slug); keep=[]
    for o in out:
        if o.side!="BUY_LONG": keep.append(o); continue
        if k=='prestart':             # ('prestart', N_min): no buys from N min before event start until it starts (live handled elsewhere)
            if ev and 0 <= ev-t <= V[1]*60: continue
        elif k=='spreadsz':           # ('spreadsz', s0): qty *= min(1, spread/s0)
            m=min(1.0,(s.ask-s.bid)/V[1]); o.qty=max(1,int(o.qty*m))
        elif k=='livesz':             # ('livesz', mult): qty *= mult once event started (ev<=t<=ev+6h)
            if ev and ev<=t<=ev+6*3600: o.qty=max(1,int(o.qty*V[1]))
        keep.append(o)
    return keep
bot.strategy=strat
def run(f,arm):
    META.clear(); BK={}; eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': META.update({k:v for k,v in e['m'].items() if v}); eng=bot.Engine([ALL[arm]],e['m'])
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()[arm]
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
VS=[('none',),('prestart',15),('prestart',45),('prestart',120),('spreadsz',0.03),('spreadsz',0.05),('livesz',0.5),('livesz',0.25)]
for arm in ('active_only','champion','base'):
  for qc in (1.0,0.25):
    QC=qc
    for v in VS:
        V=v; out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:11s} qc {qc} {str(v):20s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
