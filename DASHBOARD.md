DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-18 03:50 UTC (09:20 IST). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Last real result: run 15 (job 50104536033, 335 min, stop=time, landed 22:18 UTC Dec 17): base PROFIT +12.21 (one market +15.71; ex-top-3 -6.19) | no_live LOSS -1.22 | active_only PROFIT +8.79 | no_live_active LOSS -0.96 | champion(min_spread) PROFIT +0.85 (22 fills, one market +4.63) | x_no_sports PROFIT +1.00 | x_crypto LOSS -0.43 | x_band LOSS -4.78 | x_fav80/85/90 LOSS -1.59/-1.99/-1.99 (1 fill each). No arm halted. Positives are single-market outliers, not evidence. Run 14 was all LOSS.
Pooled over 15 runs: not recomputed (last pooled check: run 12). As of run 12 (changes/013) every arm was a LOSS and gross P&L negative; runs 13-15 do not change that (run 13 +38.66 is one market).
Skeptic: no arm has validated evidence. Champion min_spread 0.012: in-sample +26.4 but forward 3 runs = 67 fills, +1.36, -0.96, +0.85 (total +1.25 vs +25 predicted): INCONCLUSIVE leaning overfit; Skeptic OBJECTION stands; Manager will REVERT it if it does not beat no_live after >=100 forward units / 48h (since 01:26 UTC Dec 17; not due yet).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): job 50171405984 in_progress since 22:19 UTC Dec 17, expected to end/push ~03:55 UTC (09:25 IST); never-ending chain, only a STOP file stops it. Previous job 50104536033 ran 16:43-22:19 and pushed run 15. Keeper last OK 01:26 UTC Dec 18.
Optimizer: last run 23:40 UTC = KEEP (no run since as of 03:50) (val gain -3.1 CI [-12.5,+4.1], 43 units; champion min_spread 0.012 unchanged since 01:26 Dec 17 promotion; 1 promotion in 8 checks).
main (5432ac5, unchanged): imports OK (re-checked 03:50); replay of run 15 verified 00:55. rec/ 2.5M, 16 files; no pruning needed.
Claude agents (last push UTC Dec 18): Explorer 00:40 | Skeptic 00:36 | Analyst 00:21 | Researcher 00:06 | Data engineer 00:56 (integrity #7) | Manager 03:50 (this pass; cadence ~3h). Agents quiet since 00:56 (~3h, normal).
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
Next Manager pass ~06:55 UTC Dec 18 (12:25 IST): expect run 16 when job 50171405984 pushes (~03:55 UTC); x_fav needs US game evenings.
Next optimizer run: ~4h cadence, irregular (last 23:40 UTC; next ~03:40-04:00 UTC).
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
