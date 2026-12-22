# Researcher prototype 20261222c: sell-side repricing (sell_frac) and deeper bid (buy_depth). Run from databranch with bot.py on sys.path.
import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
NAMES=('base','active_only','no_live_active','champion')
ARMS=[a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json')) if a['name'] in NAMES]
SF=1.0; BD=0.0; SD=0.0; BK=0.0
orig=bot.strategy
def strat(cfg,s,pos,expo,allowed):
    out=orig(cfg,s,pos,expo,allowed)
    if SF==1.0 and BD==0.0 and SD==0.0 and BK==0.0: return out
    new=[]
    for o in out:
        if o.side=="SELL_LONG" and allowed and SF<1.0:
            p=round(s.bid+0.001+SF*max(0,(s.ask-0.001)-(s.bid+0.001)),3); o=bot.Order(o.slug,o.side,p,o.qty)
        if o.side=="SELL_LONG" and allowed and SD>0:
            o=bot.Order(o.slug,o.side,round(o.price+SD,3),o.qty)
        if o.side=="BUY_LONG" and (BD>0 or BK>0):
            p=round(o.price-BD-BK*(s.ask-s.bid),3)
            if p<=0.01: continue
            o=bot.Order(o.slug,o.side,p,max(1,int(cfg["order_usd"]/p)))
        new.append(o)
    return new
bot.strategy=strat
def run(f):
    eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e['k']=='meta': eng=bot.Engine(ARMS,e['m'])
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    return eng.results()
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
for sf,bd,sd,bk in ((1.0,0,0.0,0.25),(1.0,0,0.0,0.5),(1.0,0,0.0,0.75)):
    SF=sf;BD=bd;SD=sd;BK=bk; out=[run(f) for f in files]
    for arm in NAMES:
        tr=sum(r[arm]['pnl'] for r in out[:h]); te=sum(r[arm]['pnl'] for r in out[h:]); w=min(r[arm]['pnl'] for r in out)
        thirds=[sum(r[arm]["pnl"] for r in out[i*len(out)//3:(i+1)*len(out)//3]) for i in range(3)]
        print(f"bk {bk} sd {sd} sf {sf} bd {bd} thirds {thirds[0]:+.1f}/{thirds[1]:+.1f}/{thirds[2]:+.1f} {arm:15s} TRAIN {tr:+8.2f} TEST {te:+8.2f} worst {w:+6.2f} fills {sum(r[arm]['fills'] for r in out)} fees {sum(r[arm]['fees'] for r in out):.1f}",flush=True)
