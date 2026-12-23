# Researcher prototype pass 27 (inventory taper / add-spread gate) from pass 26 (derived from pass25_proto.py): spread-scaled CAP, fee-normalised size, convex size: (A) pre-start buy stop, (B) spread-scaled buy size, (C) live buy-size multiplier.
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
    k=V[0]
    out=orig(cfg,s,pos,expo,allowed)
    if k=='none' or not allowed: return out
    held=pos.get(s.slug,0); sp=s.ask-s.bid; keep=[]
    for o in out:
        if o.side=="BUY_LONG" and held>0:
            if k=='taper':                    # ('taper', T): qty *= max(0, 1 - T*held_usd/max_pos_usd), drop if <1
                m=max(0.0,1-V[1]*held*o.price/cfg['max_pos_usd']); o.qty=int(o.qty*m)
                if o.qty<1: continue
            elif k=='msadd':                  # ('msadd', K): adding to an open position needs spread >= K*min_spread
                if sp < V[1]*cfg['min_spread']-1e-9: continue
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
VS=[('none',),('taper',0.5),('taper',0.8),('taper',1.0),('msadd',1.5),('msadd',2.0),('msadd',3.0)]
_old=[('capsp',0.03),('capsp',0.05),('feesz',2.0),('feesz',3.0),('feesz',4.5),('spreadsz2',0.05),('capsp_sz',0.05)]
for arm in ('x_ao_sz2','champion','active_only'):
  for qc in (1.0,0.25):
    QC=qc
    for v in VS:
        V=v; out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:11s} qc {qc} {str(v):20s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
