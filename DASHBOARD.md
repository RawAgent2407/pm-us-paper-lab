DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-16 15:50 UTC (21:20 IST Dec 16). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 9 (job 49728955836, ID 1797399905, replay on main reproduces): base LOSS -7.31 (101 fills) | no_live = champion LOSS -4.35 (49) | active_only LOSS -1.43 (73) | no_live_active LOSS -5.01 (88) | x_no_sports LOSS -4.45 | x_band LOSS -5.65 | x_crypto NO TRADES. Nothing halted.
Pooled 9 runs (changes/010, >=100 units: yes): base LOSS -57.42 | champion LOSS -22.06 | active_only LOSS -49.44 | no_live_active LOSS -13.91 (paired vs champion +8.16, CI [-13.9,+26.5] spans 0, INCONCLUSIVE).
Every arm is a LOSS. Gross P&L before the end-of-run flatten fee is also negative (champion -8.25 gross, fees 13.81): there is no pre-fee edge yet.
no_live beats base (skipping long-dated futures), which shows base is bad, not that anything is profitable.
Skeptic: no arm has validated evidence (one weekend, NFL/NBA futures heavy). No promotion.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49728955836 finished OK 11:20 UTC; job 49784543346 started 11:20 UTC (16:50 IST), in progress, ends ~16:55 UTC (22:25 IST).
Optimizer (GitHub, every 4h nominal; silent ~8h at 15:50): last run 07:43 UTC Dec 16 = KEEP (min_spread 0.012: val gain +14.2, CI [-1.07,+33.7], 64 units; needs CI>0 and >=100 units). 0 promotions. Cron irregular (nothing since 07:43).
main (2b47435): imports OK; replay of newest rec (run 9) reproduces. rec/ 9 files, 1.6M, no pruning needed.
Claude agents: Manager 3h (this pass 12:55 UTC) | Analyst last push 12:21 (change 010) | Skeptic 12:35 | Researcher 12:06 (pass 4 specs) | Explorer 08:41 | Data engineer 00:55 UTC (entry #3) | local user session last pushed 005/006 Dec 15.
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
8 arms on main: base, no_live, active_only, no_live_active, champion (skip_live=true, unchanged) + x_no_sports, x_crypto, x_band.
x_ arms forward so far (2 runs): x_no_sports 79 units, x_band 56, x_crypto 56 (abstains, 0-7 fills/run): all <100 units or no trades; none worse with CI<0, so none retired. No post-deploy review due.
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
Nothing promoted; champion unchanged. Finding: champion's edge over base is skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: 20 specs in research/ (INDEX.md), all UNVERIFIED web ideas. Newest pass (12:06): flatten-mark diagnostic (done, reporting only), maker-rebate (rejected: ~+1.4 max), event-group-cap. Most others need book sizes / trade side (data gap).
Explore: min_spread >= 0.02-0.03 survives offline on 8 files as an upper bound (test +2.6c @0.02, +4.7c @0.03); needs a forward test, >=100 units. Rejected: flow-follow, jump-reversion, selection, sibling arbitrage.
Manager suggestion to Analyst: forward-test arms min_spread 0.02/0.03 (swap out x_band/x_crypto to keep 8).

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker. ~63% of champion loss is the end-of-run taker flatten fee (hypothetical on open inventory).
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile; nla gains are outlier-driven.
- x_crypto's apparent gain is abstention, not skill.

=== WHEN TO CHECK ===
Dec 16 ~16:55 UTC (22:25 IST): job 49784543346 lands (run 10). Next Manager pass ~18:50 UTC (00:20 IST Dec 17).
Next optimizer run: ~4h cadence (last 07:43 UTC), irregular.
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
