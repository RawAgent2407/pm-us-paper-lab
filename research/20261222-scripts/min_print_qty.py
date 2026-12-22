import sys, json, gzip, glob, collections
import bot
ARMS=[a for a in json.load(open('arms.json')) if a['name'] in ('base','active_only','no_live_active','champion','x_live_ms02')]
MINQ=0
class E(bot.Engine):
    def trade(s,slug,price,qty,now):
        if qty<MINQ:
            s.now=now; s._mark(now); s.trades+=1; s.tr[slug].append(now); return
        super().trade(slug,price,qty,now)
    taper=None  # (start_frac, floor)
    def snap(s, sn, now):
        if s.taper:
            for n,b in s.b.items():
                lim=s.cfg[n]['max_daily_loss_usd']; eq=b.equity(); f=1.0
                st,fl=s.taper
                if eq< -st*lim: f=max(fl, 1-(-eq-st*lim)/((1-st)*lim))
                s.cfg[n]['order_usd']=s.base_ord[n]*f
        super().snap(sn, now)
def run(f, taper):
    eng=None; last=0; sizes=[]
    try:
        fh=gzip.open(f,'rt')
        for line in fh:
            e=json.loads(line)
            if e['k']=='meta':
                eng=E(ARMS,e['m']); eng.taper=taper; eng.base_ord={n:c['order_usd'] for n,c in eng.cfg.items()}
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()

files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz'))
# print size distribution
import collections
qs=[]
for f in files:
    try:
        for line in gzip.open(f,'rt'):
            if '"k": "t"' in line: qs.append(json.loads(line)['q'])
    except EOFError: pass
qs.sort(); n=len(qs); print('prints',n,'q pct 10/25/50/75/90',[qs[int(n*p)] for p in (.1,.25,.5,.75,.9)])
h=len(files)//2
for mq in (0,3,10):
    MINQ=mq; out=[run(f,None) for f in files]
    for arm in [a['name'] for a in ARMS]:
        tr=sum(r[arm]['pnl'] for r in out[:h]); te=sum(r[arm]['pnl'] for r in out[h:])
        print(f"minq {mq:3d} {arm:15s} TRAIN {tr:+8.2f} TEST {te:+8.2f} fills {sum(r[arm]['fills'] for r in out)}")
