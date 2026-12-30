# Pre-registered forward-judging protocol for queued arms (no new alpha)
Date: 2026-12-30 (pass 53). Status: protocol only; needs NO code, only arithmetic on summary.json.

## Idea
Every pending arm (x_ao_act60, asklow300 arms, inv_px_k champion arm, only_aec) was chosen on the same 60-68 rec files, so replay numbers are in-sample. The only honest judge is paired forward P&L on runs AFTER the arm's spec date. Fix the rule now so it cannot be bent after seeing data.

## Rule (analyst/manager can apply from summary.json)
For arm A vs its parent P (x_ao_act60 vs active_only; x_ao_newlow_asklow300 vs active_only; champion+inv_px_k vs champion):
1. Use only runs with run_id > the run in which A first appears. Per run d_i = pnl_A - pnl_P.
2. Decide only after n >= 8 runs with P having >= 20 fills in at least 5 of them (tiny quiet runs carry no information).
3. PROMOTE-CANDIDATE if sum(d) > 0 AND sign-positive in >= 60% of runs AND sum(d) stays > 0 after dropping the single best run (ex-top-run check; run 68 active_only +13.63 shows one run can dominate).
4. KILL if sum(d) < -10 at any time after n>=5, or sum(d) < 0 after n>=12.
5. Costs already in P&L; do not re-add. Never re-tune parameters on forward runs; a changed parameter restarts the clock.

## Why it matters here
Run 68: active_only +13.63 vs champion -0.81 from 835 fills in 31 markets, while runs 66-67 were -0.53/-4.16. Per-run variance is bigger than any tested effect (+/-3), so single runs cannot rank arms. Mean ao fwd runs 63-68 is dominated by run 68.

## Risk
Slow: ~5 runs/day with quiet runs ignored may take 1-2 weeks. Accepting that is the price of not fooling ourselves.

## Expected effect on P&L
None directly; prevents promoting a replay-only gain (all of passes 42-50) that does not survive forward.
