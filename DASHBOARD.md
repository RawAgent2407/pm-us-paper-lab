DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-16 09:55 UTC (15:25 IST Dec 16). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 8 (job 49680718559, ID 1797379784, replay on main reproduces): base LOSS -11.52 (252 fills, HALTED) | no_live = champion LOSS -4.13 (95) | active_only LOSS -17.61 (140, HALTED) | no_live_active LOSS -0.53 (120). x_no_sports -1.46, x_band -4.17, x_crypto -0.68 (7 fills): all LOSS.
Every arm is a LOSS in run 8. Pooled 8 runs (REPORT.md, 359 units, >=100 units: yes): base LOSS -50.11 | no_live/champion LOSS -17.72 | active_only LOSS -48.01 | no_live_active LOSS -8.90 (CI [-29.9,+7.3] spans 0, INCONCLUSIVE).
no_live is BETTER than base (paired CI>0) = base is bad, not proof of profit. nla's earlier gain was outliers (ex top-3 units -2.26).
Skeptic: no arm has validated evidence (one weekend, mostly NFL/NBA futures). No promotion.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49680718559 finished OK 05:44 UTC; job 49728955836 started 05:44 UTC (11:14 IST), still in progress at 09:55 UTC, ends ~11:20 UTC (16:50 IST).
Optimizer (GitHub, every 4h): last run 07:43 UTC Dec 16 = KEEP (best variant min_spread 0.012: val gain +14.2, CI [-1.07,+33.7], 64 units; needs CI>0 and >=100 units). No promotion. Cron irregular (prior run 12:47 Dec 15).
main (2b47435): imports OK; replay of newest rec reproduces run 8. rec/ 1.5M (8 files), no pruning needed.
Claude agents: Manager 3h (this pass 09:55 UTC) | Analyst last push 06:21 | Skeptic 06:35 | Researcher 00:06 (16 specs) | Explorer 08:41 (min-spread replicated on 8 files) | Data engineer 00:55 UTC (entry #3) | local user session last pushed 005/006 Dec 15.
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
Pruned from 14 to 8 on main (commit 2b47435): base, no_live, active_only, no_live_active, champion (skip_live=true, unchanged) + x_no_sports, x_crypto, x_band.
Retired: x_boring, x_fillcap, x_poscap (identical to champion or worse), x_livefix, x_swing_mom, x_swing_fade (pooled replay worse than champion, tiny samples). Takes effect from job 49680718559 (check job logs).
x_ arms are in live results from run 8 (job 49680718559) on: all LOSS (x_no_sports -1.46, x_band -4.17, x_crypto -0.68 on 7 fills). <100 units each, no post-deploy review yet.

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
009 | run 8 pooled recheck (no code) | no | nla CI [-12.3,+25.2] spans 0; x_ arms <100 units, abstention | CLEAR | REJECT | n/a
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
Dec 16 ~11:20 UTC (16:50 IST): job 49728955836 lands. Next Manager pass ~12:55 UTC (18:25 IST).
Next optimizer run: ~4h cadence (last 07:43 UTC).
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
