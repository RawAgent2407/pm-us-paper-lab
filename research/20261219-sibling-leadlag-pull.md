# Cross-market lead-lag: pull stale sibling quotes after the main game market moves
Priority 2. Status: UNTESTED; hypothesis, no direct prediction-market lead-lag study found. Distinct from sibling-overround-gate (sum of bids) and complete-set-group-sum (sum check).
## Idea
A game has several order books resolving on correlated outcomes: moneyline (aec-nfl-sf-lac-2026-12-17), spread (asc-...-neg-10pt5), total (tsc-...-total-50pt5), props (astatc-...). Moneyline is the deepest; spreads/totals are thinner and trade on isolated books. When the moneyline mid jumps (score, injury), thin siblings are stale and informed takers pick off our resting bids. active_only profit came from 2 live-game spread/total markets, so these are exactly the books where this risk concentrates (REPORT/NOTES pass 15).
## Sources (snippets only)
- NBA moneyline/spread/total as separate isolated books, moneyline far deeper: https://arxiv.org/html/2605.00864v1
- Market maker prices the main line, others follow; derivatives mispriced get picked off (trade press, unverified): https://www.cardplayer.com/?p=1038595
- Sportsbook line-movement predictability: https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.2022.00456
## Step 1 diagnostic (reporting only, do first)
Group markets by game key = (sport, team codes, date) parsed from slug. For each game with >=1 moneyline and >=1 sibling, over recorded rows compute |delta mid| of moneyline in 30s windows; for windows where moneyline moved >= 0.03, report sibling mid change over the next 30/120/300s (mean signed, aligned with moneyline direction scaled by beta from a regression). Also report markout of OUR buy fills in siblings split by "moneyline moved >=0.03 in prior 60s" vs not. Need: rec b rows (have, ms timestamps), fills (have).
## Step 2 spec (only if siblings lag by >=10s or fill markout differs by >=1c)
- `sib_move_th` default 0 (off); try {0.02, 0.04}. `sib_pull_s` default 0; try {30, 120}.
- Rule: if any other market of the same game key changed mid by >= sib_move_th within the last 60s, do not place new buys in this market for sib_pull_s seconds (exits allowed).
- Expected effect: fewer toxic fills in live spread/total books; reduces fill count; judge by per-fill markout and paired per-game P&L, not total. Needs >=100 game units for any claim (currently far fewer).
## Risks
Moneyline may lag the siblings instead (then rule is inert/harmful). Game-key parsing errors. Fewer fills in the only profitable regime.
