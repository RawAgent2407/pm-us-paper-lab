# no_avg_down: do not add to a position that is under water (cut stacking losses of active_only/base)
Status: spec (pass 20). Aimed at: worst markets of active_only/base (aimrc-google -13.7, aec-atp -13.1, asc-cfb -11.6 are all multi-fill stacking cases).
## Idea
strategy() buys whenever held*bp < max_pos_usd, regardless of where the position stands. A maker that keeps getting filled while the bid drifts DOWN is by construction being picked off (adverse selection: fills cluster when informed sellers push price down; Glosten-Milgrom / Avellaneda-Stoikov inventory-risk logic: more inventory at a worse price = more risk, not more edge). Rule: once holding, only add if the new bid is not below our average cost by more than a tolerance. Different from the rejected buy-ladder (20261219: spacing by price steps) and market-loss-stop (exit): this only blocks the NEXT buy, never sells.
## Sources
Mechanism: Avellaneda & Stoikov 2008 (inventory-aware quoting), Glosten-Milgrom adverse selection. Generic, no Polymarket US evidence; unverified that it helps here.
## Spec
Param `avg_down_tol` default None/off (use 1.0 = off). Engine needs per-slug cost basis: avg_cost[slug] = cost of open qty / qty (update in Paper._fill on BUY; reduce qty on SELL, reset at 0). In strategy(): if held>0 and bp < avg_cost - avg_down_tol: skip the BUY order (keep the SELL).
Grid: avg_down_tol in {0.0, 0.01, 0.02, 0.04} (0.0 = never add below cost). Arms: base, active_only, no_live_active, champion.
Needs: rec b/t rows only (all present). Replay per file, 50/50 by file, TRAIN pick, judge with the halting replay (changes/036) because ao replays overstate.
Diagnostic first (no code): for each fill after the first in a market, classify by (bid at fill - avg cost) bucket and compute 5-min markout; if later-stack fills below cost have markout not worse than others, REJECT.
Expected effect: fewer fills (-10..-30% on ao), smaller worst-market loss, P&L sign unknown (can also kill recoveries: price mean-reverts after dips in quiet markets). Reject if TEST paired CI < 0 or worst run not improved.
Risks: ao P&L may come from buying dips (mean reversion) - then this hurts. Judge paired per file.
