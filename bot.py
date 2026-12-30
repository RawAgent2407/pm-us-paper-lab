"""Polymarket US paper lab (streaming). PAPER ONLY: no order-placing code exists in this file.
Several strategy variants ("arms", see arms.json) run side by side on the SAME live feed, so comparisons are fair.
  python bot.py --minutes 30                 -> run all arms, print exact FINAL RESULT per arm (PROFIT / LOSS)
  python bot.py --minutes 335 --record       -> also save the raw feed to rec/<run>.jsonl.gz for offline replay
  python replay.py rec/<run>.jsonl.gz        -> re-test arms on recorded data in seconds (no network)
Fill model (conservative): quotes sit one tick inside the best bid/ask; a BUY fills only when a real trade prints at or below
our price (size-aware, partial fills), a SELL only when a print is at or above it. No queue credit, no maker rebate.
Final equity: open inventory is flattened at the last bid and charged a FULL taker fee (theta*qty*p*(1-p)).
"""
import os, sys, time, json, argparse, pathlib, asyncio, gzip, collections
from dataclasses import dataclass
from datetime import datetime

def load_env():
    p = pathlib.Path(__file__).with_name(".env")
    if p.exists():
        for l in p.read_text().splitlines():
            if "=" in l and not l.startswith("#"):
                k, v = l.split("=", 1); os.environ.setdefault(k.strip(), v.strip())

CFG = dict(n_markets=400, taker_theta=0.0695, kill_file="KILL")
BASE = dict(                    # per-arm defaults; arms.json overrides any of these
    order_usd=5.0, max_pos_usd=10.0, max_exposure_usd=25.0, max_daily_loss_usd=5.0,
    min_spread=0.008, min_bid=0.10, max_bid=0.90,
    spread_size_pow=1.0, spread_size_drop=0,  # mm: convex ramp exponent; drop=1 skips BUY when scaled qty<1 (changes/051)
    spread_size_s0=0.0,        # mm: scale BUY qty by min(1, spread/s0) (0 = off; changes/048)
    bid_depth=0.0, bid_depth_k=0.0,   # mm: post the BUY this far (price / fraction of spread) below best bid (0 = off)
    skip_live=False,            # skip markets whose game/event starts within live_lead_hours (or already started)
    live_lead_hours=2.0,
    min_recent_trades=0,        # require this many real trades in the last window_min minutes (0 = off)
    window_min=30,
    asklow_win_s=0,             # mm: no BUY while the ask is <= its lowest over the last this-many seconds (0 = off; changes/066)
    newlow_win_s=0,             # mm: no BUY while the bid is <= its lowest over the last this-many seconds (0 = off; changes/065)
    skip_cats=[],               # never buy in these market categories (see category()): sports, crypto, culture, other
    only_cats=[],               # if set, buy only in these categories
    skip_prefix=[],             # if set, never buy in markets whose slug's first token is listed (e.g. tec); exits unchanged (changes/055)
    allow_prefix=[],            # if set, buy only in markets whose slug's first token is listed (e.g. aec); exits unchanged (changes/054)
    max_fills_per_hour=0,       # per market: stop buying after this many fills in the last hour (0 = off)
    act_n0=0, act_drop=1,       # mm: BUY qty *= min(1, prints_in_window/act_n0), dust dropped when act_drop (0 = off; changes/071)
    live_max_age_hours=0,       # skip_live fix: event time older than this many hours = long-dated future, not live (0 = old rule)
    mode="mm",                  # "mm" = market making; "swing" = taker entries on moves; "fav" = buy the in-game favorite, hold to the result
    sw_lookback_min=30,         # swing: compare mid now vs mid this many minutes ago
    sw_move=0.03,               # swing: entry when mid moved >= this (momentum: up; fade: down)
    sw_dir="mom",               # swing: "mom" buy after a rise, "fade" buy after a drop
    sw_hold_min=240,            # swing: max holding time, minutes
    sw_take=0.05, sw_stop=0.04, # swing: exit when mid is this far above / below entry
    sw_cooldown_min=120,        # swing: no re-entry in the same market for this long after an exit
    sw_slip=0.005,              # swing: extra adverse price on every taker fill (no book depth recorded)
    fav_th=0.80,                # fav: buy a side once its price reaches this, after the game started
    fav_max=0.985,              # fav: never pay more than this
    fav_prefix="aec-",          # fav: only these markets (aec- = single games)
    dip_pk=0.0,                 # fav "dip" entry (0 = off): buy a side whose in-game peak mid >= dip_pk and whose price is now in [dip_lo, dip_hi]
    dip_lo=0.70, dip_hi=0.85,   # (changes/031) replaces the fav_th entry rule when dip_pk > 0
)
MARKOUT_H = (60, 300, 1800)     # after-fill price check horizons, seconds (1m, 5m, 30m)

