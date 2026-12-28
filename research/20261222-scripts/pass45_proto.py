# Researcher pass 45: (a) _ipk: inventory price skew on BUY (bp -= k*held_usd/max_pos*spread), (b) _aga/_agh: ask aggressiveness when held_usd>=agh: ask = ask - a*(ask-bid-0.002) (maker-side unwind, no taker fee),
# (c) _tqf: toxic-print freeze: after a print at price <= bid - tq within 60 s (signed through-bid sweep), skip BUY for _tqs s.
# Derived from pass42_proto.py (same fill model, qc crude haircut, halving by file). Own replay, same-file selection risk.
import sys,json,collections
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
bot=p.bot
_o=bot.strategy
SWEEP={}
def strat(cfg,s,pos,expo,allowed):
    OV=p.OV
    tq=OV.get('_tq',0)
    if allowed and tq and s.slug in SWEEP and p.NOW[0]-SWEEP[s.slug]<OV.get('_tqs',300): allowed=False
    out=_o(cfg,s,pos,expo,allowed)
    held=pos.get(s.slug,0); sp=s.ask-s.bid; hu=held*s.bid
    k=OV.get('_ipk',0)
    if k and held>0:
        for o in out:
            if o.side=='BUY_LONG':
                o.price=round(o.price-k*min(1,hu/cfg['max_pos_usd'])*sp,3)
                if o.price<=0.01: o.qty=0
        out=[o for o in out if o.qty>0]
    a=OV.get('_aga',0)
    if a and held>0 and hu>=OV.get('_agh',3):
        for o in out:
            if o.side=='SELL_LONG': o.price=max(round(s.bid+0.001,3),round(o.price-a*(sp-0.002),3))
    return out
bot.strategy=strat
_ot=bot.Engine.trade
LASTB={}
def snap_hook(orig):
    def f(self,sn,t):
        LASTB[sn.slug]=sn.bid; return orig(self,sn,t)
    return f
def trade_hook(orig):
    def f(self,slug,price,qty,t):
        tq=p.OV.get('_tq',0)
        if tq and slug in LASTB and price<=LASTB[slug]-tq: SWEEP[slug]=t
        return orig(self,slug,price,qty,t)
    return f
bot.Engine.snap=snap_hook(bot.Engine.snap); bot.Engine.trade=trade_hook(bot.Engine.trade)
_run=p.run
def run(f,arm):
    SWEEP.clear(); LASTB.clear(); return _run(f,arm)
VS=[{},{'_ipk':0.5},{'_ipk':1.0},{'_ipk':2.0},{'_aga':0.5,'_agh':3},{'_aga':1.0,'_agh':3},{'_aga':1.0,'_agh':6},{'_tq':0.01,'_tqs':300},{'_tq':0.02,'_tqs':300},{'_tq':0.02,'_tqs':900}]
if __name__=='__main__':
    arm=sys.argv[1]; p.QC=float(sys.argv[2]); files=p.files; h=len(files)//2
    sel=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(VS))
    for vi in sel:
        v=VS[vi]; p.OV.clear(); p.OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:22s} qc {p.QC} {str(v):34s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
        json.dump(P,open(f'/tmp/claude-0/p45_{arm}_{p.QC}_{vi}.json','w'))
