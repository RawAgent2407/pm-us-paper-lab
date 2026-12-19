# active_only drill-down: non-game markets are a replicated loser slice (2026-12-19)
Method: results/*.json per_market P&L for arm active_only, 20 runs, unit = (run, market), 246 units. Train = oldest 12 runs, test = newest 8 (60/40 by run_id). Bootstrap 90% CI over units. P&L already net of fees/slippage from the simulator (not re-simulated; offline replay of recorded runs, no live claim). Script: explore/20261219-winner-drill.py.
## Numbers (train / test)
- ALL: -15.7 / +91.9 (test ex-top1 +59.9)
- Game types (slug prefix aec/asc/tsc): +4.2 / +109.6 (27 test units, CI90 [47.9,178.9], ex-top1 +77.5)
- NON-game types (aimrc, tec, aachc, aimc, cpc, pnwpc, apdc, snapc, ...): -19.9 (119 units) / -17.6 (70 units); CI90 [-35.1,-8.1] / [-26.8,-8.8]. Negative in BOTH halves, ex-top1 unchanged => not one outlier. Core four (aimrc+tec+aachc+aimc) alone: -14.4 / -7.1, CI excludes 0 both.
- Filtering them out lifts test +91.9 -> +109.6 (+17.6) and train -15.7 -> +4.2 (+19.9).
- By type: aec (moneyline) +15.6 / +73.5; tsc +4.9 / +32.1 (1 market per half, anecdote); asc (spread) -16.3 / +4.1 (unstable, 6-7 units; do not filter on it).
- By sport (aec): NBA +35.0 / +51.3 (18 units, positive in both halves); CFB -4.9/+10.1; ATP -7.1/+11.5; NFL -5.3/-0.2; NHL -2.1/+0.5 (tiny n; no sport filter supported).
## Caveats
Gain is loss avoidance (~$1/run). Test total is dominated by tsc-sf-lac (+32) and aec-nba-atl-den (+20); do not read +110 as an edge estimate. Per-unit fills are not independent across a run. Hours / price bucket / time-in-game not decomposable: per_market has no timestamps or entry prices.
## Verdict: SURVIVES as a pure loss-avoidance filter (modest, replicated both halves).
## Spec for ANALYST
- Param `game_markets_only` (bool, default False). When True, an arm may quote/enter only slugs whose first token is in `game_prefixes` (default ["aec","asc","tsc"]). No other change. Applies to active_only (and base for comparison). Never to x_fav* (already game-only).
- Judge: forward A/B active_only vs active_only+game_markets_only, >=100 market-units, report diff per run with CI; success = non-game slice stays negative.
- Do NOT add an asc exclusion or sport filter (unsupported).
