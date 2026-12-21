import json,sys,random
R=json.load(open(sys.argv[1])); fs=sorted(R); h=len(fs)//2
sets={'TRAIN':fs[:h],'TEST':fs[h:]}
arms=list(R[fs[0]]); random.seed(1)
def tot(a,F): return sum(R[f][a]['pnl'] for f in F if a in R[f])
def fills(a,F): return sum(R[f][a]['fills'] for f in F if a in R[f])
def worst(a,F): return min(R[f][a]['pnl'] for f in F if a in R[f])
def ci(a,b,F):
    d=[R[f][a]['pnl']-R[f][b]['pnl'] for f in F]; m=sorted(sum(random.choice(d) for _ in d) for _ in range(2000)); return m[100],m[1900]
print("files",len(fs),"train",h)
for a in arms:
    ctrl=a.split('_')[0]+"_ctl"; r=f"{a:12s}"
    for k,F in sets.items():
        lo,hi=ci(a,ctrl,F) if a!=ctrl else (0,0)
        r+=f" {k} {tot(a,F):+7.2f} f{fills(a,F):4.0f} w{worst(a,F):+6.2f} d[{lo:+.1f},{hi:+.1f}] |"
    print(r)
