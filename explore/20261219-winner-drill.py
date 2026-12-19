import json,glob,collections,random
rows=[]
for f in sorted(glob.glob('results/*.json')):
    try:d=json.load(open(f))
    except: continue
    if 'arms' not in d: continue
    a=d['arms'].get('active_only')
    if not a: continue
    for m,p in (a.get('per_market') or {}).items(): rows.append((d['run_id'],m,p))
runs=sorted(set(r[0] for r in rows)); cut=runs[int(len(runs)*.6)]
tr=[r for r in rows if r[0]<cut]; te=[r for r in rows if r[0]>=cut]
def pre(m): return m.split('-')[0]
def spo(m): s=m.split('-'); return s[1] if pre(m) in('aec','asc','tsc') else 'x'
def boot(v,n=4000):
    random.seed(1); 
    if not v:return (0,0)
    b=sorted(sum(random.choice(v) for _ in v) for _ in range(n)); return round(b[int(.05*n)],2),round(b[int(.95*n)],2)
def rep(name,sel):
    for lab,S in(('train',tr),('test',te)):
        v=[r[2] for r in S if sel(r[1])]
        top=sorted(v)[-1] if v else 0
        print(f'{name:28s}{lab:6s} units={len(v):3d} pnl={sum(v):8.2f} ex-top1={sum(v)-top:8.2f} CI90={boot(v)}')
rep('ALL',lambda m:True)
rep('sports game (aec/asc/tsc)',lambda m:pre(m) in('aec','asc','tsc'))
rep('aec only',lambda m:pre(m)=='aec')
rep('asc only',lambda m:pre(m)=='asc')
rep('tsc only',lambda m:pre(m)=='tsc')
rep('NOT game types (loser slice)',lambda m:pre(m) not in('aec','asc','tsc'))
rep('aimrc+tec+aachc+aimc',lambda m:pre(m) in('aimrc','tec','aachc','aimc'))
print('by sport (game types), pooled')
c=collections.defaultdict(list)
for r in rows:
    if pre(r[1]) in('aec','asc','tsc'): c[(pre(r[1]),r[1].split('-')[1])].append((r[0]<cut,r[2]))
for k,v in sorted(c.items(),key=lambda x:-sum(p for _,p in x[1])): print(k,'n',len(v),'train',round(sum(p for t,p in v if t),2),'test',round(sum(p for t,p in v if not t),2))
print('top markets test aec/asc/tsc:')
for r in sorted([r for r in te if pre(r[1]) in('aec','asc','tsc')],key=lambda r:-r[2])[:6]+sorted([r for r in te if pre(r[1]) in('aec','asc','tsc')],key=lambda r:r[2])[:5]: print(r)
