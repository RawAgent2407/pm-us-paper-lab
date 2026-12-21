import sys;sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
import load,collections,random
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
def boot(v,n=3000):
    if len(v)<2: return None
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
# per game: side-price series (live only). dip event: side peak mid>=PK earlier, then ask in [lo,hi] -> first entry
def ev_game(s,y,pk,lo,hi,slip=0.01,rnd=False):
    st=meta.get(s,0); out=[]
    for side in 'YN':
        peak=0; done=False
        for t,bid,ask in bk[s]:
            if t<st: continue
            p=ask if side=='Y' else 1-bid; m=((bid+ask)/2) if side=='Y' else 1-(bid+ask)/2
            peak=max(peak,m)
            if not done and lo<=p<hi and peak>=pk:
                done=True; win=(y==1) if side=='Y' else (y==0); q=p+slip
                out.append((1.0 if win else 0)-q-fee(q))
    return out
def ctrl(s,y,lo,hi,pk_max,slip=0.01):  # first-passage in band WITHOUT having peaked >=pk_max (non-dip favourites)
    st=meta.get(s,0); out=[]
    for side in 'YN':
        peak=0;done=False
        for t,bid,ask in bk[s]:
            if t<st: continue
            p=ask if side=='Y' else 1-bid; m=((bid+ask)/2) if side=='Y' else 1-(bid+ask)/2
            peak=max(peak,m)
            if not done and lo<=p<hi:
                done=True
                if peak<pk_max:
                    win=(y==1) if side=='Y' else (y==0); q=p+slip; out.append((1.0 if win else 0)-q-fee(q))
    return out
order=sorted(res,key=lambda s:bk[s][0][0]); cut=int(len(order)*.6)
for name,fn in (('dip pk.85 band.70-.85',lambda s:ev_game(s,res[s],.85,.70,.85)),
                ('dip pk.85 band.60-.85',lambda s:ev_game(s,res[s],.85,.60,.85)),
                ('dip pk.80 band.65-.78',lambda s:ev_game(s,res[s],.80,.65,.78)),
                ('NON-dip band.70-.85 (peak<.85)',lambda s:ctrl(s,res[s],.70,.85,.85))):
    for lab,ss in (('train',order[:cut]),('test',order[cut:]),('all',order)):
        v=[]
        for s in ss:
            r=fn(s)
            if r: v.append(sum(r)/len(r))
        print(name,lab,'games',len(v),'mean',round(sum(v)/max(1,len(v)),3),boot(v),'losers',sum(x<-0.3 for x in v))
