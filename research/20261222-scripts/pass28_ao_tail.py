# Researcher pass 28: where does active_only's TEST (last-third) loss come from? per-market pnl, category, hours to event at first fill, fills.
import sys, json, gzip, glob, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); n=len(files)
H=collections.defaultdict(float); C=collections.defaultdict(int)
agg=collections.defaultdict(lambda:[0.0,0,[]])
for i,f in enumerate(files):
    eng=None; last=0; first={}
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e['k']=='meta': eng=bot.Engine([ALL['active_only']],{k:v for k,v in e['m'].items() if v}); meta=eng.meta
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    r=eng.results()['active_only']; pm=r.get('per_market') or r.get('per') or {}
    for s,v in pm.items():
        a=agg[s]; a[0]+=v; a[2].append(i)
        H[(s.split('-')[0],'TRAIN' if i<n//2 else 'TEST')]+=v; C[(s.split('-')[0],'TRAIN' if i<n//2 else 'TEST')]+=1
print(list(r.keys()))
rows=sorted(agg.items(), key=lambda kv: kv[1][0])
tot=sum(v[0] for v in agg.values()); print('total',round(tot,1),'markets',len(agg))
for s,v in rows[:14]: print(f"{v[0]:+8.2f} {bot.category(s):7s} files{sorted(set(v[2]))[:6]} {s}")
print('...'); 
for s,v in rows[-8:]: print(f"{v[0]:+8.2f} {bot.category(s):7s} files{sorted(set(v[2]))[:6]} {s}")
cat=collections.defaultdict(float)
for s,v in agg.items():
    p=s.split('-'); cat[(bot.category(s),p[0])]+=v[0]
print(sorted(cat.items(), key=lambda kv: kv[1]))

print('prefix  TRAIN(pnl,units)  TEST(pnl,units)')
for p in sorted({k[0] for k in H}): print(f'{p:8s} {H[(p,"TRAIN")]:+8.1f} {C[(p,"TRAIN")]:4d}   {H[(p,"TEST")]:+8.1f} {C[(p,"TEST")]:4d}')
