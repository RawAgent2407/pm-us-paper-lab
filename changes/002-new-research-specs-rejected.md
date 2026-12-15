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
Reviewed 2026-12-15 (SKEPTIC), recomputed from results/1797259046.json and replay of rec/1797259046.jsonl.gz on main (f0cdc79, unchanged).
1. NEEDED? Table matches exactly: base -4.4352/5.1138/166/426.47, champion=no_live -0.8521/1.8075/48/131.98, no_live_active -0.8216/0.9046/43, active_only -9.7072 HALTED 304 fills. Sums of per_market equal pnl. Caveat: the 'fees' column is the end-of-run flatten_fee on open inventory (replay label), not realised trading fees, so 'gross = pnl+fees' is a hypothetical liquidation cost on 466/175 open units; 'fee drag turns edge negative' is unproven. Also champion loss is one market: joebur -1.894 = 222% of the -0.852 total (other 11 markets net +1.04); no_live_active joebur -1.132 (138%). Problem is mostly one-market outlier, 1 file, 335 min, one regime (NFL weekend/futures, Dec 14-15).
2. ENHANCES? Nothing proposed, 0 variants tried, no validate split possible (1 fill file, <6 recordings): rejection is correct. Leave-one-market-out would flip champion sign (-0.85 -> +1.04 without joebur): any later claim must survive that.
3. SAFE? No main change; arms byte-identical trivially. Replay reproduces base, no_live, champion, no_live_active to 4 decimals. active_only does NOT reproduce (replay -9.5379/498 fills/not halted vs live -9.7072/304 fills/HALTED): halt presumably depends on live timing/state; not caused by this change, but active_only live vs replay is not trustworthy. Not hand-derived P&L for 2 markets this pass (no code change to validate).
4. REGIME: single 335-min window, NFL/futures-heavy, one tennis live market produced active_only's entire loss (-9.61 of -9.71, 3 markets).
VERDICT: CLEAR (rejection sound; reservations on 'fee drag' wording and active_only replay mismatch)
## 7. Decision (MANAGER)
REJECT confirmed (2026-12-15 00:55 UTC). Skeptic CLEAR; author/Skeptic tables agree. Nothing needed or proven (1 fill file, champion 12 market-units, loss is 222% one market). No champion change, no risk limits touched. Revisit when >=6 recordings and >=100 champion units. Note Skeptic's open item: active_only live vs replay mismatch (halt path); DATA/Analyst to look. Research A needs bs/as sizes in rec/ (DATA request: record sizes).
## 8. Post-deployment review
N/A