SPORT = set("nfl nba nhl mlb atp wta ucl epl cfb cbb ncaa lal sea lg1 bun mls ufc lmx wnba pga f1 fifa nascar boxing golf".split())
CRYPTO = set("btc eth sol xrp doge crypto cryptoleg bitcoin ethereum memecoin".split())
CULTURE = set("oscars grammy emmy goldenglobes".split())
def category(slug):
    """Coarse market category from the slug: sports, crypto, culture or other (politics/business/economy/tech)."""
    parts = slug.split("-"); toks = set(parts[:3])
    if toks & SPORT: return "sports"
    if toks & CRYPTO or parts[0] == "cpc": return "crypto"
    if toks & CULTURE: return "culture"
    return "other"

def px(d): return float(d["value"]) if d else None

@dataclass
class Snap:
    slug: str; bid: float; ask: float; bid_sz: float = 0.0; ask_sz: float = 0.0

@dataclass
class Order:
    slug: str; side: str; price: float; qty: float   # side: BUY_LONG / SELL_LONG

def iso_ts(x):
    try: return datetime.fromisoformat(x.replace("Z", "+00:00")).timestamp()
    except Exception: return None

def event_time(m):
    ts = [t for t in (iso_ts(m.get("gameStartTime") or ""), iso_ts(m.get("endDate") or "")) if t]
    return min(ts) if ts else None

# ---------------- strategy ----------------
def strategy(cfg, s: Snap, pos: dict, expo: float, allowed: bool) -> list:
    """Join best bid and best ask one tick inside. Long-only: sell only what we hold.
    If the market is not allowed (live / quiet), never buy; just try to exit inventory."""
    out, held = [], pos.get(s.slug, 0)
    bp, ap = round(s.bid + 0.001, 3), round(s.ask - 0.001, 3)
    if cfg.get("bid_depth", 0) or cfg.get("bid_depth_k", 0):
        bp = round(bp - cfg["bid_depth"] - cfg["bid_depth_k"] * (s.ask - s.bid), 3)
        if bp <= 0.01: bp = None
    if not allowed:
        if held > 0 and ap >= s.bid and ap > 0: out.append(Order(s.slug, "SELL_LONG", ap, held))
        return out
    if not (cfg["min_bid"] <= s.bid <= cfg["max_bid"]) or s.ask - s.bid < cfg["min_spread"] or (bp is not None and bp >= ap): return out
    if bp is not None and held * bp < cfg["max_pos_usd"] and expo + cfg["order_usd"] <= cfg["max_exposure_usd"]:
        q = max(1, int(cfg["order_usd"] / bp))
        if cfg.get("spread_size_s0", 0):
            if cfg.get("spread_size_drop", 0) or cfg.get("spread_size_pow", 1) != 1:
                q = int(q * min(1.0, (s.ask - s.bid) / cfg["spread_size_s0"]) ** cfg.get("spread_size_pow", 1))
                if q < 1: q = 0 if cfg.get("spread_size_drop", 0) else 1
            else: q = max(1, int(q * min(1.0, (s.ask - s.bid) / cfg["spread_size_s0"])))
        if cfg.get("_act") is not None:
            q = int(q * cfg["_act"])
            if q < 1: q = 0 if cfg.get("act_drop") else 1
        if q > 0: out.append(Order(s.slug, "BUY_LONG", bp, q))
    if held > 0: out.append(Order(s.slug, "SELL_LONG", ap, held))
    return out

