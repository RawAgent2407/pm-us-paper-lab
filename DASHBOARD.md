DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Agents: Analyst 09:20 UTC (pass 114 notes only, no new data), Explorer 08:40 (fav rerun26); earlier Analyst 06:20 (pass 113, 074 rejected, nothing shipped), Skeptic ~06:00 (073/074 CLEAR, run 73 audit), Researcher pass 57, Explorer 04:40 (no new data), Data engineer 12:57 Dec 30. None idle; no testable spec shipped.
Updated: 2026-12-31 09:55 UTC (15:25 IST Dec 31). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
NEWEST run 73 (id 1798673721, stop=time, 48188 trades): base -5.19 LOSS (164) | no_live -0.69 LOSS (77) | active_only -6.05 LOSS (179, halted) | no_live_active -9.89 LOSS (41, halted) | champion -6.57 LOSS (11, halted) | x_fav80 +1.67 (2 fills), x_fav85 +1.23, x_fav_dip +0.83 (retired, 1-2 fills, noise) | x_ao_act30 -13.45 LOSS (retired) | x_ch_act30 -3.93 LOSS (7 fills, retired). Overall LOSS; no arm has proven profit. Champion fwd runs 71-73 -1.05,+0.99,-6.57 = -6.63 (objection stands, no promotion).
Older summary (run 72):
Newest run 72 (id 1798653588, stop=time, 32058 trades, 335 min, landed 23:35 UTC Dec 30): base -4.34 LOSS (150) | no_live -1.86 LOSS (84) | active_only -15.21 LOSS (48, halted) | no_live_active +1.09 PROFIT (116) | champion +0.99 PROFIT (23) | x_ao_act30 -13.13 LOSS (46, halted) | x_ch_act30 -0.16 (17) | x_fav80 -3.27, x_fav85 -3.64, x_fav_dip -4.47 LOSS (1-2 fills each, reversals). Overall: LOSS on base/no_live/active_only; two small profits are one run.
No arm has proven profit. active_only runs 68-72 sum is a LOSS (run 72 -15.21 halted). Champion fwd runs 70-72: -0.59,-1.05,+0.99 = -0.65 (standing Skeptic objection, no promotion). Change 071 forward (runs 70-72): x_ao_act30 -0.01,-0.51,-13.13 = -13.65 on ~143 fills (RETIRED); x_ch_act30 0,+0.22,-0.16 = +0.06 on 35 fills (neutral, held). Fav arms: 5 fills total in run 72, all lost. >=100 units: base (loser), active_only (loser), x_ao_act30 (loser).

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 73 (id 1798673721) landed ~05:10 UTC Dec 31; run 74 (job 52906564396) in progress since 05:10 UTC, ends ~10:45 UTC (16:15 IST); only a STOP file stops it (absent).
Optimizer: 06:42 UTC Dec 31 KEEP (val CI [-29.2,+266.2], 377 units, fails CI>0; main f0a0f11 whitespace only, champion unchanged). Prior: 22:14 UTC Dec 30 KEEP (champion {skip_live, min_spread 0.02}; val CI [-26.2,+266.6], 361 units, fails CI>0). No revert needed this pass (last revert 07:00 Dec 30, b97ab94).
main f2aa053 (06:50 retirement of x_ch_act30; imports OK, replay of run 73 rec OK): imports OK, 7 arms parse, rec/ 21M, no pruning needed, no STOP.
Claude agents (last push UTC): Analyst 00:21 Dec 31 | Skeptic 00:36 | Researcher 00:05 (pass 56) | Explorer 00:40 | Manager 00:55 | Data engineer 12:57 Dec 30 (no request pending).
Problems needing you: NONE.

