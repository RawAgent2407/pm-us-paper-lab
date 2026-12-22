# Researcher prototype 20261222d: queue_credit haircut on Paper.on_trade. Run: python3 queue_credit_proto.py (main bot.py on path; rec in databranch/rec)
import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
NAMES=('base','active_only','champion','x_depth03')
ARMS=[a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json')) if a['name'] in NAMES]
QC=1.0
def on_trade(s, slug, price, qty):
    for o in list(s.rest):
        if o.slug != slug or qty <= 0: continue
        if o.side == "BUY_LONG" and price <= o.price:
            eff = qty if price < o.price-0.0015 else qty*QC
            take = min(o.qty, eff)
        elif o.side == "SELL_LONG" and price >= o.price:
            eff = qty if price > o.price+0.0015 else qty*QC
            take = min(o.qty, eff, s.pos.get(slug,0))
        else: continue
        if take <= 1e-9: continue
        s._fill(o, take); qty -= take/ (1 if QC>=1 else 1); o.qty -= take
        if o.qty <= 1e-9: s.rest.remove(o)
bot.Paper.on_trade = on_trade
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
for qc in (1.0,0.5,0.25,0.0):
    QC=qc; out=[run(f) for f in files]
    for arm in NAMES:
        tr=sum(r[arm]['pnl'] for r in out[:h]); te=sum(r[arm]['pnl'] for r in out[h:]); w=min(r[arm]['pnl'] for r in out)
        th=[sum(r[arm]["pnl"] for r in out[i*len(out)//3:(i+1)*len(out)//3]) for i in range(3)]
        print(f"qc {qc} {arm:12s} TRAIN {tr:+8.2f} TEST {te:+8.2f} thirds {th[0]:+.1f}/{th[1]:+.1f}/{th[2]:+.1f} worst {w:+6.2f} fills {sum(r[arm]['fills'] for r in out)}",flush=True)
