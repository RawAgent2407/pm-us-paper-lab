# Buy-the-stabilised-dip gate (`dipbuy_win_s`, `dipbuy_min`): BUY only if bid is >= d below its W-s high (and, on the newlow arm, not at a fresh low)
Pass 42, 2026-12-27. Status: POSITIVE ON ONE ARM ONLY (x_ao_newlow300), worse tail on active_only/champion. Own replay, 56 files, 3 gate cells x 3 arms x 2 qc, same files = selection risk. Scripts: 20261222-scripts/pass42_proto.py (_dgw/_dgd), pass42_paired.py.
## Idea
Pass 38 showed 1-3 h drawdown gates are negative because the winners' edge is buying after drops. Pass 41 showed buying at a fresh low is bad. Combine: buy only after a drop AND only once the bid has stopped making new lows ("first stabilisation after a drop"). The gate on its own (no newlow) does not help the tail; it only works stacked on newlow. Evidence base for reversion is weak: web search found no direct source on fading drops; arXiv 2606.04217 (Polymarket flow autocorrelation) points to momentum, so treat as an empirical own-data finding, not theory.
## Spec (Analyst; ~4 lines in Engine.snap before strategy())
- `dipbuy_win_s` default 0 (off); `dipbuy_min` default 0. Try (900, 0.02), (3600, 0.03), (3600, 0.06).
- Keep bid history >= W (extend `s.bids` retention from 1000 s to 3700 s). `hi = max(bid over last W s)`; if `hi - sn.bid < dipbuy_min` then `ok=False`.
- Arm: `x_ao_newlow300_dip` = x_ao_newlow300 + dipbuy_win_s 900 + dipbuy_min 0.02. Do NOT put it on active_only or champion (tail worse, see table).
## Own result (x_ao_newlow300 baseline qc1 TRAIN +105 / TEST +94, worst -20.5; qc .25 +68/+41, worst -14.0)
| cell | qc1 TRAIN/TEST | qc1 paired [95% boot] | qc1 worst | qc .25 TRAIN/TEST | qc .25 paired [boot] | qc .25 worst |
|---|---|---|---|---|---|---|
| 900 s / .02 | +151/+233 | +185 [+66,+347] | -13.0 | +73/+153 | +117 [+19,+235] | -16.0 |
| 3600 s / .03 | +166/+180 | +147 [+65,+254] | -16.8 | +64/+61 | +16 [-70,+93] | -24.5 |
| 3600 s / .06 | +206/+190 | +197 [+69,+354] | -13.9 | +112/+71 | +74 [-40,+194] | -20.8 |
Fees drop 85-90% (33.6 -> 4.5) and fills fall only 5-15%, thirds all positive at qc1 (900/.02: +81/+35/+268). Same gate on active_only: worst run -20.8 -> -23..-29 (worse); champion: P&L flat, fills -65%.
## Risks
- Only the 900/.02 cell is positive in the paired CI at both qc; 3600 cells fail at qc .25. Last third carries most of the gain (+268 of +384 at qc1): regime/concentration risk. Top-3 files +111 to +120 of the paired gain.
- A stronger gate means a smaller fill set (fee fall of 85% is suspicious: check that fewer end-of-run flatten fees = fewer open positions, not a quirk of path).
- Worst-run effect is mixed at qc .25 (-14.0 -> -16..-25).
## Priority: MEDIUM. Run as a forward arm after #1 (asklow). Judge on paired per-file diff over files recorded after run 56; if not positive at qc .25 there, drop.
