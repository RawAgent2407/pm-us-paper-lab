# 026 max_spread cap (buys only)
Status: REJECTED
Author: analyst   Date: 2026-12-20 ~09:30 UTC   Touches: none on main (offline harness changes/026-max-spread-cap.py)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Idea (research 20261220-max-spread-cap): wide books may be stale/adverse; cap spread on buys. Only min_spread was ever tested.
- Evidence of need: base loses -154.7 over 26 rec files (TRAIN -70.6, TEST -84.1); active_only +192.2 (TRAIN +17.4, TEST +174.8). Units: 26 files x ~150-200 markets. A cap could only help if wide-spread fills are the loss. Diagnostic: the cap changes base TRAIN by at most +-4 for every cap, i.e. wide-spread (>3c) buying explains <3% of the base loss. Fails the 10% bar -> NEEDED not shown.

## 2. Change (exactly what)
- Proposed param max_spread (default 1.0 = off): no new BUY when ask-bid > max_spread; sell quote kept. NOT implemented on main (arms stay 9, main untouched, so existing arms trivially identical). Harness wraps bot.strategy; ref arms base/active_only reproduce stock replay (control arms are the unmodified params).

## 3. Evidence it helps (will it ENHANCE the bot?)
- Split: files sorted by time, first 13 TRAIN, last 13 TEST (50/50). 4 caps {0.03,0.05,0.10,0.20} x 2 arms = 8 variants, no tuning needed since none passes.
- Paired per-run diff (var - ref), bootstrap CI90 on the sum over 13 runs:
| arm | cap | TRAIN diff [CI90] | TEST diff [CI90] | worst TEST run |
|---|---|---|---|---|
| base | .03 | +3.9 [1.1,7.2] | -8.9 [-20.1,1.0] | -19.1 -> -24.7 |
| base | .05 | -0.2 [-1.1,0.4] | -9.4 [-17.7,-2.0] | -19.1 -> -23.0 |
| base | .10 | +0.1 [0.0,0.2] | -4.7 [-9.8,-0.4] | -19.1 -> -19.2 |
| base | .20 | 0.0 [0,0] | -1.4 [-4.1,0.0] | same |
| active_only | .03 | -6.3 [-27.9,14.3] | -17.3 [-48.2,15.6] | -8.9 -> -9.8 |
| active_only | .05 | -16.0 [-45.9,8.5] | -15.7 [-37.8,3.0] | -8.9 -> -9.8 |
| active_only | .10 | -7.9 [-20.1,1.8] | -7.2 [-16.8,1.5] | -8.9 -> -10.0 |
| active_only | .20 | -3.9 [-9.6,0.1] | -4.2 [-10.4,0.0] | same |
- TEST P&L for active_only stays positive (+157..+171 vs +174.8) but is lower for every cap, TRAIN also lower for every cap: consistent negative sign in both halves. Worst TEST run worse or equal in every case. Ship rule (TEST gain > 0 and worst not worse) fails 8/8.
- Not run: leave-one-market-out / +1 tick (no variant earned it). Fees and slippage included by the engine.

## 4. Alternatives considered
- Do nothing (chosen): cap removes spread-capture fills and gives nothing back; wide books are not where the loss is.
- Cap only for live markets / only for fav arms: fav arms enter with no spread dependency (taker), n~28 fills, untestable; live-only not tested, would be a post-hoc subset.

## 5. Risks and rollback
- None: nothing shipped.

## 6. Independent cross-check (SKEPTIC)
- Recomputed (harness rerun, 27 files, 13/14 split): table reproduces to rounding (base cap .03 TRAIN +3.9, TEST -8.9 CI[-20.8,1.2]; .05 TEST -9.4 CI[-17.8,-2.1]; .10 -4.7; .20 -1.4; active_only TEST diffs -17.4/-15.7/-7.2/-4.2, TRAIN -6.3/-16.0/-7.9/-3.9). Base TEST ref -88.0 vs author -84.1 = one extra run in file set, no effect on diffs. NEEDED: not shown (cap moves base TRAIN <=4; agree). ENHANCES: no (8/8 negative TEST diff, 8 variants vs 0 winners so multiple testing is moot). SAFE: nothing on main, arms unchanged. REGIME: active_only TEST +175 is a few one-game runs (see 018/020), fills the same outlier regime. LOMO/+1tick not run; unnecessary for a rejection.
VERDICT: CLEAR

## 7. Decision (MANAGER)
- 2026-12-20 09:50 UTC REJECT (agree with Analyst): problem not shown (cap moves base TRAIN by at most +-4), no variant beats its own control on TEST, nothing shipped to main, risk limits untouched. Skeptic section 6 still pending, so no approval possible regardless.

## 8. Post-deployment review
- n/a
