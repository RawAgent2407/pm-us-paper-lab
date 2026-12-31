# RESULT: deadline_block_h (pass 57, TESTED on 72 rec files) - small, never-harmful, forward-judge it
Tests the untested spec 20261221-deadline-block-nongame.md. Trigger: run 73 (rec 1798673721): aimrc-company1-2026-12-31-google lost -9.4 (no_live_active), -3.9 (champion/x_ch_act30), -2.1 (x_ao_act30); the market resolves ~17h after the run start, so skip_live (2h lead) cannot catch it.
## Rule (replayed via Engine.allowed wrapper; script research/20261222-scripts/pass57_deadline_block.py, output pass57_deadline_block_output.txt)
BUY blocked when category(slug) != "sports" and 0 < event_time - now < deadline_block_h*3600; SELL/exit untouched. qc 1.0, halves by file (36/36), per-file fresh Engine.
## Result (total / TRAIN / TEST)
| H | active_only | champion | base | x_fav80 |
|---|---|---|---|---|
| 0 (off) | 132.4 / 134.5 / -2.1 | 15.9 / 45.9 / -30.0 | -536.7 | 48.9 |
| 6 | identical | identical | identical | identical |
| 24 | 140.2 / 134.5 / +5.7 | 18.4 / 45.9 / -27.5 | -536.7 | 48.9 |
| 72 | 150.7 / 134.5 / +16.2 | 18.9 / 45.9 / -26.9 | -538.4 | 48.9 |
Honest read: TRAIN is byte-identical, i.e. the block never fires in the first 36 files; the whole gain (+8 / +18 active_only, +2.5 champion) sits in the TEST half and is mostly this one google market plus a few similar date-resolved ones. Worst single run unchanged (-36.3 active_only), so it does NOT fix the aec-game tails. Never worse on any arm at any H (sign-safe), x_fav* unaffected. No CIs, 1 hypothesis x 3 H values, but selected AFTER seeing run 73 -> treat as a loss-cut, not alpha.
## Spec for Analyst
- param `deadline_block_h` default 0 (off); non-sports only via bot.category(); H=24 first (6 is inert, 72 cuts more but also blocks long-dated-ish items - check not blocking tec-* futures, which have event times months away so they are outside 72h).
- Add as arm x_ao_dl24 = active_only + deadline_block_h 24 and x_ch_dl24 = champion + same. Judge forward under the pass-53 protocol; kill if cumulative paired delta < -3 over 8 active runs. Needs only meta event time (present).
- Expected: +0.1..+0.3/run on active_only, near 0 on champion; main value is removing a clearly-asymmetric binary-jump exposure the other levers cannot see.
## Also noted (no spec)
Run 73 college-football: aec-cfb-mia-utah lost -9.6 in x_ao_act30 while x_fav80/85/dip made +1.2/+0.7/+0.8 on its NO leg (2 fills; n=1, no inference). aec-cfb tails now in 3 consecutive runs: forward-judge market-loss-stop / roundtrip-loss-lock, do not tune on files 72-73.
