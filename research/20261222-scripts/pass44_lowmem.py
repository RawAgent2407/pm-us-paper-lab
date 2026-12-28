# Researcher pass 44b: skip BUY if the bid was <= m within the last L s (dead-cat-bounce after near-resolution collapse). Uses pass42 BID deque.
import sys,json
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
bot=p.bot; _o=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    L=p.OV.get('_lml',0)
    if allowed and L:
        lo=min((v for t,v in p.BID[s.slug] if t>=p.NOW[0]-L),default=1)
        if lo<=p.OV['_lmm'] and s.bid>lo: allowed=False
    return _o(cfg,s,pos,expo,allowed)
bot.strategy=strat
if __name__=='__main__':
    arm=sys.argv[1]; p.QC=float(sys.argv[2]); files=p.files; h=len(files)//2
    for vi,v in enumerate([{'_lml':1800,'_lmm':0.08},{'_lml':3600,'_lmm':0.10}]):
        p.OV.clear(); p.OV.update(v); out=[p.run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:15s} qc {p.QC} {str(v):28s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} last {P[-1]:+.1f} fills {sum(r['fills'] for r in out)}",flush=True)
        json.dump(P,open(f'/tmp/claude-0/p44b_{arm}_{vi}.json','w'))
