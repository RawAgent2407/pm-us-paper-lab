DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-14 18:55 UTC (00:25 IST Dec 15). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
No profit/loss verdict yet. Data so far: 1 test of 10 minutes (25 trades, 0 fills, 0 units; need >=100 units).
Last real result: run4 (30 min, old version) = LOSS -$2.33.  Expect LOSS or INCONCLUSIVE first; that is normal, not a bug.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49311095554 started 14:37 UTC (20:07 IST); each job ~5.5h and starts the next.
  First job ends ~20:10 UTC (01:40 IST). Newest finished recording so far is only the 10-min test.
Optimizer script (GitHub, every 4h): YES. Result so far: WAIT (needs 6 recordings, has 1).
Claude agents: Manager 3h (this pass 18:50 UTC) | Analyst last push 18:20 | Skeptic last push 18:35 | Explorer last push 16:40 (waiting for data) | Researcher 12h | Data engineer 12h.
Problems needing you: NONE.

=== ARMS (strategy variants on the same feed) ===
base, no_live, active_only, no_live_active, champion(skip_live=true; never promoted). All show NO TRADES (quiet hour, 0 fills).

=== CHANGES (each needs changes/NNN-*.md: needed? enhances? Skeptic CLEAR? Manager decision?) ===
id | what | needed? | enhances? | Skeptic | decision | forward
001 (changes/001-all-research-candidates-rejected.md) | 4 research candidates | no (0 fills) | untestable | CLEAR | REJECT (wait for data) | n/a
Nothing promoted; champion unchanged.

=== RESEARCH (4 specs by the Researcher, queue by expected value; all UNVERIFIED web ideas) ===
1 toxicity-cooldown (back off after price moves)   2 favourite-band (price/spread filters, arms only)
3 inventory-skew (likely inert at $10 max position)   4 lead-time-window (live_lead_hours sweep)

=== HONEST CAVEATS FROM THE TEAM ===
- Recordings have no book depth (sizes), so exchange liquidity-reward programmes cannot be modelled yet.
- The Polymarket US fee schedule is unconfirmed; the bot assumes 0.0695*q*p*(1-p) taker, 0 maker (conservative).
- Every test is underpowered until >=100 units exist (about 1-2 days of data).

=== WHEN TO CHECK ===
Tomorrow morning: confirm a 2nd job started and files appear in results/.   In ~2 days: first real P/L per arm.
In 4-7 days: is any champion CLEAR by the Skeptic and holding up on new data?   Stop all: add file STOP to the data branch.
