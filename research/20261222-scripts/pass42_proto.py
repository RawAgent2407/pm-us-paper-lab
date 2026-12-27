# Researcher pass 42: (a) ask fresh-low BUY skip (_alw s), (b) drop-then-stabilise gate: BUY only if bid is >= _dgd below its max over _dgw s (buy drops) AND (arm has newlow300) ; (c) per-sport P&L split.
# Derived from pass41_proto.py. Own replay, halting 30 s tick, qc crude haircut, halves by file, NO CIs here (see pass42_paired.py).
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
QC=1.0; NOW=[0.0]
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
OV={}; BID=collections.defaultdict(collections.deque); ASK=collections.defaultdict(collections.deque)
_orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    if allowed and OV.get('_skp') and (s.slug.split('-')+['',''])[1] in OV['_skp']: allowed=False
    if allowed:
        W=OV.get('_alw',0)
        if W:
            lo=min((v for t,v in ASK[s.slug] if t>=NOW[0]-W),default=None)
            if lo is not None and s.ask<=lo+OV.get('_alt',0): allowed=False
        W=OV.get('_dgw',0)
        if W and allowed:
            hi=max((v for t,v in BID[s.slug] if t>=NOW[0]-W),default=None)
            if hi is None or hi-s.bid<OV['_dgd']: allowed=False
    return _orig(cfg,s,pos,expo,allowed)
bot.strategy=strat
def run(f,arm):
    a=dict(ALL[arm]); a['params']=dict(a['params']); a['params'].update({k:v for k,v in OV.items() if not k.startswith('_')})
    eng=None; last=0; BID.clear(); ASK.clear()
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([a],e['m'])
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                for D,v in ((BID,e['b']),(ASK,e['a'])):
                    d=D[e['s']]; d.append((e['t'],v))
                    while d and d[0][0]<e['t']-3700: d.popleft()
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()[arm]
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
VS=[{},{'_alw':300},{'_alw':900},{'_dgw':3600,'_dgd':0.03},{'_dgw':3600,'_dgd':0.06},{'_dgw':900,'_dgd':0.02}]
if __name__=='__main__':
    arm=sys.argv[1]; QC=float(sys.argv[2]); persp=collections.defaultdict(float)
    for vi,v in enumerate(VS):
        OV.clear(); OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:15s} qc {QC} {str(v):34s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
        json.dump(P,open(f'/tmp/claude-0/p42_{arm}_{QC}_{vi}.json','w'))
        if vi==0:
            sp=collections.defaultdict(lambda:[0,0.0,0.0])
            for i,r in enumerate(out):
                for k,p in r['per_market'].items():
                    t=k.split('-')[1] if '-' in k else k; sp[t][0 if i<h else 1]+=p
            print(' SPORT split (TRAIN/TEST):',{t:(round(a,1),round(b,1)) for t,(a,b,_) in sorted(sp.items(),key=lambda x:x[1][0]+x[1][1])},flush=True)
