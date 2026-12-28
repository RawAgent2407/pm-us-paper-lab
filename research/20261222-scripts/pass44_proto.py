# Researcher pass 44: run-range cap (_rng R, slug-level) and game-family range cap (_grng R): skip BUY once the bid has swung >= R inside this run (max-min, any time).
# Derived from pass42_proto.py; own replay, qc crude haircut, halves by file, same-file selection risk.
import sys,json,gzip,glob,collections
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
bot=p.bot
RNG={}   # key -> [min,max]
_o=bot.strategy
def fam(slug):
    t=slug.split('-'); return '-'.join(t[:6]) if len(t)>=6 and t[4].isdigit() else slug
def strat(cfg,s,pos,expo,allowed):
    R=p.OV.get('_rng',0); G=p.OV.get('_grng',0)
    if allowed and R:
        lo,hi=RNG.get(s.slug,(s.bid,s.bid))
        if hi-lo>=R: allowed=False
    if allowed and G:
        lo,hi=RNG.get(('f',fam(s.slug)),(s.bid,s.bid))
        if hi-lo>=G: allowed=False
    return _o(cfg,s,pos,expo,allowed)
bot.strategy=strat
_run=p.run
def run(f,arm):
    RNG.clear(); orig=bot.Engine.snap
    def snap(self,sn,t):
        for k in (sn.slug,('f',fam(sn.slug))):
            lo,hi=RNG.get(k,(sn.bid,sn.bid)); RNG[k]=(min(lo,sn.bid),max(hi,sn.bid))
        return orig(self,sn,t)
    bot.Engine.snap=snap
    try: return _run(f,arm)
    finally: bot.Engine.snap=orig
if __name__=='__main__':
    arm=sys.argv[1]; p.QC=float(sys.argv[2]); files=p.files; h=len(files)//2
    VS=[{},{'_rng':0.4},{'_rng':0.6},{'_grng':0.5},{'_grng':0.7}]
    for vi,v in enumerate(VS):
        p.OV.clear(); p.OV.update(v); out=[run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:15s} qc {p.QC} {str(v):18s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
        json.dump(P,open(f'/tmp/claude-0/p44_{arm}_{p.QC}_{vi}.json','w'))
