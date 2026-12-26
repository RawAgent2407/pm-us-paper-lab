# pass38c: dip size boost (_bw window,_bd drop,_bm mult; _bdown = mult when NOT in drawdown). Researcher pass 38: _ddw/_ddd long-window drawdown from rolling max bid gate; _ruw/_rud run-up from rolling min; _rank top-K spread rank. Derived from pass 37:
# Researcher pass 37 prototype: _maxlead hours-to-event cap on BUY, _round skip BUY at price multiple of N cents, _tok slug-token skip. (orig header:) pass 36: inventory-age time-stop (_age s, sell at bid-slip taker-like; _gap=also stop buying while stale). Derived from pass35: warm-up age gate (_warm), best-bid stability gate (_bst), two-sided print gate (_tsw).
# Own replay, halting 30s tick, halves by file order, NO CIs. qc = queue haircut for prints AT our price. Derived from pass32_proto.py.
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
QC=1.0; NOW=[0.0]; OV={}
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
import collections
HIST=collections.defaultdict(collections.deque); SPR={}
ENG=[None]
_orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    out=_orig(cfg,s,pos,expo,allowed); now=NOW[0]; b=s.bid if hasattr(s,'bid') else None
    h=HIST[s.slug]; drop=False
    w=OV.get('_ddw'); 
    if w and h and b is not None:
        mx=max(x for t,x in h if now-t<=w) if any(now-t<=w for t,x in h) else b
        if mx-b>=OV['_ddd']: drop=True
    w=OV.get('_ruw')
    if w and h and b is not None:
        ws=[x for t,x in h if now-t<=w]
        if ws and b-min(ws)>=OV['_rud']: drop=True
    k=OV.get('_rank')
    if k and SPR:
        r=sorted(SPR.values(),reverse=True)
        if len(r)>k and SPR.get(s.slug,0)<r[k-1]: drop=True
    bw=OV.get('_bw')
    if bw and h and b is not None and any(now-t<=bw for t,x in h):
        mx=max(x for t,x in h if now-t<=bw)
        if mx-b>=OV['_bd']:
            for o in out:
                if o.side=="BUY_LONG": o.qty=o.qty*OV['_bm']
        elif OV.get('_bdown'):
            for o in out:
                if o.side=="BUY_LONG": o.qty=o.qty*OV['_bdown']
    if drop: out=[o for o in out if o.side!="BUY_LONG"]
    return out
bot.strategy=strat
def run(f,arm):
    a=dict(ALL[arm]); a['params']=dict(a['params']); eng=None; last=0
    HIST.clear(); SPR.clear()
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([a],e['m']); ENG[0]=eng
            elif e['k']=='b':
                sl=e['s']; h=HIST[sl]; h.append((e['t'],e['b']))
                while h and e['t']-h[0][0]>14400: h.popleft()
                SPR[sl]=e['a']-e['b']
                eng.snap(bot.Snap(sl,e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()[arm]
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
VS=[{'_bw':3600,'_bd':.05,'_bm':1.5},{'_bw':3600,'_bd':.05,'_bm':2.0},{'_bw':3600,'_bd':.05,'_bm':1.0,'_bdown':0.5}]
arm=sys.argv[1]; QC=float(sys.argv[2])
for v in VS:
    OV.clear(); OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
    th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
    print(f"{arm:13s} qc {QC} {str(v):28s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
