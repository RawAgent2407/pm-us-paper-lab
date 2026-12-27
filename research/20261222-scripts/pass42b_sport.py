# Researcher pass 42b: sport-token skip (_skp = second slug token) alone and with ask fresh-low 300 s. Walk-forward flavour: tokens chosen from TRAIN-half only (negative in train) and judged on TEST.
import sys,json,collections
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
arm=sys.argv[1]; p.QC=float(sys.argv[2]); files=p.files; h=len(files)//2
SK=['nhl','atp','ucl','epl','itfwo','lal','btc']      # in-sample list from pass42 split (neg in both halves)
for v in [{'_skp':SK},{'_skp':SK,'_alw':300},{'_skp':['nhl','atp','ucl','epl','itfwo','lal']},{'_skp':['cfb']}]:
    p.OV.clear(); p.OV.update(v); out=[p.run(f,arm) for f in files]; P=[r['pnl'] for r in out]
    th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
    print(f"{arm:15s} qc {p.QC} {str(v)[:60]:60s} TRAIN {sum(P[:h]):+7.1f} TEST {sum(P[h:]):+7.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)}",flush=True)
