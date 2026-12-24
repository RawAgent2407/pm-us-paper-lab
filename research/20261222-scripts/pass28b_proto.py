# Researcher pass 28 prototype: event-level exposure cap + stale-inventory unwind (derived from pass27_proto.py); from pass 26 (derived from pass25_proto.py): spread-scaled CAP, fee-normalised size, convex size: (A) pre-start buy stop, (B) spread-scaled buy size, (C) live buy-size multiplier.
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
FIRST={}
def evkey(slug):
    p=slug.split('-'); return '-'.join(p[1:7]) if len(p)>=7 else slug
def strat(cfg,s,pos,expo,allowed):
    k=V[0]
    held=pos.get(s.slug,0)
    if held>0: FIRST.setdefault(s.slug,NOW[0])
    else: FIRST.pop(s.slug,None)
    out=orig(cfg,s,pos,expo,allowed)
    if k=='none' or not allowed: return out
    keep=[]
    for o in out:
        if k=='allow' and o.side=="BUY_LONG" and s.slug.split('-')[0] not in V[1]: continue
        if k=='skip' and o.side=="BUY_LONG" and s.slug.split('-')[0] in V[1]: continue
        if k=='evcap' and o.side=="BUY_LONG":       # ('evcap', CAP_USD): total held $ across legs of the same game
            ek=evkey(s.slug); ev=sum(q*o.price for sl,q in pos.items() if q>0 and sl!=s.slug and evkey(sl)==ek)+held*o.price
            if ev>=V[1]: continue
        if k=='unwind' and o.side=="SELL_LONG" and held>0 and NOW[0]-FIRST.get(s.slug,NOW[0])>=V[1]:
            bp=round(s.bid+0.001,3)                  # ('unwind', AGE_S): after AGE_S in the position, sell at bid+0.001 instead of ask-0.001
            if bp<o.price: o.price=bp
        keep.append(o)
    return keep
bot.strategy=strat
def run(f,arm):
    META.clear(); FIRST.clear(); eng=None; last=0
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
VS=[('none',),('allow',{'aec','tsc'}),('allow',{'aec'}),('skip',{'asc','aimrc','tec','aachc'}),('skip',{'asc'}),('skip',{'tec'}),('skip',{'aimrc'}),('skip',{'asc','tec'})]
arms=sys.argv[1].split(','); qcs=[float(x) for x in sys.argv[2].split(',')]
for arm in arms:
  for qc in qcs:
    QC=qc
    for v in VS:
        V=v; out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:11s} qc {qc} {str(v):18s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
