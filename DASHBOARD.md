DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Agents: Analyst 15:22 UTC Jan 2 (pass 132, 080 rejected), Explorer 12:41, Skeptic 12:35 (079 CLEAR), Researcher 12:05, Data engineer 12:56 Jan 1 (idle ~27h, no open request). None blocked; no testable edge since 075 (076-080 all rejected).
Updated: 2027-01-02 15:55 UTC (21:25 IST Jan 2). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
NEWEST run 83 (id 1798875105, stop=time, 2070 trades, landed 13:07 UTC Jan 2): base -15.87 LOSS (221 fills, halted) | no_live -1.52 LOSS (44) | active_only -9.67 LOSS (94, halted) | no_live_active -0.71 LOSS (16) | champion +0.02 (2 fills) | x_fav80 -4.78 LOSS (1 fill, upset). Only base has >=100 fills; it is a LOSS. Quiet feed (2070 trades).
Run 82 LOSS (one ATP match). Run 81 (+28.57 base) was one CFB game = INCONCLUSIVE. Run 80 LOSS, 79 quiet LOSS, 78 one NFL outlier, 75-77 LOSS. Net of the outliers the feed loses.
Champion fwd runs 79-83: 0.00, -8.98, +0.51, +0.14, +0.02 = -8.31 (<100 units, no proof, under watch). x_fav80 runs 81-83: +1.32, -2.22, -4.78 = -5.68 (below -3 line but KEPT by owner rule; 7-8 fills only, no evidence).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 83 landed 13:07 UTC Jan 2; run 84 in progress (next result expected ~18:00-19:00 UTC Jan 2). Only a STOP file stops it (absent).
Optimizer: 15:26 UTC Jan 2 KEEP (val CI [-0.48,+1818], 406 units, CI not >0); 06:39 PROMOTE (drop skip_live) REVERTED by Manager (17th time, Skeptic OBJECTION change 036, halt-blind replay). Champion stays {skip_live, min_spread 0.02}.
main f312593 (rechecked 15:55): `import bot` OK, rec/ 24M, no pruning needed, no STOP. Run 83: base and active_only HALTED (max_daily_loss), others not.
Claude agents (last push UTC): Analyst 15:22 Jan 2 | Explorer 12:41 | Skeptic 12:35 | Researcher 12:05 | Data engineer 12:56 Jan 1 | Manager 12:51 (prior pass).
Problems needing you: NONE.

=== ARMS (same feed) ===
6 arms on main (cap 14): base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_fav80 (kept by owner rule). ROTATION active: no_live (switched after run 83).
No retirement this pass: x_fav80 last 3 = -5.68 (below -3) but owner rule keeps it (not the active arm; logged). x_ch_act30 already retired.
RETIRED Dec 31: x_ch_act30 runs 71-73 -3.87; x_ao_act30 runs 70-72 -13.65; x_fav85 -3.64; x_fav_dip -4.47 (changes 071/031 predictions failed forward). Earlier retirements (all rule: last 3 runs < -$3): x_ao_newlow_asklow300 -11.96, x_ao_newlow300 -22.39, x_ao_sz2 -10.50, x_champ_notec -3.04, x_crypto -5.90, x_ao_pfx -7.00, x_sprsz05 -3.15, x_depth03 -3.45, x_depth05 -4.36, x_fav90, x_live_ms02, x_no_sports, x_band + 6 early arms. Full log: MANAGER.md.

=== CHANGES (details: changes/NNN-*.md; 001-080) ===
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
079 | x_fav80 tennis exclusion | weak (1 match) | NO: 9 markets, sign flips TRAIN/TEST | Skeptic CLEAR (12:35 Jan 2) | REJECT (Manager) | n/a
080 | pregame-anchor filter on x_fav80 | weak (1 upset) | NO: filtered arms TEST +10 vs x_fav80 +18.8, <100 units (~30-35 with anchor) | Skeptic not yet reviewed | REJECT (Manager) | n/a
Newest report 080 (rejected); no section 8 trigger (no IMPLEMENTED change with >=100 fresh units).

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), UNVERIFIED web ideas; newest pass 60 (00:06 Jan 1: run-76 unrealized-mark + CFB favourite cap specs) - no spec has cleared TRAIN/TEST + Skeptic.
Explore: price/size markout family rejected 00:41 Jan 2; conservative-fill fav test 08:41 Jan 2; fav arms still <60 fresh games; favourite edge shrinks on newer games. Fav is not independently proven; dip is not an edge. Analyst 078 (momentum fav) and 079 (tennis exclusion) rejected.

=== HONEST CAVEATS FROM THE TEAM ===
- Run 74 (NBA), run 78 (NFL +636) and run 81 (CFB Iowa-ND spreads) profits are single-game outliers; runs 75-77, 79, 80, 82 lost (82: one ATP match = 75% of active_only loss). Year-end BTC expiry loss-cut idea UNTESTED.
- rec/ lacks trade side and book sizes: adverse-tick, delay, leave-one-market-out and queue tests impossible; liquidity rewards not modelled; replay ignores max_daily_loss halts.
- Fee schedule unconfirmed (assumed 0.0695*q*p*(1-p) taker, 0 maker). One weekend / one regime; units not independent; CI claims fragile.

=== WHEN TO CHECK ===
Run 84 lands ~18:00-19:00 UTC Jan 2 (23:30-00:30 IST). Next Manager pass ~18:55 UTC Jan 2 (00:25 IST Jan 3).
In 4-7 days: does any arm hold up ex-outlier with Skeptic CLEAR? Stop all: add file STOP to the data branch.
