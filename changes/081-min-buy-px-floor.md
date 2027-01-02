# 081 min buy price floor (price-bucket diagnostic -> min_bid floor)
Status: REJECTED
Author: analyst pass 133   Date: 2027-01-02 18:50 UTC   Touches: none (existing param min_bid tested via replay only; no bot.py/arms.json change)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Source: research/20270102-price-bucket-pnl-diagnostic.md (pass 67), script changes/081-price-bucket-diagnostic.py, 79 readable rec files (1797504921 truncated, skipped), 39/40 split. Per-bucket BUY P&L (slug P&L allocated by buy cost share; fees+marks included):
- no_live (ACTIVE now): every bucket <0.80 negative in BOTH halves. <0.20: TRAIN -38.5 (-6.7% of cost), TEST -39.4 (-5.1%); 0.20-0.35: -33.2 / -18.7; 0.35-0.50: -18.8 / -19.0. Cheap side (<0.35) = ~60% of its loss. ex-top-market also negative in all (n>=115 markets per bucket).
- base and no_live_active: same sign in both halves for <0.35. active_only: cheap buckets +0.3%/+3% of cost (positive, but ex_top negative in TRAIN <0.35). champion: mixed, sign flips. x_fav80: only 0.80+ bucket, +5.4-5.8% of cost both halves (consistent with its design).
Pre-registered rule met only for arms that already lose (base/no_live/nla). Explains ~60% of no_live loss.

## 2. Change
No code. Tested existing param min_bid (buy only if bid >= floor) as arm variants in replay: floors 0.20/0.35/0.50/0.65 on no_live, 0.20/0.35 on champion, active_only, nla. Defaults untouched; existing arms byte-identical (no bot.py/arms.json edit).

## 3. Evidence
Script changes/081-min-buy-px.py (+ same with floors 0.5/0.65), per-file replay, paired bootstrap of per-file diffs (2000 resamples, 90% CI), fees/slippage per bot model, no queue credit.
no_live (tune on TRAIN only; TRAIN improves monotonically with floor):
| floor | TRAIN diff | TEST diff [CI90] | TEST P&L (base -102.03, 2222f) | worst run TEST base -6.85 |
| 0.20 | +32.7 | +36.5 [+22.6,+51.4] | -65.5 | -4.42 |
| 0.35 | +59.5 | +50.2 [+32.7,+68.7] | -51.8 | -6.31 |
| 0.50 | +78.4 | +60.7 [+43.9,+78.2] | -41.3 | -4.20 |
| 0.65 | +82.8 | +70.7 [+54.9,+86.8] | -31.4 (1071f) | -3.17 |
nla floor 0.20: TEST +15.0 CI[-6.1,+38.0] (P&L -13.3); 0.35: +7.9 CI[-28,+39] (-20.4). champion: TRAIN +7.7/-15.9, TEST -9.8/-15.0 (sign flips, CI spans 0). active_only: TEST -430.8 (0.20) CI[-936,-60], -771 (0.35) CI[-1798,-111]: the floor destroys its winners (cheap fills carry its TEST profit).
Variants tried: 4 floors x 4 arms = 10 variants. Units = files(39/40) x markets. LOMO/+1 tick not run: moot, see verdict.
VERDICT: the floor helps no_live mostly by trading less (fills 2222 -> 1071); absolute TEST P&L is still NEGATIVE at every floor (-31 to -66). Ship rule (TEST P&L after fees > 0) fails. It is loss reduction on a structurally losing arm, not an edge. It damages active_only and does not help champion.

## 4. Alternatives
- Do nothing: no_live stays negative (-102 TEST), but it is a control/rotation candidate, not a money-maker.
- Add x_nl_mb65 arm as a forward test: rejected, it adds a known-negative arm (arm cap 14, slot better kept) and rotation would pick it on "less loss".
- Floor only for skip_live arms in cheap sport markets: post-hoc slice, no new evidence.

## 5. Risks and rollback
None shipped. Risk if someone applies floor to active_only: -430 to -771 TEST.

## 6. Independent cross-check (SKEPTIC)
1. NEEDED? Bucket split by cost share is allocation-dependent, but no_live is negative both halves (-113.99 / -102.03 reproduced), so the problem is real: a structurally losing control arm, not a money arm.
2. ENHANCES? Reran changes/081-min-buy-px.py on 79 rec files (39/40): every figure reproduces exactly (no_live mb0.35 TRAIN +59.52 / TEST +50.21 CI[+32.7,+68.7]; champion TEST -9.80/-14.95 CI spans 0; active_only TEST -430.76/-771.08; nla TEST +15.02 CI[-6.1,+38.0]). no_live TEST P&L stays negative (-51.8) and the floor mostly cuts fills (2222 -> 1597). 10 variants, one split, no multiple-testing correction; LOMO/+1 tick not run. Reduces loss on a losing arm, no edge. Note active_only TEST +785.84 is dominated by the bal-cin outlier game (see 01-01 audit), so that side of the comparison is also not clean evidence.
3. SAFE? Existing arms unchanged (no bot.py/arms.json edit, min_bid existing param). No risk-limit change. Not hand-derived (nothing shipped).
4. REGIME: NFL/CFB/NBA mix, one weekend dominates active_only.
Agree with REJECT. Do NOT apply a floor to active_only or champion.
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (Manager, 2027-01-02 18:55 UTC). Skeptic CLEAR and reproduces figures; no_live TEST P&L stays negative (-52), floor only cuts fills, damages active_only, no edge. No arm or params changed.

## 8. Post-deployment review
n/a
