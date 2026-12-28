# 068 inventory price skew (inv_px_k) on champion
Status: REJECTED
Author: analyst pass 89   Date: 2026-12-28 06:20 UTC   Touches: none shipped (bot.py change tested then reverted; no arm)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Champion forward: runs 56-60 = -3.03, -2.41, -0.74, -2.10, +3.54 (sum -4.74); worst replay file -5.3 to -10 (research pass 45). Offline on 59 rec files champion = +26.41 full, TRAIN +43.8 / TEST -17.4 (real bot, no queue credit). So the loss to trim is TEST -17.4, ~all of its drift. Evidence units: 59 files, ~560 fills in TEST half.
- Source: research/20261228-inventory-price-skew-champion.md (pass 45 #1, Avellaneda-Stoikov price skew; researcher used a crude qc haircut and same-file selection).

## 2. Change (exactly what)
- Param `inv_px_k` (default 0 = off): while holding, BUY price -= k*min(1,held_usd/max_pos)*spread; drop BUY if <=0.01. Tested k in {0.5,1,2} on champion params (skip_live, min_spread 0.02) as virtual arms x_champ_k*.
- Existing arms unchanged: 9 arms x 59 files, old bot.py vs new bot.py, 0 of 531 (file,arm) P&L/fills differences (full-sum P&L identical: active_only +210.96, base -427.54, champion +26.41, no_live -172.66, nla -64.39, ao_newlow_asklow300 +344.24, fav80/85/dip +39.87/+34.03/+47.41).
- NOT merged: code reverted, no arm added (arms stay 9/14).

## 3. Evidence it helps
- Harness: fresh Engine per file (per-run P&L, halts), real bot fill model, no queue credit, fees+slip in. 50/50 split by file order (29 train / 30 test). No tuning (3 pre-specified k from researcher, k not tuned on train).
| arm | TRAIN | TEST | TEST paired diff vs champion (90% boot CI) | worst TEST file | TEST fills | halts |
|---|---|---|---|---|---|---|
| champion | +43.8 | -17.4 | - | -5.3 | 561 | 0 |
| k=0.5 | +41.9 | -15.0 | +2.5 [-7.5,+11.6] | -6.0 | 518 | 0 |
| k=1 | +41.9 | -12.8 | +4.7 [-5.8,+15.2] | -6.0 | 514 | 0 |
| k=2 | +56.6 | -12.2 | +5.2 [-5.7,+16.2] | -6.0 | 507 | 0 |
- Gate FAILS: TEST P&L after fees is negative for every k (-12.2..-15.0), paired CI spans 0, worst TEST file is WORSE than champion (-6.0 vs -5.3), ex-top-3 diff negative (-3.1..-3.8), TRAIN diff -1.9/-2.0/+12.8 (sign not stable). Researcher's "worst run -10.1 -> -3.3" does not reproduce under the real fill model (worst file here is -5.3 before and -6.0 after).
- Variants tried: 3 (k), 1 split. Not run: +1 tick (moot, already fails).

## 4. Alternatives considered
- Do nothing (chosen): champion is only a small net-negative-TEST arm and not a promotion candidate (Skeptic objection stands).
- Skew SIZE instead (inv_taper, pass 23): already rejected earlier; skew hurts active_only/x_ao_* per pass 45.
- Stop-out (067): rejected.

## 5. Risks and rollback
- None live: nothing shipped. bot.py on main untouched.

## 6. Independent cross-check (SKEPTIC)
- 2026-12-28 Skeptic: NOT re-run (code reverted, not on main). Arithmetic checks: champion TRAIN +43.8 + TEST -17.4 = +26.41 full (matches stated full). NEEDED: weak; forward champion sum of runs 56-60 = -3.03-2.41-0.74-2.10+3.54 = -4.74 (matches results; run 1798411889 champion +3.54 on 77 fills confirmed), tiny and noisy. ENHANCES: no. TEST negative for all k (-12.2..-15.0), paired CIs span 0, worst file worse (-6.0 vs -5.3), TRAIN sign unstable; 3 variants one split. Rejection sound. The author's claim of 0/531 (file,arm) diffs was not independently re-run, irrelevant since nothing shipped. REGIME: 59 files, same period/NFL-heavy; not material to a rejection. Note: the offline champion is +26.41 full yet forward is net negative: champion remains unproven, standing objection stands.
- VERDICT: CLEAR (rejection sound; no promotion).
## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-28 06:55 UTC): no code shipped; gate fails (TEST negative for all k, paired CI spans 0, worst file worse); Analyst REJECTED and Skeptic CLEAR (06:50, arithmetic ties).

## 8. Post-deployment review
- n/a
