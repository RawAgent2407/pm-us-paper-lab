import sys;sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
import load,collections,random,datetime
meta,ev=load.load()
bk=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if k=='b' and s.startswith('aec'): bk[s].append((t,a,b))
fee=lambda p:0.0695*p*(1-p)
res={}
for s,v in bk.items():
    t,bid,ask=v[-1]
    if bid>=0.94 and ask>=0.95: res[s]=1
    elif ask<=0.06 and bid<=0.05: res[s]=0
print('games resolved',len(res),'of',len(bk))
def boot(v,n=3000):
    if len(v)<2: return None
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
# first-passage entry per side at ask>=th (live: t>=start). record features
rows=[]
for s,y in res.items():
    st=meta.get(s,0)
    for side in 'YN':
        for t,bid,ask in bk[s]:
            if t<st: continue
            p=ask if side=='Y' else 1-bid
            sp=ask-bid
            if p>=0.70 and p<0.90:
                win=(y==1) if side=='Y' else (y==0); q=p+0.01
                rows.append(dict(s=s,t=t,el=(t-st)/3600,p=p,sp=sp,net=(1.0 if win else 0)-q-fee(q),st=st,pre=t<st)); break
rows.sort(key=lambda r:r['st'])
print('entries',len(rows))
games=sorted({r['s'] for r in rows},key=lambda s:meta.get(s,0)); cut=int(len(games)*.6); tr=set(games[:cut])
def rep(name,f):
    for lab,sel in (('train',lambda r:r['s'] in tr),('test',lambda r:r['s'] not in tr)):
        v=[r['net'] for r in rows if f(r) and sel(r)]
        if v: print(f'{name:28s}{lab:6s} n{len(v):3d} mean {sum(v)/len(v):+.3f} {boot(v)}')
rep('all',lambda r:1)
for lo,hi in ((0,.5),(.5,1),(1,1.5),(1.5,2),(2,3),(3,99)): rep(f'elapsed {lo}-{hi}h',lambda r,lo=lo,hi=hi:lo<=r['el']<hi)
for lo,hi in ((.7,.75),(.75,.8),(.8,.85),(.85,.9)): rep(f'price {lo}-{hi}',lambda r,lo=lo,hi=hi:lo<=r['p']<hi)
for lo,hi in ((0,.015),(.015,.03),(.03,1)): rep(f'spread {lo}-{hi}',lambda r,lo=lo,hi=hi:lo<=r['sp']<hi)
rep('hour utc 0-12',lambda r:datetime.datetime.utcfromtimestamp(r['t']).hour<12)
rep('hour utc 12-24',lambda r:datetime.datetime.utcfromtimestamp(r['t']).hour>=12)
pre=collections.Counter(s.split('-')[1] if '-' in s else s[:6] for s in games); print(pre.most_common(8))
for sp in [k for k,_ in pre.most_common(5)]: rep('sport '+sp,lambda r,sp=sp:(r['s'].split('-')[1] if '-' in r['s'] else r['s'][:6])==sp)
print('--- thirds by game start')
n=len(games); import math
for i in range(3):
    g=set(games[i*n//3:(i+1)*n//3]); v=[r['net'] for r in rows if r['s'] in g]
    w=sum(x>0 for x in v)
    print('third',i,'games',len(g),'entries',len(v),'mean %+.3f'%(sum(v)/len(v)),boot(v),'winrate',round(w/len(v),2),'start',datetime.datetime.fromtimestamp(meta.get(games[i*n//3],0),datetime.UTC).date())
print('--- band 0.70-0.80 only, newest 15 entries'); b=[r for r in rows if r['p']<.8][-15:]; v=[r['net'] for r in b]; print(len(v),sum(v)/len(v),boot(v))
print('--- upper bound ask>=.9 excluded; implied-prob check: mean entry p',sum(r['p'] for r in rows)/len(rows),'realised win',sum(r['net']>-0.3 for r in rows)/len(rows))
