# Paired per-file bootstrap of variant vs baseline from pass42_proto.py outputs (/tmp/claude-0/p42_<arm>_<qc>_<vi>.json). Own analysis, 56 files, 4000 resamples.
import json,random,sys,glob
random.seed(1)
for arm in ('x_ao_newlow300','active_only','champion'):
  for qc in ('1.0','0.25'):
    try: b=json.load(open(f'/tmp/claude-0/p42_{arm}_{qc}_0.json'))
    except Exception: continue
    for vi in range(1,6):
        try: v=json.load(open(f'/tmp/claude-0/p42_{arm}_{qc}_{vi}.json'))
        except Exception: continue
        d=[y-x for x,y in zip(b,v)]; n=len(d)
        bs=sorted(sum(random.choice(d) for _ in range(n)) for _ in range(4000))
        top3=sum(sorted(d,reverse=True)[:3])
        print(f"{arm:15s} qc{qc:5s} v{vi} paired {sum(d):+7.1f} CI[{bs[100]:+.0f},{bs[3899]:+.0f}] up {sum(x>0 for x in d)} down {sum(x<0 for x in d)} top3 {top3:+.0f} worst {min(b):+.1f}->{min(v):+.1f}")
