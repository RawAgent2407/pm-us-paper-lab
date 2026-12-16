DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-16 00:55 UTC (06:25 IST Dec 16). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 7 (job 49616466181, 335 min, ID 1797359662, replay on main reproduces champion -3.60): base LOSS -8.28 (187 fills) | no_live = champion LOSS -3.60 (60) | active_only LOSS -7.45 (49, HALTED) | no_live_active LOSS -9.99 (7 fills, HALTED).
Every arm is a LOSS in run 7 (only replay-only x_crypto +0.19 on 6 fills = noise). Pooled 7 runs (REPORT.md, 300 units, >=100 units: yes): base LOSS -38.59 | no_live/champion LOSS -13.59 (CI [-20.1,-7.6]) | active_only LOSS -30.40 (CI spans 0) | no_live_active -8.37 INCONCLUSIVE (CI spans 0).
no_live is BETTER than base (paired CI>0) = base is bad, not proof of profit. nla's earlier gain was outliers (ex top-3 units -2.26).
Skeptic: no arm has validated evidence (one weekend, mostly NFL/NBA futures). No promotion.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49616466181 finished OK 00:09 UTC; job 49680718559 started 00:09 UTC (05:39 IST), ends ~05:45 UTC (11:15 IST).
Optimizer (GitHub, every 4h): last run 12:47 UTC Dec 15 = WAIT (4 recordings then; 7 now, need 6, next run decides). Cron fires irregularly (none for 12h).
main (2b47435): imports OK; replay of newest rec reproduces run 7. rec/ 1.1M (7 files), no pruning needed.
Claude agents: Manager 3h (this pass 00:55 UTC) | Analyst last push 00:21 | Skeptic 00:36 | Researcher 00:06 (16 specs) | Explorer 00:42 (explore/ has notes) | Data engineer 12:55 Dec 15 | local user session last pushed 005/006 Dec 15.
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
Pruned from 14 to 8 on main (commit 2b47435): base, no_live, active_only, no_live_active, champion (skip_live=true, unchanged) + x_no_sports, x_crypto, x_band.
Retired: x_boring, x_fillcap, x_poscap (identical to champion or worse), x_livefix, x_swing_mom, x_swing_fade (pooled replay worse than champion, tiny samples). Takes effect from job 49680718559 (check job logs).
Live results still show the 5 original arms; x_ arms exist only in replay so far. Run 7 replay: x_band -2.37, x_no_sports -2.12, champion -3.60 (one run, not evidence).

=== CHANGES (details: changes/NNN-*.md) ===
id | what | needed? | enhances? | Skeptic | decision | forward result
001 | 4 research candidates | no (0 fills) | untestable | CLEAR | REJECT | n/a
002 | 4 new specs | not shown | untestable | CLEAR | REJECT | n/a
003 | nla vs champion | gain = 1 market | CI spans 0, 36 units | CLEAR | REJECT | n/a
004 | pooled nla vs champion | no new param | CI>0 but <100 units, sign unstable | CLEAR | REJECT | n/a
005 | category filters, fill cap, markouts, x_ arms | yes (sports ~85% of loss) | unproven; run 6 x_band no gain, x_no_sports worse | CLEAR (forward only) | APPROVE forward test only | none yet (<100 units)
006 | livefix + swing arms | diagnostic | WORSE than champion | CLEAR | APPROVE then RETIRED arms | replay worse
007 | run 4 pooled recheck | no | no | CLEAR | REJECT | n/a
008 | run 7 pooled recheck + 4 specs (no code) | no | nla CI [-16.6,+21.3] spans 0 | CLEAR | REJECT | n/a
Nothing promoted; champion unchanged. Finding (005/006): champion's edge over base comes from skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: 16 specs (research/INDEX.md), all UNVERIFIED web ideas. Top: quote-latency-realism (robustness), event-group-cap, markout-diagnostic, short-longshot. Most need book sizes / trade side (data gap).
Explore: explore/INDEX.md has notes. min-spread >= 0.02-0.03 survives offline as an upper bound (spread<0.015 quoting has -0.9c markout); flow-follow, selection, sibling arbitrage rejected. Needs forward test, >=100 units.

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker.
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile.
- active_only live (halted) and replay differ; 'fees' in tables = flatten fee on open inventory (hypothetical).

=== WHEN TO CHECK ===
Dec 16 ~05:45 UTC (11:15 IST): job 49680718559 lands. Next Manager pass ~03:55 UTC (09:25 IST) and ~06:55 UTC (12:25 IST).
Next optimizer decision: any run now (7 recordings); none since 12:47 UTC Dec 15.
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
