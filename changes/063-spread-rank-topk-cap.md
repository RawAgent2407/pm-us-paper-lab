# 063 spread-rank top-K BUY cap (rank_k) on active_only / x_ao_sz2
Status: REJECTED (no code on main)
Author: analyst pass 76   Date: 2026-12-26 UTC   Touches: none (would be bot.py rank_k + arm x_ao_rank6)   Paper-only: yes

## 1. Problem
- Source: research/20261226-spread-rank-topk-cap.md (pass 38 #1). Claim: only quote BUY in the K widest-spread markets cuts fees/worst run.
- Evidence of need: run 53 (1798270920) active_only -10.52 (halted, one market aec-itfwo-ellsei-vicmil -10.52), x_ao_sz2 -5.46 (same market). Over 53 files active_only worst TEST run is -20.2, fees large on 18k fills. x_ao_sz2 is the better arm (TRAIN +165.8 / TEST +149.7), so the lever only matters if it improves x_ao_sz2.

## 2. Change (not implemented)
- Would add `rank_k` (default 0), SPR per slug expired after 300 s, BUY suppressed if slug not in top-K spreads. Existing arms untouched because nothing was written to main. Tested via monkeypatching bot.strategy in research/20261222-scripts/analyst_pass76_rank_k.py (stock Engine, stock fill model, no queue haircut, 30 s halting tick, fees included, per-file fresh engine); output changes/063-output.txt.

## 3. Evidence (53 rec files, halves 26/27 by file order, plain engine; K values were pre-specified by the researcher, not tuned by me; 3 K x 2 arms = 6 variants)
| arm | K | TRAIN | TEST | worst TEST | fills | TEST paired diff vs K=0, 90% CI | better/worse files | TEST ex-top3 markets |
|---|---|---|---|---|---|---|---|---|
| active_only | 0 | +87.1 | +57.1 | -20.2 | 18340 | | | |
| active_only | 6 | +50.0 | +200.5 | -17.7 | 11573 | +143.3 [+57.1,+236.9] | 22/5 | +43.9 (top3 156.5) |
| active_only | 10 | +96.5 | +124.2 | -22.2 | 15436 | +67.1 [+10.2,+137.6] | 15/10 | -13.1 |
| active_only | 15 | +69.2 | +133.4 | -21.9 | 18527 | +76.3 [+22.0,+145.5] | 12/5 | -14.8 |
| x_ao_sz2 | 0 | +165.8 | +149.7 | -13.5 | 18247 | | | |
| x_ao_sz2 | 6 | +99.2 | +158.4 | -5.6 | 10372 | +8.7 [-25.2,+56.6] | 14/12 | +47.6 |
| x_ao_sz2 | 10 | +150.4 | +139.6 | -11.0 | 14744 | -10.1 [-34.4,+5.8] | 17/7 | +44.3 |
| x_ao_sz2 | 15 | +185.0 | +130.6 | -11.4 | 16746 | -19.1 [-60.7,+5.1] | 9/6 | +35.1 |
- Units: $ paper P&L after fees, sum over files. TRAIN is not improved for K=6 (87 -> 50) so no K was "tuned on train and confirmed on test": the TEST gain for active_only is exactly the half where K=0 was weak, i.e. it behaves like a regime effect, not a stable gain. Non-monotone in K (ex-top3 negative at K=10/15). TEST gain is 78% from top-3 markets.
- x_ao_sz2 (the arm that matters): no significant gain (CI spans 0), TRAIN falls 40% at K=6. Only worst-run improves (-13.5 -> -5.6), at the cost of ~40% fewer fills.
- Not run (no point after the above): leave-one-market-out, +1 tick penalty.

## 4. Alternatives
- Do nothing: x_ao_sz2 already dominates active_only on TRAIN+TEST and worst run; chosen.
- Use x_ao_sz2 itself (existing, size ramp by spread) instead of a hard rank cap: it already captures the "wide spread = better" effect without a cross-market state.
- K=6 on active_only: would beat active_only TEST but is dominated by x_ao_sz2 on TRAIN and TEST, so adds no portfolio value.

## 5. Risks
- Not shipped; none. Rule would add cross-market state and a 6-slot concentration (single event can dominate).

## 6. Skeptic
- Not re-run (8 min script); judged from author's output. NEEDED: weak (one market -10.52 in run 1798270920 is a single-outlier loss). ENHANCES: no - x_ao_sz2 K=6 paired +8.7 CI [-25.2,+56.6] spans 0, TRAIN falls 165.8->99.2, K=10/15 negative; active_only gain is 78% top-3 markets, ex-top3 negative at K=10/15; 6 variants, one split, no LOMO/+1 tick/5s delay. SAFE: no code shipped. REGIME: Christmas-week NFL/NBA/boxing single-event dominance. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-26 15:55): no significant gain on x_ao_sz2 (the arm that matters); Skeptic section 6 still pending, no code shipped, no retest of K sweeps on this data.
