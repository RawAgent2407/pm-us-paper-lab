import sys;sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
import load,collections,random
meta,ev=load.load()
bk=collections.defaultdict(list); tr_=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if not s.startswith('aec'): continue
    if k=='b': bk[s].append((t,a,b))
    else: tr_[s].append((t,a,b))   # price,qty
fee=lambda p:0.0695*p*(1-p)
res={}
for s,v in bk.items():
    t,bid,ask=v[-1]
    if bid>=0.94 and ask>=0.95: res[s]=1
    elif ask<=0.06 and bid<=0.05: res[s]=0
def boot(v,n=3000):
    if len(v)<2: return None
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
def build(mode,delay=0,slip=0.01):
    rows=[]
    for s,y in res.items():
        st=meta.get(s,0)
        for side in 'YN':
            for i,(t,bid,ask) in enumerate(bk[s]):
                if t<st: continue
                p=ask if side=='Y' else 1-bid
                if not(0.70<=p<0.90): continue
                ent=None
                if mode=='base': ent=p
                elif mode=='delay':  # enter at first book update >=delay s later, if still in band
                    for t2,b2,a2 in bk[s][i+1:]:
                        if t2>=t+delay:
                            p2=a2 if side=='Y' else 1-b2
                            ent=p2 if 0.70<=p2<0.95 else None; break
                elif mode=='print': # need a print within 60s at a price >= p (YES) / <=1-p (NO) i.e. ask-side liquidity proven
                    for t2,pr,q in tr_[s]:
                        if t<=t2<=t+60:
                            pp=pr if side=='Y' else 1-pr
                            if pp>=p-0.005: ent=max(p,pp); break
                if ent is None: break
                win=(y==1) if side=='Y' else (y==0); q=ent+slip
                rows.append(dict(s=s,st=st,net=(1.0 if win else 0)-q-fee(q))); break
    return rows
allg=sorted(res,key=lambda s:meta.get(s,0))
cut=set(allg[:int(len(allg)*.6)])
# cut by games present in base
for name,kw in (('base',dict(mode='base')),('delay30s',dict(mode='delay',delay=30)),('delay120s',dict(mode='delay',delay=120)),('print60s',dict(mode='print')),('base slip3c',dict(mode='base',slip=0.03)),('print60s slip2c',dict(mode='print',slip=0.02))):
    rows=build(**kw); 
    for lab,sel in (('all',lambda r:1),('train',lambda r:r['s'] in cut),('test',lambda r:r['s'] not in cut)):
        v=[r['net'] for r in rows if sel(r)]
        if v: print(f'{name:16s}{lab:6s} n{len(v):3d} mean {sum(v)/len(v):+.3f} {boot(v)}')