=== ARMS (same feed) ===
6 arms on main after 06:50 (cap 14): base, no_live, active_only, no_live_active, champion + x_fav80 (kept by owner rule; last 3 runs 0,0,-3.27) + x_ch_act30 (change 071, 3 runs, 35 fills, +0.06, section 8 not yet due). ROTATION active: no_live_active (SWITCH from x_fav80 after run 72).
RETIRED 06:50 UTC Dec 31: x_ch_act30 runs 71-73 = +0.22,-0.16,-3.93 = -3.87 < -3 (change 071 NOT CONFIRMED); main f2aa053. ROTATION active repointed x_fav85 (retired) -> x_fav80.
RETIRED 00:55 UTC Dec 31: x_ao_act30 runs 70-72 = -0.01,-0.51,-13.13 = -13.65 (halted run 72, change 071 not confirmed); x_fav85 runs 70-72 = 0,0,-3.64; x_fav_dip runs 70-72 = 0,0,-4.47 (both < -3, 1-2 reversal fills in run 72; change 031 dip prediction failed forward); main 899f3c0.
RETIRED x_ao_newlow_asklow300 15:55 UTC Dec 28: runs 60-62 = -8.99,-2.64,-0.33 = -11.96 < -3 (~560 fills); beat active_only each run but kill rule is absolute loss; change 066 section 8: NOT confirmed, retired; main 2482e2e.
RETIRED x_ao_newlow300 00:55 UTC Dec 28: runs 58-59 = -1.81,-20.58 = -22.39 < -3 on 108 fills (halted run 59); active_only same runs -1.97,-3.92; replay-positive prediction (change 065) failed forward; main 1b96a10.
9 arms on main (cap 14): base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_fav80/85, x_fav_dip, x_ao_newlow_asklow300 (change 066). Runs 60-61: -8.99 (halted), -2.64 = -11.63 on 543 fills (LOSS) but beats active_only both runs (-18.78, -15.61); HELD (retire if runs 60-62 sum < -3 without beating active_only; run 62 decides). x_fav arms positive last 3 runs (hold-to-result, 2-3 fills per run, no evidence).
RETIRED x_ao_sz2 00:55 UTC Dec 27: runs 53-55 = -5.46,-0.01,-5.03 = -10.50 < -3 (halted in runs 53 and 55; replay-positive prediction failed forward; change 051), main dd99cad.
RETIRED x_champ_notec 15:55 UTC Dec 25: runs 47-49 = -1.32,-1.72,0 = -3.04 < -3 (055 fee-trim prediction failed forward), main 81836c3.
RETIRED x_crypto 00:55 UTC Dec 25: runs 44-46 = -2.99,-0.25,-2.66 = -5.90 (abstention arm, 2 fills in run 46). RETIRED x_ao_pfx 00:55 UTC Dec 25: runs 44-46 = -8.12 (halt, = active_only),+0.02,+1.10 = -7.00 < -3.
RETIRED x_sprsz05 12:55 UTC Dec 24: runs 42-44 = +0.46,-0.61,-3.00 = -3.15 < -3 (replay-positive prediction failed forward). 
RETIRED x_depth03 18:55 UTC Dec 23: runs 39-41 = -1.49,0,-1.96 = -3.45 < -3 (75 fills; replay-positive prediction failed forward). RETIRED x_depth05 18:55 UTC Dec 23: runs 39-41 = -2.21,0,-2.15 = -4.36 (21 fills). x_fav80 last 3 = -3.70 but kept by owner rule (hold-to-result, 1 reversal).
RETIRED x_fav90 21:55 UTC Dec 22: runs 35-37 = -3.08,0,0 = -3.08 < -3 (one reversal loss).
RETIRED x_live_ms02 09:55 UTC Dec 22: runs 33-35 = +1.40,-1.82,-9.65 = -10.07. Earlier RETIRED 12:55 UTC (rule: last 3 forward runs sum < -$3): x_no_sports -13.34 (runs 19-21: -6.08,-3.20,-4.05), x_band -7.11 (-1.90,-0.99,-4.22). x_crypto last 3 runs (41-43) -0.49, kept. x_sprsz05 last 3 -1.16, kept.
Retired earlier (2b47435): x_boring, x_fillcap, x_poscap, x_livefix, x_swing_mom, x_swing_fade.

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
018 | market loss stop for active_only | tail losses real | NO: TEST worse for k1.5/3/5 | CLEAR | REJECT | n/a
019 | champion min_spread 0.02 context (no code) | loss avoidance only | absolute ~0; train gain = 2 markets | CLEAR (descriptive) | KEEP provisional; 0.03 x_ arm not added | forward run 21 +0.34
020 | game_markets_only filter for active_only (no code shipped) | ~$1/run | NO: train -5.1, worst test run worse (-14.35 vs -8.88) | CLEAR | REJECT | n/a
021 | buy ladder (no code shipped) | no | NO: active_only train +33.6 -> test -58.6 (overfit), base ~0 | CLEAR | REJECT | n/a
022 | live-only price band on buys (no code shipped) | tail control | NO: active_only TEST +124 -> +25..+40, paired CI < 0 | CLEAR | REJECT | n/a
023 | live elapsed-time buy window | tail control yes | NO (removes outlier gains) | CLEAR | REJECT | n/a
024 | extend extreme price band (no code shipped) | not shown | NO: TRAIN-best loses TEST (-46.8); TEST winners TRAIN-negative | CLEAR | REJECT | n/a
025 | x_fav maker (passive) entry, harness only | taker cost ~10% of upside | NO: maker fills 8 vs 21 TRAIN (adverse selection), TEST edge = one run | CLEAR | REJECT | n/a
026 | max_spread cap on buys (harness only, nothing shipped) | no (cap moves base TRAIN <=+-4) | NO: no variant beats control on TEST | CLEAR | REJECT | n/a
027 | fav take-profit exit (harness only, nothing shipped) | no (tail not shown, ~6 fills/run) | NO: TEST diff vs hold -5.8..-10.3, CI<0; TRAIN also negative | CLEAR | REJECT | n/a
028 | realized round-trip loss lock (harness only) | no (next cycle after loss +0.06 vs +0.07 after win) | NO: all 18 variants lower TRAIN+TEST, active_only TEST diff CI<0 | CLEAR | REJECT | n/a
029 | x_fav pregame floor + max_open (harness only) | weak (<100 units) | NO: every floor lowers TRAIN and TEST, worst run not improved | CLEAR | REJECT | n/a
030 | activity gate sweep (min_recent_trades x window) for active_only (harness only) | no (no leak shown) | NO: TRAIN-best ao_3_10 +7.7 on 19 variants, worst TEST run worse (-9.2 vs -8.9); other winners tuned on TEST | CLEAR | REJECT | n/a
031 | x_fav_dip: buy favourite after a scare (peak>=0.85, price 0.70-0.85), default-off params + forward arm | yes (x_fav85 worst run -7.02 from one reversal) | UNPROVEN: TEST +8.36 CI [+0.9,+18.3] but TRAIN diff CI [-3.0,+1.7], 25 games, 14 variants | CLEAR (forward only; standing objection to promotion) | APPROVE forward test only; promote needs >=60 fresh games | 0 forward games
032 | last-trade recency gate for active_only/base (harness only) | loss-cutting yes | NO: champion/x_fav85 worse, ao TRAIN-best worst run -40.65 vs -28.48, fills 3-4x inflation unexplained | CLEAR (rejection) | REJECT | n/a
033 | realized-vol gate (harness only) | tail control | NO: no variant helps champion/base/active_only | CLEAR (rejection) | REJECT | n/a
034 | fav_max_elapsed_h: skip late fav entries (harness only) | weak (Explorer n12 only) | NO: all H<=2 lower TRAIN (CI<0) and TEST, worst run not improved | CLEAR (rejection) | REJECT | n/a
035 | fav slip breakeven + entry-liquidity gate (harness only) | realism check yes | NO: nothing beats control; x_fav85 TEST +7.3 -> +0.5 at 2c slip, x_fav90 -1.7 at k=1 spread | CLEAR (rejection) | REJECT; fav promotion blocked until >=60 fresh games | n/a
036 | halt-path diagnostic (harness only) | yes (replay ignores max_daily_loss) | n/a: active_only/x_live_ms02 replay inflated 30-60 USD/half; fav arms valid | CLEAR (OBJECTION to optimizer champion w/o skip_live) | REJECT (no code); mm replay claims flagged halt-inflated | n/a
037 | pregame favorite hold (harness only) | no problem to fix (new idea) | NO: n<=10 resolved/variant of 60, best +4.1 on 5 wins ~ fair price, LOMO flips | CLEAR (inconclusive) | REJECT/defer until >=40 resolved pregame favs | n/a
038 | fav loss-equalized sizing (harness only) | worst-run tail yes | NO: TEST lower than control for all k, worst run not improved | CLEAR | REJECT | n/a
039 | no_avg_down (block buys below avg cost, harness only) | no | NO: TRAIN/TEST sign flips, champion CIs span 0, tol .04 TEST-picked best-of-4 | CLEAR | REJECT | n/a
041 | big-print buy pause (harness only) | adverse fills after big prints | NO: champion TEST nohalt -2.2 CI spans 0, 1/16 variants passes, active_only destroyed | CLEAR (rejection) | REJECT | n/a
042 | same-game spread-ladder arbitrage (no code) | no | NO: 23 violations of ~13,000 snapshots, max gap 2c < ~4.4c cost | CLEAR (rejection) | REJECT | n/a
043 | bid-depth: buy 3c below best bid, arm x_depth03 | yes (base pooled -251) | replay TEST d +212.8 CI [+110.9,+363.1] with 1-tick penalty; no queue model, one window | CLEAR (forward only) | APPROVE forward test only | RETIRED 18:55 Dec 23: 75 fills, runs 39-41 -3.45 (LOSS vs replay-positive prediction)
045 | deeper bid depth 0.05, arm x_depth05 | yes (base pooled -255, worst -30.5) | replay thru_pen TEST +63 CI>0, d05 picked after seeing d03, no queue model | CLEAR (forward only) | APPROVE forward test only | RETIRED 18:55 Dec 23: runs 39-41 -4.36 (LOSS)
047 | per-game exposure cap for active_only (no code) | one game = -19.39 of run 38 loss | NO: non-monotonic, TEST P&L still negative in every cell | CLEAR (rejection) | REJECT (Manager 06:58) | n/a
049 | pregame favorite / drift (no code) | no (data gap: ~14 games with >=3h pregame book) | NO: 20 cells TEST negative where n>=5; drift untestable | CLEAR (rejection, 12:50) | REJECT (no code, Manager 09:55) | n/a
062 | warm-up gate (warm_s) for x_ao_sz2 (harness only) | weak (one file of 51) | NO: TEST +4.0 CI [-2.5,+11.9], 7 better/17 worse | CLEAR (rejection, 06:50) | REJECT (Manager 06:55) | n/a
061 | NO-leg longshot mirror for x_ao_sz2 (prototype only, no code shipped) | no (diversification idea) | NO: paired -5.99/run, gain from 3 runs, train CI spans 0 | CLEAR (rejection, 12:36) | REJECT (Manager 12:50) | n/a
059 | fav max-elapsed entry gate (harness only) | weak (Explorer n12) | NO: signs inconsistent, all CIs span 0 except dip el1 negative, TRAIN falls | pending (Analyst REJECTED) | REJECT (Manager 15:55) | n/a
058 | fav entry gates: fav_max, spread gate (harness only) | marginal (<100 fills/arm) | NO: spread gate CI spans 0, no replication on x_fav80 | CLEAR (rejection, 12:50) | REJECT (Manager 15:55) | n/a
050 | own-markout buy pause (harness only) | loss tail yes | NO: champion TEST +75 -> +15..-5 (harmed), ao/base TEST negative everywhere | CLEAR | REJECT (Manager 15:55) | n/a
069 | active_only limited to game prefixes aec+tsc, arm x_ao_game (not added) | yes (non-game markets lose both halves) | replay TEST +433.6 CI [+165.7,+773.8] reproduced, but fills +57%, worst-TEST file worse, 054 analogue retired forward | CLEAR (forward only) | REJECT (Manager 15:55): worst-market gate fails, replay optimistic | n/a
070 | active_only skip tsc / tsc+asc (no code) | one tsc totals game = -32.7 of run 61 | NO: tsc +50.2 net positive in replay, loss is one game | CLEAR (rejection) | REJECT (Manager 15:55) | n/a
048 | spread-scaled BUY size, arm x_sprsz05 | weak (~+0.3-0.5/file) | replay TEST d +7.30 CI [+2.8,+12.5], +1 tick +10.61; no queue model | CLEAR (forward only; promotion objection stands) | APPROVE forward test only, then REVERTED (section 8) | RETIRED 12:55 Dec 24: runs 42-44 -3.15 (LOSS vs replay-positive prediction)
051 | convex spread-scaled BUY size + dust drop, arm x_ao_sz2 (active_only) | yes (active_only TEST -43, worst -20.2) | replay TEST d +167 CI [+62,+291]; fragile (s0 0.04 breaks), no queue model, +1 tick abs ~0 | CLEAR (forward only; promotion objection, 18:38) | APPROVE forward test only, no promotion (Manager 18:55); 5s-delay replay + >=100 fills needed | runs 42-43: +0.46,-0.05 on 626 fills (about zero; avoids active_only's -12.6 halt but no profit; no promotion)
052 | inv_taper soft inventory size taper (no code) | no | NO (Analyst: REJECTED) | CLEAR | REJECT | n/a
053 | ms_add_k: BUY while holding needs wider spread (harness only) | weak (researcher rank LOW) | NO (Analyst: REJECTED) | CLEAR (00:50) | REJECT (Manager 21:55) | n/a
054 | x_ao_pfx: active_only + allow_prefix aec, arm x_ao_pfx | weak (ao TEST -48; 14/42 files positive) | replay TEST d +107 CI [+31,+225] but ex-top-3 files -31.5, +1 tick abs -76.6, NBA/NFL only | CLEAR (forward only; promotion objection, 00:50) | APPROVE forward test only, no promotion (Manager 00:55) | none yet (arm not in a result)
055 | x_champ_notec: champion + skip futures prefix tec (arm) | weak (fee trim, <10% of loss) | UNPROVEN: replay TEST d +3.8 CI [-15.5,+20.9] spans 0, same-file selection | CLEAR (forward only, 06:45) | APPROVE forward test only, no promotion (Manager 03:55) | none yet (arm not in run 43)
056 | buy_ttl_s: cancel stale resting buys (harness only) | weak | NO: gain only on losing arms, fills up (queue artefact), pen champion still negative | CLEAR (rejection, 06:45) | REJECT (Manager 06:55) | n/a
060 | ML vs spread consistency (no code) | no (inert) | NO: 10 violations/51,006 pairs, all <=1 tick < ~2.5c costs | CLEAR (06:36) | REJECT (Manager 06:50) | n/a
057 | fav stop-loss on x_fav80/85/dip (harness only) | no (worst-run gain < P&L loss) | NO: every stop lowers TEST (f85 +8.0 -> -3.5..-17), TRAIN also falls | CLEAR (rejection, 12:50) | REJECT (Manager 09:55) | n/a
OPT-0607 | optimizer: drop skip_live (8th time) | no | halt-blind; champion fwd runs 49-51 +0.01,-1.28,-5.76 | OBJECTION (036) | REVERTED by Manager 06:55 Dec 26 (6202c4a) | next run
OPT-1135 | optimizer: drop skip_live (7th time) | no | halt-blind; run 35 forward -9.65 halted | OBJECTION (036) | REVERTED by Manager 15:55 Dec 23 | next run
OPT-0033 | optimizer: drop skip_live (6th time) | no | halt-blind; run 35 forward -9.65 halted | OBJECTION (036) | REVERTED by Manager 00:55 Dec 23 | next run
OPT-1925 | optimizer: drop skip_live (5th time) | no | halt-blind; run 35 forward -9.65 halted | OBJECTION (036) | REVERTED by Manager 21:55 | run 37 champion +1.47
OPT-1144 | optimizer: drop skip_live (4th time) | no | halt-blind; run 35 forward -9.65 halted | OBJECTION (036) | REVERTED by Manager 15:55 | run 35
OPT-1758 | optimizer: drop skip_live again (same as OPT-0550) | no | halted TRAIN -36.70 vs no-halt +18.32; x_live_ms02 forward -0.87 | OBJECTION | REVERTED by Manager 18:55 | x_live_ms02 forward arm
OPT-0550 | optimizer: drop skip_live from champion | no (live arms lose forward) | replay only, no forward | none | REVERTED by Manager | x_live_ms02 forward arm
Optimizer re-promoted min_spread 0.02 at 05:24 (provisional; 019 Skeptic CLEAR as descriptive: offline TEST gain vs skip_live +33.6 CI [21.2,45.8] is loss avoidance, absolute ~+0.4/run, not +25; forward clock starts 05:24; section 8 at 05:24 UTC Dec 21). Earlier: Manager REVERTED the optimizer's min_spread 0.012 (forward +0.74 vs +25.4 predicted, 210 fills). Champion is now equivalent to the no_live arm. Optimizer gate was 100 units, CI lower bound +2.7, after 4 earlier non-passing checks and 20 candidates (multiple-testing risk). Finding: champion's edge over base is skipping long-dated futures, not live games.

068 | inv_px_k inventory price skew on champion (no code) | weak (champion TEST -17.4) | NO: TEST negative all k (-12..-15), paired CI spans 0, worst file worse | CLEAR (06:50) | REJECT (Manager 06:55) | n/a
071 | act_n0 activity-scaled BUY size, arms x_ao_act30, x_ch_act30 | partly (champion TEST -25.9, ao worst file -20) | replay TEST paired ao +107.5 [+3.4,+241.2], ch +34.1 [+19.0,+50.9]; TRAIN CIs span 0 | CLEAR (forward only; promotion objection) | APPROVE forward test only (Manager 07:00 Dec 30); x_ao_act30 RETIRED 00:55 Dec 31 | x_ao_act30 runs 70-72 -13.65 LOSS (replay prediction failed); x_ch_act30 +0.06 on 35 fills, held
074 | pregame drift taker round trip on aec (no code) | no | NO: all 16 cells negative both halves, n<=17/cell | CLEAR (rejection) | REJECT (Manager 06:50) | n/a
072 | expiry-convergence carry on any 0.85-0.99 market (no code) | no (idea only) | NO: 343 units, cells n<=30, survivorship-filtered outcomes, <=1c/share, 16 variants | CLEAR (rejection) | REJECT (Manager 00:55) | n/a
073 | fav_max_elapsed_h: skip fav entries once game >=2h (harness only, nothing shipped) | weak (39 games, <100 units) | NO (Analyst REJECTED; existing arms 0 diffs) | pending (no section 6 yet) | REJECT (Manager 03:55) | n/a
OPT-0644 | optimizer: drop skip_live (15th time) | no | halt-blind; champion fwd runs 67-69 +0.47,-0.81,+0.02 | OBJECTION (036) | REVERTED by Manager 07:00 Dec 30 (b97ab94) | next run

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), all UNVERIFIED web ideas; newest pass 56 (00:05 Dec 31, run 72 read, no new spec; forward-judging protocol 20261230). Explorer 00:40 Dec 31: fav rerun25 identical + elapsed>=2h filter spec (not yet a change report). Fav arms still <60 fresh games; run 72 fav fills 5, all lost.
Explore: 00:40 Dec 21 independent check: Analyst's fav_dip is NOT an independent edge (non-dip 0.70-0.85 favourites earn the same, +0.125 vs dip +0.107), so 031 stays forward-test only at best. Favourite edge shrinks on newest games (0.7-0.9: older +0.18, newer +0.10); gate 60 games not met. Rejected: flow-follow, jump-reversion, sibling arbitrage, long-dated carry, late carry 0.95-0.99, momentum filter.

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker. ~63% of champion loss is the end-of-run taker flatten fee (hypothetical on open inventory).
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile; nla gains are outlier-driven.
- x_crypto's apparent gain is abstention, not skill.

