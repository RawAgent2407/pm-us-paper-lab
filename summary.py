"""Writes summary.json for the dashboard from results/*.json (PAPER ONLY). Usage: python summary.py <results_dir> <out>"""
import glob, json, os, sys, time

def main(rdir="results", out="summary.json"):
    runs = []
    for f in glob.glob(os.path.join(rdir, "*.json")):
        d = json.load(open(f))
        arms = {}
        for name, a in d.get("arms", {}).items():
            pm = a.get("per_market") or {}
            top = sorted(pm.items(), key=lambda kv: -abs(kv[1]))[:3]
            arms[name] = {k: a.get(k) for k in ("pnl", "fees", "fills", "volume", "verdict", "halted", "quoted_markets")}
            arms[name]["top_markets"] = [[m, round(v, 3)] for m, v in top]
            arms[name]["params"] = a.get("params", {})
        runs.append({"run_id": d.get("run_id"), "tag": d.get("tag"), "minutes": d.get("minutes"),
                     "stop": d.get("stop"), "trades": d.get("trades"), "arms": arms})
    runs.sort(key=lambda r: r["run_id"] or 0)
    json.dump({"updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "paper_only": True, "runs": runs},
              open(out, "w"), indent=1)
    print(f"summary: {len(runs)} runs")

if __name__ == "__main__":
    main(*sys.argv[1:])