# ---------------- paper broker ----------------
class Paper:
    def __init__(s):
        s.cash = 0.0; s.pos = {}; s.rest = []; s.last_bid = {}; s.last_ask = {}; s.mcash = {}; s.vol = 0.0; s.nfills = 0; s.log = None; s.fill_cb = None
    def on_snap(s, snap: Snap):                       # book crossed through our quote
        s.last_bid[snap.slug] = snap.bid; s.last_ask[snap.slug] = snap.ask
        s.last_bid[snap.slug + "#NO"] = round(1 - snap.ask, 4); s.last_ask[snap.slug + "#NO"] = round(1 - snap.bid, 4)
        for o in list(s.rest):
            if o.slug != snap.slug: continue
            if o.side == "BUY_LONG" and snap.ask <= o.price: s._fill(o, o.qty); s.rest.remove(o)
            elif o.side == "SELL_LONG" and snap.bid >= o.price:
                q = min(o.qty, s.pos.get(o.slug, 0))
                if q > 0: s._fill(o, q)
                s.rest.remove(o)
    def on_trade(s, slug, price, qty):                # a print at/through our price (we are priced inside the book)
        for o in list(s.rest):
            if o.slug != slug or qty <= 0: continue
            if o.side == "BUY_LONG" and price <= o.price: take = min(o.qty, qty)
            elif o.side == "SELL_LONG" and price >= o.price: take = min(o.qty, qty, s.pos.get(slug, 0))
            else: continue
            if take <= 0: continue
            s._fill(o, take); qty -= take; o.qty -= take
            if o.qty <= 1e-9: s.rest.remove(o)
    def _fill(s, o, q):
        sign = 1 if o.side == "BUY_LONG" else -1
        s.cash -= sign * q * o.price; s.mcash[o.slug] = s.mcash.get(o.slug, 0) - sign * q * o.price
        s.pos[o.slug] = s.pos.get(o.slug, 0) + sign * q
        s.vol += q * o.price; s.nfills += 1
        if s.log: s.log(event="fill", slug=o.slug, side=o.side, qty=q, price=o.price)
        if s.fill_cb: s.fill_cb(o, q)
    def taker(s, slug, side, price, q):              # immediate fill + full taker fee (swing mode)
        fee = CFG["taker_theta"] * q * price * (1 - price)
        s._fill(Order(slug, side, price, q), q); s.cash -= fee; s.mcash[slug] = s.mcash.get(slug, 0) - fee
    def requote(s, slug, orders): s.rest = [o for o in s.rest if o.slug != slug] + orders
    def exposure(s): return sum(q * s.last_bid.get(k, 0) for k, q in s.pos.items() if q > 0)
    def equity(s): return s.cash + sum(q * s.last_bid.get(k, 0) for k, q in s.pos.items())
    def settle(s, resolve=False):
        fees, per = 0.0, {}
        for k in set(s.mcash) | set(s.pos):
            q, b = s.pos.get(k, 0), s.last_bid.get(k, 0)
            if resolve and q > 0 and (b >= 0.98 or s.last_ask.get(k, 1) <= 0.02):     # game decided: redeem at 1 or 0
                b = 1.0 if b >= 0.98 else 0.0; s.last_bid[k] = b
            f = CFG["taker_theta"] * q * b * (1 - b) if q > 0 else 0.0
            fees += f; per[k] = round(s.mcash.get(k, 0) + q * b - f, 4)
        return s.equity() - fees, fees, per

