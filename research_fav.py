"""PAPER research: 'late favorite' strategy on live game markets, replayed on recorded feeds.
Rule: after a game has started, the first time one side's price reaches >= TH (and <= MAXP), buy that side as a taker
(ask + slip, full taker fee) for $STAKE and hold to resolution (mid >= 0.985 -> pays 1, <= 0.015 -> pays 0).
Unresolved at the end of the data: marked at the bid minus a taker fee (conservative). One entry per game.
Usage: python research_fav.py rec/*.jsonl.gz"""
import gzip, json, sys, glob, collections

THETA, SLIP, STAKE, MAXP = 0.0695, 0.005, 5.0, 0.985

def load(files):
    meta, ev = {}, []
    for f in sorted(files):
        for l in gzip.open(f, "rt"):
            j = json.loads(l)
            if j["k"] == "meta": meta.update({k: v for k, v in j["m"].items() if v})
            elif j["k"] == "b" and j["s"].startswith("aec-"): ev.append((j["t"], j["s"], j["b"], j["a"]))
    ev.sort()
    return meta, ev

def fee(q, p): return THETA * q * p * (1 - p)

def run(meta, ev, th, min_after_start_min=0):
    pos, last = {}, {}
    for t, s, b, a in ev:
        last[s] = (t, b, a)
        start = meta.get(s)
        if s in pos or not start or t < start + min_after_start_min * 60: continue
        if th <= a + SLIP <= MAXP:                                   # YES is the favorite
            p = a + SLIP; q = STAKE / p; pos[s] = dict(side="YES", p=p, q=q, t=t, cost=q * p + fee(q, p))
        elif th <= (1 - b) + SLIP <= MAXP:                           # NO is the favorite (buy NO at 1 - bid)
            p = (1 - b) + SLIP; q = STAKE / p; pos[s] = dict(side="NO", p=p, q=q, t=t, cost=q * p + fee(q, p))
    out = []
    for s, o in pos.items():
        tl, b, a = last[s]; mid = (b + a) / 2
        yes = 1.0 if mid >= 0.985 else 0.0 if mid <= 0.015 else None
        if yes is None:                                              # unresolved: exit at bid of our side, taker fee
            px = b if o["side"] == "YES" else 1 - a
            val, res = o["q"] * px - fee(o["q"], px), "OPEN"
        else:
            win = (yes == 1.0) == (o["side"] == "YES"); val, res = (o["q"] if win else 0.0), ("WIN" if win else "LOSS")
        out.append(dict(slug=s, t=o["t"], side=o["side"], price=round(o["p"], 3), pnl=round(val - o["cost"], 3), res=res))
    return sorted(out, key=lambda x: x["t"])

def summ(tr):
    n = len(tr); pnl = sum(x["pnl"] for x in tr); c = collections.Counter(x["res"] for x in tr)
    return f"n={n:<3} W/L/open={c['WIN']}/{c['LOSS']}/{c['OPEN']}  P&L=${pnl:+7.2f}  per $100 staked={pnl / (n * STAKE) * 100 if n else 0:+6.1f}"

if __name__ == "__main__":
    files = [x for p in sys.argv[1:] for x in glob.glob(p)]
    meta, ev = load(files)
    cut = ev[0][0] + (ev[-1][0] - ev[0][0]) * 0.5                   # first half of time = train, second = test
    print(f"{len(ev)} game book updates, {len(set(e[1] for e in ev))} game markets; split at 50% of time\n")
    for delay in (0, 30):
        for th in (0.70, 0.80, 0.85, 0.90, 0.95):
            tr = run(meta, ev, th, delay)
            a = [x for x in tr if x["t"] < cut]; b = [x for x in tr if x["t"] >= cut]
            print(f"TH={th:.2f} wait={delay:>2}m  TRAIN {summ(a)}   TEST {summ(b)}")
    print("\nTrades at TH=0.85, wait 0:")
    for x in run(meta, ev, 0.85): print("  ", x)
