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
import re
DRE=re.compile(r'\d{4}-\d{2}-\d{2}')
def gkey(slug):
    m=DRE.search(slug)
    if not m: return None
    p=slug.split('-'); return '-'.join(p[1:4])+'|'+m.group(0) if len(p)>4 else None
GROUP=collections.defaultdict(set); LASTMOVE={}   # key -> {slug: (t_move, |move|)}
BLOCK={}   # slug -> until t
MID=collections.defaultdict(collections.deque)
_orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    SX=OV.get('_sbx',0)
    if allowed and SX and not OV.get('_sbm'):
        if BLOCK.get(s.slug,0)>NOW[0]: allowed=False
    H=OV.get('_endh',0); W=OV.get('_shw',0); X=OV.get('_shx',0)
    if allowed and H:
        et=META.get(s.slug)
        if et and 0<et-NOW[0]<H*3600: allowed=False
    if allowed and W:
        d=MID[s.slug]; m=(s.bid+s.ask)/2; ref=None
        for t,v in d:
            if t>=NOW[0]-W: ref=v; break
        if ref is not None and abs(m-ref)>=X: allowed=False
    out=_orig(cfg,s,pos,expo,allowed)
    if SX and OV.get('_sbm') and BLOCK.get(s.slug,0)>NOW[0]:
        for o in out:
            if o.side=='BUY_LONG': o.qty=max(1,int(o.qty*OV['_sbm']))
    return out
bot.strategy=strat
def run(f,arm):
    a=dict(ALL[arm]); a['params']=dict(a['params']); a['params'].update({k:v for k,v in OV.items() if not k.startswith('_')})
    eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([a],e['m']); META.clear(); META.update(e['m']); MID.clear(); GROUP.clear(); BLOCK.clear()
            elif e['k']=='b':
                SX=OV.get('_sbx',0)
                if SX:
                    k=gkey(e['s']); mm=(e['b']+e['a'])/2
                    if k:
                        d0=MID[e['s']]; ref=None
                        for t0,v0 in d0:
                            if t0>=e['t']-OV['_sbw']: ref=v0; break
                        if ref is not None and abs(mm-ref)>=SX:
                            for sib in GROUP[k]:
                                if sib!=e['s']: BLOCK[sib]=e['t']+OV['_sbp']
                        GROUP[k].add(e['s'])
                MID[e['s']].append((e['t'],(e['b']+e['a'])/2))
                while MID[e['s']] and MID[e['s']][0][0]<e['t']-1000: MID[e['s']].popleft()
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()[arm]
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
VS=[{},{'_sbx':0.02,'_sbw':60,'_sbp':120,'_sbm':1.5},{'_sbx':0.02,'_sbw':60,'_sbp':120,'_sbm':2.0},{'_sbx':0.04,'_sbw':60,'_sbp':300,'_sbm':2.0},{'_sbx':0.02,'_sbw':120,'_sbp':300,'_sbm':1.5}]
arm=sys.argv[1]; QC=float(sys.argv[2])
for v in VS:
    OV.clear(); OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
    th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
    print(f"{arm:13s} qc {QC} {str(v):44s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
