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
HELD0={}; FIRST={}; BCH={}; LB={}; TUP=collections.defaultdict(float); TDN=collections.defaultdict(float)
_orig=bot.strategy
ENG=[None]
def strat(cfg,s,pos,expo,allowed):
    out=_orig(cfg,s,pos,expo,allowed)
    ev=ENG[0].meta.get(s.slug) if ENG[0] else None
    now=NOW[0]
    mx=OV.get('_maxlead',0); tok=OV.get('_tok'); rd=OV.get('_round')
    drop=False
    if mx and ev and ev-now>mx*3600: drop=True          # event further away than mx hours
    if mx and not ev and OV.get('_noev'): drop=True
    if tok and any(t in s.slug for t in tok): drop=True
    if drop: out=[o for o in out if o.side!="BUY_LONG"]
    if rd:
        def isr(p): return abs(round(p*100)%rd)<1e-9
        out=[o for o in out if not (o.side=="BUY_LONG" and isr(o.price))]
    return out
bot.strategy=strat
def run(f,arm):
    a=dict(ALL[arm]); a['params']=dict(a['params']); eng=None; last=0
    HELD0.clear(); FIRST.clear(); BCH.clear(); LB.clear(); TUP.clear(); TDN.clear()
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([a],e['m']); ENG[0]=eng
            elif e['k']=='b':
                sl=e['s']; FIRST.setdefault(sl,e['t'])
                if LB.get(sl)!=e['b']: LB[sl]=e['b']; BCH[sl]=e['t']
                eng.snap(bot.Snap(sl,e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t':
                sl=e['s']; bk=eng.book.get(sl)
                if bk:
                    if e['p']>=bk[1]-0.0015: TUP[sl]=e['t']      # print at/above ask: buyer-initiated
                    elif e['p']<=bk[0]+0.0015: TDN[sl]=e['t']    # print at/below bid: seller-initiated
                eng.trade(sl,e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()[arm]
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
VS=[{},{'_maxlead':48},{'_maxlead':96},{'_maxlead':168},{'_round':5},{'_round':10},{'_tok':['tie','series','playoffq','pricerange','mvp']}]
arm=sys.argv[1]; QC=float(sys.argv[2])
for v in VS:
    OV.clear(); OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
    th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
    print(f"{arm:13s} qc {QC} {str(v):18s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
