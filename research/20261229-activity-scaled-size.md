# Activity-scaled BUY size (act_n0): size = clip * min(1, recent_trades / act_n0)   [pass 50, TESTED on 65 rec files]
Status: Researcher prototype on a scratch copy of bot.py (patch + harness saved: 20261229-act-size.patch.txt, 20261229-act-size-harness.py). Not in main. Carry-over item "activity-scaled size" from passes 12-16 (never tested until now).

## Idea
active_only buys whenever >=3 prints in 30 min. Thin-but-alive markets (3-10 prints) are where a resting BUY is most likely hit by an informed seller (Bartlett & O'Hara, Kalshi: informed flow concentrates in thin single-name markets, https://conference.nber.org/conf_papers/f243677.pdf; adverse-selection framing, Glosten-Milgrom). Keep the gate but SIZE with the evidence of two-way flow: more prints in the window = bigger clip. Unverified for Polymarket US; this is a replay result, not a live one.

## Spec (Analyst)
- New BASE param `act_n0` (default 0 = off) and `act_drop` (default 1).
- In Engine.snap, when the market is allowed and act_n0>0: n = number of prints for the slug in the last `window_min` minutes (same deque s.tr[slug] min_recent_trades uses); factor = min(1, n / act_n0). In strategy() after the existing size block: q = int(q*factor); if q < 1: q = 0 if act_drop else 1 (drop dust BUYs; sells untouched).
- Arms: `x_ao_act60` = {min_recent_trades:3, act_n0:60}; also act_n0 in {30, 120}. For champion: `x_ch_act30` = {skip_live:true, min_spread:0.02, min_recent_trades:3, act_n0:30}.
- Needs only rec b + t rows. ~8 lines (see patch file).

## Result (65 rec files, each file replayed with a fresh Engine like a live run; 33/32 file split; paired bootstrap over files, 2000 resamples; no tick/halt modelling, same as replay.py; queue credit = fraction of print qty credited to our resting order, snap-cross fills unchanged)
active_only paired vs min_recent_trades 3 (base total +105.7 at qc1, -141.7 at qc .25):
| arm | qc1 paired | CI | qc .25 paired | CI |
|---|---|---|---|---|
| act_n0 15 | +26 | [-83,+146] | +82 | [+21,+159] |
| act_n0 30 | +146 | [+12,+323] | +154 | [+39,+320] |
| act_n0 60 | +228 | [+68,+446] | +177 | [+57,+346] |
| act_n0 120 | +272 | [+57,+544] | +152 | [+9,+345] |
- Monotone in n0 (good sign, no single cherry-picked cell). qc1 TRAIN/TEST for n0 60: +112/+222 vs +75/+30 base. Thirds of the paired diff all positive at qc .25 for n0 15/30/60.
- CONTROL, important: uniform smaller clip (order_usd 1.5, same gate): qc1 -6 [-173,+141] (no gain) but qc .25 +175 [+43,+298] (= act60's +177). So at qc .25 the gain is mostly "smaller phantom fills", NOT activity-conditioning; at qc 1 activity-conditioning is what helps. Treat the gain as qc-dependent / partly a plain size effect. order_usd 3.0: -60 / +50, CIs span 0.
- act_drop 0 (floor 1 instead of dust-drop), n0 60: +182 / +152, still positive.
- Worst run NOT cut (-20.2 -> -22..-23 at qc1; -24 -> -26 at qc .25). Fills rise 21.4k -> 28.6k (smaller size lets more fills fit under max_pos: path effect).
- champion (skip_live, min_spread .02): plain min_recent_trades 3 adds +20 (qc1) / +16 (qc .25), CI spans 0. act_n0 30 on top: total -4.2 -> +27.1 (qc1), -15.2 -> +18.7 (qc .25); worst run -10.1 -> -3.2 (qc1) / -8.2 -> -0.9 (qc .25); vs mrt3 alone +11 [-25,+55] / +17.5 [-6,+51] (CI spans 0), thirds + at qc .25. Champion loss-tail trim, small.

## Risks / honesty
- Same 65 files used to choose n0 (but all 4 n0 values reported, monotone). Needs forward runs: Analyst should add `x_ao_act60` as a forward arm, judge cumulative paired vs active_only over >=5 runs.
- Larger n0 shrinks size most of the time -> part of the effect is variance reduction; absolute active_only at qc .25 is still ~+10..+35 total, i.e. weak.
- Queue-credit realism unresolved (see 20261222-queue-credit-measured.md); at qc 0 nothing here is evidence.
## Priority: MEDIUM-HIGH (ease: 8 lines + arms.json only; expected effect: +150..+270 of replay P&L on the active_only family, champion tail -10 -> -3).
