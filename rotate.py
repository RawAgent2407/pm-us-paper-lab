"""PAPER ONLY. Strategy rotation, run after every paper job: if the ACTIVE strategy lost money in the run that just
finished, switch to the next one. All strategies keep running side by side on the same feed, so nothing is lost by
switching; the rotation decides which one is the headline result. The next strategy = best pooled P&L over all runs
among the strategies in this run, skipping the one that just lost and any benched in the last 3 switches.
Usage: python rotate.py <data_dir>   (reads summary.json, writes ROTATION.json)"""
import json, os, sys, time

START = "x_fav80"

def main(d):
    summ = json.load(open(os.path.join(d, "summary.json")))
    path = os.path.join(d, "ROTATION.json")
    st = json.load(open(path)) if os.path.exists(path) else {"active": START, "since_run": None, "history": []}
    runs = [r for r in summ["runs"] if (r.get("minutes") or 0) >= 60]
    if not runs: return
    last = runs[-1]
    if any(h["run_id"] == last["run_id"] for h in st["history"]): return          # already judged
    pooled = {}
    for r in runs:
        for n, a in r["arms"].items(): pooled[n] = pooled.get(n, 0) + (a.get("pnl") or 0)
    act = st["active"]; a = last["arms"].get(act)
    pnl = None if a is None else a.get("pnl")
    rec = {"run_id": last["run_id"], "t": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "active": act,
           "pnl": pnl, "fills": None if a is None else a.get("fills")}
    if a is None:                                                                  # e.g. a job that started before it was added
        rec["action"] = "KEEP (active strategy was not in this run)"
    elif pnl is not None and pnl < 0:
        benched = {h["active"] for h in st["history"][-3:] if h.get("action", "").startswith("SWITCH")} | {act}
        cands = sorted((n for n in last["arms"] if n not in benched), key=lambda n: -pooled.get(n, 0))
        new = cands[0] if cands else act
        rec["action"] = f"SWITCH -> {new} (lost ${pnl:.2f})"
        st["active"], st["since_run"] = new, last["run_id"]
    else:
        rec["action"] = "KEEP" + (" (no trades)" if not a.get("fills") else f" (made ${pnl:.2f})")
    st["history"].append(rec)
    st["pooled"] = {k: round(v, 3) for k, v in sorted(pooled.items(), key=lambda kv: -kv[1])}
    st["updated"] = rec["t"]
    json.dump(st, open(path, "w"), indent=1)
    print(rec)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