# ---------------- engine: all arms on one feed (shared by live run and replay) ----------------
class Engine:
    def __init__(s, arms, meta, log=None):
        s.arms = arms; s.meta = meta                     # meta: slug -> event start/end epoch (or None)
        s.cfg = {a["name"]: {**BASE, **a.get("params", {})} for a in arms}
        s.b = {n: Paper() for n in s.cfg}; s.halted = set(); s.quoted = {n: set() for n in s.cfg}
        s.tr = collections.defaultdict(collections.deque); s.book = {}
        s.updates = s.trades = s.in_book = s.inverted = 0; s.now = 0.0
        s.ft = {n: collections.defaultdict(collections.deque) for n in s.cfg}      # fill times per arm/market
        s.pend = {h: collections.deque() for h in MARKOUT_H}                      # fills waiting for their markout
        s.mk = {n: {} for n in s.cfg}                                             # arm -> (h, cat) -> [value $, qty]
        s.asks = collections.defaultdict(collections.deque)                       # slug -> (t, ask), last 1000 s (asklow_win_s)
        s.bids = collections.defaultdict(collections.deque)                       # slug -> (t, bid), last 1000 s (newlow_win_s)
        s.mids = collections.defaultdict(collections.deque)                       # slug -> (t, mid), last 3h
        s.pk = {}                                                                 # fav dip: in-game peak mid per side key
        s.sw = {n: {} for n in s.cfg}; s.swcd = {n: {} for n in s.cfg}            # swing: open trade / cooldown per market
        for n, b in s.b.items():
            if log: b.log = (lambda _n=n, **k: log(arm=_n, **k))
            b.fill_cb = (lambda o, q, _n=n: s._on_fill(_n, o, q))
    def _on_fill(s, n, o, q):
        s.ft[n][o.slug].append(s.now); sign = 1 if o.side == "BUY_LONG" else -1
        for h in MARKOUT_H: s.pend[h].append((s.now + h, n, o.slug, sign, o.price, q))
    def _mark(s, now):
        """Markout: (mid h seconds after the fill - fill price) * side * qty. Negative = price moved against us."""
        for h, dq in s.pend.items():
            while dq and dq[0][0] <= now:
                _, n, slug, sign, p, q = dq.popleft(); bk = s.book.get(slug)
                if not bk: continue
                for c in ("all", category(slug)):
                    acc = s.mk[n].setdefault((h, c), [0.0, 0.0]); acc[0] += sign * ((bk[0] + bk[1]) / 2 - p) * q; acc[1] += q
    def _swing(s, n, c, b, sn, now):
        """Directional taker trade: enter on a price move, exit on target/stop/time. Fees on both legs + slippage."""
        mid = (sn.bid + sn.ask) / 2; op = s.sw[n].get(sn.slug)
        if op:
            if mid >= op["entry"] + c["sw_take"] or mid <= op["entry"] - c["sw_stop"] or now - op["t"] >= c["sw_hold_min"] * 60 \
               or n in s.halted or not s.allowed(c, sn.slug, now, n) and now - op["t"] > 60:
                p = max(0.001, sn.bid - c["sw_slip"]); q = b.pos.get(sn.slug, 0)
                if q > 0: b.taker(sn.slug, "SELL_LONG", p, q)
                del s.sw[n][sn.slug]; s.swcd[n][sn.slug] = now
            return
        if n in s.halted or now - s.swcd[n].get(sn.slug, -1e18) < c["sw_cooldown_min"] * 60: return
        if not s.allowed(c, sn.slug, now, n) or not (c["min_bid"] <= sn.bid and sn.ask <= c["max_bid"]): return
        if sn.ask - sn.bid > c["sw_move"]: return                                 # wide book: the "move" may be noise
        old = next((m for t, m in s.mids[sn.slug] if t >= now - c["sw_lookback_min"] * 60), None)
        if old is None or s.mids[sn.slug][0][0] > now - c["sw_lookback_min"] * 60: return   # not enough history yet
        mv = mid - old
        if (c["sw_dir"] == "mom" and mv >= c["sw_move"]) or (c["sw_dir"] == "fade" and mv <= -c["sw_move"]):
            if b.exposure() + c["order_usd"] > c["max_exposure_usd"]: return
            p = min(0.999, sn.ask + c["sw_slip"]); q = max(1, int(c["order_usd"] / p))
            b.taker(sn.slug, "BUY_LONG", p, q); s.sw[n][sn.slug] = dict(entry=mid, t=now); s.quoted[n].add(sn.slug)
    def _fav(s, n, c, b, sn, now):
        """In-game favorite: once a game has started, the first time either side trades at >= fav_th, buy that side as a
        taker (ask + slip, full fee) and hold to the result. NO side = slug#NO priced 1 - bid. One entry per game."""
        op = s.sw[n].get(sn.slug)
        if op and not op.get("done") and (sn.bid >= 0.98 or sn.ask <= 0.02):     # game decided: redeem at 1 or 0, free the cash
            yes = sn.bid >= 0.98; k = op["side"]; q = b.pos.get(k, 0)
            pay = 1.0 if yes == (k == sn.slug) else 0.0
            b.cash += q * pay; b.mcash[k] = b.mcash.get(k, 0) + q * pay; b.pos[k] = 0; op["done"] = True
            if b.log: b.log(event="redeem", slug=k, qty=q, pay=pay)
        if n in s.halted or op or not sn.slug.startswith(c["fav_prefix"]): return
        ev = s.meta.get(sn.slug)
        if not ev or now < ev or not s.allowed(c, sn.slug, now, n): return
        if b.exposure() + c["order_usd"] > c["max_exposure_usd"]: return
        for key, p in ((sn.slug, sn.ask + c["sw_slip"]), (sn.slug + "#NO", 1 - sn.bid + c["sw_slip"])):
            if (c["dip_lo"] <= p <= c["dip_hi"] and s.pk.get(key, 0) >= c["dip_pk"]) if c["dip_pk"] > 0 else (c["fav_th"] <= p <= c["fav_max"]):
                b.taker(key, "BUY_LONG", round(p, 4), c["order_usd"] / p); s.sw[n][sn.slug] = dict(t=now, side=key)
                s.quoted[n].add(sn.slug); return
    def markouts(s, n):
        out = {}
        for (h, c), (v, q) in sorted(s.mk[n].items()):
            out.setdefault(f"{h // 60}m", {})[c] = dict(qty=round(q, 2), usd=round(v, 4), c_per_share=round(100 * v / q, 3) if q else None)
        return out
    def allowed(s, cfg, slug, now, n=None):
        if cfg.get("skip_prefix") and slug.split("-")[0] in cfg["skip_prefix"]: return False
        if cfg.get("allow_prefix") and slug.split("-")[0] not in cfg["allow_prefix"]: return False
        cat = category(slug) if (cfg["skip_cats"] or cfg["only_cats"]) else None
        if cat and (cat in cfg["skip_cats"] or (cfg["only_cats"] and cat not in cfg["only_cats"])): return False
        if cfg["max_fills_per_hour"] > 0 and n is not None:
            dq = s.ft[n][slug]
            while dq and dq[0] < now - 3600: dq.popleft()
            if len(dq) >= cfg["max_fills_per_hour"]: return False
        if cfg["skip_live"]:
            ev = s.meta.get(slug)
            if ev and now >= ev - cfg["live_lead_hours"] * 3600 and \
               not (cfg["live_max_age_hours"] > 0 and now > ev + cfg["live_max_age_hours"] * 3600): return False
        if cfg["min_recent_trades"] > 0:
            cut = now - cfg["window_min"] * 60
            if sum(1 for t in s.tr[slug] if t >= cut) < cfg["min_recent_trades"]: return False
        return True
    def snap(s, sn: Snap, now):
        s.now = now; s._mark(now); s.updates += 1; s.book[sn.slug] = (sn.bid, sn.ask)
        ev = s.meta.get(sn.slug)
        if ev and now >= ev:                                                      # fav dip: track in-game peak mid of both sides
            m = (sn.bid + sn.ask) / 2
            if m > s.pk.get(sn.slug, 0): s.pk[sn.slug] = m
            if 1 - m > s.pk.get(sn.slug + "#NO", 0): s.pk[sn.slug + "#NO"] = 1 - m
        dq = s.mids[sn.slug]; dq.append((now, (sn.bid + sn.ask) / 2))
        while dq and dq[0][0] < now - 3 * 3600: dq.popleft()
        for n, b in s.b.items():
            b.on_snap(sn)
            c = s.cfg[n]
            if c["mode"] == "swing": s._swing(n, c, b, sn, now); continue
            if c["mode"] == "fav": s._fav(n, c, b, sn, now); continue
            if n in s.halted: b.requote(sn.slug, []); continue
            ok = s.allowed(c, sn.slug, now, n)
            if ok and c["newlow_win_s"] > 0:
                lo = min((v for t, v in s.bids[sn.slug] if t >= now - c["newlow_win_s"]), default=None)
                if lo is not None and sn.bid <= lo: ok = False
            if ok and c["asklow_win_s"] > 0:
                lo = min((v for t, v in s.asks[sn.slug] if t >= now - c["asklow_win_s"]), default=None)
                if lo is not None and sn.ask <= lo: ok = False
            cc = c
            if ok and c.get("act_n0"):
                cut = now - c["window_min"] * 60
                cc = dict(c, _act=min(1.0, sum(1 for t in s.tr[sn.slug] if t >= cut) / c["act_n0"]))
            orders = strategy(cc, sn, b.pos, b.exposure(), ok)
            if any(o.side == "BUY_LONG" for o in orders): s.quoted[n].add(sn.slug)
            b.requote(sn.slug, orders)
        bq = s.bids[sn.slug]; bq.append((now, sn.bid))
        while bq and bq[0][0] < now - 1000: bq.popleft()
        aq = s.asks[sn.slug]; aq.append((now, sn.ask))
        while aq and aq[0][0] < now - 1000: aq.popleft()
    def trade(s, slug, price, qty, now):
        s.now = now; s._mark(now); s.trades += 1; dq = s.tr[slug]; dq.append(now)
        while dq and dq[0] < now - 3600: dq.popleft()
        bk = s.book.get(slug)
        if bk:                                            # convention check: print priced like the long-side book?
            if bk[0] - 0.05 <= price <= bk[1] + 0.05: s.in_book += 1
            elif bk[0] - 0.05 <= 1 - price <= bk[1] + 0.05: s.inverted += 1
        for b in s.b.values(): b.on_trade(slug, price, qty)
    def tick(s):
        eq = {n: b.equity() for n, b in s.b.items()}
        for n, e in eq.items():
            if e <= -s.cfg[n]["max_daily_loss_usd"]: s.halted.add(n)
        return eq
    def results(s):
        res = {}
        for n, b in s.b.items():
            total, fees, per = b.settle(resolve=s.cfg[n]["mode"] == "fav")
            v = "NO TRADES" if b.nfills == 0 else ("PROFIT" if total > 0 else "LOSS" if total < 0 else "BREAK-EVEN")
            res[n] = dict(params={k: s.cfg[n][k] for k in s.cfg[n] if s.cfg[n][k] != BASE[k]}, pnl=round(total, 4), fees=round(fees, 4),
                          fills=b.nfills, volume=round(b.vol, 2), verdict=v, halted=n in s.halted,
                          quoted_markets=len(s.quoted[n]), per_market=per, markout=s.markouts(n), open_pos={k: round(q, 2) for k, q in b.pos.items() if q > 1e-9})
        return res

