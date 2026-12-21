import json,sys,random
R=json.load(open(sys.argv[1])); fs=sorted(R); h=len(fs)//2
H={"TRAIN":fs[:h],"TEST":fs[h:]}
names=list(next(iter(R.values())))
tot=lambda n,fl:sum(R[f][n]['pnl'] for f in fl)
fil=lambda n,fl:sum(R[f][n]['fills'] for f in fl)
wor=lambda n,fl:min(R[f][n]['pnl'] for f in fl)
def boot(a,b,fl):
    d=[R[f][a]['pnl']-R[f][b]['pnl'] for f in fl];random.seed(1)
    s=sorted(sum(random.choices(d,k=len(d)))for _ in range(4000));return s[200],s[3800]
print(len(fs),h)
for n in names:
    b=n.split('_rv')[0]
    r=" | ".join(f"{k} {tot(n,fl):+8.2f} f{fil(n,fl):5d} w{wor(n,fl):+7.2f}" for k,fl in H.items())
    ci="" if n==b else " dTEST %+.2f CI[%+.1f,%+.1f] dTRAIN %+.2f"%((tot(n,H['TEST'])-tot(b,H['TEST']),)+boot(n,b,H['TEST'])+(tot(n,H['TRAIN'])-tot(b,H['TRAIN']),))
    print(f"{n:24s}{r}{ci}")
