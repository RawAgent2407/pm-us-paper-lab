# Hot-hand sizing: bigger size only in markets where we just realized a win (mirror of rt_loss_lock)
Idea: if informed/directional flow is autocorrelated in time within a market, a market where the last completed cycle made money is likelier to keep paying; one that lost is likelier toxic. Instead of blocking (rt_loss_lock, untested), tilt SIZE: boost after a win, shrink after a loss, so losers get less capital without being locked out.
Sources: none new; relies on within-market autocorrelation of cycle P&L (unverified; Bartlett & O'Hara NBER adverse-selection work cited in INDEX motivates clustering). No evidence for Polymarket US.
Risks: cycles per market are few; pure noise is likely; boosting after wins can concentrate risk. Run the shared diagnostic from 20261220-roundtrip-loss-lock first (next-cycle P&L vs previous-cycle sign); if the correlation is <= 0, REJECT both.
SPEC (Analyst):
- params cyc_size_win default 1.0 (off), cyc_size_loss default 1.0. At each flat->flat cycle end in a market, set size_mult = cyc_size_win if cycle_pnl > 0, cyc_size_loss if < 0 (persist for the run). order_usd_eff = order_usd * size_mult; keep max_pos_usd and max_exposure_usd absolute caps.
- grid (win,loss) in {(1,0.5),(1.5,1),(1.5,0.5)} on active_only and base.
- Data: replay fills only. Judge TEST paired CI90 per $100 volume (volume changes), worst run, ex-top-3.
Expected: null to +$5; if diagnostic correlation is positive, loss-side shrink (1,0.5) is the cheap test.
