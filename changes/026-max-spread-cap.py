# replay: max_spread cap (buys only; exits kept). Usage: python3 026-max-spread-cap.py OUT.json
import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
bot.BASE["max_spread"]=1.0
orig = bot.strategy
def strat(cfg, s, pos, expo, allowed):
    ms = cfg.get("max_spread", 1.0)
    if allowed and s.ask - s.bid > ms:
        # wide book: no buys, keep exit quote
        return orig(cfg, s, pos, 1e9, allowed)   # expo huge => buy branch blocked, sell kept
    return orig(cfg, s, pos, expo, allowed)
bot.strategy = strat
arms=[{"name":"base","params":{}},{"name":"active_only","params":{"min_recent_trades":3}}]
for ms in (0.03,0.05,0.10,0.20):
    arms.append({"name":f"base_ms{ms}","params":{"max_spread":ms}})
    arms.append({"name":f"ao_ms{ms}","params":{"min_recent_trades":3,"max_spread":ms}})
def run(f):
    eng=None
    try:
        with gzip.open(f,'rt') as fh:
            for line in fh:
                try: e=json.loads(line)
                except Exception: break
                if e["k"]=="meta":
                    if eng is None: eng=bot.Engine(arms,e["m"])
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
    except EOFError: pass
    return eng.results() if eng else None
R={}
for f in files:
    r=run(f)
    if r: R[f.split('/')[-1]]={n:dict(pnl=v['pnl'],fills=v['fills'],per=v['per_market']) for n,v in r.items()}
json.dump(R,open(sys.argv[1],'w')); print(len(R))
