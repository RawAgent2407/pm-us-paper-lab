# Researcher pass 29 prototype (stale-book order TTL; spread relative to own history). Derived from pass28b_proto.py. Orig:: event-level exposure cap + stale-inventory unwind (derived from pass27_proto.py); from pass 26 (derived from pass25_proto.py): spread-scaled CAP, fee-normalised size, convex size: (A) pre-start buy stop, (B) spread-scaled buy size, (C) live buy-size multiplier.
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
LAST={}; SPH=collections.defaultdict(collections.deque)
def strat(cfg,s,pos,expo,allowed):
    k=V[0]; t=NOW[0]; LAST[s.slug]=t
    dq=SPH[s.slug]; sp=s.ask-s.bid; med=None
    if len(dq)>=10:
        xs=sorted(x for _,x in dq); med=xs[len(xs)//2]
    dq.append((t,sp))
    while dq and dq[0][0]<t-3*3600: dq.popleft()
    out=orig(cfg,s,pos,expo,allowed)
    if k=='rel' and allowed and med:
        lo,hi=V[1],V[2]   # keep BUY only if lo<=spread/med<=hi
        r=sp/med
        out=[o for o in out if o.side!="BUY_LONG" or lo<=r<=hi]
    return out
bot.strategy=strat
orig_on_trade=bot.Paper.on_trade
def on_trade2(s,slug,price,qty):
    if V[0]=='ttl':
        for o in list(s.rest):
            if o.slug==slug and o.side=="BUY_LONG" and NOW[0]-LAST.get(slug,NOW[0])>V[1]: s.rest.remove(o)
    orig_on_trade(s,slug,price,qty)
bot.Paper.on_trade=on_trade2
def run(f,arm):
    META.clear(); LAST.clear(); SPH.clear(); eng=None; last=0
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
VS=[('none',),('ttl',300),('ttl',900),('ttl',1800),('rel',0,1.0),('rel',0,1.5),('rel',1.0,99),('rel',0.7,99)]
arms=sys.argv[1].split(','); qcs=[float(x) for x in sys.argv[2].split(',')]
for arm in arms:
  for qc in qcs:
    QC=qc
    for v in VS:
        V=v; out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:11s} qc {qc} {str(v):18s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
