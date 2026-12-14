"""Aggregate every run in results/*.json into one honest report (stdlib only).
  python analyze.py [results_dir]  > REPORT.md
Arms run on the SAME feed, so each arm is compared to 'base' on the same (run, market) units (paired bootstrap).
A verdict of BETTER/WORSE needs the 90% interval to exclude zero; otherwise it says INCONCLUSIVE. Never tune on small samples."""
import sys, glob, json, random, collections

def boot_sum(xs, n=2000, seed=7):
    if not xs: return 0.0, 0.0
    rnd = random.Random(seed); k = len(xs)
    sums = sorted(sum(xs[rnd.randrange(k)] for _ in range(k)) for _ in range(n))
    return sums[int(0.05 * n)], sums[int(0.95 * n)]

def main(d="results"):
    runs = [json.load(open(f)) for f in sorted(glob.glob(f"{d}/*.json"))]
    runs = [r for r in runs if "arms" in r and r.get("run_id") != "replay"]
    if not runs: print("no runs yet"); return
    names = list(runs[0]["arms"].keys())
    mins = sum(r.get("minutes", 0) for r in runs)
    print(f"# Paper lab report\n\nruns={len(runs)}  total_minutes={mins:.0f} (~{mins/60:.1f} h)  "
          f"trades_seen={sum(r.get('trades', 0) for r in runs)}  "
          f"price-convention in/inverted={sum(r.get('price_in_book', 0) for r in runs)}/{sum(r.get('price_inverted', 0) for r in runs)}\n")
    stops = collections.Counter(r.get("stop") for r in runs); print("stops:", dict(stops), "\n")
    units = {n: {} for n in names}; fills = collections.Counter(); vol = collections.Counter(); halts = collections.Counter()
    for r in runs:
        for n in names:
            a = r["arms"].get(n)
            if not a: continue
            fills[n] += a["fills"]; vol[n] += a["volume"]; halts[n] += 1 if a.get("halted") else 0
            for m, v in a["per_market"].items(): units[n][(r["run_id"], m)] = v
    keys = sorted({k for n in names for k in units[n]})
    print("| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |")
    print("|---|---|---|---|---|---|---|---|---|")
    for n in names:
        xs = [units[n].get(k, 0.0) for k in keys]; tot = sum(xs); lo, hi = boot_sum(xs)
        if n == "base" or "base" not in names: vs, verdict = "-", "-"
        else:
            diff = [units[n].get(k, 0.0) - units["base"].get(k, 0.0) for k in keys]; dl, dh = boot_sum(diff)
            vs = f"{sum(diff):+.3f} [{dl:+.3f}, {dh:+.3f}]"
            verdict = "BETTER" if dl > 0 else "WORSE" if dh < 0 else "INCONCLUSIVE"
        per100 = 100 * tot / vol[n] if vol[n] else 0.0
        print(f"| {n} | {fills[n]} | {vol[n]:.0f} | {tot:+.3f} | {per100:+.2f} | [{lo:+.2f}, {hi:+.2f}] | {vs} | {verdict} | {halts[n]} |")
    nunits = sum(1 for k in keys if any(units[n].get(k) for n in names))
    print(f"\nunits (run x market with activity) = {nunits}. " + ("**Too few units (<100) to trust any verdict.**" if nunits < 100 else ""))
    print("\nWorst markets for the best-total arm:")
    best = max(names, key=lambda n: sum(units[n].values()))
    agg = collections.Counter()
    for (rid, m), v in units[best].items(): agg[m] += v
    for m, v in sorted(agg.items(), key=lambda x: x[1])[:5]: print(f"  {m}: {v:+.3f}")
    print("\nNotes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).")

if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "results")
