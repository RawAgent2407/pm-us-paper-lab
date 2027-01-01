import gzip,json,glob,collections,statistics as st
files=sorted(glob.glob('databranch/rec/*.jsonl.gz'))
ev=[]
for fi,f in enumerate(files):
    ser=collections.defaultdict(list)
    def rd(f):
        try:
            for l in gzip.open(f,'rt'):
                yield l
        except EOFError: pass
    for l in rd(f):
        try: e=json.loads(l)
        except Exception: continue
        if e['k']=='b' and e['b']>0: ser[e['s']].append((e['t'],e['b'],e['a']))
    for s,v in ser.items():
        i=0;last=-1e9
        for j in range(len(v)):
            t,b,a=v[j]
            while v[i][0]<t-1800:i+=1
            lo=min(x[1] for x in v[i:j+1])
            if lo<=0.3 and b>=2.5*lo and b>=lo+0.15 and t-last>7200:
                last=t
                # future
                fut=[x for x in v[j:] if x[0]>=t+3600]
                f1=fut[0][1] if fut else None
                fin=v[-1][1]
                ev.append((fi,s,round(lo,3),round(b,3),f1,fin,a))
print(len(ev))
for x in ev: print(x)
d=[(x[4]-x[3]) for x in ev if x[4] is not None]
print('n',len(d),'mean 1h drift after spike',st.mean(d) if d else None, 'median',st.median(d) if d else None)
import random
def rep(es,name):
    d=[x[3]-0.005-x[5] for x in es]  # sell at spike bid less slip vs final bid
    if not d: print(name,'n0');return
    bs=[st.mean(random.choices(d,k=len(d))) for _ in range(2000)];bs.sort()
    print(name,'n',len(d),'mean gain/sh',round(st.mean(d),4),'90%CI',round(bs[100],4),round(bs[1900],4))
# dedupe to (slug) first event per slug
seen=set();u=[]
for x in ev:
    if x[1] in seen: continue
    seen.add(x[1]);u.append(x)
h=len(files)//2
rep(u,'all-uniq');rep([x for x in u if x[0]<h],'first half');rep([x for x in u if x[0]>=h],'second half')
for th in (0.5,0.7):
    rep([x for x in u if x[3]>=th and x[0]>=h],f'2nd half bid>={th}'); rep([x for x in u if x[3]>=th and x[0]<h],f'1st half bid>={th}')

print('--- BUY spike at ask, hold to final bid (sell at final bid-0.005), fee both')
def fee(p): return 0.0695*p*(1-p)
def rep2(es,name):
    d=[x[5]-0.005-x[6]-0.005-fee(x[6]) for x in es]
    if not d: print(name,'n0');return
    bs=[st.mean(random.choices(d,k=len(d))) for _ in range(2000)];bs.sort()
    print(name,'n',len(d),'mean/sh',round(st.mean(d),4),'CI',round(bs[100],4),round(bs[1900],4))
rep2(u,'all');rep2([x for x in u if x[0]<h],'1st');rep2([x for x in u if x[0]>=h],'2nd')
