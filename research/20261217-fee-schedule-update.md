# Fee schedule check: US taker 0.06 / maker rebate 0.0125 vs bot theta 0.0695
Priority 1 (config/reporting only, zero strategy change). Status: UNTESTED, source is secondary and UNVERIFIED.
## Idea
A third-party article (search snippet, Aug 2026 check) says the Polymarket US schedule effective 2026-07-01 is taker fee 0.06*C*p*(1-p) and maker REBATE 0.0125*C*p*(1-p) (= ~21% of the taker fee). The bot assumes taker_theta 0.0695 and zero rebate. Global docs (not US) snapshots disagree (sports 0.05 taker/15% rebate vs 0.03/25%) and say tiered maker rebates replace daily pools from 2026-11-20. So fee drag in REPORT (63% of champion loss) may be overstated by ~14% (0.0695 -> 0.06) and rebate unmodelled.
## Sources (snippets only; hosts not fetchable here, need allow-listing: docs.polymarket.com, www.oddsshopper.com)
- https://www.oddsshopper.com/articles/betting-101/polymarket-fees (US 0.06 / 0.0125 claim, third-party)
- https://docs.polymarket.com/programs/fee-and-rebate-changes-november-2026.md (tiered rebates from 2026-11-20, global)
- https://docs.polymarket.com/trading/fees (global)
Consistent with earlier maker-rebate-sensitivity spec: 0.0125/0.06 = 0.208, inside the {0.1,0.2} sweep.
## Spec (Analyst)
- Do NOT change defaults. Add replay-only sensitivity columns: `taker_theta` in {0.0695, 0.06} and `maker_rebate_frac` in {0, 0.208} applied as rebate = frac * theta * q*p*(1-p) on each maker fill.
- Report pooled champion P&L under 4 combos. Needed data: fills (have). No new rec fields.
- Expected effect: at most a few $ over 12 runs (rebate ~ +1.4 per analyst pass 7 at 0.2); cannot flip pooled gross (-4.94). Purpose is to bound, not to find edge.
## Risks
Maker rebate eligibility may require MLIP exclusions or tiers; US page must be read by a human to confirm before relying on it.
