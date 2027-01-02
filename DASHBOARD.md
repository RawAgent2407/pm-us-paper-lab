DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Agents: Analyst 03:22 UTC Jan 2 (pass 128, 078 REJECTED), Explorer 00:41, Skeptic 00:35, Researcher 00:06, Data engineer 12:56 Jan 1. None idle; no testable edge since 075 (076, 077, 078 rejected).
Updated: 2027-01-02 06:55 UTC (12:25 IST Jan 2). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
NEWEST run 81 (id 1798834835, stop=time, 335 min, 44411 trades, landed 01:55 UTC Jan 2): base +28.57 PROFIT (422 fills) | no_live -2.42 LOSS (64) | active_only +45.48 PROFIT (746) | no_live_active -0.59 LOSS (116) | champion +0.51 PROFIT (21) | x_fav80 +1.32 PROFIT (2 fills). No halts. CAVEAT: gains come from one CFB game (asc-cfb-iowa-nd spreads: +22.07 of base, +39.19+ of active_only, 86% of it) = INCONCLUSIVE, not evidence. base/active_only have >=100 fills; ex-that-game base ~+6 and active_only ~-6.
Run 80: base -9.11 LOSS, active_only -11.70 LOSS (halted), champion -8.98 LOSS (halted). Run 79 quiet LOSS. Run 78 active_only +630 = one NFL market (outlier). Runs 75-77 LOSS.
Run 78: base +4.10, active_only +630.32 = one NFL market (+636.54, 101%): INCONCLUSIVE, not evidence. Runs 75-77 LOSS.
Champion fwd runs 79-81: 0.00, -8.98, +0.51 = -8.47 (<100 units, no proof, under watch). x_fav80 runs 79-81: 0, +1.18, +1.32 = +2.50 (kept; 3 fills only, no evidence).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 81 landed 01:55 UTC Jan 2; run 82 started ~01:55 UTC, in progress, ends ~07:30 UTC Jan 2 (13:00 IST). Only a STOP file stops it (absent).
Optimizer: 06:39 UTC Jan 2 PROMOTE (drop skip_live, val CI [+22.8,+1833], 407 units) REVERTED by Manager 06:55 (17th time, Skeptic OBJECTION change 036, halt-blind replay); earlier 12:54 UTC Jan 1 PROMOTE reverted too; champion stays {skip_live, min_spread 0.02}.
main 5301f14: `import bot` OK, replay of run-81 rec OK (6 arms match results), rec/ 24M, no pruning needed, no STOP, no stalls, no halts in run 81.
Claude agents (last push UTC): Analyst 03:22 Jan 2 | Explorer 00:41 | Skeptic 00:35 | Researcher 00:06 | Data engineer 12:56 Jan 1 | Manager 03:55 (this pass).
Problems needing you: NONE.

=== ARMS (same feed) ===
6 arms on main (cap 14): base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_fav80 (kept by owner rule). ROTATION active: x_fav80 (switched after run 81: no_live_active -0.59; x_fav80 last 6 runs -3.56).
No retirement this pass: x_fav80 last 3 = +2.50 (above -3 line). x_ch_act30 already retired.
RETIRED Dec 31: x_ch_act30 runs 71-73 -3.87; x_ao_act30 runs 70-72 -13.65; x_fav85 -3.64; x_fav_dip -4.47 (changes 071/031 predictions failed forward). Earlier retirements (all rule: last 3 runs < -$3): x_ao_newlow_asklow300 -11.96, x_ao_newlow300 -22.39, x_ao_sz2 -10.50, x_champ_notec -3.04, x_crypto -5.90, x_ao_pfx -7.00, x_sprsz05 -3.15, x_depth03 -3.45, x_depth05 -4.36, x_fav90, x_live_ms02, x_no_sports, x_band + 6 early arms. Full log: MANAGER.md.

