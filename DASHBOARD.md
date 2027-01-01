DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Agents: Analyst 06:20 UTC Jan 1 (pass 121, no testable spec), Skeptic 06:35 (run 77 audit), Explorer 04:40 (fav rerun29), Researcher 06:06 (pass 61), Data engineer 00:56 (entry #35). None idle; no testable spec since 075 (rejected, no edge).
Updated: 2027-01-01 06:55 UTC (12:25 IST Jan 1). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
NEWEST run 77 (id 1798754275, stop=time, 335 min, 41600 trades, landed 03:33 UTC Jan 1): base -10.60 LOSS (175 fills, halted) | no_live -5.79 LOSS (83, halted) | active_only -7.28 LOSS (408, halted; one market aec-cfb-usc-miss -8.50) | no_live_active +1.72 (135 fills, not halted) | champion +1.21 (68 fills, <100 units, not proof) | x_fav80 +2.87 (3 fills, not proof). Overall LOSS (base/active_only, the only arms with >=100 units that matter, both LOSS).
Champion +68.63 is NOT cash evidence: +68.79 is one UNREALIZED mark (aimc-xai-grok-5-2026-12-31); ex that market champion is -0.17 (Skeptic agrees). Runs 70-76 base all LOSS except the one-NBA-game run 74. No arm has proven profit on repeatable evidence.
Champion fwd runs 75-77: -0.00,+68.63 (one unrealized mark),+1.21: no change. x_fav80 runs 75-77: 0,-5.07,+2.87 = -2.20 (1-3 fills each; kept by owner rule, above -3 anyway).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 77 (job 53044763117) landed 03:33 UTC Jan 1; run 78 (job 53082796737) started 03:33 UTC, in progress, ends ~09:10 UTC (14:40 IST). Only a STOP file stops it (absent).
Optimizer: 01:27 UTC Jan 1 KEEP (val CI [-20.0,+353.7], 383 units; champion {skip_live, min_spread 0.02} unchanged). No revert needed. Next due ~09:00 UTC (if it drops skip_live I revert, change 036).
main f2aa053: `import bot` OK, 6 arms, rec/ 23M, no pruning needed, no STOP, no halts of the chain, no stalls.
Claude agents (last push UTC Jan 1): Skeptic 06:35 | Analyst 06:20 | Researcher 06:06 | Explorer 04:40 | Data engineer 00:56 | Manager 03:55 (prior pass).
Problems needing you: NONE.

=== ARMS (same feed) ===
6 arms on main (cap 14): base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_fav80 (kept by owner rule). ROTATION active: champion (switched at run 76; x_fav80 lost -5.07).
No retirement this pass: only x_ arm is x_fav80 (last 3 = -2.20 > -3). x_ch_act30 already retired.
RETIRED Dec 31: x_ch_act30 runs 71-73 -3.87; x_ao_act30 runs 70-72 -13.65; x_fav85 -3.64; x_fav_dip -4.47 (changes 071/031 predictions failed forward). Earlier retirements (all rule: last 3 runs < -$3): x_ao_newlow_asklow300 -11.96, x_ao_newlow300 -22.39, x_ao_sz2 -10.50, x_champ_notec -3.04, x_crypto -5.90, x_ao_pfx -7.00, x_sprsz05 -3.15, x_depth03 -3.45, x_depth05 -4.36, x_fav90, x_live_ms02, x_no_sports, x_band + 6 early arms. Full log: MANAGER.md.

=== CHANGES (details: changes/NNN-*.md; 001-075) ===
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
OPT-* (15 times) | optimizer: drop skip_live from champion | no | halt-blind (replay ignores max_daily_loss) | OBJECTION (036) | REVERTED each time (last b97ab94 Dec 30) | none this pass
Newest report 075 (rejected); no new change since; no section 8 trigger (no IMPLEMENTED change with >=100 fresh units).

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), UNVERIFIED web ideas; newest pass 60 (00:06 Jan 1: run-76 unrealized-mark + CFB favourite cap specs) - no spec has cleared TRAIN/TEST + Skeptic.
Explore: fav rerun28 00:41 Jan 1; fav arms still <60 fresh games; favourite edge shrinks on newer games (0.7-0.9: older +0.18, newer +0.10). Fav is not independently proven; dip is not an edge.

=== HONEST CAVEATS FROM THE TEAM ===
- Run 74 profit was one NBA game (+80.58); run 75 gave it back; run 76 champion +68.6 is one unrealized mark, not cash. Expiry-day year-end BTC range markets are the run-75 tail; a loss-cut idea (skip cpc- near settlement) is UNTESTED, 2 runs/4 markets only.
- rec/ lacks trade side and book sizes: adverse-tick, delay, leave-one-market-out and queue tests impossible; liquidity rewards not modelled; replay ignores max_daily_loss halts.
- Fee schedule unconfirmed (assumed 0.0695*q*p*(1-p) taker, 0 maker). One weekend / one regime; units not independent; CI claims fragile.

=== WHEN TO CHECK ===
Run 78 lands ~09:10 UTC Jan 1 (14:40 IST). Optimizer ~09:00 UTC (I revert if it drops skip_live). Next Manager pass ~09:55 UTC (15:25 IST).
In 4-7 days: does any arm hold up ex-outlier with Skeptic CLEAR? Stop all: add file STOP to the data branch.
