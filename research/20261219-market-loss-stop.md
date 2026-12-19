# Per-market loss stop for active_only (cut the tail, keep the passive winners)
Priority 1 (ease: easy, arms-only after ~10 lines in Engine). Status: UNTESTED.
## Idea
active_only is +76 pooled but its worst markets are -9..-11.6 each (cfb-kenest-tulsa, aimrc-google, atp-leoros) while its winners (gs-tor +17, lal-min +7.7) are live games. Run 18: one market was 74% of the loss. A hard per-market, per-run loss budget stops buying a market that keeps adverse-filling us; the market becomes sell-only. Limits tail, costs some upside on markets that would have mean-reverted.
## Sources (mechanism only, unverified for Polymarket US)
- Kalshi adverse selection, informed flow concentrated in some markets; makers should withdraw there: https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ (snippet), NBER https://conference.nber.org/conf_papers/f243677.pdf
- Practitioner note (unverified blog-grade): Kalshi sports makers pull odds per event when inventory skews hard.
## Spec (Analyst)
- `mkt_stop_usd` default 0.0 (off). Try {1.5, 3.0, 5.0} on active_only and base.
- Per snap, per arm, per slug: mtm = Paper.mcash[slug] + pos[slug]*last_bid[slug] (no flatten fee needed for the trigger). If mtm <= -mkt_stop_usd: add slug to a stopped set; in strategy() treat as `allowed=False` (existing sell-only branch: never buy, try to exit). Latch for the rest of the run (no re-entry).
- Report per arm: total P&L, worst market, number of stopped markets, P&L of stopped markets AFTER the stop would have fired (regret) from the unstopped arm.
- Needs from rec: b rows + trades only (have).
## Expected effect
Worst-market loss bounded near -mkt_stop-ish (plus slippage while exiting). Mean effect likely small positive (loss tail) or small negative (cuts mean-reverters). Judge paired per unit vs the same arm without stop, on the held-out half by run; require worst-market and pooled both not worse. Honest null is plausible.
## Risks
Marks use last_bid, noisy on thin books: false triggers. Do not tune k on all 22 runs; fix k on the earlier half, report the later half. Concentration: active_only totals are dominated by 2-3 markets, so judge ex-top-3 too.
