import sys, json, gzip, glob, random
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
SPR={}; NOW=[0.0]; K=[0]; EXP=[300]
_o=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    out=_o(cfg,s,pos,expo,allowed); k=K[0]
    if k:
        now=NOW[0]; live=sorted((v for t,v in SPR.values() if now-t<=EXP[0]),reverse=True)
        mine=SPR.get(s.slug,(0,0))[1]
        if len(live)>k and mine<live[k-1]: out=[o for o in out if o.side!="BUY_LONG"]
    return out
bot.strategy=strat
def run(f,arm,k):
    a=ALL[arm]; K[0]=k; SPR.clear(); eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line); NOW[0]=e.get('t',NOW[0])
            if e['k']=='meta': eng=bot.Engine([a],e['m'])
            elif e['k']=='b':
                SPR[e['s']]=(e['t'],e['a']-e['b']); eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    r=eng.results()[arm]; return r['pnl'],r['fills'],r['per_market']
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
random.seed(1)
out={}
for arm in ('active_only','x_ao_sz2'):
    for k in (0,6,10,15):
        R=[run(f,arm,k) for f in files]; out[(arm,k)]=R
        p=[r[0] for r in R]
        print(arm,k,'TRAIN %.1f TEST %.1f worstTEST %.1f fills %d'%(sum(p[:h]),sum(p[h:]),min(p[h:]),sum(r[1] for r in R)),flush=True)
        if k:
            B=out[(arm,0)]; d=[x[0]-y[0] for x,y in zip(R[h:],B[h:])]
            bs=sorted(sum(random.choice(d) for _ in d) for _ in range(4000))
            print('   TEST paired diff %.1f CI90 [%.1f,%.1f] better/worse %d/%d'%(sum(d),bs[200],bs[3800],sum(x>1e-9 for x in d),sum(x<-1e-9 for x in d)))
            mk={}
            for r in R[h:]:
                for m,v in r[2].items(): mk[m]=mk.get(m,0)+(v if isinstance(v,(int,float)) else v.get('pnl',0))
            t=sorted(mk.values(),reverse=True); print('   TEST ex-top3 markets %.1f (top3 %.1f)'%(sum(t[3:]),sum(t[:3])))
