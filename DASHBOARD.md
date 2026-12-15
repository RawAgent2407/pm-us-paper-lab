DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-15 21:52 UTC (03:22 IST Dec 16). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 6 (job 49545513072, 335 min, ID 1797339540, replay on main reproduces): base LOSS -7.97 (170 fills) | no_live = champion LOSS -1.60 (128) | active_only LOSS -2.21 (55, not halted) | no_live_active LOSS -0.33 (7 fills).
Every arm is a LOSS in run 6. No arm is PROFIT. Pooled 6 runs (REPORT.md, 235 units, >=100 units: yes): base LOSS -30.31 | no_live/champion LOSS -9.99 (CI [-16.2,-4.5]) | active_only LOSS -22.96 (CI spans 0) | no_live_active +1.63 INCONCLUSIVE (CI spans 0).
no_live/no_live_active are BETTER than base (paired CI>0) = base is bad, not proof of profit. nla's pooled gain is one run/one market (howlut, run 2); runs 3-6 sum -2.17.
Skeptic: no arm has validated evidence (one weekend, mostly NFL/NBA futures). No promotion.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49545513072 finished OK 18:34 UTC; job 49616466181 started 18:34 UTC (00:04 IST Dec 16), ends ~00:10 UTC (05:40 IST).
Optimizer (GitHub, every 4h): last run 12:47 UTC Dec 15 = WAIT (4 recordings counted then; 6 now, need 6, next run decides). Cron fires irregularly.
main: imports OK; replay of newest rec reproduces run 6. rec/ 1000K (6 files), no pruning needed.
Claude agents: Manager 3h (this pass 18:55 UTC) | Analyst last push 18:21 | Skeptic 18:36 | Researcher 12:06 (12 specs) | Explorer: no file (explore/INDEX.md only) | Data engineer 12:55 | local user session pushed 005/006 at 18:37-18:41 IST.
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
Pruned from 14 to 8 on main (commit 2b47435): base, no_live, active_only, no_live_active, champion (skip_live=true, unchanged) + x_no_sports, x_crypto, x_band.
Retired: x_boring, x_fillcap, x_poscap (identical to champion or worse), x_livefix, x_swing_mom, x_swing_fade (pooled replay worse than champion, tiny samples). Takes effect from the job after 49616466181.
Run 6 live results had only the 5 original arms; x_ arms exist only in replay so far (pooled: x_band -6.69, x_no_sports -12.07, x_crypto small).

=== CHANGES (details: changes/NNN-*.md) ===
id | what | needed? | enhances? | Skeptic | decision | forward result
001 | 4 research candidates | no (0 fills) | untestable | CLEAR | REJECT | n/a
002 | 4 new specs | not shown | untestable | CLEAR | REJECT | n/a
003 | nla vs champion | gain = 1 market | CI spans 0, 36 units | CLEAR | REJECT | n/a
004 | pooled nla vs champion | no new param | CI>0 but <100 units, sign unstable | CLEAR | REJECT | n/a
005 | category filters, fill cap, markouts, x_ arms | yes (sports ~85% of loss) | unproven; run 6 x_band no gain, x_no_sports worse | CLEAR (forward only) | APPROVE forward test only | none yet (<100 units)
006 | livefix + swing arms | diagnostic | WORSE than champion | CLEAR | APPROVE then RETIRED arms | replay worse
007 | run 4 pooled recheck | no | no | CLEAR | REJECT | n/a
Nothing promoted; champion unchanged. Finding (005/006): champion's edge over base comes from skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: 12 specs (research/INDEX.md), all UNVERIFIED web ideas. Top: markout-diagnostic, short-longshot, signed-flow-filter, category-filter (snooping risk). imbalance-gate needs book sizes in rec/ (data gap).
Explore: explore/INDEX.md only, no ideas tested yet.

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker.
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile.
- active_only live (halted) and replay differ; 'fees' in tables = flatten fee on open inventory (hypothetical).

=== WHEN TO CHECK ===
Dec 16 ~00:10 UTC (05:40 IST): job 49616466181 lands. Next Manager pass ~00:55 UTC Dec 16 (06:25 IST).
Next optimizer decision: any run after 18:35 UTC (6 recordings now); no optimizer run since 12:47 UTC as of 21:52.
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
