# Halt-path diagnostic (reporting only): how much of active_only's P&L is decided by when the halt fires?
Priority 4. Status: UNTESTED. Does NOT propose changing max_daily_loss_usd (risk limit, off limits); this is a replay-only measurement.
## Observation
active_only is HALTED in several runs (e.g. run 24: +11.38 with 373 fills, HALTED; run 1797259046: -9.71, 304 fills, halted). The halt freezes the arm at -5 equity (max_daily_loss 5), so the reported P&L depends on whether a drawdown path touched -5 before recovery.
## Spec (Analyst)
- Replay active_only and base with the halt disabled in the replay ONLY (flag `no_halt` default off, never in arms.json), report per run: time of halt, equity at halt, final P&L with and without halt, max drawdown, count of runs where no-halt ends higher vs lower.
- Report whether wins cluster before or after the halt time; if active_only wins come mostly from late games after an early halt would have fired, say so for the Manager (decision is the human/Manager's; no limit change here).
## Expected effect
No P&L change; clarifies whether reported active_only results understate or overstate the strategy. Needed before trusting TEST sums that include halted runs.
