# Cap the number of simultaneously held markets (breadth, not event-group, cap)
Pass 16. Status: NEW, testable on existing rec/. Loss-tail control for active_only / base; distinct from event-group-cap (siblings) and mkt_stop (rejected, no exits).
## Idea
Worst-market lists are single games, but run-level HALTS (base 9/28, active_only 8/28 halted runs in REPORT) come from many simultaneous correlated losers (same sport/time block, e.g. NBA/ATP slates). Cap concurrent held markets so a bad slate cannot stack up; no forced exits, only no NEW market entry while the cap is hit.
## Sources
- Own data: REPORT.md halted-runs column; changes/028 shows loss cycles are NOT predictive of next cycle (so no per-market memory), which leaves breadth as the remaining lever.
- Inventory/risk-aware MM: Feil & Nendel arXiv 2607.17991 https://arxiv.org/pdf/2607.17991 and Avellaneda-Stoikov inventory risk (snippet-level knowledge). Unverified for PM US.
## Why it might work
Halts end the day's trading (opportunity loss) and exposure limit 25 already exists but binds by dollars, not by count; many $1-3 positions across 10+ markets are correlated through the slate. Entry order matters: earliest wins a slot, so rank by activity to avoid slot starvation.
## Risks
Starving winners: gains come from 2-3 live games per run; if they enter after the cap is full they are skipped. Variant B (slot by activity rank) mitigates. Likely mild; judge by worst run and halted-run count, not total.
## Spec
- Param (default off): max_open_mkts=0. Rule: BUY allowed in slug if held>0 in slug OR count(slugs with held>0) < max_open_mkts. Try {3,5,8}. Variant B: allow a new slug beyond cap if its recent trade count (window_min 30) exceeds the lowest-activity held slug; do not sell the old one (just permit 1 extra).
- Diagnostic first: per run, the count of open markets over time vs run P&L and halt flag; if halted runs never exceed 4 open markets at halt, drop the idea.
- Judge: 50/50 by file; paired vs stock on TEST; halted-run count, worst run, std of run P&L. Expected: lower std and fewer halts, total P&L ~flat or slightly lower; accept only if worst run improves AND total not worse by more than paired CI.
