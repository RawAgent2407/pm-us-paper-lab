import pickle,bisect,statistics as st
meta,books,fileof,files=pickle.load(open('d.pkl','rb'))
def at(bk,ts,t,tol=600):
    i=bisect.bisect_right(ts,t)-1
    return bk[i] if i>=0 and t-ts[i]<=tol else None
for L in (1,3):
  rows=[]
  for s,bk in books.items():
    ev=meta.get(s)
    if not ev or len(bk)<20: continue
    ts=[b[0] for b in bk]; a=at(bk,ts,ev-L*3600); z=at(bk,ts,ev-60)
    if not a or not z: continue
    if a[2]-a[1]>0.05: continue
    ma=(a[1]+a[2])/2; mz=(z[1]+z[2])/2
    rows.append((ev,s,ma,mz-ma,(a[2]-a[1])))
  rows.sort(); print(L,len(rows))
  for lo,hi in ((0.1,0.4),(0.4,0.6),(0.6,0.9)):
    r=[x for x in rows if lo<=x[2]<hi]
    if len(r)<4: continue
    d=[x[3] for x in r]; print(' ',lo,hi,len(r),'mean drift c',round(100*st.mean(d),2),'sd',round(100*st.pstdev(d),2),'mean spr c',round(100*st.mean(x[4] for x in r),2))
