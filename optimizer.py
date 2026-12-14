"""Automatic, rule-based optimizer (PAPER ONLY, stdlib + bot.py). No LLM, no network, no keys.
  python optimizer.py <databranch_dir> [--arms arms.json] [--apply]
Each recorded feed file = one independent run. Files are split by time: older ~60% = TRAIN, newer ~40% = VALIDATE.
1. Candidates = the champion with ONE parameter changed (risk limits are never touched).
2. Replay all on TRAIN; pick the single best candidate by train P&L.
3. Promote it ONLY if on VALIDATE (data it never saw) its paired gain over the champion has a 90% CI above 0,
   with >= MIN_UNITS (file x market) units. Otherwise the champion stays. 'base' (control) is never changed.
Writes STATUS.md (+ history.json) into <databranch_dir>; with --apply rewrites arms.json when a promotion happens."""
import sys, os, json, gzip, zlib, glob, random, argparse, datetime
import bot

GRID = dict(min_spread=[0.004, 0.006, 0.008, 0.012, 0.02], min_bid=[0.05, 0.10, 0.20, 0.30], max_bid=[0.70, 0.80, 0.90, 0.95],
            skip_live=[False, True], live_lead_hours=[1.0, 2.0, 4.0, 8.0], min_recent_trades=[0, 1, 3, 5, 10], window_min=[15, 30, 60])
MIN_FILES, MIN_UNITS, KEEP_FILES = 6, 100, 80

def replay_file(f, arms):
    eng = None
    try:                                   # a job killed mid-write leaves a truncated gzip: use what is readable
        with gzip.open(f, "rt") as fh:
            for line in fh:
                try: e = json.loads(line)
                except ValueError: break
                if e["k"] == "meta":
                    if eng is None: eng = bot.Engine(arms, e["m"])
                    else: eng.meta.update(e["m"])
                elif eng is None: continue
                elif e["k"] == "b": eng.snap(bot.Snap(e["s"], e["b"], e["a"]), e["t"])
                elif e["k"] == "t": eng.trade(e["s"], e["p"], e["q"], e["t"])
    except (EOFError, OSError, zlib.error): pass
    return eng.results() if eng else {}

def units(files, arms):
    u = {a["name"]: {} for a in arms}
    for f in files:
        res = replay_file(f, arms)
        for n, r in res.items():
            for m, v in r["per_market"].items(): u[n][(os.path.basename(f), m)] = v
    return u

def boot(xs, n=2000, seed=7):
    if not xs: return 0.0, 0.0
    rnd = random.Random(seed); k = len(xs)
    s = sorted(sum(xs[rnd.randrange(k)] for _ in range(k)) for _ in range(n)); return s[int(.05 * n)], s[int(.95 * n)]

def total(u, n): return sum(u[n].values())

def candidates(champ):
    out = {}
    for k, vals in GRID.items():
        for v in vals:
            p = dict(champ); cur = p.get(k, bot.BASE[k])
            if v == cur: continue
            p[k] = v
            if v == bot.BASE[k]: p.pop(k)
            out[json.dumps(p, sort_keys=True)] = p
    return list(out.values())

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("data"); ap.add_argument("--arms", default="arms.json"); ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(); now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    files = sorted(f for f in glob.glob(f"{a.data}/rec/*.jsonl.gz") if os.path.getsize(f) > 200)  # skip empty/junk
    arms = json.load(open(a.arms)); champ = next((x for x in arms if x["name"] == "champion"), None)
    hist_p = f"{a.data}/history.json"; hist = json.load(open(hist_p)) if os.path.exists(hist_p) else []
    msg = ""
    if champ is None: champ = dict(name="champion", params={"skip_live": True}); arms.append(champ); msg += "champion arm created (skip_live). "
    if len(files) < MIN_FILES:
        msg += f"Only {len(files)} recording(s), need {MIN_FILES}: waiting for more data."
        decision = "WAIT"; detail = {}
    else:
        cut = int(len(files) * 0.6); tr, va = files[:cut], files[cut:]
        cands = candidates(champ["params"])
        carms = [dict(name="champion", params=champ["params"])] + [dict(name=f"c{i}", params=p) for i, p in enumerate(cands)]
        ut = units(tr, carms); best = max((x["name"] for x in carms[1:]), key=lambda n: total(ut, n))
        bp = next(x["params"] for x in carms if x["name"] == best)
        uv = units(va, [dict(name="champion", params=champ["params"]), dict(name="cand", params=bp), dict(name="base", params={})])
        keys = sorted(set(uv["champion"]) | set(uv["cand"]))
        diff = [uv["cand"].get(k, 0) - uv["champion"].get(k, 0) for k in keys]; lo, hi = boot(diff)
        nu = sum(1 for k in keys if uv["champion"].get(k) or uv["cand"].get(k))
        gain_tr = total(ut, best) - total(ut, "champion")
        ok = lo > 0 and nu >= MIN_UNITS and gain_tr > 0
        decision = "PROMOTE" if ok else "KEEP"
        detail = dict(best_candidate=bp, train_gain=round(gain_tr, 3), val_gain=round(sum(diff), 3), val_ci=[round(lo, 3), round(hi, 3)],
                      val_units=nu, champion_val_pnl=round(total(uv, "champion"), 3), base_val_pnl=round(total(uv, "base"), 3),
                      files=dict(train=len(tr), validate=len(va)), tested=len(cands))
        msg += (f"{decision}: best of {len(cands)} one-step variants = {bp}; train gain {gain_tr:+.3f}, validation gain {sum(diff):+.3f} "
                f"90% CI [{lo:+.3f}, {hi:+.3f}] over {nu} units (need CI>0 and >={MIN_UNITS} units).")
        if ok:
            champ["params"] = bp
    hist.append(dict(t=now, decision=decision, champion=champ["params"], **detail)); hist = hist[-200:]
    json.dump(hist, open(hist_p, "w"), indent=1)
    if a.apply: json.dump(arms, open(a.arms, "w"), indent=1)
    with open(f"{a.data}/STATUS.md", "w") as fh:
        fh.write(f"# Optimizer status ({now})\n\nPAPER ONLY. Champion params: `{champ['params']}`\n\nLatest decision: {msg}\n\n")
        fh.write("Promotions so far: " + str(sum(1 for h in hist if h['decision'] == 'PROMOTE')) + f" of {len(hist)} checks.\n\n")
        fh.write("| time | decision | champion | val gain | val CI | units |\n|---|---|---|---|---|---|\n")
        for h in hist[-15:][::-1]: fh.write(f"| {h['t']} | {h['decision']} | `{h['champion']}` | {h.get('val_gain','-')} | {h.get('val_ci','-')} | {h.get('val_units','-')} |\n")
    # prune oldest recordings to keep the repo small
    for f in files[:-KEEP_FILES]: os.remove(f)
    for f in glob.glob(f"{a.data}/rec/*.jsonl.gz"):
        if os.path.getsize(f) <= 200: os.remove(f)
    print(msg)

if __name__ == "__main__": main()
