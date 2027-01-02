import sys;sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
import load,collections,random
meta,ev=load.load()
bk=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if s.startswith('aec') and k=='b': bk[s].append((t,a,b))
fee=lambda p:0.0695*p*(1-p)
res={}
for s,v in bk.items():
    t,bid,ask=v[-1]
    if bid>=0.94 and ask>=0.95: res[s]=1
    elif ask<=0.06 and bid<=0.05: res[s]=0
def boot(v,n=3000):
    if len(v)<3: return None
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
rows=[]
for s,y in res.items():
    st=meta.get(s,0); v=bk[s]
    for side in 'YN':
        cross=0;prev=None;mx=0;mn=1;lastm=None;absmv=0
        for i,(t,bid,ask) in enumerate(v):
            m=(bid+ask)/2
            if t>=st:
                if prev is not None and (prev-.5)*(m-.5)<0: cross+=1
                if lastm is not None: absmv+=abs(m-lastm)
                lastm=m;prev=m
            p=ask if side=='Y' else 1-bid
            if t<st or not(0.70<=p<0.90): continue
            win=(y==1) if side=='Y' else (y==0); q=p+.01
            rows.append(dict(s=s,cross=cross,mv=absmv,net=(1.0 if win else 0)-q-fee(q)));break
allg=sorted(res,key=lambda s:meta.get(s,0)); cut=set(allg[:int(len(allg)*.6)])
def rep(name,f):
    for lab,sel in (('train',lambda r:r['s'] in cut),('test',lambda r:r['s'] not in cut)):
        v=[r['net'] for r in rows if sel(r) and f(r)]
        if v: print(f'{name:14s}{lab:6s} n{len(v):3d} {sum(v)/len(v):+.3f} {boot(v)}')
print(len(rows))
rep('cross0',lambda r:r['cross']==0);rep('cross1-2',lambda r:1<=r['cross']<=2);rep('cross3+',lambda r:r['cross']>=3)
rep('mv<.15',lambda r:r['mv']<.15);rep('mv.15-.4',lambda r:.15<=r['mv']<.4);rep('mv>=.4',lambda r:r['mv']>=.4)
print('--- thirds by game start, cross0 vs cross>=1')
g=sorted(res,key=lambda s:meta.get(s,0)); n=len(g)
for k in range(3):
    S=set(g[k*n//3:(k+1)*n//3])
    for nm,f in (('cross0',lambda r:r['cross']==0),('cross>=1',lambda r:r['cross']>=1)):
        v=[r['net'] for r in rows if r['s'] in S and f(r)]
        print(k,nm,len(v),round(sum(v)/max(1,len(v)),3),boot(v))
# slip 3c robustness for cross0
for sl in (0.03,):
    v=[r['net']-(sl-.01) -0 for r in rows if r['cross']==0]
    print('cross0 slip3c all',len(v),round(sum(v)/len(v),3),boot(v))
print('cross0 per sport-ish prefix n', collections.Counter(r['s'].split('-')[1] if '-' in r['s'] else '?' for r in rows if r['cross']==0).most_common(6))
