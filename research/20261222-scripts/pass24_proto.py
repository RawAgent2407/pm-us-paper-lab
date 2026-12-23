# Researcher prototype 20261223: (B) price-band min_spread, (A) min_recent_qty share-volume activity gate, (D) tick-rule sell-flow imbalance pause.
# Arms champion + active_only. Own replay, halting 30s tick, halves by file order, NO CIs. qc = crude queue haircut for prints AT our price.
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
QC=1.0; V=('none',); NOW=[0.0]
TR=collections.defaultdict(list)   # slug -> [(t,p,q,sellside)]
BK={}                              # slug -> (bid,ask)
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
    keep=[]
    for o in out:
        if o.side!="BUY_LONG": keep.append(o); continue
        spr=s.ask-s.bid
        if k=='band':                 # ('band', ms_mid, ms_ext, lo, hi)
            _,mm,me,lo,hi=V; need=mm if lo<=s.bid<=hi else me
            if spr<need-1e-9: continue
        elif k=='qty':                # ('qty', Q, window_min): share volume in window
            _,Q,w=V; q=sum(x[2] for x in TR[s.slug] if t-x[0]<=w*60)
            if q<Q: continue
        elif k=='flow':               # ('flow', win_s, thr): share of print volume at/below bid (tick rule)
            _,w,thr=V; xs=[x for x in TR[s.slug] if t-x[0]<=w]
            tot=sum(x[2] for x in xs)
            if tot>=20 and sum(x[2] for x in xs if x[3])/tot>thr: continue
        keep.append(o)
    return keep
bot.strategy=strat
def run(f,arm):
    TR.clear(); BK.clear(); eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([ALL[arm]],e['m'])
            elif e['k']=='b':
                BK[e['s']]=(e['b'],e['a']); eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t':
                b=BK.get(e['s']); sell = b is not None and e['p']<=b[0]+0.0005
                TR[e['s']].append((e['t'],e['p'],e['q'],sell))
                eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()[arm]
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
VS=[('none',),('band',0.02,0.01,0.3,0.7),('band',0.03,0.02,0.3,0.7),('band',0.04,0.02,0.3,0.7),('band',0.03,0.015,0.25,0.75),
    ('qty',50,30),('qty',200,30),('qty',500,30),('flow',300,0.7),('flow',300,0.85),('flow',900,0.7)]
for arm in ('champion','active_only'):
  for qc in (1.0,0.25):
    QC=qc
    for v in VS:
        V=v; out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:11s} qc {qc} {str(v):32s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
