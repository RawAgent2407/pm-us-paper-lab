import json,sys,random
R=json.load(open(sys.argv[1])); fs=sorted(R); h=len(fs)//2
halves={"TRAIN":fs[:h],"TEST":fs[h:]}
names=list(next(iter(R.values())).keys())
def units(n,fl): return [v for f in fl for v in [R[f][n]['per'][m]['pnl'] if isinstance(R[f][n]['per'][m],dict) else R[f][n]['per'][m] for m in R[f][n]['per']]]
def tot(n,fl): return sum(R[f][n]['pnl'] for f in fl)
def fills(n,fl): return sum(R[f][n]['fills'] for f in fl)
def worst(n,fl): return min(R[f][n]['pnl'] for f in fl)
def boot(a,b,fl):
    d=[R[f][a]['pnl']-R[f][b]['pnl'] for f in fl]; random.seed(1); s=sorted(sum(random.choices(d,k=len(d)))for _ in range(4000)); return s[200],s[3800]
print("files",len(fs),"train",len(halves['TRAIN']),"test",len(halves['TEST']))
for b in ("base","active_only","champion","x_fav85"):
    for n in [b]+[x for x in names if x.startswith(b+"_age")]:
        r=[]
        for k,fl in halves.items(): r.append(f"{k} {tot(n,fl):+8.2f} f{fills(n,fl):5d} worst{worst(n,fl):+7.2f}")
        ci="" if n==b else " pairedTEST %+.2f CI90[%+.1f,%+.1f] TRAINdiff %+.2f"%((tot(n,halves['TEST'])-tot(b,halves['TEST']),)+boot(n,b,halves['TEST'])+(tot(n,halves['TRAIN'])-tot(b,halves['TRAIN']),))
        print(f"{n:18s}"," | ".join(r),ci)