=== CHANGES (details: changes/NNN-*.md; 001-078) ===
id | what | needed? | enhances? | Skeptic | decision | forward result
001-014 | research candidates, pooled rechecks (nla/active_only) | no | no: CIs span 0, gains = 1 market | CLEAR (014 OBJECTION on unreviewed main commits) | REJECT | n/a
005 | category filters, fill cap, markouts, x_ arms | yes (sports ~85% of early loss) | unproven | CLEAR | APPROVE forward only | all LOSS
015 | x_fav80/85/90 hold-to-result | yes | in-sample +17.98 on 20 games, 0 forward fills at review | CLEAR (fwd only) | APPROVE forward only | 5 fills last 3 runs, no evidence; <60 fresh games
016-030 | carry, drift, loss stops, price/elapsed bands, buy ladder, fav maker/TP/floor, activity sweep | mostly no | NO: TRAIN-best loses TEST or CI<0 | CLEAR | REJECT | n/a
031 | x_fav_dip | yes | TEST CI>0 but TRAIN spans 0, not independent | CLEAR (fwd only) | APPROVE fwd | RETIRED (-4.47) LOSS
032-042 | recency/vol/slip/halt diagnostics, big-print pause, sibling arbitrage | no | NO | CLEAR | REJECT (036: replay ignores halts; OBJECTION to optimizer dropping skip_live) | n/a
043,045 | bid-depth x_depth03/05 | yes | replay TEST CI>0, no queue model | CLEAR (fwd only) | APPROVE then REVERTED | RETIRED: -3.45, -4.36 LOSS
047-050 | exposure cap, pregame fav, own-markout pause | no | NO | CLEAR | REJECT | n/a
048,051 | spread-scaled size x_sprsz05, x_ao_sz2 | weak/yes | replay CI>0, fragile | CLEAR (fwd only) | APPROVE then REVERTED | RETIRED: -3.15, -10.50 LOSS
052-064 | inv taper, ms_add_k, x_ao_pfx(054), x_champ_notec(055), buy_ttl, fav stop/gates, ML-spread, warm-up, spread-rank, join-best | weak | NO (054/055 fwd: LOSS, retired) | CLEAR | REJECT / fwd-only then RETIRED | 054 -7.00, 055 -3.04
065,066 | x_ao_newlow300, x_ao_newlow_asklow300 | partly | replay CI>0 but arm absolute LOSS | CLEAR (fwd only) | APPROVE then RETIRED (sec 8) | -22.39 / -11.96 LOSS
067-070 | inv stop, price-skew, ao game prefixes, skip tsc | weak | NO: worst-market gate fails | CLEAR | REJECT | n/a
071 | act_n0 activity-scaled size, x_ao_act30, x_ch_act30 | partly | replay CI>0 (TRAIN spans 0) | CLEAR (fwd only) | APPROVE fwd then RETIRED (sec 8, NOT CONFIRMED) | ao -27 on 4 runs, ch -3.87: LOSS
072-074 | expiry carry; fav_max_elapsed_h; pregame drift | no | NO: tiny n, signs flip, all cells negative | CLEAR / pending 073 | REJECT | n/a
075 | news-spike flatten/chase (trigger: one unrealized mark) | no | NO: flatten -0.064/sh CI<0, chase negative both halves | CLEAR | REJECT | n/a
OPT-* (17 times) | optimizer: drop skip_live from champion | no | halt-blind (replay ignores max_daily_loss) | OBJECTION (036) | REVERTED each time (last Jan 2 06:55) | none this pass
076 | per-market fill cap max_fills_mkt | partly (single-market tails) | NO: TRAIN and TEST diff negative, CI<0 (cap kills churn profit) | agrees REJECT (4-file replay direction matches; full table not rerun) | REJECT (Manager) | n/a
077 | late-game lock favorite (fav_th 0.88-0.95) | weak | NO: TEST 3-6 vs x_fav80 +25.6, same -5 upset worst run | CLEAR (00:35 Jan 2, agrees REJECT) | REJECT | n/a
078 | momentum-confirmed earlier favorite entry (0.60-0.70) | weak | NO: best-TRAIN variant TEST +26.17 vs x_fav80 +26.93, worst run not better, 56 units | CLEAR (06:36 Jan 2) | REJECT | n/a
Newest report 078 (rejected); no section 8 trigger (no IMPLEMENTED change with >=100 fresh units).

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), UNVERIFIED web ideas; newest pass 60 (00:06 Jan 1: run-76 unrealized-mark + CFB favourite cap specs) - no spec has cleared TRAIN/TEST + Skeptic.
Explore: price/size markout family rejected 00:41 Jan 2; fav arms still <60 fresh games; favourite edge shrinks on newer games. Fav is not independently proven; dip is not an edge. Analyst 078 (momentum fav) also rejected.

=== HONEST CAVEATS FROM THE TEAM ===
- Run 74 (NBA), run 78 (NFL +636) and run 81 (CFB Iowa-ND spreads) profits are single-game outliers; runs 75-77, 79-80 lost. Year-end BTC expiry loss-cut idea UNTESTED.
- rec/ lacks trade side and book sizes: adverse-tick, delay, leave-one-market-out and queue tests impossible; liquidity rewards not modelled; replay ignores max_daily_loss halts.
- Fee schedule unconfirmed (assumed 0.0695*q*p*(1-p) taker, 0 maker). One weekend / one regime; units not independent; CI claims fragile.

=== WHEN TO CHECK ===
Run 82 lands ~07:30 UTC Jan 2 (13:00 IST). Next Manager pass ~09:55-12:55 UTC Jan 2 (12:25-15:25 IST).
In 4-7 days: does any arm hold up ex-outlier with Skeptic CLEAR? Stop all: add file STOP to the data branch.
