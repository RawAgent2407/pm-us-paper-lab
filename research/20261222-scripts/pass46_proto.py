# Researcher pass 46: per-game BUY cap _gc (USD held cost across sibling markets sharing game key = slug minus first token and minus trailing line/v2, through date), on 61 files.
# Also _gl: ladder cap: block BUY if a DIFFERENT line of same (type,game) holds inventory (asc/tsc only). Derived from pass45/42 harness. Own replay, same-file selection risk.
import sys,json,re
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
bot=p.bot; _o=bot.strategy; LB={}
def gkey(sl):
    m=re.match(r'^[a-z]+-([a-z]+-[a-z0-9]+-[a-z0-9]+-\d{4}-\d\d-\d\d)',sl)
    return m.group(1) if m else None
def lkey(sl):
    m=re.match(r'^((?:asc|tsc)-[a-z]+-[a-z0-9]+-[a-z0-9]+-\d{4}-\d\d-\d\d)',sl)
    return m.group(1) if m else None
def strat(cfg,s,pos,expo,allowed):
    OV=p.OV
    gc=OV.get('_gc',0)
    if allowed and gc:
        g=gkey(s.slug)
        if g:
            held=sum(q*LB.get(k,0) for k,q in pos.items() if q>0 and gkey(k)==g)
            if held>=gc: allowed=False
    if allowed and OV.get('_gl'):
        l=lkey(s.slug)
        if l and any(q>0 and k!=s.slug and lkey(k)==l for k,q in pos.items()): allowed=False
    return _o(cfg,s,pos,expo,allowed)
bot.strategy=strat
def sh(orig):
    def f(self,sn,t): LB[sn.slug]=sn.bid; return orig(self,sn,t)
    return f
bot.Engine.snap=sh(bot.Engine.snap)
_run=p.run
def run(f,arm): LB.clear(); return _run(f,arm)
VS=[{},{'_gc':5},{'_gc':7.5},{'_gc':10},{'_gl':1},{'_gl':1,'_gc':10}]
if __name__=='__main__':
    arm=sys.argv[1]; p.QC=float(sys.argv[2]); files=p.files; h=len(files)//2
    sel=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(VS))
    for vi in sel:
        v=VS[vi]; p.OV.clear(); p.OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:22s} qc {p.QC} {str(v):22s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
        json.dump(P,open(f'/tmp/claude-0/p46_{arm}_{p.QC}_{vi}.json','w'))
