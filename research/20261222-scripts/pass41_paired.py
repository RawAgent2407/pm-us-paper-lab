# Researcher pass 40: sibling-market move pause (_sbx move th, _sbp pause s, _sbw window s). Derived from pass31_proto.py.
# Researcher pass 31: pre-resolution buy stop (_endh hours) and mid-shock buy pause (_shw s, _shx price). Derived from pass30_proto.py. Own replay, NO CIs.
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



OV={}
# Researcher pass 41: (a) fresh-low buy filter _nlw s window, _nlt ticks tol; (b) probation sizing: qty*_pm until market had >=1 SELL fill (_pm)
MID=collections.defaultdict(collections.deque); SELLS=collections.Counter(); BID=collections.defaultdict(collections.deque)
_of=bot.Paper._fill
def _fill(s,o,q):
    if o.side=="SELL_LONG": SELLS[o.slug]+=1
    return _of(s,o,q)
bot.Paper._fill=_fill
_orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    W=OV.get('_nlw',0)
    if allowed and W:
        d=BID[s.slug]; lo=min((v for t,v in d if t>=NOW[0]-W),default=None)
        if lo is not None and s.bid<=lo+OV.get('_nlt',0): allowed=False
    out=_orig(cfg,s,pos,expo,allowed)
    pm=OV.get('_pm',0)
    if pm and SELLS[s.slug]==0:
        for o in out:
            if o.side=='BUY_LONG': o.qty=max(1,int(o.qty*pm))
    return out
bot.strategy=strat
def run(f,arm):
    a=dict(ALL[arm]); a['params']=dict(a['params']); a['params'].update({k:v for k,v in OV.items() if not k.startswith('_')})
    eng=None; last=0; SELLS.clear(); BID.clear()
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([a],e['m']); META.clear(); META.update(e['m'])
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                d=BID[e['s']]; d.append((e['t'],e['b']))
                while d and d[0][0]<e['t']-1000: d.popleft()
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()[arm]
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
import random
arm=sys.argv[1]; QC=float(sys.argv[2]); W=int(sys.argv[3])
OV.clear(); A=[run(f,arm)['pnl'] for f in files]
OV.clear(); OV['_nlw']=W; B=[run(f,arm)['pnl'] for f in files]
d=[b-a for a,b in zip(A,B)]
pos=sum(1 for x in d if x>1e-9); neg=sum(1 for x in d if x<-1e-9)
random.seed(1); bs=sorted(sum(random.choice(d) for _ in d) for _ in range(4000))
print(f"{arm} qc{QC} nlw{W} n={len(d)} base {sum(A):+.1f} var {sum(B):+.1f} diff {sum(d):+.1f} files+ {pos} files- {neg} boot95 [{bs[100]:+.1f},{bs[3900]:+.1f}] top3 diff share {sum(sorted(d,reverse=True)[:3])/max(sum(d),1e-9):.2f} worst base {min(A):+.1f} var {min(B):+.1f}")
