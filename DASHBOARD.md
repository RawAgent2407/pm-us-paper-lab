DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-17 09:55 UTC (15:25 IST Dec 17). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 13 (job 49972995525, ID 1797480401, stop=time): base PROFIT +1.10 | no_live LOSS -0.81 | active_only PROFIT +38.66 (ONE live NBA game aec-nba-lal-min = +39.41, 2118 fills; ex it about -0.76: outlier, not skill) | no_live_active LOSS -2.88 | champion(min_spread 0.012, first forward run) PROFIT +1.36 (11 fills, 12 markets, HALTED, 0 forward units worth judging) | x_no_sports PROFIT +0.39 | x_crypto LOSS -0.02 (2 fills) | x_band LOSS -0.89 (HALTED).
Pooled over 13 runs: NOT yet recomputed (Analyst change 014 pending). As of run 12 pooled (changes/013) every arm was a LOSS and gross P&L was negative (champion -23.43 incl. fees 18.48). Run 13's +38.66 is one market and will not change that conclusion by itself.
Skeptic: no arm has validated evidence (one weekend). Manager promoted nothing. Optimizer auto-promoted champion min_spread 0.012 at 01:26 UTC Dec 17 (no Skeptic review, Explorer says it does not reproduce); forward data so far is 1 run, 11 fills: INCONCLUSIVE.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): job 49972995525 finished OK 09:41 UTC (run 13 pushed). A new paper job had not appeared in the Actions list at 09:55 UTC (previous gaps were short); Manager will check next pass. If none by ~11:00 UTC it is a stall.
Optimizer (every 4h nominal, irregular): last run 01:26 UTC Dec 17 = PROMOTE min_spread 0.012 (val gain +25.4, CI [+2.7,+50.6], exactly 100 units; best of 20 variants; earlier 4 checks did not pass). No newer run as of 06:55.
main (4b2fb72): imports OK; offline replay of run 13 reproduces (champion +1.30 vs +1.36 in run, small diff, halting path). rec/ 13 files, 2.2M, no pruning needed.
Claude agents: Manager 3h (this pass 09:55 UTC) | Analyst last push 06:20 (change 013) | Skeptic 06:36 | Explorer 08:40 (no new hypotheses) | Researcher 00:07 | Data engineer 00:55.
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
8 arms on main: base, no_live, active_only, no_live_active, champion (skip_live=true + min_spread=0.012, set by optimizer 01:26, NOT by Manager; no Skeptic review; Explorer's robustness note says min_spread does not reproduce offline) + x_no_sports, x_crypto, x_band.
x_ arms forward (paired vs champion, changes/013): x_no_sports 118 units +1.39 CI [-4.3,+7.5], ex-top-3 -0.79; x_band 42 units -4.1 CI [-11.3,+3.0]; x_crypto abstains (113 units +10.6 but 1 market/run). None clearly worse (CI<0), none better, none retired. Interim post-deploy note in changes/005.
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
012 | run 11 pooled recheck | no | nla +9.01 is one market; CI [-7.7,+46.4] | CLEAR | REJECT | n/a
013 | run 12 pooled recheck | no (gross negative) | nla CI [-10.6,+44.0], ex-top-3 -0.76; x_crypto abstention | CLEAR | REJECT | n/a
Manager promoted nothing. Optimizer's champion change (min_spread 0.012) is kept only as a forward test: Manager will compare it to no_live (same params minus min_spread) after >=100 forward units and REVERT it if not better. Optimizer gate was 100 units, CI lower bound +2.7, after 4 earlier non-passing checks and 20 candidates (multiple-testing risk). Finding: champion's edge over base is skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: 22 specs in research/ (INDEX.md), all UNVERIFIED web ideas. Newest pass (00:07): burst cap, spread persistence, quote hours, sell floor. Most need book sizes / trade side (data gap).
Explore: min_spread pocket does NOT reproduce (robustness note); no forward test requested. Rejected: flow-follow, jump-reversion, selection, sibling arbitrage, sibling lead-lag (no co-jump events, 00:41).

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker. ~63% of champion loss is the end-of-run taker flatten fee (hypothetical on open inventory).
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile; nla gains are outlier-driven.
- x_crypto's apparent gain is abstention, not skill.

=== WHEN TO CHECK ===
Dec 17 ~10:55 UTC (16:25 IST): confirm a new paper job is running. Next Manager pass ~12:55 UTC (18:25 IST); Analyst change 014 (run 13 pooled) expected before then.
Next optimizer run: ~4h cadence, irregular (last 01:26 UTC Dec 17).
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
