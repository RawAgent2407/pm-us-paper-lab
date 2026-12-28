import json,glob,collections,random
random.seed(3)
rows=[]
for f in sorted(glob.glob('results/*.json')):
    try:d=json.load(open(f))
    except: continue
    a=d.get('arms',{}).get('active_only')
    if a: rows.append(a)
cut=int(len(rows)*.6)
def U(rs):
    u=collections.defaultdict(float)
    for a in rs:
        for m,p in a['per_market'].items():u[m]+=p
    return u
ut,us=U(rows[:cut]),U(rows[cut:])
ok=lambda m:m.split('-')[0] in('aec','tsc')
both=[m for m in ut if m in us and ok(m)]
print(len(rows),'runs; aec/tsc mkts in both halves',len(both))
for name,sel in(('train loser (<-0.5)',lambda m:ut[m]<-0.5),('train winner (>0.5)',lambda m:ut[m]>0.5)):
    v=[us[m] for m in both if sel(m)]
    if v:
        B=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(2000))
        print(name,'n',len(v),'test sum',round(sum(v),1),'mean',round(sum(v)/len(v),2),'CI90',round(B[100],2),round(B[1900],2))
# concentration
t=sorted(us.items(),key=lambda x:x[1]);print('test worst5',[(m[:30],round(v,1)) for m,v in t[:5]]);print('test best5',[(m[:30],round(v,1)) for m,v in t[-5:]])
