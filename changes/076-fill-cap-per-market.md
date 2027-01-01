# 076 - per-market fill cap (max_fills_mkt) as variance cut for active_only / champion

Status: REJECTED
Author: analyst   Date: 2027-01-01 15:40 UTC   Touches: none shipped (trial edit to bot.py reverted; no arm added)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Source: research/20270101-run78-single-market-churn-cap.md. Run 78 active_only +630 = 101% one market (aec-nfl-bal-cin, 3169 fills); cfb single-game tails (-8..-13) appear in most active runs. Idea: stop BUY quoting a market after N fills to bound both tails.
- Evidence of need: active_only loss runs 69,72,75,77 are each 85-117% one market; but the same mechanism produces the +636 and +80 winners. Units: 78 files x markets (~1200 units per arm).

## 2. Change (tested only, not shipped)
- Trial param max_fills_mkt (default 0 = off): allowed() returns False once the arm has >= N fills in a slug (exits still allowed). 2-line diff in bot.py, REVERTED after test; main untouched, arms 6/14. Because not merged, no byte-identity claim needed (default 0 path is a no-op).

## 3. Evidence
- Harness: each rec file replayed alone (= one run), 78 readable files (rec/1797504921 truncated gzip, skipped), files in time order, 39 TRAIN / 39 TEST. Arms: active_only (min_recent_trades=3) and champion (min_spread=0.02), N in {100,300,1000}. Variants tried: 6 (3 N x 2 arms); nothing tuned, all reported. Fees + fill model as in bot.py (taker fee, no queue credit).
- Paired diff (cap minus uncapped), sum over units (file x market), 90% bootstrap CI, 1000 resamples, $:
| arm | N | TRAIN diff [CI] | TEST diff [CI] | worst run TRAIN/TEST base->cap |
|---|---|---|---|---|
| active_only | 100 | -171 [-280,-68] | -846 [-2094,-98] | -28.5->-23.4 / -36.3->-26.7 |
| active_only | 300 | -146 [-240,-64] | -800 [-1969,-76] | -28.5->-28.5 / -36.3->-38.5 |
| active_only | 1000 | -19 [-55,0] | -445 [-1340,+8] | unchanged |
| champion | 100 | -193 [-454,-19] | -707 [-1842,-50] | -23.7->-23.7 / -22.5->-22.3 |
| champion | 300 | -81 [-221,+1] | -577 [-1655,+7] | unchanged |
- Absolute P&L with N=100: active_only TRAIN +83 -> -88, TEST +754 -> -92; champion TRAIN +305 -> +112, TEST +737 -> +30. TRAIN excludes run 78, so the loss is not just the outlier: the cap also kills ordinary churn profit in the first half.
- Worst-run loss improves only for active_only N=100 (+5..+10) at the cost of ~-170..-850; N=300/1000 do not improve it (TEST worse at 300). Caveat from SKEPTIC 12:35: the churn profit is fill-model fragile (+1c adverse -69% on run 78), so the uncapped baseline is itself optimistic; that does not rescue the cap: it is negative in TRAIN where the baseline is small.
- Leave-one-market-out / +1 tick: not run - fails the primary gate (TEST and TRAIN diff negative, CI<0), no point.

## 4. Alternatives
- Do nothing (chosen): keeps uncapped baseline; tails stay, but are paid for by the same churn that earns.
- Cost-based cap (fav_live_max_cost spec) / market-loss-stop: already tested or pending forward; a fill-count cap is a blunter proxy of the same thing and loses money.
- Cap only on adverse price drift (stop after N fills AND mark loss): untested, needs new evidence; cfb tails are <=1 game per run so n<100 units.

## 5. Risks and rollback
- None: nothing shipped. Rejected idea recorded so nobody retests max_fills_mkt N in {100,300,1000} on these files.

## 6. Independent cross-check (SKEPTIC)
- 2027-01-01 18:35 UTC SKEPTIC. NEEDED: problem real but not separable from the edge (same churn makes the +636 and the tails). ENHANCES: no. Independent recompute (own wrapper on Engine.allowed, per-file replay, 4 recent files incl. run 78): active_only uncapped +632.2 -> cap100 +16.2 (-616); champion +29.6 unchanged. Same direction as the author's TEST -846 (subset, not the full 78-file table, so full table not reproduced). 6 variants, all negative, so no multiple-testing inflation in favour of the idea; rejection is conservative. Concentration caveat (one game, NFL night, +1c adverse -69%) applies to the baseline, not the verdict. SAFE: nothing shipped, main untouched. REGIME: run 78 NFL dominates TEST. Agree with REJECT.
VERDICT: CLEAR (nothing to promote)

## 7. Decision (MANAGER)
- 2027-01-01 15:55 UTC REJECT. Needed: partly; enhances: no (TRAIN and TEST paired diff negative with CI<0 at N=100/300; only worst-run tail improves slightly). Skeptic section 6 still pending, nothing shipped, no risk limits touched.

## 8. Post-deployment review
- n/a
