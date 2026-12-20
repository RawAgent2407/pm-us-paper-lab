# replay: realized round-trip loss lock. Usage: python3 028-roundtrip-loss-lock.py OUT.json
import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
files = sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
bot.BASE["rt_loss_lock_usd"]=0.0; bot.BASE["rt_lock_min"]=60
CYC={}   # (arm) -> list of (slug, cycle_pnl, t_end)
class E(bot.Engine):
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.base={n:{} for n in s.cfg}; s.lock={n:{} for n in s.cfg}; s.cyc={n:[] for n in s.cfg}
    def _on_fill(s,n,o,q):
        super()._on_fill(n,o,q); b=s.b[n]; sl=o.slug
        if o.side=="SELL_LONG" and b.pos.get(sl,0)<=1e-9:
            c=b.mcash.get(sl,0)-s.base[n].get(sl,0); s.base[n][sl]=b.mcash.get(sl,0)
            s.cyc[n].append((sl,c,s.now)); cf=s.cfg[n]
            if cf["rt_loss_lock_usd"]>0 and c<=-cf["rt_loss_lock_usd"]: s.lock[n][sl]=s.now+cf["rt_lock_min"]*60
    def allowed(s,cfg,slug,now,n=None):
        if n is not None and cfg["rt_loss_lock_usd"]>0 and now<s.lock[n].get(slug,0):
            # buys blocked, exits kept: emulate via expo block done below
            return False
        return super().allowed(cfg,slug,now,n)
# allowed()=False in strategy still keeps SELL quote? check strategy: blocked buys only if 'allowed' false
arms=[{"name":"base","params":{}},{"name":"active_only","params":{"min_recent_trades":3}}]
for X in (0.10,0.25,0.50):
    for L in (30,120,100000):
        arms.append({"name":f"base_x{X}_{L}","params":{"rt_loss_lock_usd":X,"rt_lock_min":L}})
        arms.append({"name":f"ao_x{X}_{L}","params":{"min_recent_trades":3,"rt_loss_lock_usd":X,"rt_lock_min":L}})
def run(f):
    eng=None
    try:
        with gzip.open(f,'rt') as fh:
            for line in fh:
                try: e=json.loads(line)
                except Exception: break
                if e["k"]=="meta":
                    if eng is None: eng=E(arms,e["m"])
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
    except EOFError: pass
    return (eng.results(),eng.cyc) if eng else None
R={}
for f in files:
    r=run(f)
    if r:
        res,cyc=r
        R[f.split('/')[-1]]={n:dict(pnl=v['pnl'],fills=v['fills'],per=v['per_market'],cyc=cyc[n] if n in('base','active_only') else None) for n,v in res.items()}
json.dump(R,open(sys.argv[1],'w')); print(len(R))
