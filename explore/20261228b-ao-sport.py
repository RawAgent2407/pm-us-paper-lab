import json,glob,collections,random,re
random.seed(2)
rows=[]
for f in sorted(glob.glob('results/*.json')):
    try:d=json.load(open(f))
    except: continue
    a=d.get('arms',{}).get('active_only')
    if a: rows.append(a)
cut=int(len(rows)*.6)
def units(rs):
    u=collections.defaultdict(float)
    for a in rs:
        for m,p in a['per_market'].items():u[m]+=p
    return u
def sport(m):
    p=m.split('-');return p[1] if len(p)>1 else '?'
def boot(v,B=2000):
    ms=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(B));return round(ms[int(.05*B)],2),round(ms[int(.95*B)],2)
ut,us=units(rows[:cut]),units(rows[cut:])
print(len(rows),'runs')
for s in sorted({sport(m) for m in list(ut)+list(us) if m.split('-')[0] in('aec','tsc')}):
    a=[v for m,v in ut.items() if sport(m)==s and m.split('-')[0] in('aec','tsc')];b=[v for m,v in us.items() if sport(m)==s and m.split('-')[0] in('aec','tsc')]
    if len(a)+len(b)>=5: print(f'{s:8s} train n{len(a):3d} sum {sum(a):7.1f} | test n{len(b):3d} sum {sum(b):7.1f}', boot(b) if len(b)>2 else '')
