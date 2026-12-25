# Researcher pass 32 (post-exit re-buy ceiling _rbx/_rbt, post-exit cooldown _rcd). Derived from pass31_proto.py. Orig: # Researcher pass 31: pre-resolution buy stop (_endh hours) and mid-shock buy pause (_shw s, _shx price). Derived from pass30_proto.py. Own replay, NO CIs.
# Researcher pass 29 prototype (stale-book order TTL; spread relative to own history). Derived from pass28b_proto.py. Orig:: event-level exposure cap + stale-inventory unwind (derived from pass27_proto.py); from pass 26 (derived from pass25_proto.py): spread-scaled CAP, fee-normalised size, convex size: (A) pre-start buy stop, (B) spread-scaled buy size, (C) live buy-size multiplier.
# Own replay, halting 30s tick, halves by file order, NO CIs. qc = crude queue haircut for prints AT our price. Main bot.py/arms.json (cwd-independent paths).
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
QC=0.25; V=('none',); NOW=[0.0]; META={}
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
LS={}
_of=bot.Paper._fill
def _fill2(self,o,q):
    if o.side=='SELL_LONG': LS[o.slug]=(NOW[0],o.price)
    return _of(self,o,q)
bot.Paper._fill=_fill2
MID=collections.defaultdict(collections.deque)
_orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    H=OV.get('_endh',0); W=OV.get('_shw',0); X=OV.get('_shx',0)
    if allowed and H:
        et=META.get(s.slug)
        if et and 0<et-NOW[0]<H*3600: allowed=False
    if allowed and W:
        d=MID[s.slug]; m=(s.bid+s.ask)/2; ref=None
        for t,v in d:
            if t>=NOW[0]-W: ref=v; break
        if ref is not None and abs(m-ref)>=X: allowed=False
    X=OV.get('_rbx'); T=OV.get('_rbt',1e9); CD=OV.get('_rcd',0)
    if allowed and s.slug in LS:
        t0,p0=LS[s.slug]
        if CD and NOW[0]-t0<CD: allowed=False
        elif X is not None and NOW[0]-t0<T and s.bid+0.001>p0-X: allowed=False
    return _orig(cfg,s,pos,expo,allowed)
bot.strategy=strat
def run(f,arm):
    a=dict(ALL[arm]); a['params']=dict(a['params']); a['params'].update({k:v for k,v in OV.items() if not k.startswith('_')})
    eng=None; last=0; NOHI=OV.get('_nohi'); YESQ=OV.get('_yes',1)
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta':
                eng=bot.Engine([a],e['m']); META.clear(); META.update(e['m'])
                for k,v in list(e['m'].items()): eng.meta[k+'#NO']=v
            elif e['k']=='b':
                sl=e['s']; b_,a_=e['b'],e['a']
                if YESQ: eng.snap(bot.Snap(sl,b_,a_),e['t'])
                if NOHI is not None and a_<=NOHI:   # mirror: NO leg only when YES is a longshot (ask<=NOHI)
                    eng.snap(bot.Snap(sl+'#NO',round(1-a_,4),round(1-b_,4)),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t':
                eng.trade(e['s'],e['p'],e['q'],e['t'])
                if NOHI is not None: eng.trade(e['s']+'#NO',round(1-e['p'],4),e['q'],e['t'])
    except EOFError: pass
    r=eng.results()[arm]; r['no_pnl']=sum(v for k,v in r['per_market'].items() if k.endswith('#NO')); return r
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz'))
arm=sys.argv[1]; QC=float(sys.argv[2]); OV.update({'_nohi':float(sys.argv[3]),'_yes':0})
import re
M=collections.defaultdict(float); P=[]
for f in files:
    r=run(f,arm); P.append(r['pnl'])
    for k,v in r['per_market'].items(): M[k]+=v
vals=sorted(M.values()); n=len(vals); tot=sum(vals)
print(arm,'qc',QC,'nohi',sys.argv[3],'total',round(tot,1),'markets',n,'pos',sum(v>0 for v in vals),'top3',[round(x,1) for x in vals[-3:]],'ex-top5',round(tot-sum(vals[-5:]),1),'worst',[round(x,1) for x in vals[:3]],'runs+',sum(p>0 for p in P),'/',len(P))
E=collections.defaultdict(float)
for k,v in M.items():
    m=re.search(r'(\d{4}-\d{2}-\d{2})',k); p=k.replace('#NO','').split('-'); E[(m.group(1) if m else 'x')+'|'+'-'.join(p[:4])]+=v
ev=sorted(E.values()); print('events',len(ev),'ex-top3 events',round(sum(ev[:-3]),1),'top3',[round(x,1) for x in ev[-3:]])
import random; random.seed(7); vs=list(E.values()); bs=sorted(sum(random.choice(vs) for _ in range(len(vs))) for _ in range(4000)); print('event-boot 90% CI',round(bs[200],1),round(bs[3800],1))
