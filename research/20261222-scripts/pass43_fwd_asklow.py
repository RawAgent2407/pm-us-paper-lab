import sys,glob
sys.argv=['x']
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/research/20261222-scripts')
import pass42_proto as p
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz'))[-2:]
print(files)
for arm in ('x_ao_newlow300','active_only','champion'):
  for qc in (1.0,0.25):
    p.QC=qc
    for v in ({},{'_alw':300}):
        p.OV.clear();p.OV.update(v)
        out=[p.run(f,arm) for f in files]
        print(arm,qc,v,[round(r['pnl'],2) for r in out],[r['fills'] for r in out],flush=True)
