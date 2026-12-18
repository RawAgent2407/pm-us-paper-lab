DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-18 06:55 UTC (12:25 IST). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 16 (job 50171405984, 335 min, stop=time, landed 03:54 UTC Dec 18): base LOSS -14.97 (halted) | no_live LOSS -3.18 (halted) | active_only PROFIT +6.67 | no_live_active PROFIT +2.75 | champion(min_spread) PROFIT +2.28 (52 fills) | x_no_sports LOSS -9.03 (halted) | x_crypto PROFIT +0.16 (2 fills) | x_band LOSS -3.03 (halted) | x_fav80/85/90 PROFIT +2.49/+1.86/+1.27 (3 fills each, n=3, not evidence). Mixed; no >=100-unit validated result. Run 15 was mixed outliers, run 14 all LOSS.
Pooled over 16 runs: not recomputed (last pooled check: run 12). As of run 12 (changes/013) every arm was a LOSS and gross P&L negative; runs 13-16 have not been pooled (run 13 +38.66 is one market).
Skeptic: no arm has validated evidence. Champion min_spread 0.012: in-sample +26.4 but forward 4 runs = 119 fills, +1.36, -0.96, +0.85, +2.28 (total +3.53 vs +25 predicted; run 16 beat no_live -3.18): INCONCLUSIVE leaning overfit; Skeptic OBJECTION stands; Manager will REVERT it if it does not beat no_live after >=100 forward units / 48h (since 01:26 UTC Dec 17, ~29h; 48h mark ~01:26 UTC Dec 19).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): job 50220663378 in_progress since 03:54 UTC Dec 18, expected to end/push ~09:30 UTC (15:00 IST); never-ending chain, only a STOP file stops it. Previous job 50171405984 (22:19-03:54) pushed run 16. Keeper last OK 01:26 UTC Dec 18.
Optimizer: last run 05:33 UTC = KEEP (val gain -3.1 CI [-12.7,+4.3], 47 units; champion min_spread 0.012 unchanged; 1 promotion in 9 checks).
main (5432ac5, unchanged): imports OK (re-checked 06:55); replay of run 15 verified 00:55 (run 16 not replayed). rec/ 3.0M, 17 files; no pruning needed.
Claude agents (last push UTC Dec 18): Skeptic 06:36 | Analyst 06:21 | Explorer 00:40 | Researcher 00:06 | Data engineer 00:56 | Manager 06:55 (this pass; cadence ~3h).
Problems needing you: NONE urgent. Note: main has 11 arms (cap 8, owner x_fav arms) and rotate.py headlines x_fav80 with 0 forward fills; Skeptic flags both.

=== ARMS (same feed; max 8) ===
11 arms on main (8 listed here + x_fav80/85/90 hold-to-result, owner-authored, 0 fills so far): base, no_live, active_only, no_live_active, champion (skip_live=true + min_spread=0.012, set by optimizer 01:26, NOT by Manager; no Skeptic review; Explorer's robustness note says min_spread does not reproduce offline) + x_no_sports, x_crypto, x_band.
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
014 | run 13 pooled recheck | no (gross negative) | active_only +38.66 is one NBA game (ex-it -0.75); x_crypto abstention | OBJECTION (on unreviewed main commits: x_fav + min_spread), 014 itself sound | REJECT | n/a
015 | x_fav80/85/90 hold-to-result (owner commits, retro review) | yes (all MM arms gross-negative) | in-sample +17.98 on 20 games, 0 forward fills; settle proxy optimistic | CLEAR (forward test only) | APPROVE forward test only, no promotion | none yet (0 fills)
016 | long-dated taker carry (no code) | untestable (no outcomes) | NO: all 15 cells negative train+test | CLEAR | REJECT | n/a
017 | pregame favorite drift (no code) | unproven | NO: <=6 units/cell, sign flips | CLEAR | REJECT | n/a
Manager promoted nothing. Optimizer's champion change (min_spread 0.012) is kept only as a forward test: Manager will compare it to no_live (same params minus min_spread) after >=100 forward units and REVERT it if not better. Optimizer gate was 100 units, CI lower bound +2.7, after 4 earlier non-passing checks and 20 candidates (multiple-testing risk). Finding: champion's edge over base is skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), all UNVERIFIED web ideas. Newest pass 00:06: fav-mode specs (calibration, horizon, bid depth, event cap, group-sum).
Explore: min_spread pocket does NOT reproduce (robustness note); no forward test requested. Rejected: flow-follow, jump-reversion, selection, sibling arbitrage, sibling lead-lag, long-dated carry (cost-dominated, 00:40). ROTATION now x_no_sports (run 15 switch on n=1 x_fav80 loss).

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker. ~63% of champion loss is the end-of-run taker flatten fee (hypothetical on open inventory).
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile; nla gains are outlier-driven.
- x_crypto's apparent gain is abstention, not skill.

=== WHEN TO CHECK ===
Next Manager pass ~09:55 UTC Dec 18 (15:25 IST): expect run 17 when job 50220663378 pushes (~09:30 UTC). Champion 48h forward mark 01:26 UTC Dec 19 (06:56 IST).
Next optimizer run: ~4h cadence, irregular (last 05:33 UTC; next ~09:30-10:00 UTC).
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
