# bid_depth beyond 0.03: 0.05 (and 0.07) survive even qc=0 - candidate arm x_depth05
Idea: extend pass 22 / analyst 043 (depth 0.03 grid stopped at 0.03). Post the buy bid `bid_depth` below the BEST BID (bot already has the param). Deeper bids only fill on strict-through prints (dislocations/panic dumps), where queue priority matters least and the sim is least optimistic.
## Measured (Researcher prototype depth_variants_proto*.py; base arm, 36 rec files, 18/18 split, halting 30 s tick; NO CIs; grid chosen AFTER seeing 0.03 results = selection risk)
| bid_depth | qc 1 TRAIN/TEST; thirds; worst; fills | qc .25 TRAIN/TEST | qc 0 TRAIN/TEST |
|---|---|---|---|
| 0.01 | +23/+75; -4/+86/+15; -12.8; 5262 | +6/+52 | -25/-9 (negative) |
| 0.02 | +29/+104; +5/+89/+38; -8.8; 3595 | +22/+62 | n/a |
| 0.03 | +12/+82; +14/+68/+12; -5.4; 1852 | +12/+73 | -13/+50 (x_depth03) |
| 0.05 | +27/+118; +26/+51/+68; -5.8; 986 | +21/+111 | +1/+47 |
| 0.07 | +10/+79; +6/+58/+26; -7.5; 429 | +11/+73 | +4/+59 |
All three thirds positive at 0.05 for qc 1 and .25 (not true for 0.01/0.015 whose first third is negative). Base control is -87/-168 with worst run -30.5.
## Why it might work here / risks
Fee on makers is 0 in sim, edge is buying dislocations then selling back near ask. Real risks: (1) in-game score shocks do not mean-revert, fill = knife catch, only 986 fills over 36 files (~27/file), markouts needed; (2) queue_credit prototype is crude; (3) 0.05 is 10% of a 0.50 price, so almost every fill is a panic print: check what share of P&L is 3-5 markets (ex-top-3).
## Spec (Analyst)
- New forward arm `x_depth05` = base + bid_depth 0.05 (param exists, default 0). Grid for report: bid_depth {0.04,0.05,0.06,0.07,0.10} x queue_credit {1,.25,0} (needs 20261222-queue-credit-measured first), base/no_live (skip_live) only; drop sell-side changes.
- Pass criteria (set BEFORE looking): TEST > 0 and every third >= 0 at qc .25, paired CI90 vs base > 0 on TEST, positive ex-top-3 markets, worst run no worse than -8. If only one third carries it, say so and keep it forward-only.
- Expected effect: base -255 -> about 0..+40 over 190 h at ~1000 fills; realistic haircut 50% after queue/tick. Aimed at the loss tail of mm arms: worst run -30 -> -6.
## Sources
Unverified mechanism only: same set as 20261222-queue-credit-measured.md; "most likely fills have worst post-fill returns" (https://arxiv.org/abs/2502.18625) is the argument for depth.
