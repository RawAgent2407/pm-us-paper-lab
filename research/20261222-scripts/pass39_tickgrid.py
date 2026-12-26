# pass39: tick-grid realism replay. tick per market inferred from the run's own bid/ask (coarsest of .01/.005/.0025 with >=99% of observations on grid).
# MODE gridN = improve one tick only if spread>=N ticks else join (grid == grid2). grid mode: BUY = bid+tick if spread>=2 ticks else JOIN bid; SELL = ask-tick if spread>=2 ticks else JOIN ask. Fill: prints strictly through price fill fully, prints AT price filled at QC share (queue haircut). Snap-cross fill unchanged (ask<=bid price).
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
arm=sys.argv[1]; QC=float(sys.argv[2]); MODE=sys.argv[3]   # off|grid|join (join = always join best price, never improve)
TICK={}
OV=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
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
_orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    out=_orig(cfg,s,pos,expo,allowed)
    if MODE=='off': return out
    t=TICK.get(s.slug,0.01); sp=s.ask-s.bid; res=[]; N=int(MODE[4:]) if MODE.startswith('grid') and len(MODE)>4 else 2
    for o in out:
        if o.side=="BUY_LONG":
            p=round(s.bid+t,4) if (MODE.startswith('grid') and sp>=N*t-1e-9) else s.bid
            if p>=s.ask: continue
            q=o.qty if p==o.price else max(1,int(o.qty*o.price/p))
            res.append(bot.Order(o.slug,o.side,p,q))
        else:
            p=round(s.ask-t,4) if (MODE.startswith('grid') and sp>=N*t-1e-9) else s.ask
            res.append(bot.Order(o.slug,o.side,p,o.qty))
    return res
bot.strategy=strat
def infer(f):
    on=collections.defaultdict(lambda:[0,0,0,0]); n=collections.Counter()
    try:
        for line in gzip.open(f,'rt'):
            if '"k": "b"' not in line: continue
            e=json.loads(line); sl=e['s']; n[sl]+=1
            for j,g in enumerate((0.01,0.005,0.0025)):
                if abs(round(e['b']/g)*g-e['b'])<1e-6 and abs(round(e['a']/g)*g-e['a'])<1e-6: on[sl][j]+=1
    except EOFError: pass
    T={}
    for sl,c in n.items():
        T[sl]=0.01
        for j,g in ((0,0.01),(1,0.005),(2,0.0025)):
            if on[sl][j]>=0.99*c: T[sl]=g; break
        # coarsest grid with >=99% of observations on it = inferred tick
    return T
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2; out=[]
for f in files:
    a=dict(ALL[arm]); a['params']={**a['params'],**OV}; eng=None; last=0
    TICK.clear(); TICK.update(infer(f) if MODE!='off' else {})
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e['k']=='meta': eng=bot.Engine([a],e['m'])
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    out.append(eng.results()[arm])
P=[r['pnl'] for r in out]; th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
print(f"{arm:12s} qc {QC} {MODE:5s} {OV if OV else ''} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
