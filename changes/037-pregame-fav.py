import pickle,sys,itertools,random
sys.path.insert(0,'.'); import bot
meta,ser=pickle.load(open('/tmp/ser.pk','rb'))
SLIP=0.005;TH=0.0695
def trades(lo,hi,pre_h,cats,pref=''):
    out=[]
    for s,v in ser.items():
        if not s.startswith(pref): continue
        if cats and bot.category(s) not in cats: continue
        fb,fa=v[-1][1],v[-1][2]
        res=1 if fb>=0.98 else 0 if fa<=0.02 else None
        if res is None: continue
        ev=meta.get(s)
        if not ev: continue
        for t,b,a in v:
            if t>=ev: break
            if t<ev-pre_h*3600: continue
            if a-b>0.06: continue
            for side,p,win in (('Y',a+SLIP,res==1),('N',1-b+SLIP,res==0)):
                if lo<=p<=hi:
                    pnl=(1 if win else 0)-p-TH*p*(1-p)
                    out.append((t,s,side,p,pnl/p)) # per $ staked
                    break
            else: continue
            break
    return out
def stat(x):
    if not x: return (0,0,0)
    return (len(x),round(sum(r[4] for r in x)*5,2),round(sum(1 for r in x if r[4]>0)/len(x),2))
if __name__=='__main__':
    for cats in ({'sports'},{'other'},None):
      for pre_h in (3,12,48,1000):
        for lo,hi in ((0.80,0.90),(0.88,0.95),(0.92,0.98),(0.85,0.95),(0.70,0.85)):
            x=trades(lo,hi,pre_h,cats)
            x.sort()
            h=len(x)//2
            print(sorted(cats) if cats else 'all',pre_h,lo,hi,'ALL',stat(x),'TR',stat(x[:h]),'TE',stat(x[h:]))
