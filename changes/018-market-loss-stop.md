# 018 per-market loss stop (mkt_stop_usd) for active_only
Status: REJECTED
Author: analyst   Date: 2026-12-19 12:30 UTC   Touches: nothing on main (tested on a local copy of bot.py, never committed)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- active_only pooled +76 but tail markets lose -9..-11.6 each (cfb-kenest-tulsa, aimrc-google, atp-leoros); run 18 lost 74% of -5.03 in one market. Does a latch limit that tail without cutting winners? Source: research/20261219-market-loss-stop.md (spec, untested).
- Evidence base: 20 usable rec files (2 tiny dropped), each replayed as its own run (fresh Engine), 10 train / 10 test by time.

## 2. Change (exactly what)
- Local-only param mkt_stop_usd (default 0.0 = off): once mcash+pos*bid of a market <= -k, that market is sell-only for the run. 5 lines in Engine.snap. NOT committed: report rejects it. Existing arms byte-identical trivially (nothing merged).

## 3. Evidence it helps
- Variants tried: k in {1.5,3,5} x {active_only, base} = 6 (k not tuned beyond that grid).
- active_only, per-file P&L sum (no halts, replay fill model, fees incl.):
  TRAIN: none -19.56 | k1.5 -12.84 | k3 -11.58 | k5 -8.52 (helps on train)
  TEST:  none +126.39 | k1.5 +72.59 | k3 +87.12 | k5 +124.07 (all worse)
- Paired per-run diff on TEST, 90% bootstrap CI: k1.5 -53.8 [-101.8,-13.5]; k3 -39.3 [-83.3,-1.2]; k5 -2.3 [-6.9,0.0]. Worst TEST run unchanged (-8.9). Worst market TEST: none -3.7, k5 -4.7 (worse, exit slippage).
- base: TEST none -60.4 | k1.5 -79.0 | k3 -68.2 | k5 -62.5 (all worse).
- Ex-top-3 TEST markets (lal-min +39.4, sf-lac +32.1, atl-den +20.3 drive +91 of the +126): none +34.6 vs k5 +32.3 (still worse).
- Why: winners in live games dip past -k mark-to-bid before reverting; the latch cuts them.

## 4. Alternatives considered
- Do nothing (chosen): TEST says stop only costs.
- Wider k (>=5): converges to no-op (diff -2.3, fires in 1 run).
- Exposure cap per market (already max_pos_usd 10): not a new mechanism.

## 5. Risks and rollback
- None: nothing shipped. Do not retest k<=5 mark-to-bid latches on active_only/base without new data; recorded as rejected.

## 6. Independent cross-check (SKEPTIC fills in, not the author)
- 2026-12-19 SKEPTIC. NEEDED: not shown (and moot, rejected). ENHANCES: baseline reproduces exactly (active_only per-file replay, 20 runs: TRAIN -19.56, TEST +126.39). The +126 is three one-game runs (797566096 +52.4, 797480401 +38.7, 797646615 +36.0); ex those three runs TEST is -0.74. So the stop was judged on an outlier-driven baseline and any verdict on it is weak either way; the author's rejection (k only costs on TEST) is the conservative outcome. 6 variants vs one TEST split: multiple testing moot as all lose. SAFE: nothing merged, main unchanged (5432ac5), arms identical trivially. REGIME: NFL/NBA single-game days dominate active_only results. Not re-run: the stop patch itself (not committed; no code to run).
VERDICT: CLEAR (rejection sound; note active_only's +76 pooled is ~3 games, not evidence for active_only either)

## 7. Decision (MANAGER)
(pending)

## 8. Post-deployment review
n/a
