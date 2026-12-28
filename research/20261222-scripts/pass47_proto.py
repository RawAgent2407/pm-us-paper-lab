# Researcher pass 47: (a) max_fills_per_hour (existing engine param, never swept) as whipsaw-loss cap; (b) _askpad: SELL price = ask-0.001+pad (passive exit). Own replay, same-file selection risk.
import sys,json
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
bot=p.bot; _o=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    out=_o(cfg,s,pos,expo,allowed); pad=p.OV.get('_askpad',0)
    if pad:
        out=[bot.Order(o.slug,o.side,round(min(0.99,o.price+pad),3),o.qty) if o.side=="SELL_LONG" else o for o in out]
    return out
bot.strategy=strat
VS=[{},{'max_fills_per_hour':3},{'max_fills_per_hour':6},{'max_fills_per_hour':10},{'max_fills_per_hour':20},{'_askpad':0.002},{'_askpad':0.005}]
if __name__=='__main__':
    arm=sys.argv[1]; p.QC=float(sys.argv[2]); files=p.files; h=len(files)//2
    sel=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(VS))
    for vi in sel:
        v=VS[vi]; p.OV.clear(); p.OV.update(v); out=[p.run(f,arm) for f in files]; P=[r['pnl'] for r in out]
        th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
        print(f"{arm:22s} qc {p.QC} {str(v):26s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}",flush=True)
        json.dump(P,open(f'/tmp/claude-0/p47_{arm}_{p.QC}_{vi}.json','w'))
