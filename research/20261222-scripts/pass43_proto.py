import sys,glob,collections,json
arm=sys.argv[1]; qc=float(sys.argv[2]); vi=int(sys.argv[3])
sys.argv=['x']
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
p.QC=qc
V=[{},{'min_recent_trades':6},{'min_recent_trades':10},{'min_recent_trades':3,'window_min':10}][vi]
p.OV.clear();p.OV.update(V)
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz'));h=len(files)//2
out=[p.run(f,arm) for f in files];P=[r['pnl'] for r in out]
th=[sum(P[i*len(P)//3:(i+1)*len(P)//3]) for i in range(3)]
print(arm,qc,V,f"TRAIN {sum(P[:h]):+.1f} TEST {sum(P[h:]):+.1f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in out)} fees {sum(r['fees'] for r in out):.1f}")
json.dump(P,open(f'{sys.path[0]}/../../../../../../tmp/claude-0/p43_{arm}_{qc}_{vi}.json','w')) if 0 else json.dump(P,open(f'/tmp/claude-0/p43_{arm}_{qc}_{vi}.json','w'))
