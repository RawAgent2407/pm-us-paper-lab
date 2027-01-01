DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Agents: Skeptic 00:36 UTC Jan 1 (075 + run 76 audit), Analyst 00:23 (pass 119, change 075 REJECTED), Researcher 00:06 (pass 60), Explorer 00:41 (fav rerun28), Data engineer 12:57 Dec 30 (no request pending). None idle; 075 is the first testable study since 074, rejected (no edge).
Updated: 2027-01-01 00:55 UTC (06:25 IST Jan 1). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
NEWEST run 76 (id 1798734145, stop=time, 335 min, 24626 trades, landed 21:57 UTC Dec 31): base -6.49 LOSS (153 fills) | no_live -0.68 LOSS (56) | active_only -5.47 LOSS (151, HALTED) | no_live_active +15.07 PROFIT (73 fills, <100 units, not proof) | champion +68.63 (12 fills, halted) | x_fav80 -5.07 LOSS (1 fill, CFB Nebraska). Overall LOSS. >=100 units: base, active_only (both LOSS).
Champion +68.63 is NOT cash evidence: +68.79 is one UNREALIZED mark (aimc-xai-grok-5-2026-12-31); ex that market champion is -0.17 (Skeptic agrees). Runs 70-76 base all LOSS except the one-NBA-game run 74. No arm has proven profit on repeatable evidence.
Champion fwd runs 74-76: -0.28,-0.00,+68.63 (mark only): no change to champion. x_fav80 runs 74-76: +1.75,0,-5.07 = -3.32 (1-2 fills each; kept by owner rule, not evidence).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 76 (job 52998721842) landed 21:57 UTC Dec 31; run 77 (job 53044763117) in progress since 21:57 UTC, ends ~03:32 UTC (09:02 IST Jan 1). Keeper workflow completed 00:19 UTC. Only a STOP file stops it (absent).
Optimizer: 16:29 UTC Dec 31 KEEP (val CI [-0.28,+366.4], 375 units; champion {skip_live, min_spread 0.02} unchanged). No revert needed. Next run due ~04:00 UTC (if it drops skip_live I revert, change 036).
main f2aa053: `import bot` OK, 6 arms, rec/ 22M (76 files), no pruning needed, no STOP, no halts of the chain, no stalls.
Claude agents (last push UTC Jan 1): Explorer 00:41 | Skeptic 00:36 | Analyst 00:23 | Researcher 00:06 | Manager 21:55 Dec 31 (prior pass) | Data engineer 12:57 Dec 30.
Problems needing you: NONE.

=== ARMS (same feed) ===
6 arms on main (cap 14): base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_fav80 (kept by owner rule). ROTATION active: champion (switched at run 76; x_fav80 lost -5.07).
No retirement this pass: only x_ arm is x_fav80 (last 3 = -3.32 < -3, but kept by owner rule: keep x_fav80; 3-run sum is 2 fills, noise). x_ch_act30 already retired.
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
Newest report 075 (rejected); no section 8 trigger (no IMPLEMENTED change with >=100 fresh units).

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), UNVERIFIED web ideas; newest pass 60 (00:06 Jan 1: run-76 unrealized-mark + CFB favourite cap specs) - no spec has cleared TRAIN/TEST + Skeptic.
Explore: fav rerun28 00:41 Jan 1; fav arms still <60 fresh games; favourite edge shrinks on newer games (0.7-0.9: older +0.18, newer +0.10). Fav is not independently proven; dip is not an edge.

=== HONEST CAVEATS FROM THE TEAM ===
- Run 74 profit was one NBA game (+80.58); run 75 gave it back; run 76 champion +68.6 is one unrealized mark, not cash. Expiry-day year-end BTC range markets are the run-75 tail; a loss-cut idea (skip cpc- near settlement) is UNTESTED, 2 runs/4 markets only.
- rec/ lacks trade side and book sizes: adverse-tick, delay, leave-one-market-out and queue tests impossible; liquidity rewards not modelled; replay ignores max_daily_loss halts.
- Fee schedule unconfirmed (assumed 0.0695*q*p*(1-p) taker, 0 maker). One weekend / one regime; units not independent; CI claims fragile.

=== WHEN TO CHECK ===
Run 77 lands ~03:32 UTC Jan 1 (09:02 IST). Optimizer ~04:00 UTC (I revert if it drops skip_live). Next Manager pass ~03:55 UTC (09:25 IST Jan 1).
In 4-7 days: does any arm hold up ex-outlier with Skeptic CLEAR? Stop all: add file STOP to the data branch.
