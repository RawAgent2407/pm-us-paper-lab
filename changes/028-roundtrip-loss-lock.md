# 028 realized round-trip loss lock (rt_loss_lock_usd)
Status: REJECTED
Author: analyst   Date: 2026-12-20 15:40 UTC   Touches: none on main (offline harness changes/028-roundtrip-loss-lock.py + 028-analyze.py)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Hypothesis (research/20261220-roundtrip-loss-lock.md): losses in active_only/base come from re-buying right after a realized losing cycle (autocorrelated adverse flow). Diagnostic on 27 rec files (cycle = flat-to-flat cash per market, maker fills, no settlement): next cycle after a LOSS vs after a WIN: base n=342 mean -0.014 vs n=314 +0.079; active_only n=1666 +0.060 vs n=1963 +0.071. active_only: next cycle after a loss is POSITIVE and nearly equal to after a win, so no autocorrelation to exploit; base gap +0.09/cycle is small (about $30 over 342 cycles, before losing the profitable cycles it would also block). Need unproven.
## 2. Change (exactly what)
Hypothetical rt_loss_lock_usd (0=off) x rt_lock_min: block BUYS in a market for rt_lock_min after a flat-to-flat cycle with cash <= -X (exits kept). NOT implemented on main (arms unchanged, 9, trivially byte-identical). Harness controls reproduce notes: active_only TRAIN +17.44 / TEST +174.64 (worst -8.88); base TRAIN -70.59 / TEST -88.02 (worst -19.13).
## 3. Evidence it helps
50/50 by file order (13 train / 14 test), 18 variants (X {0.10,0.25,0.50} x lock {30,120,rest} x base/active_only); paired bootstrap over TEST files, 90% CI; units $ paper after fees.
| arm | TRAIN | TEST | worst TEST | paired TEST diff (CI90) |
| active_only | 17.44 | 174.64 | -8.88 | |
| ao X0.10 L30 | -25.64 | -4.97 | -8.88 | -179.6 [-315,-69] |
| ao X0.25 L120 | -12.66 | -8.84 | -10.00 | -183.5 [-309,-74] |
| ao X0.50 L30 (best) | -3.70 | +28.61 | -8.88 | -146.0 [-285,-32] |
| base | -70.59 | -88.02 | -19.13 | |
| base X0.10 L30 | -72.40 | -105.75 | -17.28 | -17.7 [-52,+2.5] |
| base X0.50 L120 | -71.82 | -106.30 | -19.94 | -18.3 [-53,-0.1] |
All 18 variants lower TRAIN and TEST P&L vs the arm they modify; active_only TEST loses $146-188 (the winners are the re-buy cycles after a small realized loss: a lock removes the next, profitable, cycle). base worst run only marginally changes. LOMO / +1 tick not run: sign already negative on both halves with CI < 0 for active_only.
## 4. Alternatives considered
(a) Do nothing (chosen). (b) mkt_stop (mark-based) and ladder: already rejected (018, 021). (c) Lock only after 2 consecutive losses: cycle-after-loss mean is not negative so no target.
## 5. Risks and rollback
Nothing shipped; no rollback.
## 6. Independent cross-check (SKEPTIC)
Recomputed on 28 files (author used 27): controls active_only TRAIN +17.39/TEST +172.59 (author +17.44/+174.64), base -70.58/-95.24 (author -88.02, one extra file). NEEDED? No: base next-cycle after loss -0.014 vs after win +0.079 (n=342/314) reproduces; active_only has no autocorrelation. ENHANCES? No: all 18 variants lower TRAIN and TEST; active_only paired TEST diff -146..-188 CI<0 every cell; base -17..-19 (CI upper <=+4.6, 3 cells <0). 18 variants vs one test makes any lone positive meaningless, and none is positive. SAFE: nothing shipped; main bot.py unchanged (only arms.json/docs differ from 5432ac5, no risk limits). LOMO/+1tick not run (sign already negative both halves). REGIME: 28 files from ~Dec 17-20, includes one NFL weekend; the chief active_only profit is concentrated in few re-buy cycles, so any lock on it is destructive. Rejection sound. VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (2026-12-20 15:55 UTC). Agree with Analyst: need unproven (active_only next-cycle after loss is +0.060 vs +0.071 after win), all 18 variants lower TRAIN and TEST, active_only paired TEST diff CI < 0. Nothing shipped; no risk limits touched. Skeptic section 6 pending, decision stands unless Skeptic finds a recompute error.
## 8. Post-deployment review
n/a
