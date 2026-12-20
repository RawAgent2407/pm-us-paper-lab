# Realized round-trip loss lock (no re-buy in a market after it just cost us)
Idea: active_only's worst markets (cfb-kenest-tulsa -11.6, aec-atp-leoros -9.6, nba-tor-cha -5.3) lose via repeated buy-sell cycles in one market while the price trends against us. mkt_stop (mark-to-market, sell-only latch) and ladder (price-based) were REJECTED. This variant is different: it keys on REALIZED cash loss of completed round trips (fill-to-fill), not on marks, and only blocks NEW buys (never forces an exit, so no extra taker fees and winners that dip temporarily are unaffected unless they have actually realized a loss).
Sources: none new; motivated by autocorrelated informed flow in live sports (adverse selection clusters in time; Bartlett & O'Hara NBER f243677 already cited in INDEX). Unverified for Polymarket US.
Risks: realized-loss events are few (<60 per arm), so the filter may fire on noise; may lock out a market right before it mean-reverts.
SPEC (Analyst):
- params rt_loss_lock_usd default 0 (off); rt_lock_min default 60.
- state per market: when position returns to flat (sell fills bring pos to 0) compute cycle_pnl = cash_since_last_flat; if cycle_pnl <= -rt_loss_lock_usd, set locked_until = now + rt_lock_min*60. While locked: allowed=False for buys (exits still allowed).
- grid rt_loss_lock_usd {0.10, 0.25, 0.50} x rt_lock_min {30, 120, 100000 (rest of run)} on active_only and base.
- first a diagnostic: for each completed cycle, P&L of the NEXT cycle in the same market vs previous-cycle sign (autocorrelation table). If next-cycle mean after a loss is >= 0, stop and report REJECT.
- accept if TEST paired CI90 excludes 0 and worst run improves; judge ex-top-3 markets.
Needs from rec/: fills are produced by replay (present: b rows + trades). Expected: +$2-10 on losers' tail if autocorrelation exists; else null.
