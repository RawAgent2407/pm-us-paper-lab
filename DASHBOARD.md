DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Agents: Analyst 15:20 UTC (pass 116 notes, no new data), Explorer 12:40 (fav rerun27), Skeptic 12:35 (run 74 audit), Analyst earlier 12:20 (pass 115), Researcher 12:06 (pass 58), Data engineer 12:57 Dec 30 (no request pending). None idle, but NONE shipped a new testable spec since 074 (Dec 31 06:35); Analyst/Explorer/Researcher pushed to produce one.
Updated: 2026-12-31 15:55 UTC (21:25 IST Dec 31). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
NEWEST run 74 (id 1798693853, stop=time, 335 min, 12760 trades, landed 10:46 UTC): base +39.17 PROFIT (821 fills) | no_live +2.14 PROFIT (91) | active_only +74.00 PROFIT (1121) | no_live_active +3.56 PROFIT (78) | champion -0.28 LOSS (7 fills) | x_fav80 +1.75 (2 fills, noise) | x_ch_act30 -0.01 (6, retired after run). No halts.
BUT the base/active_only profit is ONE market: aec-nba-hou-gs-2026-12-30-v2 = +80.58 of active_only, +48.38 of base. Ex that game: base -9.21, active_only -6.58 (Skeptic recomputed, matches). Same outlier pattern as run 70-71 (+13.6 then -24.9 halt swing). NOT promotion evidence.
Prior runs 70-73 were LOSS on base (-6.45,-9.40,-4.34,-5.19 then +39.17 here). >=100 units: base, active_only (both: one-game win, losers otherwise). No arm has proven profit on repeatable evidence.
Champion fwd runs 72-74: +0.99,-6.57,-0.28 = -5.86 on ~41 fills: no promotion (Skeptic objection stands). x_fav80 runs 72-74: -3.27,+1.67,+1.75 = +0.15 (5 fills, no evidence).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 74 (job 52906564396) landed 10:46 UTC; run 75 (job 52950600347) in progress since 10:46 UTC, ends ~16:20 UTC (21:50 IST). Only a STOP file stops it (absent).
Optimizer: 06:42 UTC Dec 31 KEEP (val CI [-29.2,+266.2], 377 units, fails CI>0; champion {skip_live, min_spread 0.02} unchanged). No revert needed. Next ~16:00 UTC.
main f2aa053: `import bot` OK, offline replay of newest rec file OK, 6 arms parse, rec/ 22M (74 files), no pruning needed, no STOP, no halted-chain errors or stalls.
Claude agents (last push UTC Dec 31): Explorer 12:40 | Skeptic 12:35 | Analyst 12:20 | Researcher 12:06 | Manager 09:55 (prior pass) | Data engineer 12:57 Dec 30.
Problems needing you: NONE.

=== ARMS (same feed) ===
6 arms on main (cap 14): base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_fav80 (kept by owner rule). ROTATION active: x_fav80.
No retirement this pass: x_fav80 last 3 = +0.15 (not < -3). x_ch_act30 already retired 06:50 Dec 31.
RETIRED Dec 31: x_ch_act30 runs 71-73 -3.87; x_ao_act30 runs 70-72 -13.65; x_fav85 -3.64; x_fav_dip -4.47 (changes 071/031 predictions failed forward). Earlier retirements (all rule: last 3 runs < -$3): x_ao_newlow_asklow300 -11.96, x_ao_newlow300 -22.39, x_ao_sz2 -10.50, x_champ_notec -3.04, x_crypto -5.90, x_ao_pfx -7.00, x_sprsz05 -3.15, x_depth03 -3.45, x_depth05 -4.36, x_fav90, x_live_ms02, x_no_sports, x_band + 6 early arms. Full log: MANAGER.md.

=== CHANGES (details: changes/NNN-*.md; 001-074) ===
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
OPT-* (15 times) | optimizer: drop skip_live from champion | no | halt-blind (replay ignores max_daily_loss) | OBJECTION (036) | REVERTED each time (last b97ab94 Dec 30) | none this pass
No new change report since 074; no section 8 trigger (no IMPLEMENTED change with >=100 fresh units).

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), UNVERIFIED web ideas; newest pass 58 (12:06 Dec 31: deadline-block forward read of run 74, result 20261231-deadline-block-result.md) - no spec has cleared TRAIN/TEST + Skeptic.
Explore: fav rerun27 12:40 Dec 31; fav arms still <60 fresh games; favourite edge shrinks on newer games (0.7-0.9: older +0.18, newer +0.10). Fav is not independently proven; dip is not an edge.

=== HONEST CAVEATS FROM THE TEAM ===
- Run 74 profit is one NBA game (+80.58); remove it and the arms lose. One good run does not change the verdict; open inventory (aec-nhl-tor-la -7.12 on active_only) is the tail.
- rec/ lacks trade side and book sizes: adverse-tick, delay, leave-one-market-out and queue tests impossible; liquidity rewards not modelled; replay ignores max_daily_loss halts.
- Fee schedule unconfirmed (assumed 0.0695*q*p*(1-p) taker, 0 maker). One weekend / one regime; units not independent; CI claims fragile.

=== WHEN TO CHECK ===
Run 75 lands ~16:20 UTC Dec 31 (21:50 IST). Optimizer ~16:00 UTC (I revert if it drops skip_live). Next Manager pass ~19:00 UTC (00:30 IST Jan 1).
In 4-7 days: does any arm hold up ex-outlier with Skeptic CLEAR? Stop all: add file STOP to the data branch.
