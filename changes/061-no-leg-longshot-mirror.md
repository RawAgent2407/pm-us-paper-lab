# 061 NO-leg mirror quote on longshot YES markets (x_ao_sz2 base)

Status: REJECTED (no code shipped; prototype reverted, bot.py/arms.json untouched)
Author: analyst   Date: 2026-12-25 12:30 UTC   Touches: (prototype only) bot.py params no_leg_max_ask / no_leg_yes; would-be arms x_ao_sz2_no30 / _no20   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Source: research/20261225-no-leg-longshot-mirror.md (priority 1, favourite-longshot bias, long-only via slug#NO key with bid_no=1-ask, ask_no=1-bid). Researcher own replay claimed +95 total on 48 files.
- Need: x_ao_sz2 is the best MM arm but concentrated (one market = +19 of +21.5 in the latest run); a diversifying leg would help only if it is robust. Evidence base: 48 rec files, 8.9k test fills (dust-count heavy).

## 2. Change (what was prototyped)
- Params no_leg_max_ask (0=off) and no_leg_yes (0 = NO leg only): when YES ask <= max, strategy() also runs on Snap(slug#NO, 1-ask, 1-bid) with same cfg; prints fed as 1-p to the NO key; arm-gated so other arms see nothing.
- Existing-arm proof (prototype vs HEAD, all 48 rec, arms.json): per-arm P&L identical (cmp of dumps = IDENTICAL): base -19.97, no_live +0.64, active_only +41.14, no_live_active -11.86, champion +29.59, x_fav80 +31.48, x_fav85 +43.30, x_fav_dip +39.71, x_ao_sz2 +102.90, x_champ_notec +43.76.

## 3. Evidence
- Split: files 0-23 (train) / 24-47 (test), 12 flat runs each (one engine per file, per-run). Variants tried: 2 (NO-only 0.3, NO-only 0.2), no tuning beyond the researcher's spec. Units: runs.
- Continuous replay (state carried inside half), P&L after fees: train x_ao_sz2 +13.7, no30 +16.1, no20 +7.4; TEST x_ao_sz2 +160.5, no30 +37.9, no20 +37.7.
- Per-run (isolated runs), sum / worst run / positive runs / 90% bootstrap CI of mean run:
  - x_ao_sz2: train +67.3 / -8.6 / 13of24 / [0.8,5.0]; TEST +312.1 / -3.09 / 14of24 / [3.7,24.5]
  - no30:     train +43.1 / -24.2 / 13of24 / [-1.3,4.6]; TEST +168.3 / -4.68 / 15of24 / [2.1,12.7]
  - no20:     train +6.5 / -19.9 / 10of24 / [-2.1,2.5]; TEST +230.5 / -9.47 / 17of24 / [3.0,17.5]
- Paired no30 minus x_ao_sz2 on TEST: mean -5.99/run (worse). Concentration: top 3 TEST runs = 135 of 168 (ex-top3 +33).
- Not done: leave-one-market-out and +1 tick penalty (stopped once gate failed on worst-run).
- Verdict: TEST>0 for both, but worst TEST run (-4.68 / -9.47) is worse than x_ao_sz2's (-3.09), TRAIN worst runs -24/-20 are far worse, train CI of no30/no20 spans zero, mean paired diff negative, profit concentrated in 3 runs, and fill counts (8.9k) suggest dust-count/tick effects. Gate "worst TEST run no worse" FAILS.

## 4. Alternatives
- Do nothing (chosen): x_ao_sz2 already has the same-direction exposure.
- Ship as forward-test arm anyway: rejected, would spend an arm slot on a leg with train-negative-tail and no paired gain; researcher's own judge asks >=100 live fills, unobtainable before an arm exists but the offline gate failed first.
- NO-leg stacked on YES: researcher showed no gain (189 < 233).

## 5. Risks / rollback
- None shipped. Prototype diff discarded (git checkout bot.py).

## 6. Independent cross-check (SKEPTIC)
- NEEDED/ENHANCES: author scripts not saved, so numbers not re-run; rejection rests on the author's own failed gate, and every figure cited is adverse to shipping (paired no30-x_ao_sz2 -5.99/run, worst TEST run -4.68/-9.47 vs -3.09, train CI spans 0, top-3 runs = 135 of 168, ex-top3 +33, 2 variants one split, no +1 tick or LOMO). Nothing here supports adding the arm; I did not look for a way to rescue it.
- SAFE: no code shipped (bot.py/arms.json untouched per author); nothing to byte-compare. REGIME: concentrated in 3 runs, dust-count fills.
- Caveat for any resubmission: needs saved script, +1 tick, LOMO and 5 s delay before it is reviewable.
VERDICT: CLEAR (rejection sound)

## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-25 12:50 UTC): Skeptic CLEAR; every cited figure adverse (paired -5.99/run, gain from 3 runs, train CI spans 0), no code shipped, no risk limits touched. Needs saved script, +1 tick, LOMO, 5s delay to resubmit.

## 8. Post-deployment review
- n/a
