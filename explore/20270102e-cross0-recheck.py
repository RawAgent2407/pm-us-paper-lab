import sys,re,random
sys.argv=['x']
src=open('/home/user/pm-us-paper-lab/databranch/explore/20270102d-fav-volhist.py').read().split("print(len(rows))")[0]
exec(src)
c0=[r for r in rows if r['cross']==0]
print('rows',len(rows),'cross0',len(c0),'games',len({r['s'] for r in c0}))
# cluster bootstrap by game (market id), all / train / test
def cboot(rs,n=3000):
    g={}
    for r in rs: g.setdefault(r['s'],[]).append(r['net'])
    ks=list(g); random.seed(2); out=[]
    for _ in range(n):
        v=[x for k in (random.choice(ks) for _ in ks) for x in g[k]]
        out.append(sum(v)/len(v))
    out.sort(); return round(out[int(.05*n)],3),round(out[int(.95*n)],3)
for lab,sel in(('all',lambda r:True),('train',lambda r:r['s'] in cut),('test',lambda r:r['s'] not in cut)):
    rs=[r for r in c0 if sel(r)]; v=[r['net'] for r in rs]
    print(lab,len(v),round(sum(v)/len(v),3),cboot(rs))
# by sport, cross0
for sp in ('nba','nfl','cfb'):
    for lab,sel in(('train',lambda r:r['s'] in cut),('test',lambda r:r['s'] not in cut)):
        v=[r['net'] for r in c0 if sel(r) and sp in r['s']]
        if v: print(sp,lab,len(v),round(sum(v)/len(v),3),boot(v))
# cross>=1 complement, all
v=[r['net'] for r in rows if r['cross']>=1]; print('cross>=1 all',len(v),round(sum(v)/len(v),3),boot(v))
