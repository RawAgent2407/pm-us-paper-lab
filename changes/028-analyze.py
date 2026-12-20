import json,random,statistics as st
R=json.load(open('/tmp/claude-0/s/o28.json')); fs=sorted(R); n=len(fs); h=n//2
tr,te=fs[:h],fs[h:]
arms=list(R[fs[0]])
def tot(a,F): return sum(R[f][a]['pnl'] for f in F)
def worst(a,F): return min(R[f][a]['pnl'] for f in F)
random.seed(1)
def boot(a,b,F):
    d=[R[f][a]['pnl']-R[f][b]['pnl'] for f in F]; m=[]
    for _ in range(4000): m.append(sum(random.choice(d) for _ in d))
    m.sort(); return sum(d),m[200],m[3800]
print(n,len(tr),len(te))
for b,pre in (('base','base'),('active_only','ao')):
    print(b,'TRAIN %.2f TEST %.2f worst %.2f'%(tot(b,tr),tot(b,te),worst(b,te)))
    for a in arms:
        if a.startswith(pre+'_x'):
            d=boot(a,b,te); print(' %-18s TR %7.2f TE %7.2f worst %6.2f diff %6.2f [%6.2f,%6.2f]'%(a,tot(a,tr),tot(a,te),worst(a,te),*d))
# diagnostic
for b in ('base','active_only'):
    prev={};after_l=[];after_w=[];
    for f in fs:
        last={}
        for sl,c,t in R[f][b]['cyc']:
            if sl in last:
                (after_l if last[sl]<0 else after_w).append(c)
            last[sl]=c
    print(b,'cycles after loss n=%d mean=%.3f | after win n=%d mean=%.3f'%(len(after_l),st.mean(after_l) if after_l else 0,len(after_w),st.mean(after_w) if after_w else 0))
