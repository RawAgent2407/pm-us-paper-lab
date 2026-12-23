import pickle,bisect,random
meta,books,fileof,files=pickle.load(open('d.pkl','rb'))
TH=0.0695;SL=0.005
games=[]
for s,bk in books.items():
    if not s.startswith('aec-') or s not in meta: continue
    fb,fa=bk[-1][1],bk[-1][2]; out=1.0 if fb>=0.98 else 0.0 if fa<=0.02 else None
    if out is None: continue
    games.append((meta[s],s,bk,out))
games.sort(); print(len(games))
def trade(bk,ev,L,lo,hi):
    ts=[b[0] for b in bk]; t=ev-L*3600; i=bisect.bisect_left(ts,t)
    if i>=len(ts) or ts[i]-t>900 or ts[i]>=ev: return None
    _,b,a=bk[i]
    if a-b>0.04: return None
    for side,p,w in (('y',a+SL,1.0),('n',1-b+SL,0.0)):
        if lo<=p<=hi:
            win=(w==bk[-1][1]>=0.98) if side=='y' else (bk[-1][2]<=0.02)
            q=5/p; return q*((1 if win else 0)-p)-TH*q*p*(1-p)
    return None
for L in (0.25,0.5,1,2,4):
  for lo,hi in ((0.7,0.8),(0.8,0.9),(0.9,0.97),(0.6,0.97)):
    r=[(g[0],trade(g[2],g[0],L,lo,hi)) for g in games]; r=[x for x in r if x[1] is not None]
    if len(r)<5: continue
    h=len(r)//2; a=sum(x[1] for x in r[:h]); b=sum(x[1] for x in r[h:])
    print(L,lo,hi,len(r),round(a,2),round(b,2))
