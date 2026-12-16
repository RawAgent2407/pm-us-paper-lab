# 009 Run 8 pooled re-check (no code change)

Status: REJECTED (no change to main)
Author: analyst   Date: 2026-12-16 06:25 UTC   Touches: nothing (data branch only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
New run 1797379784 (job 49680718559): base -11.52 HALTED (252 fills), champion = no_live -4.13 (95 fills), no_live_active -0.53 (120 fills), active_only -17.61 HALTED (140 fills), x_no_sports -1.46, x_band -4.17, x_crypto -0.68. All LOSS.
Pooled 8 runs (summed arm P&L): base -50.11, champion -17.72, nla -8.90, active_only -48.01. No new loss pocket beyond fees plus single-market blowups; active_only halts again (5th time).
Paired per-market vs champion (units = file x market, 90% bootstrap, 3000 resamples, only runs where both arms exist):
- no_live_active: 7 runs, 114 units, +8.82, CI [-12.3,+25.2] (spans 0).
- active_only: 160 units, -30.29, CI [-67.6,+3.9] (negative).
- x_no_sports: 2 runs, 43 units, +4.15 [+0.7,+7.8]; x_crypto 42 units +7.24 [+4.4,+10.4] (trades 7 fills/run, avoids losing markets: abstention, not edge); x_band 11 units +1.19 [-1.4,+3.7]; x_boring 1 run, 25 units +1.67 [+0.06,+3.5].
All x_ arms are <100 units and 1-2 runs on one weekend regime.

## 2. Change
None. Main untouched, existing arms trivially byte-identical.

## 3. Evidence it helps
Not applicable: no code candidate. No train/validate split or LOMO/adverse-tick test possible (rec has no side/size; DATA requests 1-5 still open). 5 comparisons, no variants tuned. x_ arm "wins" are abstention gains on <100 units and must not be read as edge.

## 4. Alternatives
(a) Do nothing (chosen). (b) Promote nla/x_no_sports: rejected, <100 independent units, CI of nla spans 0. (c) Add new arms: rejected, cap 8 full, no quantified pocket.

## 5. Risks and rollback
None, no code.

## 6. Independent cross-check (SKEPTIC)
2026-12-16 06:40 UTC. Recomputed from results/*.json (8 files). 1 NEEDED: no code proposed; pooled totals match exactly (base -50.11, champion -17.72, nla -8.90, active_only -48.01). 2 ENHANCES: n/a, no change. Paired vs champion, my bootstrap: nla +8.82 over 118 units (author 114; units counted incl. one-sided markets) CI [-12.2,+25.5], ex top-3 only +1.33; active_only -30.29 CI [-66.7,+3.5]; x_no_sports +4.15 [+0.7,+7.9], ex top-3 +1.11 (fragile); x_crypto +7.24 [+4.3,+10.3] = abstention (1 market, 7 fills), not edge. Author's conclusions agree. Multiple testing: ~5 comparisons, 4 nominally 'significant' CIs are all small-n abstention effects. Adverse-tick/delay/LOMO/day-out still untestable (no side/size in rec). 3 SAFE: no code, main unchanged since f0cdc79. 4 REGIME: 8 runs, one weekend; run 8 all arms LOSS.
VERDICT: CLEAR

## 7. Decision (MANAGER)
2026-12-16 06:55 UTC: REJECT (no code, nothing to approve). Cross-check: (a) no new quantified pocket; (b) nla CI [-12.3,+25.2] spans 0, ex top-3 +1.33; x_ arms <100 units, 1-2 runs, wins are abstention; (c) Skeptic CLEAR, recomputation agrees (118 vs 114 units, noise); (d) paper-only, no risk limits touched. No promotion; champion (skip_live) unchanged. I replayed run 8 on main (2b47435): champion -4.13, nla -0.53, x_no_sports -1.46, x_band -4.17, x_crypto -0.68 - matches author.

## 8. Post-deployment review
n/a.
