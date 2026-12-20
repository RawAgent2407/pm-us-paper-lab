import sys, json, gzip, glob, collections, random
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
bot.BASE["fav_maker"]=False
from bot import Order
class E(bot.Engine):
    def _fav(s, n, c, b, sn, now):
        if not c.get("fav_maker"): return super()._fav(n,c,b,sn,now)
        op = s.sw[n].get(sn.slug)
        if op and not op.get("done") and (sn.bid >= 0.98 or sn.ask <= 0.02):
            yes = sn.bid >= 0.98; k = op["side"]; q = b.pos.get(k, 0)
            pay = 1.0 if yes == (k == sn.slug) else 0.0
            b.cash += q * pay; b.mcash[k] = b.mcash.get(k, 0) + q * pay; b.pos[k] = 0; op["done"] = True
        yk=sn.slug+"#NO"
        # NO-side fill by book cross
        for o in list(b.rest):
            if o.slug==yk and o.side=="BUY_LONG" and (1-sn.bid)<=o.price:
                b._fill(o,o.qty); b.rest.remove(o)
        if not op:
            for k in (sn.slug,yk):
                if b.pos.get(k,0)>1e-9: s.sw[n][sn.slug]=op=dict(t=now,side=k); s.quoted[n].add(sn.slug)
        if op:
            b.rest=[o for o in b.rest if o.slug not in (sn.slug,yk)]; return
        if n in s.halted or not sn.slug.startswith(c["fav_prefix"]): return
        ev = s.meta.get(sn.slug)
        if not ev or now < ev or not s.allowed(c, sn.slug, now, n): return
        if b.exposure() + c["order_usd"] > c["max_exposure_usd"]: return
        b.rest=[o for o in b.rest if o.slug not in (sn.slug,yk)]
        lo=c["fav_th"]
        for key,p in ((sn.slug, sn.bid+0.001),(yk, (1-sn.ask)+0.001)):
            if lo<=p<=c["fav_max"] and p<sn.ask+0 :
                b.rest.append(Order(key,"BUY_LONG",round(p,4),c["order_usd"]/p)); return
    def trade(s, slug, price, qty, now):
        super().trade(slug,price,qty,now)
        for n,b in s.b.items():
            if s.cfg[n].get("fav_maker"): b.on_trade(slug+"#NO",1-price,qty)
    def on_fillhook(s): pass
def mk(arms, f):
    eng=None
    try:
        with gzip.open(f,'rt') as fh:
            for line in fh:
                try: e=json.loads(line)
                except Exception: break
                if e["k"]=="meta":
                    if eng is None: eng=E(arms,e["m"])
                    else: eng.meta.update(e["m"])
                elif e["k"]=="b":
                    eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
                elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
    except EOFError: pass
    return eng
def hook(eng):
    pass