=== WHEN TO CHECK ===
Next Manager pass ~09:55 UTC Dec 31 (15:25 IST); run 74 due ~10:45 UTC Dec 31 (16:15 IST); optimizer next ~16:00 UTC (I revert if it drops skip_live).
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.

063 | spread-rank top-K BUY cap (no code) | no | NO: x_ao_sz2 K=6 paired +8.7 CI [-25.2,+56.6] spans 0, TRAIN -40% | CLEAR (rejection, 18:50) | REJECT (Manager 18:55) | n/a
064 | improve_min_ticks join best price (no code) | no (realism dial) | NO: gain is free at-price fills without queue position; fill-model artefact | CLEAR (rejection, 00:35) | REJECT (Manager 21:55, confirmed 00:55) | n/a
OPT-2011 | optimizer: drop skip_live (10th time) | no | halt-blind; champion fwd runs 52-54 -0.26,-1.87,+0.56 | OBJECTION (036) | REVERTED by Manager 21:55 Dec 26 (381bf5b) | next run
OPT-2344 | optimizer: drop skip_live (11th time) | no | halt-blind; champion fwd runs 53-55 -1.87,+0.56,-0.37 | OBJECTION (036) | REVERTED by Manager 00:55 Dec 27 (dd99cad) | next run
065 | newlow_win_s: no BUY at fresh 300s bid low, arm x_ao_newlow300 (active_only) | partly (CFB halts -14.6/-12.3 in runs 55-56; active_only lottery arm) | replay TEST d +65.3 CI [+27.6,+104.5], Skeptic reproduces; but strict-fill/+1tick models: arm itself still -268/-299 over 56 runs; 4 cells, 1 split | CLEAR (forward only; promotion objection) | APPROVE forward test only, no promotion (Manager 06:55) | RETIRED 00:55 Dec 28 (section 8): runs 58-59 -22.39 on 108 fills vs active_only -5.89 (LOSS, prediction failed)
OPT-0556 | optimizer: drop skip_live (12th time) | no | halt-blind; champion fwd runs 54-56 +0.56,-0.37,-3.03 | OBJECTION (036) | REVERTED by Manager 06:55 Dec 27 (75a83d2) | next run
066 | asklow_win_s: no BUY at ask 300s low, arm x_ao_newlow_asklow300 | yes (active_only losses) | forward beat active_only 3/3 runs but absolute LOSS | CLEAR (forward only) | RETIRED by Manager 15:55 Dec 28 (section 8) | runs 60-62 -8.99,-2.64,-0.33 = -11.96 LOSS
OPT-2043 | optimizer: drop skip_live (14th time) | no | halt-blind; champion fwd runs 56-58 -3.03,-2.41,-0.74 | OBJECTION (036) | REVERTED by Manager 21:55 Dec 27 (0fa45ad) | next run
067 | inv_stop inventory stop-out for active_only (prototype only, not on main) | weak (1 market, <100 units) | NO (Analyst: REJECTED) | pending | REJECT (Manager 03:55) | n/a
