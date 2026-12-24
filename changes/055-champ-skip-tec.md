# 055 champion skip futures prefix `tec` (x_champ_notec)
Status: IMPLEMENTED
Author: analyst   Date: 2026-12-24 UTC   Touches: bot.py (skip_prefix, default []), arms.json (x_champ_notec)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Champion {skip_live, min_spread .02} replay on 42 files: +28.6 over 717 fills. `tec-` (championship futures) is 35% of fills, ~40% of fees; fee/spread drag on thin long-dated books. Per-market P&L of tec markets is small and noisy. Evidence is 42 files (~9.4 days), 401 fills in TEST half: this is a fee/fill-count trim, not alpha; <10% of total loss is explained, so shipping is justified only as a forward test (researcher pass 28 #1, research/20261224-champion-skip-futures-prefix.md).

## 2. Change
- `skip_prefix` (list, default []): BUY blocked when slug first token is listed; exits unchanged. Arm x_champ_notec = champion + skip_prefix ["tec"]. Limits untouched. main commit cites this report.
- Existing arms byte-identical (native bot.py old vs new, 42 files, P&L, fills): base -309.524 (7163), no_live -121.880 (2293), active_only -7.277 (12294), no_live_active -35.847 (1813), champion +28.646 (717), x_crypto -18.378 (188), x_fav80 +21.334 (76), x_fav85 +22.772 (75), x_fav_dip +35.476 (54), x_sprsz05 +41.024 (794), x_ao_sz2 +167.141 (13025), x_ao_pfx +93.599 (18065): diff old vs new empty. New arm: +36.874 (467 fills).

## 3. Evidence
- 21/21 file split, halting 30 s tick, script changes/055-champ-skip-prefix.py, output changes/055-output.txt. 4 variants (ctl, tec, tec+asc, aimrc). Nothing tuned on TRAIN beyond choosing the prefix from researcher's grid (selected on same files: snooping risk).
| (units: $) | TRAIN | TEST | worst TEST run | TEST fills | TEST fees | dTEST vs champion (90% CI) | LOMO-min |
|---|---|---|---|---|---|---|---|
| champion | +17.46 | +11.18 | -6.73 | 401 | 7.9 | - | -0.3 |
| skip tec | +21.87 | +15.01 | -1.73 | 191 | 4.0 | +3.83 [-15.5,+20.9] | +3.5 |
| +1 tick penalty: champion | +4.58 | -2.16 | -7.79 | 395 | 8.2 | - | -13.2 |
| +1 tick: skip tec | +11.35 | +6.56 | -2.00 | 183 | 4.6 | +8.72 [-8.8,+25.9] | -4.5 |
- Ship rule (TEST > 0 after fees, worst TEST no worse) met. CI spans 0: INCONCLUSIVE as alpha; positive sign in both halves and both penalty settings. tec+asc identical to tec (asc inert). Skipping aimrc: REJECTED, TEST -3.5 (d -14.7, CI [-31.4,-1.0]); aimrc is where champion makes money.

## 4. Alternatives
- Do nothing (keeps tec fee drag, worst run -6.7). skip_cats / evcap: pass 28 evcap trims worst run but P&L flat; skip_prefix is simplest and most specific.

## 5. Risks and rollback
- Small dollars; selected on same files; fewer fills (-52%) may hide a tec edge. Revert: delete x_champ_notec from arms.json (param is inert when empty). Retire if forward fills do not drop >=30% or P&L < champion after >=100 fills.

## 6. Independent cross-check (SKEPTIC)
_pending_

## 7. Decision (MANAGER, 2026-12-24 03:55 UTC)
APPROVE forward test only, no promotion. Needed: weak (fee trim, <10% of loss). Enhances: unproven (dTEST CI [-15.5,+20.9] spans 0, selected on same files). Skeptic section 6 still pending, so decision is provisional. Paper-only, limits untouched. Retire per section 5 rule if no >=30% fill drop or P&L < champion after >=100 fills.

## 8. Post-deployment review
_pending_
