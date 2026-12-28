import json,glob,collections,random
random.seed(1)
rows=[]
for f in sorted(glob.glob('results/*.json')):
    try:d=json.load(open(f))
    except: continue
    a=d.get('arms',{}).get('active_only')
    if a: rows.append((f,a))
n=len(rows);cut=int(n*.6)
def units(rs):
    u=collections.defaultdict(float)
    for f,a in rs:
        for m,p in a['per_market'].items(): u[m]+=p   # independent unit = market (sum across runs)
    return u
def boot(v,B=3000):
    if not v: return None
    ms=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(B));return ms[int(.05*B)],ms[int(.95*B)]
def rep(nm,u,keep):
    v=[p for m,p in u.items() if keep(m)]
    if not v: print(nm,'none');return
    s=sum(v);tr=sorted(v)
    ex=sum(tr[:-3]) if len(v)>6 else float('nan')  # drop top-3 winners
    print(f'{nm:28s} n_mkts {len(v):3d} sum {s:8.2f} mean/mkt {s/len(v):+.3f} CI90 {boot(v)} sum_ex_top3 {ex:.2f}')
pre=lambda m:m.split('-')[0]
F={'aec+tsc':lambda m:pre(m) in('aec','tsc'),'aec':lambda m:pre(m)=='aec','not aec/tsc':lambda m:pre(m) not in('aec','tsc'),
 'asc':lambda m:pre(m)=='asc','all':lambda m:True,'aec nfl':lambda m:pre(m)=='aec' and '-nfl-' in m,'aec nba':lambda m:pre(m)=='aec' and '-nba-' in m,'aec other':lambda m:pre(m)=='aec' and '-nfl-' not in m and '-nba-' not in m}
for nm,rs in(('TRAIN older60%',rows[:cut]),('TEST newer40%',rows[cut:])):
    print(nm,len(rs),'runs'); u=units(rs)
    for k,fn in F.items(): rep(k,u,fn)
# test excluding the 4 largest-abs test markets
u=units(rows[cut:]);big=sorted(u,key=lambda m:-abs(u[m]))[:5];print('largest test markets',[(m,round(u[m],1)) for m in big])
print('--- per prefix (sum, n_mkts) train | test')
ut,us=units(rows[:cut]),units(rows[cut:])
for p in sorted({pre(m) for m in list(ut)+list(us)}):
    a=[v for m,v in ut.items() if pre(m)==p];b=[v for m,v in us.items() if pre(m)==p]
    if len(a)+len(b)>=6: print(f'{p:8s} train {sum(a):7.2f} n{len(a):3d} | test {sum(b):7.2f} n{len(b):3d}')
