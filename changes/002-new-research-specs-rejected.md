# 002 - imbalance gate / exit decay / quote depth / fee-aware spread
Status: REJECTED (underpowered; no main change)
Author: analyst   Date: 2026-12-15 UTC   Touches: nothing (no bot.py/arms.json change)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Only one recording with fills exists (results/1797259046.json, 335 min; 1797254591 had 0 fills). Numbers:
| arm | P&L | fees | gross (P&L+fees) | fills | volume | markets | open pos units |
|---|---|---|---|---|---|---|---|
| base | -4.435 | 5.114 | +0.679 | 166 | 426 | 40 | 466 |
| champion (skip_live) | -0.852 | 1.808 | +0.956 | 48 | 132 | 12 | 175 |
| no_live_active | -0.822 | 0.905 | +0.083 | 43 | 147 | 4 | 115 |
| active_only | -9.707 (HALTED) | 0.204 | -9.50 | 304 | 878 | 3 | 44 |
- Fees exceed the total loss in base and champion (fees 115% / 212% of loss): gross edge is slightly positive, fee drag turns it negative. This is the only quantified loss driver, and it points at fee-aware-spread (D) as the one relevant candidate.
- Base loss is diffuse: worst market tec-nfl-mvp joebur -1.12 (25%); 3 winners (tennis live +1.93, lawec +0.53, nfcchamp +0.22). Live markets dominate the base-vs-champion gap (-3.58), consistent with Manager hint; that is already captured by champion skip_live.
- Large inventory left open at end (base 466 units over 40 markets) = mark-to-market risk, not yet attributed to exit timing.
- Evidence volume: 1 fill-bearing file; champion has 12 market-units (<100). No split into train/validate is possible (optimizer also needs >=6 recordings). Imbalance gate (A) additionally needs bid/ask sizes that rec/ does not contain, so it cannot even be replayed.
## 2. Change
None. No bot.py / arms.json edit; existing arms trivially unchanged.
## 3. Evidence it helps
None obtainable: no train/validate, no bootstrap CI (n=1 file), 0 variants tried. INCONCLUSIVE for B, C, D; A unevaluable (data missing).
## 4. Alternatives
- Do nothing / wait for >=6 recordings and >=100 champion units (chosen).
- Implement D blind as x_ arm: rejected, a forward test cannot beat noise with ~12 markets, and would burn an arm slot.
## 5. Risks and rollback
N/A (no change). Risk of waiting: none, paper only.
## 6. Independent cross-check (SKEPTIC)
(pending)
## 7. Decision (MANAGER)
(pending)
## 8. Post-deployment review
N/A
