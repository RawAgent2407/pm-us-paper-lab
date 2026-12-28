# 2026-12-28 WAR ROOM: active_only P&L by market-type prefix (forward paper results, 58 runs)
Data: results/*.json per_market for arm active_only (live paper fills, fees+slippage already in), runs split by time: older 34 runs / newer 24. Independent unit = market (P&L summed over runs). Script: 20261228-ao-prefix-filter.py. Bootstrap 90% CI over markets.
Fav rerun (59 rec files, 99/103 games): test n45 +0.041 [-.06,.14], thirds +.116/-.025/+.075; no slice survives, unchanged.

## Result
| slice | train n / sum / mean | test n / sum / mean [CI90] |
|---|---|---|
| NOT aec/tsc (all other prefixes) | 131 / -72.8 / -0.56 | 98 / -50.4 / -0.51 [-.96,-.03] |
| aec+tsc | 53 / +100.3 / +1.89 | 31 / +120.2 / +3.88 [-.69,9.4] |
| asc | 18 / -13.9 | 12 / -5.6 |
Every non-aec/tsc prefix (tec, aachc, aimrc, aqc, asc, atc, tac, apdc, astatc) is negative in BOTH halves; no prefix with >=6 markets flips sign. The losing side is robust (CI<0 in train and test, n 131/98).
The winning side is NOT robust: aec+tsc test sum drops to -21.9 without top 3 markets (boxing jakpau-ceddou +78, gb-chi +44, hou-phi +20); mean CI incl 0. So: the filter's value is mainly AVOIDING ~-0.5/market losses (~ +50 saved in the test 40%), not a proven edge in aec/tsc.

## Caveat vs analyst's rejection of game_markets_only (change 020)
020 tested aec/asc/tsc via replay and saw sign flips. This is forward live-paper evidence and drops asc (also negative both halves). Different evidence base, not a contradiction; multiple-testing risk is low (single split, 1 pre-registered cut: game vs non-game, from 20261219-winner-drill).

## Spec for ANALYST (default OFF, arms-only)
- param `quote_prefix_allow` (list, default None=off). Arm: active_only + `quote_prefix_allow=["aec","tsc"]` (also variant with "asc" to confirm drop).
- rule: Engine.allowed(slug) false unless slug.split('-')[0] in allow. Never affects exits of already-held inventory.
- judge: net P&L vs active_only on same runs, >=24 runs; expected: fewer fills, loss avoided ~0.5 USD/market/non-game market. Kill if aec/tsc-only underperforms active_only on forward runs.
- Related open item: x_ao_newlow300 held-inventory leak (cle-bal, -16) is orthogonal; this filter does not fix it.
