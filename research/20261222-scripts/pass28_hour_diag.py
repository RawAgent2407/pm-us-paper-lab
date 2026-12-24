# Researcher pass 28: hour-of-day / day diagnostic. Per-fill 300s markout ($) and final-run P&L by UTC hour of fill; TRAIN/TEST by file halves.
import sys, json, gzip, glob, collections, datetime
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
MK=collections.defaultdict(lambda:[0.0,0.0,0])   # (half,hour)->[markout$, qty, nfills]
HALF=['T']
orig_mark=bot.Engine._mark
def _mark(s, now):
    for h, dq in s.pend.items():
        while dq and dq[0][0] <= now:
            t_exp, n, slug, sign, p, q = dq.popleft(); bk = s.book.get(slug)
            if not bk: continue
            if h==300:
                hr=datetime.datetime.utcfromtimestamp(t_exp-300).hour
                a=MK[(HALF[0],hr)]; a[0]+=sign*((bk[0]+bk[1])/2-p)*q; a[1]+=q; a[2]+=1
            for c in ("all", bot.category(slug)):
                acc = s.mk[n].setdefault((h, c), [0.0, 0.0]); acc[0] += sign * ((bk[0] + bk[1]) / 2 - p) * q; acc[1] += q
bot.Engine._mark=_mark
def run(f,arm):
    eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e['k']=='meta': eng=bot.Engine([ALL[arm]],{k:v for k,v in e['m'].items() if v})
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
for arm in sys.argv[1:]:
    MK.clear()
    files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); h=len(files)//2
    for i,f in enumerate(files):
        HALF[0]='TRAIN' if i<h else 'TEST'; run(f,arm)
    print(arm,'hour  TRAIN(mk$,fills)  TEST(mk$,fills)')
    for hr in range(24):
        a=MK.get(('TRAIN',hr),[0,0,0]); b=MK.get(('TEST',hr),[0,0,0])
        print(f"{hr:2d} {a[0]:+8.2f} {a[2]:5d}   {b[0]:+8.2f} {b[2]:5d}")
