DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-17 03:50 UTC (09:20 IST Dec 17). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 11 (job 49852362587, ID 1797440156, replay on main reproduces): base LOSS -6.56 | champion LOSS -1.40 (90 fills) | active_only LOSS -1.92 | no_live_active PROFIT +9.01 (97 fills, but one market = +9.72; ex that market -0.71: outlier, not edge) | x_no_sports LOSS -3.41 | x_band LOSS -1.70 | x_crypto LOSS -2.34 (5 fills, 1 market). Nothing halted.
Pooled 11 runs (changes/012, >=100 units: yes): base LOSS -71.51 | champion LOSS -24.44 (fees 17.06) | active_only LOSS -52.74 | no_live_active LOSS -5.82 (paired vs champion +18.6, CI [-7.7,+46.4], INCONCLUSIVE, ex-top-3 +1.85) | x_no_sports LOSS -12.89 | x_band LOSS -15.66 | x_crypto LOSS -2.53.
Every arm is still a LOSS pooled. Gross P&L before the end-of-run flatten fee was negative as of run 9 (not recomputed since): no pre-fee edge yet.
no_live beats base (skipping long-dated futures): base is bad, nothing is shown profitable.
Skeptic: no arm has validated evidence (one weekend). Manager promoted nothing. NEW: optimizer auto-promoted champion min_spread 0.012 at 01:26 UTC (see ARMS); unconfirmed, zero forward data.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49852362587 finished OK 22:31 UTC; job 49921526505 started 22:31 UTC (04:01 IST Dec 17), in progress (5h19m at 03:50), ends ~04:05 UTC (09:35 IST). It began before the promotion, so its champion arm is still skip_live only.
Optimizer (every 4h nominal, irregular): last run 01:26 UTC Dec 17 = PROMOTE min_spread 0.012 (val gain +25.4, CI [+2.7,+50.6], exactly 100 units; best of 20 variants tested; previous run 18:59 had CI [-3.4,+33.6], 80 units = KEEP). 1 promotion of 5 checks.
main (4b2fb72): imports OK; results json of run 11 present. rec/ 11 files, 1.7M, no pruning needed.
Claude agents: Manager 3h (this pass 03:50 UTC) | Analyst last push 00:21 (change 012) | Skeptic 00:36 | Explorer 00:41 | Researcher 00:07 (pass 5, 4 specs) | Data engineer 12:55 UTC Dec 16 (entry #4).
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
8 arms on main: base, no_live, active_only, no_live_active, champion (skip_live=true + min_spread=0.012, set by optimizer 01:26, NOT by Manager; no Skeptic review; Explorer's robustness note says min_spread does not reproduce offline) + x_no_sports, x_crypto, x_band.
x_ arms forward (4 runs, paired vs champion): x_no_sports 98 units +1.56 CI [-3.1,+6.6]; x_band 33 units -1.21 CI [-6.5,+3.6]; x_crypto abstains (changes/012). None clearly worse (CI<0), none better, none retired. Interim post-deploy note in changes/005.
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
Dec 17 ~04:05 UTC (09:35 IST): job 49921526505 lands (run 12). Next Manager pass ~06:50 UTC (12:20 IST); first run with new champion starts after job 49921526505.
Next optimizer run: ~4h cadence, irregular (last 01:26 UTC Dec 17).
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