def print_results(res, out):
    out("=" * 72)
    for n, r in res.items():
        out(f"FINAL [{n}]: {r['verdict']} ${r['pnl']:+.4f}  fills={r['fills']} volume=${r['volume']:.2f} flatten_fee=${r['fees']:.4f} markets={r['quoted_markets']}{' HALTED' if r['halted'] else ''}")
        mk = r.get("markout", {})
        if mk: out("    markout c/share (all): " + "  ".join(f"{h}={v['all']['c_per_share']}" for h, v in mk.items() if "all" in v))

def lite_to_snap(msg):
    d = msg["marketDataLite"]; b, a = px(d.get("bestBid")), px(d.get("bestAsk"))
    if b is None or a is None or a <= b: return None
    return Snap(d["marketSlug"], b, a, float(d.get("bidDepth") or 0), float(d.get("askDepth") or 0))

def load_arms(path):
    return json.load(open(path)) if path and os.path.exists(path) else [{"name": "base", "params": {}}]

# ---------------- live runner ----------------
async def run(a):
    from polymarket_us import PolymarketUS
    from polymarket_us.websocket import MarketsWebSocket
    load_env()
    import base64
    try: nb = len(base64.b64decode(os.environ.get("POLYMARKET_SECRET_KEY", "").strip()))
    except Exception: nb = -1
    if nb not in (32, 64) or not os.environ.get("POLYMARKET_KEY_ID", "").strip():
        sys.exit(f"bad credentials: secret decodes to {nb} bytes (need 32 or 64) or key id empty. Re-set the secret; nothing was printed.")
    outdir = pathlib.Path(a.outdir); outdir.mkdir(parents=True, exist_ok=True)
    run_id = int(time.time()); log = open(outdir / f"{run_id}.log.jsonl", "a")
    def L(**k): k["t"] = time.time(); log.write(json.dumps(k) + "\n"); log.flush()
    def out(msg): print(f"{time.strftime('%H:%M:%S')} {msg}", flush=True)
    c = PolymarketUS(); meta = {}; slugs = []
    for off in range(0, CFG["n_markets"], 200):
        for m in c.markets.list({"limit": 200, "offset": off, "active": True, "closed": False, "orderBy": ["volume"], "orderDirection": "desc"})["markets"]:
            slugs.append(m["slug"]); meta[m["slug"]] = event_time(m)
    arms = load_arms(a.arms); eng = Engine(arms, meta, log=L)
    rec = None
    if a.record:
        pathlib.Path("rec").mkdir(exist_ok=True); rec = gzip.open(f"rec/{run_id}.jsonl.gz", "wt")
        rec.write(json.dumps({"k": "meta", "m": meta, "arms": arms, "t": time.time()}) + "\n")
    out(f"PAPER run {run_id}: {len(slugs)} markets, {len(arms)} arms {[x['name'] for x in arms]}, {a.minutes} min, record={a.record}")
    L(event="start", n_markets=len(slugs), arms=arms, minutes=a.minutes)
    st = dict(last_msg=time.time(), closed=False, last_book={})
    def on_lite(msg):
        st["last_msg"] = time.time(); sn = lite_to_snap(msg)
        if not sn or st["last_book"].get(sn.slug) == (sn.bid, sn.ask): return
        st["last_book"][sn.slug] = (sn.bid, sn.ask); now = time.time()
        if rec: rec.write(json.dumps({"t": round(now, 3), "k": "b", "s": sn.slug, "b": sn.bid, "a": sn.ask}) + "\n")
        eng.snap(sn, now)
    def on_msg(m):
        st["last_msg"] = time.time(); t = m.get("trade")
        if not t or "marketSlug" not in t: return
        p_, q_, now = float(t["price"]["value"]), float(t["quantity"]["value"]), time.time()
        if rec: rec.write(json.dumps({"t": round(now, 3), "k": "t", "s": t["marketSlug"], "p": p_, "q": q_}) + "\n")
        eng.trade(t["marketSlug"], p_, q_, now)
    async def connect():
        ws = MarketsWebSocket(key_id=os.environ["POLYMARKET_KEY_ID"], secret_key=os.environ["POLYMARKET_SECRET_KEY"])
        ws.on("market_data_lite", on_lite); ws.on("message", on_msg)
        ws.on("close", lambda *x: st.__setitem__("closed", True))
        ws.on("error", lambda e: L(event="err", err=str(e)[:200]))
        await ws.connect(); await ws.subscribe_market_data_lite(f"r{run_id}", slugs); await ws.subscribe_trades(f"t{run_id}", slugs)
        st["closed"] = False; st["last_msg"] = time.time()
        return ws
    ws = await connect(); deadline = time.time() + a.minutes * 60; reason = "time"; fails = 0
    try:
        while time.time() < deadline:
            await asyncio.sleep(30)
            if os.path.exists(CFG["kill_file"]): reason = "kill file"; break
            if time.time() - st["last_msg"] > 90: st["closed"] = True      # feed went silent -> treat as dead
            if st["closed"]:
                out("feed stalled/closed, reconnecting"); L(event="reconnect", fails=fails)
                try: await ws.close()
                except Exception: pass
                try: ws = await connect(); fails = 0
                except Exception as e:
                    fails += 1; L(event="err", err="reconnect: " + str(e)[:150])
                    if fails > 40: reason = "could not reconnect (network down)"; break
                    continue
            eq = eng.tick(); L(event="tick", updates=eng.updates, trades=eng.trades, equity={n: round(v, 4) for n, v in eq.items()})
            out(f"upd={eng.updates} trades={eng.trades} " + " ".join(f"{n}={v:+.3f}/{eng.b[n].nfills}f" for n, v in eq.items()))
            if rec: rec.flush()
            if len(eng.halted) == len(eng.b): reason = "all arms hit loss stop"; break
    except BaseException as e:
        reason = f"interrupted: {type(e).__name__}"
    try: await ws.close()
    except BaseException: pass
    if rec: rec.close()
    res = eng.results(); print_results(res, out)
    out(f"stop={reason}; trade-price convention check: {eng.in_book} in long-book range, {eng.inverted} inverted, of {eng.trades} trades")
    json.dump(dict(run_id=run_id, tag=a.tag, minutes=a.minutes, stop=reason, updates=eng.updates, trades=eng.trades,
                   price_in_book=eng.in_book, price_inverted=eng.inverted, arms=res), open(outdir / f"{run_id}.json", "w"), indent=1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true"); ap.add_argument("--minutes", type=float, default=30)
    ap.add_argument("--arms", default=str(pathlib.Path(__file__).with_name("arms.json")))
    ap.add_argument("--outdir", default="results"); ap.add_argument("--record", action="store_true"); ap.add_argument("--tag", default="")
    a = ap.parse_args()
    if a.live: sys.exit("live mode does not exist in this lab. Paper only.")
    asyncio.run(run(a))

if __name__ == "__main__": main()
