"""Offline replay of a recorded feed through the same Engine (no network, no keys).
  python replay.py rec/*.jsonl.gz [--arms arms.json] [--save results/replay_x.json]
Use it to test a new arm on data that already exists, in seconds."""
import sys, json, gzip, argparse, glob
import bot

def replay(files, arms_path):
    eng = None; first = True
    for f in sorted(files):
        with gzip.open(f, "rt") as fh:
            for line in fh:
                e = json.loads(line)
                if e["k"] == "meta":
                    if eng is None: eng = bot.Engine(bot.load_arms(arms_path) if arms_path else e["arms"], e["m"])
                    else: eng.meta.update(e["m"])
                elif e["k"] == "b": eng.snap(bot.Snap(e["s"], e["b"], e["a"]), e["t"])
                elif e["k"] == "t": eng.trade(e["s"], e["p"], e["q"], e["t"])
    return eng

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("files", nargs="+"); ap.add_argument("--arms"); ap.add_argument("--save")
    a = ap.parse_args(); files = [x for p in a.files for x in glob.glob(p)]
    eng = replay(files, a.arms); res = eng.results()
    bot.print_results(res, print)
    print(f"replayed {eng.updates} book updates, {eng.trades} trades from {len(files)} file(s)")
    if a.save: json.dump(dict(run_id="replay", arms=res), open(a.save, "w"), indent=1)
