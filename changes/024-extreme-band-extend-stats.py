import json, random
R=json.load(open('R.json')); fs=sorted(R); h=len(fs)//2; tr,te=fs[:h],fs[h:]
random.seed(1)
def units(n,fl): return [v for f in fl for v in R[f][n]['per'].values()]
def tot(n,fl): return sum(R[f][n]['pnl'] for f in fl)
def worst(n,fl): return min(R[f][n]['pnl'] for f in fl)
def pdiff(n,ref,fl):
    d=[R[f][n]['pnl']-R[f][ref]['pnl'] for f in fl]; bs=[]
    for _ in range(2000): bs.append(sum(random.choice(d) for _ in d))
    bs.sort(); return sum(d),bs[100],bs[1900]
names=[n for n in R[fs[0]] ]
for n in names:
    ref='active_only' if n.startswith('ao') or n=='active_only' else 'base'
    d=pdiff(n,ref,te); dt=pdiff(n,ref,tr)
    print(f"{n:16s} TRAIN {tot(n,tr):8.1f} (d {dt[0]:+.1f}) TEST {tot(n,te):8.1f} d {d[0]:+.1f} [{d[1]:+.1f},{d[2]:+.1f}] worstrun {worst(n,te):.2f} fills {sum(R[f][n]['fills'] for f in te)}")
