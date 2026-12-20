# 027 fav take-profit (sell favourite at fav_take before resolution)
Status: REJECTED
Author: analyst   Date: 2026-12-20 12:30 UTC   Touches: none on main (offline harness changes/027-fav-take-profit.py only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
x_fav80/85/90 hold to resolution; research/20261220-fav-take-profit.md hypothesised a late-reversal tail. Replay of 27 rec files: per-arm TEST (last 13 files) x_fav80 +7.69 (worst run -6.56), x_fav85 +14.48 (worst -1.99), x_fav90 +3.48 (worst -2.99). Pooled fav loss is dominated by entry-then-reversal from 0.80-0.90, not by drops after >=0.93; explorer already rejected stop-loss (20261220-fav-exit-and-timing). Evidence for a tail at >=0.93 is thin (28-29 fills per half), so the need is unproven.
## 2. Change (exactly what)
Hypothetical param fav_take (default 0=off): taker SELL (bid - sw_slip 0.005, fee 0.0695*q*p*(1-p)) once the held side's bid >= fav_take and < 0.98. NOT implemented on main: arms unchanged (9), so existing arms are trivially byte-identical; the off-control (fav_take=0) in the harness reproduces notes figures exactly (x_fav85 TRAIN +13.73 / TEST +14.48; x_fav80 TEST +7.69).
## 3. Evidence it helps
Split 50/50 by file order (13 train / 14 test), 9 variants (take {0.93,0.96,0.98} x th {0.80,0.85,0.90}); paired 90% bootstrap over test files; units = $ paper after fees+slip.
| arm | TRAIN | TEST | worst TEST run | paired TEST diff vs hold (CI90) |
| f0.80 hold | 19.12 | 7.69 | -6.56 | |
| +take 0.93 | 11.36 | -2.12 | -8.10 | -9.81 [-15.5,-4.6] |
| +take 0.96 | 13.98 | 1.86 | -7.50 | -5.83 [-9.4,-2.8] |
| f0.85 hold | 13.73 | 14.48 | -1.99 | |
| +take 0.93 | 6.35 | 4.15 | -1.99 | -10.34 [-16.5,-4.8] |
| +take 0.96 | 8.83 | 8.34 | -1.99 | -6.15 [-9.9,-3.0] |
| f0.90 hold | 8.97 | 3.48 | -2.99 | |
| +take 0.93 | 1.93 | -6.00 | -4.82 | -9.48 [-14.9,-4.6] |
| +take 0.96 | 4.30 | -2.16 | -4.11 | -5.64 [-9.1,-2.6] |
take 0.98 is inert (bid>=0.98 is already treated as resolved). Worse in BOTH halves, CI excludes 0 every time, worst run not improved (worse for 0.80/0.90). Insurance premium ~ $6-10 per half for no tail reduction. LOMO/+1 tick not run: the sign is already negative under the gentlest assumptions.
## 4. Alternatives considered
(a) Do nothing = hold (chosen). (b) Maker take-profit: would sell only into prints, the taker cost is already the lower bound of lost upside (hold wins redeem at 1.0 for free), so a maker exit cannot beat holding on winners. (c) Stop-loss: already rejected by explorer.
## 5. Risks and rollback
Nothing shipped; no rollback needed.
## 6. Independent cross-check (SKEPTIC)
- Recomputed (harness rerun, 27 files, 13/14 split): all 9 variants reproduce; take 0.93/0.96 TEST diff vs hold: f80 -9.8 [-15.6,-4.8]/-5.8, f85 -10.3 [-16.4,-4.9]/-6.1, f90 -9.5/-5.6; TRAIN also negative (-4.7..-7.8, CI<0). take 0.98 diff 0.0 (inert). Worst TEST run not improved (f80 -6.6->-8.1, f90 -3.0->-4.8). NEEDED: tail not shown (n~6 fills per run, ~10 games/arm per half; author concedes). ENHANCES: no, both halves negative with CI excluding 0. SAFE: nothing on main. REGIME: fav arm P&L is a handful of games; hold-wins beat taker sells by construction. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
- 2026-12-20 12:55 UTC REJECT (agree with Analyst and Skeptic CLEAR): take-profit loses to hold on TEST (paired CI < 0 for all fav arms), TRAIN also negative, worst run not improved, nothing shipped, risk limits untouched.
## 8. Post-deployment review
n/a
