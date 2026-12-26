# Researcher pass 36 prototype: inventory-age time-stop (_age s, sell at bid-slip taker-like; _gap=also stop buying while stale). Derived from pass35: warm-up age gate (_warm), best-bid stability gate (_bst), two-sided print gate (_tsw).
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
def strat(cfg,s,pos,expo,allowed):
    H=OV.get('_age',0); slip=OV.get('_slip',0.005); G=OV.get('_gap',0)
    held=pos.get(s.slug,0)
    if held<=0: HELD0.pop(s.slug,None)
    elif s.slug not in HELD0: HELD0[s.slug]=NOW[0]
    out=_orig(cfg,s,pos,expo,allowed)
    if H and held>0 and NOW[0]-HELD0.get(s.slug,NOW[0])>=H:
        px=round(s.bid-slip,3)
        if px>0.01:
            out=[o for o in out if o.side!="SELL_LONG"]
            if G: out=[o for o in out if o.side!="BUY_LONG"]
            out.append(bot.Order(s.slug,"SELL_LONG",px,held))
    return out
bot.strategy=strat
def run(f,arm):
    a=dict(ALL[arm]); a['params']=dict(a['params']); a['params'].update({k:v for k,v in OV.items() if not k.startswith('_')}); eng=None; last=0
    HELD0.clear(); FIRST.clear(); BCH.clear(); LB.clear(); TUP.clear(); TDN.clear()
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([a],e['m'])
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
VS=[{},{'max_daily_loss_usd':3.0},{'max_daily_loss_usd':2.0},{'max_daily_loss_usd':1.0},{'max_daily_loss_usd':7.0}]
arm=sys.argv[1]; QC=float(sys.argv[2])
for v in VS:
    OV.clear(); OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
    th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
    print(f"{arm:13s} qc {QC} {str(v):18s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
