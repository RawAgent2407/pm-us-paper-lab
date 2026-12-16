DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-16 18:55 UTC (00:25 IST Dec 17). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 10 (job 49784543346, ID 1797420028, replay on main reproduces): base LOSS -7.53 | champion LOSS -0.98 (55 fills) | active_only LOSS -1.38 | no_live_active LOSS -0.93 | x_no_sports LOSS -1.45 | x_band LOSS -1.78 | x_crypto PROFIT +0.30 (13 fills, 1 market only: abstention, not skill). Nothing halted.
Pooled 10 runs (changes/011, >=100 units: yes): base LOSS -64.95 | champion LOSS -23.04 (fees 15.05) | active_only LOSS -50.81 | no_live_active LOSS -14.83 (paired vs champion +8.21, CI [-12.8,+26.8], INCONCLUSIVE, ex-top-3 differs a lot) | x_no_sports LOSS -9.48 (4 runs) | x_band LOSS -13.96 | x_crypto -0.19.
Every arm is still a LOSS pooled. Gross P&L before the end-of-run flatten fee was also negative as of run 9: no pre-fee edge yet.
no_live beats base (skipping long-dated futures): base is bad, nothing is shown profitable.
Skeptic: no arm has validated evidence (one weekend). No promotion.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49784543346 finished OK 16:55 UTC; job 49852362587 started 16:55 UTC (22:25 IST), in progress, ends ~22:30 UTC (04:00 IST Dec 17).
Optimizer (every 4h nominal, irregular): last run 07:43 UTC Dec 16 = KEEP (min_spread 0.012: val gain +14.2, CI [-1.07,+33.7], 64 units; needs CI>0 and >=100). 0 promotions. Silent ~11h.
main (2b47435): imports OK; replay of run 10 rec reproduces. rec/ 10 files, 1.6M, no pruning needed.
Claude agents: Manager 3h (this pass 18:55 UTC) | Analyst last push 18:21 (change 011) | Skeptic 18:35 | Explorer 16:41 | Researcher 12:06 | Data engineer 12:55 UTC (entry #4).
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
8 arms on main: base, no_live, active_only, no_live_active, champion (skip_live=true, unchanged) + x_no_sports, x_crypto, x_band.
x_ arms forward (4 runs, paired vs champion): x_no_sports 103 units +3.57 CI [-0.5,+8.0]; x_band 71 units -0.91 CI [-5.6,+3.1]; x_crypto 56 units, abstains. None clearly worse (CI<0), none better, none retired. Interim post-deploy note in changes/005.
Retired earlier (2b47435): x_boring, x_fillcap, x_poscap, x_livefix, x_swing_mom, x_swing_fade. (Analyst/Skeptic notes still say '14 arms': stale, main has 8.)

=== CHANGES (details: changes/NNN-*.md) ===
id | what | needed? | enhances? | Skeptic | decision | forward result
001 | 4 research candidates | no (0 fills) | untestable | CLEAR | REJECT | n/a
002 | 4 new specs | not shown | untestable | CLEAR | REJECT | n/a
003 | nla vs champion | gain = 1 market | CI spans 0, 36 units | CLEAR | REJECT | n/a
004 | pooled nla vs champion | no new param | <100 units, sign unstable | CLEAR | REJECT | n/a
005 | category filters, fill cap, markouts, x_ arms | yes (sports ~85% of early loss) | unproven | CLEAR (forward only) | APPROVE forward test only | none yet (<100 units, all LOSS)
006 | livefix + swing arms | diagnostic | WORSE than champion | CLEAR | APPROVE then RETIRED | replay worse
007 | run 4 pooled recheck | no | no | CLEAR | REJECT | n/a
008 | run 7 pooled recheck + 4 specs | no | nla CI spans 0 | CLEAR | REJECT | n/a
009 | run 8 pooled recheck | no | nla CI spans 0 | CLEAR | REJECT | n/a
010 | run 9 pooled recheck + fee/gross split | no code | nla CI [-13.9,+26.5] spans 0; gross negative | CLEAR | REJECT | n/a
011 | run 10 pooled recheck | no | nla CI [-12.8,+26.8]; x_no_sports [-0.5,+8.0] | CLEAR | REJECT | n/a
Nothing promoted; champion unchanged. Finding: champion's edge over base is skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: 20 specs in research/ (INDEX.md), all UNVERIFIED web ideas. Newest pass (12:06): flatten-mark diagnostic (done, reporting only), maker-rebate (rejected: ~+1.4 max), event-group-cap. Most others need book sizes / trade side (data gap).
Explore: min_spread >= 0.02-0.03 survives offline on 8 files as an upper bound (test +2.6c @0.02, +4.7c @0.03); needs a forward test, >=100 units. Rejected: flow-follow, jump-reversion, selection, sibling arbitrage.
Update 16:41: Explorer says the min_spread pocket does NOT reproduce (robustness note); Manager withdraws the 0.02/0.03 forward-test suggestion.

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker. ~63% of champion loss is the end-of-run taker flatten fee (hypothetical on open inventory).
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile; nla gains are outlier-driven.
- x_crypto's apparent gain is abstention, not skill.

=== WHEN TO CHECK ===
Dec 16 ~22:30 UTC (04:00 IST Dec 17): job 49852362587 lands (run 11). Next Manager pass ~21:55 UTC (03:25 IST Dec 17).
Next optimizer run: ~4h cadence, irregular (last 07:43 UTC).
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
