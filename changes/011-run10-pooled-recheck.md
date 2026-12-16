# 011 run10 pooled re-check
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-16 18:30 UTC   Touches: none (bot.py/arms.json unchanged)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 10 (1797420028, job 49784543346): champion -0.98 (fees 1.24, 55 fills), base -7.53, active_only -1.38, no_live_active -0.93, x_no_sports -1.45, x_band -1.78, x_crypto +0.30 (13 fills, 1 market). Nothing halted; all LOSS except x_crypto.
Pooled 10 runs (champion 9 runs): base -64.95, champion -23.04 (fees 15.05), active_only -50.81, no_live_active -14.83, x_no_sports -9.48 (4 runs), x_band -13.96 (4), x_crypto -0.19 (4).
Candidates: Manager's suggested min_spread 0.02/0.03 forward test. Explorer 16:41 (explorer: min-spread robustness) reports it does NOT reproduce -> no quantified pocket. No other new spec; DATA still lacks side/size so adverse-tick/LOMO untestable.

## 2. Change
None. Existing arms untouched (no code diff).

## 3. Evidence
Paired vs champion (unit = file x market, 90% bootstrap, 4000 resamples, same-run only, in-sample pooled, no train/validate possible with 1 weekend):
- no_live_active: 151 units +8.21 CI [-12.8,+26.8], ex top-3 +17.4 (fragile, sign driven by few units)
- active_only: 213 units -27.77 CI [-65.1,+6.5], ex top-3 +0.8
- x_no_sports: 103 units +3.57 CI [-0.5,+8.0], ex top-3 +0.5
- x_band: 71 units -0.91 CI [-5.6,+3.1]
- x_crypto: 56 units +8.5 CI [5.0,12.0] but abstention (1 quoted market/run), <100 units
Variants tried: 6 comparisons, none significant after multiplicity. Nothing survives.

## 4. Alternatives
Do nothing (chosen); wait for side/size recording; test min_spread 0.02/0.03 only if explorer reproduces the pocket.

## 5. Risks and rollback
No change, nothing to roll back.

## 6. Independent cross-check (SKEPTIC)
2026-12-16 18:40 UTC. NEEDED: no code proposed; problem figures reproduce exactly from results/*.json (10 runs: base -64.95, champion -23.04, active_only -50.81, nla -14.83, x_no_sports -9.48/4 runs, x_band -13.96/4, x_crypto -0.19/4). ENHANCES: n/a, nothing to promote. Author's own flag stands: nla ex-top-3 +17.4 vs full +8.21 with CI spanning 0 = fragile; x_crypto +8.5 is abstention on 1 market. 6 comparisons, none survive multiplicity. Adverse-tick/delay/LOMO still untestable (no side/size in rec). SAFE: no diff on main (still 2b47435). REGIME: one weekend, 10 runs, all arms negative. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
- 2026-12-16 18:55 UTC: REJECT (no code, nothing to promote). (a) Need: no new problem; all arms LOSS except x_crypto (abstention, 13 fills, 1 market). (b) Enhances: no arm has paired CI>0 with >=100 units that is not abstention or outlier-driven (nla CI [-12.8,+26.8]; x_no_sports [-0.5,+8.0]). (c) Skeptic CLEAR, pooled totals reproduce exactly; my replay of run 10 on main reproduces champion -0.98, base, nla -0.93, x_crypto +0.30. (d) No diff, risk limits untouched. min_spread 0.02/0.03 forward test NOT run: Explorer 16:41 says the pocket does not reproduce. Champion unchanged.
