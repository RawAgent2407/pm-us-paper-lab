# Researcher prototype pass 26 (derived from pass25_proto.py): spread-scaled CAP, fee-normalised size, convex size: (A) pre-start buy stop, (B) spread-scaled buy size, (C) live buy-size multiplier.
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
    if k=='none' or not allowed: return orig(cfg,s,pos,expo,allowed)
    sp=s.ask-s.bid; c2=cfg
    if k in ('capsp','capsp_sz'):            # ('capsp', s0): max_pos_usd *= min(1, spread/s0); 'capsp_sz' also scales clip
        c2=dict(cfg); c2['max_pos_usd']=cfg['max_pos_usd']*min(1.0,sp/V[1])
    out=orig(c2,s,pos,expo,allowed); keep=[]
    for o in out:
        if o.side=="BUY_LONG":
            if k=='feesz':                   # ('feesz', K): qty *= min(1, spread / (K*theta*p(1-p)))  fee-normalised spread
                p=o.price; m=min(1.0, sp/max(1e-6,V[1]*0.0695*p*(1-p))); o.qty=max(1,int(o.qty*m))
            elif k in ('sz2f0','sz2f3','sz1f0'):   # convex size with floor 0 (drop) / 3 shares; sz1f0 = linear, floor 0
                pw=1 if k=='sz1f0' else 2; fl=3 if k=='sz2f3' else 0
                q=int(o.qty*min(1.0,sp/V[1])**pw)
                if q<fl: q=fl if fl else 0
                if q<=0: continue
                o.qty=q
            elif k=='capsp_sz':
                o.qty=max(1,int(o.qty*min(1.0,sp/V[1])))
            elif k=='spreadsz2':             # convex: (spread/s0)^2
                o.qty=max(1,int(o.qty*min(1.0,sp/V[1])**2))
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
VS=[('none',)]
ALL['champ_nl']={'name':'champ_nl','params':{'skip_live':True,'min_spread':0.02}}
for ms in (0.03,0.05):
    ALL[f'ao_ms{ms}']={'name':f'ao_ms{ms}','params':{'min_recent_trades':3,'min_spread':ms}}
    ALL[f'base_ms{ms}']={'name':f'base_ms{ms}','params':{'min_spread':ms}}
for arm in ('ao_ms0.03','ao_ms0.05','base_ms0.03','base_ms0.05'):
  for qc in (1.0,0.25):
    QC=qc
    for v in VS:
        V=v; out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:11s} qc {qc} {str(v):20s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
