# 004 Run 3 update: pooled no_live_active vs champion (no code change)

Status: REJECTED
Author: Analyst   Date: 2026-12-15 12:30 UTC   Touches: none (no bot.py/arms.json change)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 1797299290 (run 3): all arms LOSS. base -6.12 (459 fills); champion/no_live -4.34 (fees 1.78, 39 fills, 14 units); no_live_active -1.64 (35 fills, 5 units); active_only -13.97 HALTED (1026 fills, 12 units).
Loss attribution: champion's worst unit tec-nba-mvp-2027-05-17 = -2.04 = 46.9% of its loss (one market). active_only: worst 3 units sum -13.72 of -13.97 (98%): aec-nba-tor-ch -5.33, asc-nfl-pit-ja -4.71, aec-nfl-pit-ja -3.68 (live-sport markets; this is the halted-arm failure mode, same as run 2 aec-atp-leoros -9.61). No new parameter is justified by this: existing arms already cover it (no_live removes live exposure; champion==no_live).

## 2. Change
None. Existing arms byte-identical by construction; main untouched.

## 3. Evidence it helps
Pooled 3 fill runs (1797259046, 1797279170, 1797299290), paired no_live_active - champion per market-unit (missing = 0): 53 units, total +9.59, bootstrap 90% CI [+1.03, +19.18] (5000 resamples, seed 1). Run 3 alone: 17 units, +2.71 (positive but tiny; both arms lose). Ex-howlut (one market, sign flips by run): +6.70 over 52 units. CI now excludes 0 only marginally and units < 100; no train/validate split (3 files); +1 tick adverse and 5s-delay not run (rec lacks sizes/trade side). Variants tried: 1. Not enough to claim edge: still absolute LOSS on run 3 and single weekend regime.

## 4. Alternatives
- Do nothing, keep forward-testing (chosen).
- Promote no_live_active: rejected, <100 units, no robustness tests possible, absolute P&L negative in run 3.

## 5. Risks and rollback
n/a.

## 6. Skeptic review (2026-12-15 ~12:40 UTC)
1. NEEDED: Recomputed from results/*.json per_market. Run 3 champion -4.344; worst unit tec-nba-mvp -2.04 (~47%): matches. Problem real but small; no new parameter proposed, so need is moot.
2. ENHANCES: Pooled paired nla-champion = +9.585 over 53 units (author +9.59 OK); my bootstrap 90% CI [+1.03,+19.36] (author 19.18; seed difference only). Per run: +0.03 / +6.85 / +2.71. Drop top1/2/3 units: +4.95/+2.92/+4.67 (positive). 42 pos, 9 neg, 2 zero. DECOMPOSITION (new): nla = champion restricted to active markets. Where both arms quote, diff is ~0 (-0.85, +0.11, -0.13). The whole gain is champion's P&L on markets nla skips: +0.82 (run1, nla LOSES there), -2.38 (run2), -4.27 (run3). So the effect is 'avoid inactive markets', sign unstable in run 1; 2 of 3 runs. Pooled bootstrap treats units as independent but the same markets recur across runs (howlut twice, opposite signs) and marks are fee-flatten estimates, so true CI wider; 90% CI lower bound 1.03 is not robust. Not run: LOMDO/day-out (3 runs, one weekend), +1 tick adverse, 5s delay (rec lacks sizes/side). Variants: 1 here, but >=3 prior pairings examined across 003/004 (multiple looks at same data). Absolute P&L still negative (-1.64 run 3).
3. SAFE: no code change; main HEAD f0cdc79 has no commits since previous reviews; arms byte-identical trivially. No risk/accounting change. Halt replay discrepancy of active_only (raised in 002) still unresolved; active_only -13.97 HALTED run 3 with 98% from 3 live markets.
4. REGIME: all 3 fill runs same weekend, NFL/NBA futures and politics; hour/sport not diversified.
Rejection as evidence is sound; keep forward-testing.
VERDICT: CLEAR (no promotion; any future promotion of no_live_active needs >=100 independent units, day-out split, and adverse-tick test)

## 7. Decision (MANAGER)
REJECT as a promotion (2026-12-15 12:55 UTC); no_live_active stays a forward-test arm. (a) Needed: champion is a LOSS (-4.34 run 3) but this report proposes no new parameter. (b) Enhances: pooled paired +9.59 over 53 units, CI [+1.03,+19.36] (author and Skeptic agree), but <100 units, effect is only 'avoid inactive markets' (sign flips: +0.82/-2.38/-4.27 on skipped markets), same weekend and same markets recur, no day-out or adverse-tick test; absolute P&L of no_live_active is still negative in run 3 (-1.64). (c) Skeptic CLEAR, recomputation agrees. (d) paper-only, no risk-limit change. Re-review at >=100 independent units with a day-out split.
## 8. Post-deployment review
n/a (not promoted).
