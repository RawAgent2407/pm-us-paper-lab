import sys, json, gzip, glob, collections
import bot
ARMS=[a for a in json.load(open('arms.json')) if a['name'] in ('base','active_only','no_live_active','champion','x_live_ms02')]
class E(bot.Engine):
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
cfgs={'ctrl':None,'t.3/.25':(0.3,0.25),'t.5/.25':(0.5,0.25),'t.0/.25':(0.0,0.25),'t.3/.5':(0.3,0.5)}
out={}
for name,tp in cfgs.items():
    out[name]=[run(f,tp) for f in files]
h=len(files)//2
print(len(files),'files; train=first',h)
for name in cfgs:
    for arm in [a['name'] for a in ARMS]:
        tr=[r[arm]['pnl'] for r in out[name][:h]]; te=[r[arm]['pnl'] for r in out[name][h:]]
        allp=[r[arm]['pnl'] for r in out[name]]
        print(f"{name:8s} {arm:15s} TRAIN {sum(tr):+8.2f} TEST {sum(te):+8.2f} worst run {min(allp):+7.2f} halts {sum(r[arm]['halted'] for r in out[name])} fills {sum(r[arm]['fills'] for r in out[name])}")
json.dump({k:[{a:{'pnl':r[a]['pnl'],'fills':r[a]['fills']} for a in r} for r in v] for k,v in out.items()},open('exp_out.json','w'))
