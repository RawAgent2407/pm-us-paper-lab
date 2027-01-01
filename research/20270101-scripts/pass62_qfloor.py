"""pass62: queue-priority proxy. Ignore prints smaller than QMIN shares (tiny prints would be eaten by queue ahead of us)
and optionally fill only FRAC of the print. Monkeypatch only; bot.py untouched."""
import sys,glob,bot,replay
QMIN=float(sys.argv[1]); FRAC=float(sys.argv[2]); files=[l.strip() for l in open(sys.argv[3])]
orig=bot.Paper.on_trade
def ot(s,slug,price,qty):
    if qty<QMIN: return
    orig(s,slug,price,qty*FRAC)
bot.Paper.on_trade=ot
eng=replay.replay(files,'arms.json'); res=eng.results()
for n in ('base','active_only','champion'):
    r=res.get(n)
    if r: print(QMIN,FRAC,n,round(r['pnl'],2),r['fills'],[ (m) for m in r.get('top_markets',[])[:2]])
