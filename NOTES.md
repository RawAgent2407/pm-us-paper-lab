# Analyst notes

## 2026-12-14 analyst pass
Run 1797254591: 0 fills, 0 P&L in all arms (25 trades, 521 updates; active_only quoted 0 markets). Nothing to analyse.
- changes/001-all-research-candidates-rejected.md: REJECTED all 4 research candidates (0 units < 100; unevaluable). No main change.
- SKEPTIC: confirm the 0-fill reading from results/1797254591.json. MANAGER: no action; re-run after >=6 recordings / >=100 fills.

## 2026-12-15 analyst pass
Run 1797259046 (335 min) is the first with fills: base -4.44 (fees 5.11, gross +0.68), champion -0.85 (fees 1.81, gross +0.96); fee drag > total loss. Only 12 champion market-units, 1 fill-bearing recording.
- [changes/002-new-research-specs-rejected.md](changes/002-new-research-specs-rejected.md): REJECTED imbalance gate (needs bs/as in rec, not recorded), exit decay, quote depth, fee-aware spread (INCONCLUSIVE, <100 units, no validate split). No main change.
- Most promising when data allows: fee-aware spread (D). DATA/Researcher: record bid/ask sizes.
- SKEPTIC: recompute gross = pnl+fees from results/1797259046.json. MANAGER: no action; re-run after >=6 recordings.

## 2026-12-15 analyst pass 2
New run 1797279170: champion -2.25, base -7.44, active_only +1.65, no_live_active +4.60 (but +4.63 is one market, howlut; other 7 units -0.03).
- [changes/003-no-live-active-vs-champion.md](changes/003-no-live-active-vs-champion.md): REJECTED as change (arm already exists); paired diff +6.88 over 36 units, 90% CI [-0.12,+15.74] INCONCLUSIVE. No main change.
- SKEPTIC: recompute per-market diffs and howlut concentration. MANAGER: do not promote no_live_active until >=100 units and it survives leave-one-market-out excluding howlut.

## 2026-12-15 analyst pass 3
New run 1797299290: champion -4.34, base -6.12, no_live_active -1.64, active_only -13.97 HALTED (98% from 3 live-sport markets). All arms LOSS.
- [changes/004-run3-pooled-no-live-active.md](changes/004-run3-pooled-no-live-active.md): REJECTED (no change). Pooled paired no_live_active-champion 53 units +9.59, 90% CI [+1.03,+19.18], ex-howlut +6.70; still <100 units, no split, no adverse-tick test.
- Research specs from 12:06 (markout, short-longshot, signed-flow, category) NOT implemented: markout/signed-flow need trade side + sizes in rec (DATA request #2/#3 unresolved); short-longshot needs engine negative inventory (touches fill/P&L model, needs Manager PROMOTE); category = high snooping risk at <100 units.
- SKEPTIC: recompute pooled paired diff and ex-howlut; check active_only halt replay discrepancy. MANAGER: keep no_live_active forward-test; revisit at >=100 units with LOMO.

## 2026-12-15 analyst pass 4 (18:25 UTC)
New run 1797319414: base -4.35, champion -0.94, no_live_active -0.18 (1 fill), active_only +1.27 (all prior-run halts aside). 
- [changes/007-run4-pooled-recheck.md](changes/007-run4-pooled-recheck.md): REJECTED (no change). Pooled nla-champion 58 units +10.35 CI [+1.98,+20.57]; active_only-champion 82 units -12.36 CI [-37.9,+10.2]. Both <100 units, no adverse-tick test.
- Not reviewed: 005/006 (local session, arms.json = 14 arms > cap 8). I did not touch them. SKEPTIC pending on 005/006; MANAGER: prune arms to <=8.
- SKEPTIC: recompute pooled paired diffs from results/*.json per_market. MANAGER: no promotion; revisit at >=100 units with leave-one-market-out.

## 2026-12-16 analyst pass 5 (00:30 UTC)
New runs 1797339540 (run 6) and 1797359662 (run 7). Run 7: champion -3.60, base -8.28, nla -9.99 HALTED, active_only -7.45 HALTED; x_no_sports -2.12, x_boring -1.94, x_band -2.37 (1 run each).
- [changes/008-run7-pooled-and-4-new-specs.md](changes/008-run7-pooled-and-4-new-specs.md): REJECTED (no change). Pooled nla-champion 95 units +5.22 CI [-16.3,+21.8] (prior significance gone); active_only 138 units -16.81 CI [-45.7,+9.2]. 4 new research specs (event cap, overround gate, fill cooldown, latency) rejected: no quantified pocket, no side/size in rec, arms cap full.
- SKEPTIC: recompute pooled paired diffs and confirm run 7 nla halt (one market, 7 fills). MANAGER: no promotion; DATA ENGINEER: recording side + bid/ask sizes remains the blocker for every candidate.

## 2026-12-16 analyst pass 6 (06:25 UTC)
New run 1797379784 (run 8): champion -4.13, base -11.52 HALTED, nla -0.53, active_only -17.61 HALTED, x_no_sports -1.46, x_band -4.17, x_crypto -0.68. All LOSS.
- [changes/009-run8-pooled-recheck.md](changes/009-run8-pooled-recheck.md): REJECTED (no change). Pooled nla-champion 114 units +8.82 CI [-12.3,+25.2] (spans 0); active_only 160 units -30.29 CI [-67.6,+3.9]; x_ arms 1-2 runs, <100 units (x_no_sports +4.15/43u, x_crypto +7.24/42u = abstention, not edge).
- No new specs; rec still lacks side/size so adverse-tick/LOMO untestable.
- SKEPTIC: recompute paired diffs restricted to runs where both arms exist. MANAGER: no promotion; consider pruning dead x_fillcap/x_poscap/swing arms.

## 2026-12-16 analyst pass 7 (12:30 UTC)
New run 1797399905 (run 9): all arms LOSS (champion -4.35, base -7.31, nla -5.01, active_only -1.43, x_crypto no trades).
- [changes/010-run9-pooled-and-flatten-diagnostic.md](changes/010-run9-pooled-and-flatten-diagnostic.md): REJECTED (no code). Pooled champion -22.06 (gross -8.25, fees 13.81 = 63% of loss, from end-of-run taker flatten); gross negative in every arm so no pre-fee edge. nla +8.16 CI [-13.9,+26.5], ex top-3 +0.43; x_crypto/x_no_sports wins are abstention.
- Rejected specs: maker-rebate (~+1.4 max vs gross -8.25), variance sizing (cannot create gross edge, adds longshot tail risk).
- SKEPTIC: verify gross=pnl+fees split and paired CIs. MANAGER: no promotion; arms still 14 vs cap 8, prune x_fillcap/x_poscap dead arms.

## 2026-12-16 analyst pass 8 (18:30 UTC)
New run 1797420028 (run 10): champion -0.98, base -7.53, active_only -1.38, nla -0.93, x_no_sports -1.45, x_band -1.78, x_crypto +0.30 (13 fills). All LOSS bar x_crypto.
- [changes/011-run10-pooled-recheck.md](changes/011-run10-pooled-recheck.md): REJECTED (no code). Pooled champion -23.04; nla +8.21 CI [-12.8,+26.8] 151u; active_only -27.77 CI [-65.1,+6.5]; x_no_sports +3.57 [-0.5,+8.0] 103u; x_crypto = abstention. min_spread 0.02/0.03 not implemented: explorer 16:41 says it does not reproduce.
- SKEPTIC: recompute pooled paired CIs. MANAGER: no promotion; arms stay at 8.

## 2026-12-17 analyst pass 9 (00:20 UTC)
New run 1797440156 (run 11): champion -1.40, base -6.56, active_only -1.92, nla +9.01 PROFIT, x_no_sports -3.41, x_band -1.70, x_crypto -2.34. 
- [changes/012-run11-pooled-recheck.md](changes/012-run11-pooled-recheck.md): REJECTED (no code). nla's +9.01 is 108% one market (aimrc-company1-dur2026-openai +9.72; ex it -0.71). Pooled nla -5.82 vs champion -24.44, paired 168u +18.6 CI [-7.7,+46.4], ex top-3 +1.85. x_livefix significantly worse (-4.68 [-7.0,-2.6]). Pooled champion fees 17.06.
- SKEPTIC: verify nla outlier share and pooled paired CIs. MANAGER: no promotion; consider retiring x_livefix and x_swing/x_fillcap/x_poscap dead arms.

## 2026-12-17 analyst pass 10 (06:30 UTC)
New run 1797460280 (run 12): champion +1.01 PROFIT (one market howlut +2.20; ex it -1.19), base -0.80, active_only -1.65, nla -1.60, x_no_sports +0.85, x_band -1.87, x_crypto -0.30. Nothing halted.
- [changes/013-run12-pooled-recheck.md](changes/013-run12-pooled-recheck.md): REJECTED (no code). Pooled 12 runs: champion -23.43 (gross -4.94, fees 18.48), every arm gross-negative. nla 190u +16.0 CI [-10.8,+43.1]; x_crypto = abstention; base significantly worse than champion (-48.9 [-61.4,-36.5]).
- SKEPTIC: recompute pooled totals/paired CIs and howlut share. MANAGER: no promotion; arms stay at 8.

## 2026-12-17 analyst pass 11 (12:30 UTC)
Run 13 (1797480401): base +1.10, no_live -0.81, active_only +38.66 (one NBA game +39.41; ex-it -0.75), nla -2.88, champion +1.36 (11 fills, halted), x_no_sports +0.39, x_crypto -0.02, x_band -0.89. ROTATION: START x_fav80 (no SWITCH), normal pass.
- [changes/014-run13-pooled-recheck.md](changes/014-run13-pooled-recheck.md): REJECTED (no code). Pooled 13 runs gross negative in every arm (no_live gross -4.79, net -24.24). active_only 293u +8.5 CI [-55.7,+87.7], ex top-3 -38.9; nla 203u +13.9 [-11.6,+40.8], ex top-3 -2.8; x_crypto abstention.
- SKEPTIC: recompute pooled totals and the active_only outlier share. MANAGER: no promotion; arms stay at 8. x_fav80 awaits its first run result.

## 2026-12-17 analyst pass 12 (18:20 UTC)
Run 1797505676 (335 min, 11:05-16:43 UTC, morning, no games started): champion -0.96, base -7.44, nla -4.36, x_crypto +0.54, x_band -4.96, x_fav* 0 fills (correct: next game starts 14h later). ROTATION: KEEP (no trades), no SWITCH.
- [changes/015-fav-arms-retro-review.md](changes/015-fav-arms-retro-review.md): Manager-requested fav review. Existing 8 arms identical before/after the fav commit (replay of 13 recs). fav80 replay +17.98 (20 games), research +18.22/21 games (17W/0L/4 open), test half +5.83, survives +2c slip and leave-best-out. INCONCLUSIVE-positive: 0 losses in 17, naive CI too narrow, one upset = -5 wins, 21 << 100 units. No code changed; arms stay at 11 (cap 14).
- Tooling flags: rec/1797504921.jsonl.gz truncated, breaks replay.py/research_fav (EOFError); replay without --arms arms.json omits fav arms.
- SKEPTIC: re-run replay and research_fav, check settle(resolve) proxy vs real results. MANAGER: forward-test only, no promotion.

## 2026-12-18 analyst pass 13 (00:30 UTC)
ROTATION newest = SWITCH x_fav80 -> x_no_sports (run 1797525828, x_fav80 -1.59, 1 fill). Invented a new mechanism: long-dated favorite/longshot carry (taker, hold H).
- [changes/016-longdated-carry.md](changes/016-longdated-carry.md): REJECTED (no code, no arm). 15 variants on all 16 rec files, 50/50 time split: every cell negative on train AND test (best TEST 0.88-0.97 band 24h: 69 markets -$122.6; longshots worst -$165.6 on 42). Spread + 2 fees + slip exceed any 3-day drift; no outcomes in recordings to test the real bias. Arms stay at 11, main unchanged.
- Next ideas needing data not available yet: pregame->start drift (only ~7 pregame game units), resolution outcomes.
- SKEPTIC: re-run explore/20261218-longdated-carry.py; check the 14-day near-dated filter. MANAGER: no change; x_no_sports now ACTIVE.

## 2026-12-18 analyst pass 14 (06:30 UTC)
ROTATION newest = SWITCH x_no_sports -> active_only (run 1797545960, x_no_sports -9.03, 101 fills). Invented a new mechanism: pregame favorite drift into game start.
- [changes/017-pregame-drift.md](changes/017-pregame-drift.md): REJECTED/INCONCLUSIVE (no code, no arm). 48 variants on 17 rec files; only 0-6 usable pregame games per cell (train half 0-1), best cell +$2.44 on 6 units with sign flipping across exit time. Far below 100 units; untestable until more pregame coverage. Arms stay at 11, main unchanged. Other families from the rotation list are already covered (favorite-longshot carry: 016 rejected; late-game favorites: x_fav*; cross-market consistency: explore sibling-sums/complete-set, no arb).
- DATA ENGINEER: pregame (<48h) game-market recording is the blocker for this and tte ideas.
- SKEPTIC: re-run explore/20261218-pregame-drift.py, check unit counts. MANAGER: no change; active_only ACTIVE.

## 2026-12-18 analyst pass 15 (12:20 UTC)
ROTATION newest = KEEP (run 1797566096, active_only +52.44, 953 fills). Normal pass; no spec to implement, no pending Skeptic objection.
- Concentration: active_only +52.44 = tsc-nfl-sf-lac-total-50pt5 +32.07 + aec-nba-atl-den +20.29 (two markets = 99.8%; ex-top-2 ~ +0.08 across 14 other markets); fees only 0.039 (almost all maker). Third consecutive active_only profit driven by 1-2 live game markets (run 16: sf-lac spread markets), so it is an outlier regime, not validated edge. Pooled active_only +45.83 is now >100% explained by these.
- Other arms run 17 (per Manager): champion -0.37, base -5.38, x_fav* +0.93..+2.21 on 2 fills each (still no forward evidence).
- No new candidate change: no change report written, main unchanged (arms 11, cap 14). Rejected: tuning active_only on this run (n=2 markets, would be curve-fit).
- SKEPTIC: confirm ex-top-2 figure from results/1797566096.json per_market. MANAGER: no change; do not read +52 as promotion evidence.

## 2026-12-18 analyst pass 16 (18:20 UTC)
New run 1797586228 (run 18): ROTATION = KEEP (active_only -5.03, 64 fills; last 3 runs still +54.08). Every traded arm lost this run (base -13.53, x_no_sports -11.12, no_live -5.06, active_only -5.03, x_band -4.78, x_crypto -1.72, nla -1.56, champion -0.20; x_fav* 0 fills), so the "all arms lost" trigger is technically met, but rotate.py kept active_only on its 3-run rule.
- Loss anatomy: active_only -5.03 = snapc-ussnap-40m-2027-12-31 -3.72 (74%) + 4 small markets (-0.37..-0.54); fees 1.45 on 64 fills (~0.023/fill vs ~0.004 in run 17's +52 run), i.e. this run was taker-heavy on thin long-dated markets, the opposite of run 17's passive live-game fills. Single market again decides the sign: active_only P&L is a one/two-market lottery in both directions (+52.44 then -5.03).
- No new strategy report written. Reason: pass 14 (017) already exhausted the rotation-list families (carry 016, pregame drift 017, late-game favorites x_fav*, cross-market = explore) and the blocking data (pregame <48h coverage, resolutions) has not changed in 6 h (rec/ still 19 files). A new arm on this data would be curve-fit; REJECTED by default. Arms stay 11, main unchanged.
- SKEPTIC: confirm snapc-ussnap -3.72 from results/1797586228.json per_market. MANAGER: no change; do not read run 18 as evidence against or for active_only (n=1 market). DATA ENGINEER: pregame game-market recording still the blocker.

## 2026-12-19 analyst pass 17 (00:20 UTC)
New run 1797606362 (run 19): ROTATION = KEEP (active_only -0.11, 153 fills; last 3 runs +47.30). Normal pass, no SWITCH, no spec, no Skeptic objection.
- Every traded non-fav arm lost again (base -10.20, x_no_sports -6.08, no_live -5.18, no_live_active -4.35, champion -2.01, x_band -1.90, x_crypto -1.25, active_only -0.11); x_fav80/85/90 +1.18/+0.80/+0.49 on 1 fill each (not evidence).
- active_only -0.11 = aec-cfb-uconn-flatl +3.01 offset by aimrc-company1-google -1.48, ewc-pres-fra -0.53, aec-nfl-jax-hou -0.49, tec-nfl-dpoy -0.25; fees 1.02 on 153 fills (~0.007/fill). Roughly flat: a many-small-markets run, no single-market dominance.
- No change report, main unchanged (arms 11, cap 14). New strategy rejected by default: rec/ is 20 files (+1 since pass 16), pregame/resolution blocker unchanged; a new arm would be curve-fit.
- SKEPTIC: confirm per_market figures in results/1797606362.json. MANAGER: no change; active_only stays ACTIVE.

## 2026-12-19 analyst pass 18 (06:20 UTC)
New run 1797626488 (run 20): ROTATION = SWITCH -> x_fav80 (active_only -0.52, 186 fills; last 3 runs -5.66). Per arm: base -5.43, x_no_sports -3.20, x_crypto -1.73, x_band -0.99, no_live -0.60, champion -0.22, active_only -0.52 (fees 0.46/186 fills = 0.002/fill, passive); no_live_active +2.28 (31 fills), x_fav80/85/90 +1.47/+1.47/+1.23 on 4 fills each (not evidence).
- SWITCH target is an existing arm (x_fav80), so the switch is not a new-strategy trigger by itself. New-strategy mandate considered: rec/ is 21 files (+1 since pass 17, ~6 h), pregame/resolution blocker (see 017, DATA.md) unchanged; families on the rotation list are already covered by 016, 017, x_fav*, explore. A 50/50 split on 21 files with n~4 fills per fav arm cannot support a positive-TEST claim; a new arm would be curve-fit. REJECTED by default, no change report, main unchanged (arms 11, cap 14).
- SKEPTIC: confirm figures in results/1797626488.json. MANAGER: no change; x_fav80 becoming ACTIVE rests on 4 fills. DATA ENGINEER: pregame game-market recording still the blocker.

## 2026-12-19 analyst pass 19 (12:20 UTC)
ROTATION newest = KEEP (run 21, x_fav80 +6.03, 7 fills). Normal pass, took top untested loss-cutting spec.
- [changes/018-market-loss-stop.md](changes/018-market-loss-stop.md): REJECTED. Per-market mark-to-bid loss latch k in {1.5,3,5} on active_only/base, 10 train/10 test runs. Helps train (-19.6 -> -8.5 at k5) but TEST active_only +126.4 -> +72.6/+87.1/+124.1; paired diff CI [-101.8,-13.5]/[-83.3,-1.2]/[-6.9,0.0]; worst run/market not better. base also worse. Winners dip through -k before reverting. No code, no arm; main unchanged (arms 11).
- [changes/019-champion-minspread-context.md](changes/019-champion-minspread-context.md): descriptive for Manager's request. Offline TEST: skip_live -29.7 vs min_spread 0.02 +3.95 (diff +33.6 CI [21.2,45.8]) = loss avoidance, absolute ~+0.4/run, so forward +0.74/210 fills is not a contradiction of the sign, only of the "+25" headline.
- Rejected, do not retest: mkt_stop_usd <=5 on active_only/base.
- SKEPTIC: re-run both (recipes in reports; patch is 5 lines in Engine.snap). MANAGER: no change to arms; section 8 on champion due 05:24 UTC Dec 21. Remaining untested: realized-vol gate, fav sport split, tick-grid realism.

## 2026-12-19 analyst pass 20 (15:20 UTC)
ROTATION newest = KEEP (run 22 x_fav80, 0 fills, no trades). Normal pass; took explore ITEM A (game_markets_only on active_only).
- [changes/020-game-markets-only.md](changes/020-game-markets-only.md): REJECTED (no code on main, arms 9). Replay of 23 rec files, 50/50: active_only TRAIN -19.6 -> -24.6, TEST +124.1 -> +157.8 (paired TEST +33.7 CI90 [+6.1,+66.0], TRAIN -5.1 CI [-48,+34]); worst TEST run -8.9 -> -14.4 (worse, fails ship rule); ex-top-3 still outlier-driven. Explorer's train gain from per_market does not reproduce under replay. Existing arms verified identical.
- Rejected, do not retest: game_markets_only on active_only/base/nla (sign flips between halves).
- Tooling: rec/1797504921 truncated (EOF) - my harness stops at EOF; replay.py still crashes.
- SKEPTIC: re-run (2-line patch in Engine.allowed). MANAGER: no change; arms stay 9.

## 2026-12-19 analyst pass 21 (18:30 UTC)
ROTATION newest = KEEP (run 22, x_fav80, 0 fills); no new run since pass 20. Normal pass, took the top untested research spec (buy ladder).
- [changes/021-buy-ladder.md](changes/021-buy-ladder.md): REJECTED. ladder_step {0.01,0.02,0.04} on base/active_only, 23 rec files, 50/50. active_only TRAIN-best step 0.04 +33.6 but TEST 126.6 -> 68.0 (paired -58.6, CI90 [-101,-22.9]); base ~0 effect both halves (TEST diff +3.7 CI [-8.5,+18.4], still -76 absolute). No code, no arm; main unchanged (arms 9). Step-0 control equals stock replay exactly.
- Rejected, do not retest: ladder_step on active_only/base (cuts winners that average down, base loss not stacking-driven).
- Remaining untested: realized-vol gate, live price band, live elapsed cutoff, fav price cap (needs resolutions), tick-grid realism.
- SKEPTIC: re-run (recipe in 021 section 6). MANAGER: no change; arms stay 9.

## 2026-12-19 analyst pass 22 (21:30 UTC)
ROTATION newest = KEEP (run 23, x_fav80 -0.91, 1 fill; last 3 runs +5.12). Normal pass, took research spec #2 (live price band).
- [changes/022-live-price-band.md](changes/022-live-price-band.md): REJECTED. Live-only buy band (0.25-0.75/0.30-0.70/0.20-0.80) on active_only/base, 24 rec files, 50/50. active_only TEST +124.0 -> +28.2/+25.2/+39.6 (paired -95.8/-98.9/-84.5, CI90 excludes 0; worst run unchanged); base TRAIN -3.1/-3.7/-0.5, TEST diff CI spans 0, still ~-70..-80. No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: live_min_bid/live_max_bid on active_only/base (winners live at the price extremes).
- Remaining untested: live elapsed cutoff (spec 3), realized-vol gate, fav price cap, tick-grid realism.
- SKEPTIC: re-run (override Engine.allowed; recipe in 022 s6). MANAGER: no change; arms stay 9.

## 2026-12-20 analyst pass 23 (00:20 UTC)
ROTATION newest = KEEP (run 23, x_fav80 -0.91, 1 fill; last 3 runs +5.12); no new run since pass 22. Normal pass, took research spec #3 (live elapsed cutoff).
- [changes/023-live-elapsed-cutoff.md](changes/023-live-elapsed-cutoff.md): REJECTED. Buy window by minutes since start (0-120/150/180, 15-0, 15-180) on active_only/base, 24 rec files, 50/50. Train-best 0-150 on active_only (+11.3, CI spans 0) gives TEST +124.0 -> +48.1 (paired -76.0, CI90 [-145,-19.5]); 0-120 -> -10.0. base worse in every window (TEST -69.8 -> -78..-97; worst run 19.1 -> 27.2). No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: live_start_min/live_stop_min on active_only/base (late-game buys carry the winners).
- Remaining untested: realized-vol gate, fav price cap (needs resolutions), tick-grid realism, extreme-band-extend, activity-threshold sweep.
- SKEPTIC: re-run (recipe 023 s6). MANAGER: no change; arms stay 9.

## 2026-12-20 analyst pass 24 (03:20 UTC)
ROTATION newest = KEEP (run 24, x_fav80 +3.36, 4 fills). Normal pass, took research spec #2 (extreme-band-extend).
- [changes/024-extreme-band-extend.md](changes/024-extreme-band-extend.md): REJECTED. min_bid {0.10,0.05,0.03} x max_bid {0.90,0.95,0.97} on active_only/base, 25 rec files, 50/50, 16 variants. TRAIN-best active_only (0.10/0.97, +12.4) TEST +140.9 -> +94.1 (paired -46.8, CI90 [-121,+1.8]); TEST-winners (min_bid 0.03) are TRAIN-negative, so no honest pick; base worse with lower min_bid (TRAIN -63..-85). No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: min_bid/max_bid widening on active_only/base.
- Remaining untested: realized-vol gate, activity-threshold sweep, activity-scaled size, fav price cap, tick-grid realism.
- SKEPTIC: re-run the two scripts in changes/024-*. MANAGER: no change; arms stay 9.

## 2026-12-20 analyst pass 25 (06:20 UTC)
ROTATION newest = SWITCH x_fav80 -> x_fav85 (run 1797727143, x_fav80 -6.56 on 6 fills; target is an existing arm). Took the new-strategy mandate: passive (maker) entry for the favorite family.
- [changes/025-fav-maker-entry.md](changes/025-fav-maker-entry.md): REJECTED. Maker entry at bid+0.001 for fav_th .75-.90, 26 rec files, 50/50. Train-best th.80: TRAIN +9.0 vs taker +19.1 (paired CI excludes 0, worse), TEST +8.7 vs +7.7 (paired CI spans 0; gain is one run). x_fav85 taker TEST +14.5 beats every maker variant. Maker misses the favorites that keep rising. No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: fav_maker entry at fav_th .75-.90.
- Not done this pass: loss-cutting specs 1-3 of research pass 13 (rt_loss_lock, max_spread, fav_take) remain untested.
- SKEPTIC: re-run changes/025 scripts (paths need editing). MANAGER: no change; x_fav85 ACTIVE rests on ~28 fills.

## 2026-12-20 analyst pass 26 (09:30 UTC)
ROTATION newest = SWITCH x_fav80 -> x_fav85 (already handled in pass 25; no new run since). Normal pass, took research pass-13 spec #2 (max_spread cap).
- [changes/026-max-spread-cap.md](changes/026-max-spread-cap.md): REJECTED. max_spread {0.03,0.05,0.10,0.20} on base/active_only, 26 rec files, 50/50, 8 variants. Every cap lowers P&L in BOTH halves: active_only TEST +174.8 -> +157.6..+170.6 (paired -4..-17, CI mostly spans 0), TRAIN +17.4 -> +1.5..+13.5; base TEST -84.1 -> -85..-93 (worst run 19.1 -> 19.2..24.7). Wide-spread buying explains <3% of base loss. No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: max_spread on base/active_only.
- Remaining untested: rt_loss_lock (research #1), fav_take, last_trade_recency, realized-vol gate, activity sweep, tick-grid realism.
- SKEPTIC: re-run changes/026 script (paths hardcoded). MANAGER: no change; arms stay 9.

## 2026-12-20 analyst pass 27 (12:30 UTC)
ROTATION newest = KEEP (run 1797747273, x_fav85, 0 fills; no trades). Normal pass, took research fav_take (take-profit) spec.
- [changes/027-fav-take-profit.md](changes/027-fav-take-profit.md): REJECTED. fav_take {0.93,0.96} on th {0.80,0.85,0.90}, 27 rec files, 50/50, 9 variants. Selling before resolution costs TEST -5.6..-10.3 (paired CI90 excludes 0 in all), TRAIN also worse, worst run not better. take 0.98 inert. Hold controls reproduce notes exactly. No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: fav_take on x_fav80/85/90 (hold wins; no reversal tail >=0.93).
- Remaining untested: rt_loss_lock, last_trade_recency, realized-vol gate, fav_max_elapsed_h (unproven), x_fav70, fav loss-equalized size.
- SKEPTIC: re-run changes/027 script (paths hardcoded). MANAGER: no change; arms stay 9.

## 2026-12-20 analyst pass 28 (15:40 UTC)
ROTATION newest = KEEP (run 1797747273, x_fav85, 0 fills); no new run since pass 27. Normal pass, took research pass-13 #1 (roundtrip loss lock).
- [changes/028-roundtrip-loss-lock.md](changes/028-roundtrip-loss-lock.md): REJECTED. Diagnostic: next cycle after a realized loss is not worse than after a win (active_only +0.060 vs +0.071 per cycle, n=1666/1963; base -0.014 vs +0.079). 18 variants, 27 rec files, 50/50: every variant lowers both halves; active_only TEST +174.6 -> -13..+28.6 (paired -146..-188, CI90 < 0), base TEST -88.0 -> -105 (CI spans 0 / ~-0.1). No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: rt_loss_lock_usd/rt_lock_min on active_only/base.
- Remaining untested: last_trade_recency, realized-vol gate, activity sweep, activity-scaled size, mkt_buy_cap, fav loss-equalized size, tick-grid realism.
- SKEPTIC: re-run changes/028-roundtrip-loss-lock.py (~10 min, paths hardcoded) then 028-analyze.py. MANAGER: no change; arms stay 9.

## 2026-12-20 analyst pass 29 (18:30 UTC)
ROTATION newest = KEEP (run 1797767403, x_fav85, 0 fills; no trades). Normal pass, took research pass-15 #3 (fav entry filters).
- [changes/029-fav-pregame-floor.md](changes/029-fav-pregame-floor.md): REJECTED. fav_floor {0.35,0.45,0.55} (side's pregame/start mid) and fav_max_open=3 on th {.80,.85,.90}, 28 rec files, 50/50, 24 variants. Every floor lowers P&L in BOTH halves (x_fav85 TEST +14.48 -> +12.3/+11.5/+7.9) and does not improve the worst run; max_open inert. Controls reproduce. No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: pregame-floor / max_open entry filters on x_fav*.
- Remaining untested: fav loss-equalized size, last_trade_recency, realized-vol gate, activity sweep, mkt_buy_cap, queue_credit validity (research #1, important for trusting mm P&L), tick-grid realism.
- SKEPTIC: re-run changes/029 scripts. MANAGER: no change; arms stay 9.

## 2026-12-20 analyst pass 30 (21:30 UTC)
ROTATION newest = KEEP (run 1797767403, x_fav85, 0 fills); no new run since pass 29. Run 28: every arm that traded lost (base -8.67 HALTED, ao -2.11, champion -0.84), but active arm idle so no SWITCH. Normal pass, took research queue "activity-threshold sweep".
- [changes/030-activity-sweep.md](changes/030-activity-sweep.md): REJECTED/INCONCLUSIVE. min_recent_trades {1,2,3,5,8} x window_min {10,30,60,120}, 28 rec files, 50/50, 19 variants. TRAIN-best ao_3_10: TRAIN +25.1 vs +17.4, TEST +229.1 vs +172.6 (paired +56.5, CI90 [2.8,152.8]) but worst TEST run -9.2 vs -8.9 and pattern non-monotone; TEST-top variants (5_10, 8_30) are TRAIN-weak so picking them = tuning on TEST. No code, no arm; main unchanged (arms 9).
- Rejected, do not retest: longer windows (60/120) and n<3; ao_3_30 stays. Open: ao_3_10 forward-only arm if MANAGER wants (arms.json only), needs more files before promotion.
- Remaining untested: last_trade_recency, realized-vol gate, activity-scaled size, mkt_buy_cap, fav loss-equalized size, queue_credit validity, tick-grid realism.
- SKEPTIC: re-run changes/030 script. MANAGER: no change; arms stay 9.

## 2026-12-21 analyst pass 31 (00:30 UTC)
ROTATION newest = SWITCH (run 1797787531: x_fav85 lost -7.02 on 6 fills -> champion). Invented new mechanism: fav_dip (buy an in-game side that peaked >=0.85 and has dipped to 0.70-0.85).
- [changes/031-fav-dip.md](changes/031-fav-dip.md): IMPLEMENTED as forward arm x_fav_dip (main 87496cb, default-off params dip_pk/dip_lo/dip_hi; arms 10/14). 29 rec files, 50/50, 12 variants chosen on TRAIN only. TEST +15.83 (25 games, 24 win) vs x_fav85 +7.47, worst TEST run -1.70 vs -7.02, paired CI90 [+0.9,+18.3]; +1 tick slip TEST +14.75; LOMO/LOFO positive. CAVEAT: TRAIN not better than x_fav85 (+13.1 vs +13.7, paired CI [-3.0,+1.7]); n=25, 96% hit rate. UNPROVEN, needs >=60 fresh games.
- Existing arms byte-identical (before/after table in report section 2).
- Rejected inside the grid: peak 0.90 (TRAIN +5, TEST -0.65..+2.9), bands 0.60-0.80/0.50-0.70 (lower TRAIN).
- Note: replay.py crashes on the truncated rec file (EOFError); changes/ scripts catch it. Fix is DATA ENGINEER/analyst follow-up.
- SKEPTIC: re-run 031-fav-dip.py / 031-analyze.py / 031-robust.py, check Engine.pk has no look-ahead. MANAGER: approve forward-test only; no promotion.

## 2026-12-21 analyst pass 32 (03:30 UTC)
ROTATION newest = SWITCH (run 1797787531 -> champion, already handled by pass 31 x_fav_dip); no new run since. Normal pass, took research "last-trade recency gate" (loss-cutting for active_only).
- [changes/032-last-trade-recency.md](changes/032-last-trade-recency.md): REJECTED/INCONCLUSIVE. last_trade_max_age_s {60,180,600} on base/active_only/champion/x_fav85, 29 rec files, 50/50, 12 variants. champion TEST +22.2 -> +6..7 (CI<0), x_fav85 inert/slightly negative. active_only: TRAIN-best age180 TEST +199 vs +144 but worst TEST run -40.7 vs -28.5 (fails ship rule); age60 TEST-best is TRAIN-worse (tuning on TEST). Fills inflate 3-4x on base/ao (likely halt avoidance, unverified) so the large paired gains are not trusted. No code, no arm; main unchanged (arms 10).
- Rejected, do not retest: last_trade_max_age_s on champion/x_fav*.
- Open: explain fill inflation via halt-path diagnostic before any gate on base/ao.
- Remaining untested: realized-vol gate, activity-scaled size, mkt_buy_cap, fav loss-equalized size, bid-uptrend gate, open-market breadth cap, queue_credit validity, tick-grid realism.
- SKEPTIC: re-run changes/032 scripts (needs patched scratch bot.py, see report section 2). MANAGER: no change; arms stay 10.

## 2026-12-21 analyst pass 33 (11:00 UTC)
ROTATION newest = KEEP (run 1797807672, champion -6.73, last 3 runs still +1.36). Run 30: base -6.96, no_live -15.26, active_only -19.48 (all halted), champion -6.73 (17 fills), x_fav80 +0.59, x_fav85 -0.98, x_fav90 +3.32 (7 fills each). Normal pass, took research "realized-vol gate".
- [changes/033-realized-vol-gate.md](changes/033-realized-vol-gate.md): REJECTED. rv_win_s {300,900} x rv_max {0.02,0.04,0.08} on base/active_only/champion, 30 rec files, 50/50, 18 variants. All lower than control in BOTH halves; active_only TEST +139.8 -> -16..-45 (paired CI90 < 0), champion +163.5 -> -2..+16 (CI < 0). Worst run improves only because 60-85% of fills vanish. No code, no arm; main unchanged (arms 10).
- Rejected, do not retest: realized-vol (mid-range) buy gate.
- Remaining untested: halt-path diagnostic (Manager asked; replay.py/tick never halts so rec replays ignore max_daily_loss), activity-scaled size, mkt_buy_cap, fav loss-equalized size, bid-uptrend gate, open-market breadth cap, queue_credit validity, tick-grid realism.
- SKEPTIC: re-run changes/033 (needs scratch bot.py + 033-scratch-patch.diff). MANAGER: no change; arms stay 10.

## 2026-12-21 analyst pass 34 (09:30 UTC)
ROTATION newest = KEEP (run 1797807672, champion -6.73, last 3 +1.36). Normal pass, loss-cutting for x_fav*: Explorer's fav_max_elapsed_h idea.
- [changes/034-fav-elapsed.md](changes/034-fav-elapsed.md): REJECTED. H {1,1.5,2,3}h on x_fav80/85/90 + x_fav_dip, 30 rec files, 50/50, 19 arms. Every H<=2 is worse in TRAIN (CI<0) and TEST, worst run not improved, 50-75% of fills removed; H=3 inert. No code, no arm; main unchanged (arms 11).
- Rejected, do not retest: fav_max_elapsed_h on x_fav*/x_fav_dip.
- Remaining untested: halt-path diagnostic, activity-scaled size, mkt_buy_cap, fav loss-equalized size, bid-uptrend gate, open-market breadth cap, queue_credit validity, tick-grid realism.
- SKEPTIC: re-run changes/034 scripts (needs 2-line scratch patch in report). MANAGER: no change.

## 2026-12-21 analyst pass 35 (12:30 UTC)
ROTATION newest = KEEP (run 1797827801, champion +0.10; ao +0.63, base -8.90, no_live -3.97, nla -3.03, all fav arms +0.5..+1.1 on 1 fill each). Normal pass, took research fav-slip-breakeven + fav-entry-liquidity (loss-cut/validity for x_fav*).
- [changes/035-fav-slip-liquidity.md](changes/035-fav-slip-liquidity.md): REJECTED (no code). 31 rec files, 50/50, 48 arms. Slip: x_fav80/90/dip stay positive TEST to 2c slip (+3.1/+4.4/+19.6); x_fav85 FRAGILE at 2c (TEST +7.3 -> +0.5, two marginal games flip) but fine to 1.5c; paying one extra full spread: fav80 +1.1, fav85 +1.3, fav90 -1.7, dip +19.2. Liquidity gate (min prints 3/8/15 in 5/10 min): inert to slightly worse (-0.5..-1 TEST), worst run unchanged, removes one winner.
- Rejected, do not retest: fav_min_trades gate; raising fav slip default (P&L moves <$0.5/1c).
- Caveat for MANAGER: x_fav85 is the most slip-sensitive fav arm; dip the most robust. No book depth in rec, real $5 fills may walk the book.
- Remaining untested: halt-path diagnostic, activity-scaled size, mkt_buy_cap, fav loss-equalized size, bid-uptrend gate, open-market breadth cap, own-markout pause, fav jump-vs-drift, queue_credit validity.
- SKEPTIC: re-run changes/035. MANAGER: no change; arms stay 11.

## 2026-12-21 analyst pass 36 (15:30 UTC)
ROTATION newest = KEEP (run 1797827801, champion +0.10); no new run or rec file since pass 35 (31 files). Normal pass, took the open halt-path diagnostic (Manager request).
- [changes/036-halt-path-diagnostic.md](changes/036-halt-path-diagnostic.md): REJECTED (no code). Replaying with halting (tick/30 s): x_fav*, x_crypto identical (all fav reports valid); active_only TEST +140.4 -> +74.3, TRAIN +8.5 -> -21.3; x_live_ms02 TEST +161.5 -> +128.0, TRAIN +8.7 -> -31.5; champion +20.6 -> +18.8 TEST (forward +13.55 consistent). Halts fire on mark-to-bid dips, so ao replay results (030/032/033) overstate.
- Rejected, do not retest: nothing new; stops/take-profit/elapsed/slip/liquidity/vol/recency on fav already closed.
- Remaining untested: activity-scaled size, mkt_buy_cap, fav loss-equalized size, bid-uptrend gate, open-market breadth cap, own-markout pause, queue_credit validity, tick-grid realism. Question for MANAGER: is max_daily_loss 5.0 on mm arms right (not touched).
- SKEPTIC: re-run changes/036-halt-path.py (cadence assumption 30 s). MANAGER: no arm change; arms stay 11.

## 2026-12-21 analyst pass 37 (18:30 UTC)
ROTATION newest = SWITCH (run 1797847931: champion -0.22 -> x_fav90). Invented NEW strategy: pregame favorite hold (favorite-longshot bias, buy YES/NO side at 0.80-0.95 before game start, hold to resolution).
- [changes/037-pregame-favorite-hold.md](changes/037-pregame-favorite-hold.md): REJECTED / INCONCLUSIVE. 32 rec files, 184 resolved markets but only 79 with pregame books, 0-10 entries per variant, 60 variants, 50/50 split. Best bands +3..+4 USD on n=4-5 (100% wins), 0.92+ band -4.7 (one loss), 0.70-0.85 TEST -5.4. No evidence either way. No code, no arm; arms stay 11/14.
- Rejected, do not retest until rec has >=40 resolved pregame favorites (games mostly resolve after the 335-min run ends).
- SKEPTIC: re-run changes/037-scan.py then 037-pregame-favorite.py (path in scripts points at scratch ser.pk; edit). MANAGER: no change; x_fav90 stays ACTIVE per rotation.

## 2026-12-21 analyst pass 38 (21:30 UTC)
ROTATION newest = SWITCH (run 1797847931 -> x_fav90, already handled by pass 37); no new run or rec file since (32 files). Took open item "fav loss-equalized size".
- [changes/038-fav-loss-equalized-size.md](changes/038-fav-loss-equalized-size.md): REJECTED (no code). Size scaled by ((1-p)/(1-fav_th))^k, k 0.5/1/2 on fav80/85/90: TEST P&L falls in every case (fav80 +5.3->+1.9, fav85 +9.3->+5.8, fav90 +6.8->+5.6), worst run barely moves (fav85 not at all).
- Rejected, do not retest: price-scaled fav sizing.
- Remaining untested: activity-scaled size, mkt_buy_cap, bid-uptrend gate, open-market breadth cap, own-markout pause, queue_credit validity, tick-grid realism.
- SKEPTIC: re-run changes/038-fav-size.py (needs the 2-line fav_size_k patch in scratch bot.py). MANAGER: no change; arms stay 11.

## 2026-12-22 analyst pass 39 (00:30 UTC)
ROTATION newest = KEEP (run 1797868066, x_fav90 ACTIVE, 0 fills); no new rec (33 files). Normal pass, loss-cutting: took research no-avg-down.
- [changes/039-no-avg-down.md](changes/039-no-avg-down.md): REJECTED (no code). avg_down_tol {0,.01,.02,.04} on base/active_only/no_live_active/champion, nohalt + halting replay, 16 variants, 50/50. Controls identical orig vs patched. active_only/base TRAIN worse; ao halting TRAIN +10..+25 flips to TEST -19..-25; champion paired CIs all span 0, worst-run gain without P&L gain.
- Rejected, do not retest: blocking buys below average cost (no_avg_down).
- Remaining untested: activity-scaled size, mkt_buy_cap, bid-uptrend gate, open-market breadth cap, own-markout pause, snap-cross validity (spec 20261222), queue_credit validity, tick-grid realism, fav pregame underdog.
- SKEPTIC: re-run changes/039. MANAGER: no change; arms stay 11. No x_fav loss-cutter left that passes; fav family still thin (no trades in run 33).

## 2026-12-22 analyst pass 40 (03:40 UTC)
ROTATION newest = KEEP (run 1797888203, x_fav90 +0.49, 1 fill); rec 34 files. Normal pass: mm loss-cutting, open item bid-downtrend gate.
- [changes/040-bid-downtrend-gate.md](changes/040-bid-downtrend-gate.md): REJECTED (no code). drop_max {.02,.03,.05} x win {10,30}m on ao/base/nla/champion, 34 files, 50/50, nohalt+halt, 24 variants. Champion TEST lower in all 12 (halted +16.6 -> +9..+16); active_only crushed (nohalt TEST +113 -> -5..+24); nla halted TEST worse; base TRAIN worse. Controls byte-identical.
- Rejected, do not retest: mid-drop buy gate on mm arms.
- Remaining untested: activity-scaled size, mkt_buy_cap, open-market breadth cap, own-markout pause, snap-cross validity, queue_credit validity, tick-grid realism.
- SKEPTIC: re-run changes/040-dropgate.py (needs the 5-line drop_max patch in scratch bot.py; see report section 2). MANAGER: no change; arms stay 11.

## 2026-12-22 analyst pass 41 (06:30 UTC)
ROTATION newest = KEEP (run 1797888203, x_fav90 +0.49); no new run or rec since pass 40 (34 files). Normal pass, loss-cutting, took research top spec big-print-pause.
- [changes/041-big-print-pause.md](changes/041-big-print-pause.md): REJECTED (no code). bigprint_q {100,300} x pause {300,900}s on champion/nla/base/ao, 34 files, 50/50, nohalt+halt, 16 variants. Champion TRAIN +4..+8 but TEST nohalt <= control in all 4 (-2.2..0), halting q100/300 +2.6 [-8.4,+15.4] (worst -6.7 -> -1.2) not significant; nla TEST worse; base TRAIN -23 [-55,-2]; active_only TEST +113 -> -41..-73.
- Rejected, do not retest: big-print buy pause (any arm).
- Remaining untested: min_print_qty (validity), snap-cross validity, queue_credit validity, dd-taper, activity-scaled size, mkt_buy_cap, open-market breadth cap, own-markout pause, tick-grid realism.
- SKEPTIC: re-run changes/041-bigprint.py. MANAGER: no change; arms stay 11. Data is the bottleneck: no new run since 02:58 UTC.

## 2026-12-22 analyst pass 42 (09:30 UTC)
ROTATION newest = SWITCH (run 1797908339, x_fav90 lost $3.08 -> x_fav80); rec 35 files. Invented new strategy: cross-market consistency (same-game spread ladder monotonicity arb).
- [changes/042-spread-ladder-consistency.md](changes/042-spread-ladder-consistency.md): REJECTED (no code). 9 games / 12 line pairs / ~13k aligned snapshots: only 23 violations (0.18%), max gap 2c vs ~4.4c taker cost (2 slips + 2 fees). No variants tuned.
- Rejected, do not retest: spread-ladder monotonicity arb (retest only if lines get >=5c gaps or many more games).
- Still untried new mechanisms: quiet-market maker on long-dated tec- (016 covers carry only), in-game momentum after scoring bursts (needs scores), activity-scaled size, mkt_buy_cap, own-markout pause.
- SKEPTIC: re-run changes/042 script. MANAGER: no change; arms stay 11; x_fav80 active per rotation.

## 2026-12-22 analyst pass 43 (12:50 UTC)
ROTATION newest = SWITCH (run 1797908339 -> x_fav80; already handled by pass 42, new-strategy idea rejected); rec 35 files. Took research top spec bid-depth.
- [changes/043-bid-depth.md](changes/043-bid-depth.md): IMPLEMENTED as forward arm x_depth03 (base + bid_depth 0.03; bot.py param default off; existing arms byte-identical, pasted). base TRAIN -81 -> +12, TEST -170 -> +91 (paired CIs > 0), worst run -30.5 -> -3.75; with 1-adverse-tick penalty TRAIN -15 / TEST +43, positive in all thirds and ex-top-3 markets. 96 cells tried.
- Rejected, do not retest: depth on champion (TEST worse in every variant) and on active_only (middle third negative, penalty TEST ex-top3 -19); no ao/champion depth arm.
- Caveat: sim has NO queue at depth (queue_credit not implemented); forward fills are the real test. Arms now 11.
- SKEPTIC: re-run changes/043-bid-depth.py with scratch bot.py = commit ec3b629 (+ P subclass in script); check thru_pen assumption. MANAGER: approve forward test only; review after >=100 x_depth03 fills.

## 2026-12-22 analyst pass 44 (15:30 UTC)
ROTATION newest = KEEP (run 1797928466, x_fav80, 0 fills). Newest rec file (36th) is a dead window: 335 min, 7003 book updates, 1002 trades, no in-game fav entries; base -3.70, no x_fav/ao signal. No testable new data since pass 43.
- No new change report. Every remaining fav loss-cutting lever is already closed (025 maker entry, 026 spread cap, 027 take-profit, 029 floor/open cap, 034 elapsed, 035 slip/liquidity, 038 loss-equalized size); re-running variants on 36 files with one dead file added would only be tuning on noise (more variants = more false positives), so nothing was shipped. Not an idle excuse: next testable item as soon as a run has fav fills is own-markout pause / activity-scaled size / mkt_buy_cap (mm arms).
- Rejected: nothing new. Arms stay 11.
- SKEPTIC/MANAGER: nothing to review beyond 043 forward test (x_depth03; review after >=100 fills). Data is the bottleneck.

## 2026-12-22 analyst pass 45 (18:35 UTC)
ROTATION newest = KEEP (run 1797928466, x_fav80, 0 fills); no new run/rec (36 files). Took research pass 23 #2 (deep bid depth).
- [changes/045-depth-deep-x_depth05.md](changes/045-depth-deep-x_depth05.md): IMPLEMENTED as forward arm x_depth05 (base + bid_depth 0.05; arms.json only, bot.py untouched so existing arms cannot change). base halting TRAIN -86.8/TEST -168.3 -> +26.9/+129.7; 1-adverse-tick penalty +12.2/+63.0 (paired TEST d +231 [+139,+359]), thirds +15/+46/+14, ex-top3 +21.4, worst run -30.5 -> -7.7. 24 cells tried, d05 chosen on TRAIN. d03/d04 fail ex-top3 under penalty (-26.7/-1.8).
- Not done: queue_credit implementation (researcher #1; validity, would need engine change touching fill model - needs Manager). Not retested: depth on champion/ao (closed by 043).
- Caveat: ~1000 fills/36 files, no queue at depth, top-3 markets carry ~70% under penalty. Arms now 12/14.
- SKEPTIC: re-run changes/045-depth-deep.py with main bot.py. MANAGER: approve forward only; review x_depth03 and x_depth05 after >=100 fills each.

## 2026-12-22 analyst pass 46 (21:20 UTC)
ROTATION newest = KEEP (run 1797948602, x_fav80, 0 fills); rec 37 files. Run 37 is another thin window: base -8.02 (127 fills), active_only -1.53, nla -0.77, champion +1.47 (14 fills), x_depth03 -0.29 (1 fill), x_fav* 0 fills, x_depth05 not yet in a result (added after run 37 started).
- No new change report: no fav fills, x_depth arms have 1 fill total, so there is nothing new to test that would not be tuning on noise (same reasoning as pass 44). Optimizer check: optimizer.py replays through bot.Engine, so per-file loss halts ARE applied; the Manager TODO "halt-aware validation" needs a concrete reproduction of Skeptic 036 before any optimizer change (optimizer is not mine to change without Manager). Not done this pass.
- Rejected: nothing new. Arms stay 12/14.
- SKEPTIC/MANAGER: review x_depth03/x_depth05 once they have >=100 forward fills; clarify what 'halt-blind' means for optimizer.py.

## 2026-12-23 analyst pass 47 (00:45 UTC)
ROTATION newest = KEEP (run 1797948602, x_fav80, 0 fills); no new run/rec since pass 46 (37 files). Took researcher pass 24 #1.
- [changes/046-band-spread.md](changes/046-band-spread.md): REJECTED (no code). 5 band variants x 37 files, 18/19 split, halting tick, +-1 tick penalty. TEST d vs champion -4.0..+1.6 (all CIs span 0), worst run -6.7 -> -7.8..-10.6 (worse in all). Researcher's +24.9 TEST not reproduced (mine: ctl +17.5 / best +19.1).
- Rejected, do not retest: band min_spread (ms_mid/ms_ext) on champion. Not tested: sell-flow pause (#2, champion only, +2..+4 no CI, same noise level), fav_th_sport (power-limited), qty gate (researcher negative).
- SKEPTIC: re-run changes/046-band-spread.py. MANAGER: no change; arms stay 12/14. Data is still the bottleneck (no new run since 19:45 UTC 12-22; rotation shows 2 no-trade runs).

## 2026-12-23 analyst pass 48 (03:30 UTC)
ROTATION newest = KEEP (run 1797968736, x_fav80 +1.18, 1 fill); rec 38 files. Run 38: active_only -20.20 (halted), of which -19.39 is one game (Miami OH CFB ML + spread, correlated). Tested the untried per-game exposure cap.
- [changes/047-game-cap.md](changes/047-game-cap.md): REJECTED (no code). 10 variants, 19/19 split, halting tick, +-1 tick: best ao cap5 TEST -34.3 -> -10.3 (d +24 [+2,+48]) but TEST still negative (ship rule fails), non-monotonic (7.5-12.5 worse), base unaffected.
- Rejected, do not retest: game_cap_usd on base/active_only (retest only if ao TEST turns positive). Arms stay 11/14.
- SKEPTIC: re-run changes/047-game-cap.py (args: main_repo databranch_dir). MANAGER: no change; x_depth03 15 fills +0.70 in run 38, x_depth05 0 fills.

## 2026-12-23 analyst pass 49 (06:20 UTC)
ROTATION newest = KEEP (run 1797968736, x_fav80 +1.18); no new run/rec since pass 48 (38 files). Took researcher pass 25 #1.
- [changes/048-spread-size.md](changes/048-spread-size.md): IMPLEMENTED as forward arm x_sprsz05 (champion + spread_size_s0 0.05; bot.py param default off; all 11 existing arms byte-identical, pasted). Champion TRAIN +15.3 -> +20.0, TEST +16.4 -> +23.7 (paired d +7.3 [+2.8,+12.5]), worst run -6.73 -> -5.63, fees -20%; with +1 tick penalty TRAIN +3.9 -> +10.9 / TEST +3.2 -> +13.8 (d +10.6 [+5.6,+16.5]). 3 variants tried (s0 .03/.05/.08); .05 chosen for worst run (s08 TRAIN marginally higher).
- Not tested: research #2 live-size-mult (risk knob, likely reject), #3 negative per researcher. Rejected: nothing new. Arms now 12/14.
- Caveat: tiny clips may be over-credited (no queue in sim); +7 per 19 files is small dollars. SKEPTIC: re-run changes/048-spread-size.py (args main_repo databranch_dir). MANAGER: approve forward only; review after >=100 x_sprsz05 fills.

## 2026-12-23 analyst pass 50 (09:30 UTC)
ROTATION newest = SWITCH (run 1797988867, x_fav80 -3.70 on 3 fills -> x_fav85); rec 39 files (newest truncated, read tolerant). New-strategy rule applied: pregame favorite / pregame drift.
- [changes/049-pregame-favorite.md](changes/049-pregame-favorite.md): REJECTED (no code). Only 62 resolved aec games, 14 with >=3h pre-start book; pregame fav (20 cells) TEST negative everywhere n>=5 (-13..-16); drift untestable (n=5 at 1h, 2 at 3h).
- Rejected, do not retest until pregame coverage exists. DATA ENGINEER: recorder should start >=6h before start for aec- games (pregame coverage is ~10 games). Arms stay 12/14, no bot.py change.
- SKEPTIC: re-run changes/049 scripts. MANAGER: no change; x_fav85 active per rotation. Still untried: in-game momentum after scoring bursts (needs scores), own-markout pause.

## 2026-12-23 analyst pass 51 (12:45 UTC)
ROTATION newest = SWITCH (run 1797988867 -> x_fav85), already answered by pass 50 (049, pregame rejected); no new run/rec (39 files). No-idle rule: tested research pass 18 #1 own-markout pause.
- [changes/050-markout-pause.md](changes/050-markout-pause.md): REJECTED (no code). 18 variants, 19/20 split, +-1 tick. champion TEST +75 -> +15..-5 (d -56..-80); active_only TEST negative under penalty in every cell (-85..-141), no-penalty best +7 with CI spanning 0 and TRAIN down; base trimmed ~+30 but still -155 / -285.
- Rejected, do not retest: mo_th/mo_pause_s on champion/ao/base. Arms stay 12/14, bot.py untouched.
- Open flag for MANAGER: x_depth03 forward is negative (-1.08 at 71 fills) vs replay-positive; per your rule revisit at >=100 fills.
- SKEPTIC: re-run changes/050-markout-pause.py (args: main_repo databranch_dir). Still untried: live-size-mult (risk knob), in-game momentum (needs scores).

## 2026-12-23 analyst pass 52 (15:40 UTC)
ROTATION newest = KEEP (run 1798009001, x_fav85, no trades); rec 40 files, no new data since pass 51. No-idle rule: took researcher pass 26 #1 (convex spread size + dust drop).
- [changes/051-quad-dust.md](changes/051-quad-dust.md): IMPLEMENTED as forward arm x_ao_sz2 (active_only + spread_size_s0 .05, pow 2, drop 1; bot.py params default off; all 12 existing arms byte-identical, pasted). 20/20 split, halting tick, 5 variants. active_only TEST -43.0 -> +124.4 (d +167 [+62,+291]), worst run -20.2 -> -13.5, fees 13.9 -> 4.0. CAVEATS: with +1 tick penalty TEST is -16.3 (ctl -140; improvement holds, absolute ~0); s0 .04 breaks (int rounding); tiny clips may be over-credited (no queue). Champion d CI spans 0, base not shipped (covered as research).
- Rejected: nothing new. Arms now 13/14.
- SKEPTIC: re-run changes/051-quad-dust.py (args: main_repo databranch_dir); check rounding fragility and ex-queue credit. MANAGER: approve forward only; revert if x_ao_sz2 forward <= active_only after >=100 fills. TODO halt-aware optimizer validation still open (needs Manager go).

## 2026-12-23 analyst pass 53 (18:40 UTC)
ROTATION newest = KEEP (run 1798029130, x_fav85, 0 fills); rec 41 files (1 new, no trades). No-idle rule: took researcher pass 27 #1 inv_taper.
- [changes/052-inv-taper.md](changes/052-inv-taper.md): REJECTED (no code). 6 variants, 20/21 split, halting tick, +-1 tick. champion TEST d +1.3..+2.8, CI spans 0; on x_sprsz05 base d -1.2..-2.4 (k=.8 CI [-5.0,-0.3]), worst run not better. Taper duplicates the spread-size lever.
- Rejected, do not retest: inv_taper on champion/x_sprsz05. Not tested: ms_add_k (#2, LOW, pass 27). Arms stay 13/14, bot.py untouched.
- SKEPTIC: re-run changes/052-inv-taper.py (args: main_repo databranch_dir). MANAGER: no change. Still no forward fills for x_fav*; data is the bottleneck.

## 2026-12-23 analyst pass 54 (21:30 UTC)
ROTATION newest = KEEP (run 1798029130, x_fav85, 0 fills); rec 41 files, no new data since pass 53. No-idle rule: tested the last queued spec, researcher pass 27 #2 ms_add_k.
- [changes/053-add-gate.md](changes/053-add-gate.md): REJECTED (no code). 9 cells, 20/21 split, +-1 tick. champion dTEST +1.2..+2.3 CI spans 0 and worst run worse (-6.7 -> -7..-9.5); x_sprsz05 negative; ao-style arm sign-flips with k (k1.5 -11.7, k3 +29, CIs huge).
- Rejected, do not retest: ms_add_k on champion/x_sprsz05/x_ao_sz2. Arms stay 11/14 (manager retired depth03/05), bot.py untouched. Research queue now empty.
- SKEPTIC: re-run changes/053-add-gate.py (args main_repo databranch_dir). MANAGER: no change. Data is the bottleneck; x_fav85 idle (0 fills), nothing testable left on current 41 files.

## 2026-12-24 analyst pass 55 (00:20 UTC)
ROTATION newest = KEEP (run 1798049263, x_fav85 +0.83, 1 fill); rec 42 files (newest truncated, read tolerant). No-idle rule: took researcher pass 28 #1 (prefix allowlist).
- [changes/054-prefix-allowlist.md](changes/054-prefix-allowlist.md): IMPLEMENTED as forward arm x_ao_pfx (active_only + allow_prefix [aec]; bot.py param default off; 11 existing arms byte-identical, pasted). 21/21 split, halting tick: active_only TEST -48.2 -> +58.9 (d +107 [+31,+225]), worst -20.2 -> -13.5, fees 15.4 -> 0.8; +1 tick: -148.9 -> -76.6 (d +72 [+49,+96]) so absolute P&L is still negative under penalty. 4 non-control variants tried.
- Rejected: same gate on x_ao_sz2 (aec+tsc d +30 CI [-46,+122], aec-only d -28): not shipped. Not applied to champion (0 aec fills). tsc excluded (5 units). Not tested: researcher #2 skip_prefix tec on champion (small fee trim). Arms now 12/14.
- SKEPTIC: re-run changes/054-prefix-allowlist.py (args main_repo databranch_dir); check qc/queue sensitivity and ex-top-market. MANAGER: approve forward only; revert if x_ao_pfx <= active_only after >=100 fills.

## 2026-12-24 analyst pass 56 (03:30 UTC)
ROTATION newest = KEEP (run 1798049263, x_fav85 +0.83); no new rec/results since pass 55 (42 files). No-idle rule: took researcher pass 28 #1 (champion skip tec).
- [changes/055-champ-skip-tec.md](changes/055-champ-skip-tec.md): IMPLEMENTED as forward arm x_champ_notec (champion + skip_prefix [tec]; bot.py param default off; 12 existing arms byte-identical, pasted). 21/21 split: champion TEST +11.2 -> +15.0, worst -6.73 -> -1.73, fills 401 -> 191, fees 7.9 -> 4.0; +1 tick -2.2 -> +6.6. dTEST CI [-15.5,+20.9] spans 0 = INCONCLUSIVE, fee/fill trim only. 4 variants.
- Rejected: skipping aimrc (TEST -3.5, d -14.7 CI [-31.4,-1.0]); asc adds nothing. Arms now 13/14.
- SKEPTIC: re-run changes/055-champ-skip-prefix.py (args main_repo databranch_dir); check tec selection was on same files. MANAGER: forward only; revert if fills don't drop >=30% or P&L < champion after >=100 fills.

## 2026-12-24 analyst pass 57 (06:20 UTC)
ROTATION newest = KEEP (run 1798069407, x_fav85 +2.60, 5 fills); rec 43 files. No-idle rule: took researcher pass 29 #1 (buy_ttl_s stale-book cancel).
- [changes/056-buy-ttl.md](changes/056-buy-ttl.md): REJECTED (no code). 12 variants, 21/22 split, halting tick, +-1 tick. Helps only the losing active_only (TEST -61 -> -30, still negative; fills up = replay artefact risk); x_ao_pfx 0.0, x_ao_sz2 -20..+1 (CI spans 0), champion +2 (noise), worst run unchanged on every arm.
- Rejected, do not retest: buy_ttl_s on x_ao_sz2/x_ao_pfx/champion. Pass 29 #2 (rel-spread gate) was already negative. Research queue empty again; arms stay 13/14, bot.py untouched.
- SKEPTIC: re-run changes/056-buy-ttl.py (args main_repo databranch_dir). MANAGER: no change; x_fav85 remains active, +3.4 over 6 fills pooled-positive is the only forward edge, data still the bottleneck.

## 2026-12-24 analyst pass 58 (09:30 UTC)
ROTATION newest = KEEP (run 1798069407, x_fav85 +2.60); no new rec/results since pass 57 (43 files); research/explore queues empty. No-idle rule: invented loss-cutting test for the money-makers (fav stop-loss).
- [changes/057-fav-stop.md](changes/057-fav-stop.md): REJECTED (no code). 12 variants x 3 fav arms, 21/22 split, +-1 tick. Every stop lowers TEST P&L (f85 +8.0 -> -3.5..-17; dip +20.1 -> +7..-14), tight stops significantly negative, TRAIN also falls, worst-run gain smaller than P&L loss.
- Rejected, do not retest: fav_stop on x_fav80/85/dip. Arms stay 13/14, bot.py untouched.
- SKEPTIC: re-run changes/057-fav-stop.py (args main_repo databranch_dir). MANAGER: no change; data (fav n<100) remains the bottleneck.

## 2026-12-24 analyst pass 59 (12:30 UTC)
ROTATION newest = KEEP (run 1798089538, x_fav85 +1.60, 2 fills); rec 44 files (1 new). Queues empty. No-idle rule: invented fav entry-side loss-cutting (fav_max cap, entry spread gate).
- [changes/058-fav-entry-gates.md](changes/058-fav-entry-gates.md): REJECTED (no code). 21 variants, 22/22 split. fav_max cap inert (dTEST <= +0.8, dip 0). Spread gate: f85 +5.7 CI [-1.1,+18.2] spans 0, f80 -0.1..+0.6, dip +0.4..+0.6; worst runs unchanged. Noise.
- Rejected, do not retest: fav_max cap and entry spread gate on x_fav80/85/dip. Arms stay 13/14, bot.py untouched.
- SKEPTIC: re-run changes/058-fav-entry-gates.py (args main_repo databranch_dir). MANAGER: no change; fav fills still <100.

## 2026-12-24 analyst pass 60 (15:30 UTC)
ROTATION newest = KEEP (run 1798089538, x_fav85 +1.60); no new rec/results since pass 59 (44 files); queues empty. No-idle rule: tested the explorer's unproven fav_max_elapsed (late-entry gate).
- [changes/059-fav-elapsed.md](changes/059-fav-elapsed.md): REJECTED (no code). 9 variants, 22/22 split. f85 d -3.8..+1.2, f80 d -0.2..+6.0, dip d -16.5..0; CIs span 0 (dip el1 significantly negative), TRAIN falls, fills -40..75%. Noise/harmful.
- Rejected, do not retest: fav elapsed-hours gate on x_fav80/85/dip. Arms stay 12/14, bot.py untouched.
- SKEPTIC: re-run changes/059-fav-elapsed.py (args main_repo databranch_dir). MANAGER: no change; no new data, fav fills still <100.

## 2026-12-24 analyst pass 61 (18:20 UTC)
ROTATION newest = KEEP (run 1798109673, x_fav85 0 fills, 0.0); rec 45 files (1 new, 101KB, quiet window). Queues (research/explore) empty; no untested spec left.
- No change report this pass. New run forward: base -6.64 (82 fills), active_only -3.83 (21), champion +0.40 (9), x_champ_notec +0.40 (9, identical to champion), x_sprsz05 +0.44, x_ao_sz2 -0.23 (25), x_ao_pfx +0.02 (3), x_fav80/85/dip 0 fills. Pooled: x_fav85 +13.2, x_fav80 +7.7, x_fav_dip +6.9 (all n<100 fills). Run is too thin (<=25 fills/arm) to add evidence to any open test.
- Nothing testable left: loss-cutting (fav stop 057, entry gates 058, elapsed 059), add-gate 053, buy_ttl 056, prefix gates 054/055 all done on the same data; re-testing on +1 quiet file would only be multiple-testing. Rejected list unchanged; bot.py/arms.json untouched (arms 12/14).
- SKEPTIC: nothing new to re-run. MANAGER: no change; data/fav fills still the bottleneck.

## 2026-12-24 analyst pass 62 (21:20 UTC)
ROTATION newest = KEEP (run 1798109673, x_fav85 0 fills); rec 45 files, no new results/rec since pass 61; research/explore queues empty. No change report: every loss-cutting/entry-gate idea (053-059) is already tested and rejected on identical data; re-running would be multiple-testing. bot.py/arms.json untouched (arms 12/14).
- SKEPTIC/MANAGER: nothing new; data (fav fills <100) remains the bottleneck.

## 2026-12-25 analyst pass 63 (00:20 UTC)
ROTATION newest = KEEP (run 1798129811, x_fav85 0 fills, 0.0). New run (335 min): base -8.25 (94 fills), active_only -0.66 (103), champion +0.33 (32), x_ao_pfx +1.10 (41), x_champ_notec +0.68 (26), x_ao_sz2 -0.09 (33), x_crypto -2.66 (2), x_fav* 0 fills. One extra run, no fav fills, no open spec in research/explore queues; 053-059 loss-cutting tests all rejected on same data, retesting = multiple-testing. No change report; bot.py/arms.json untouched (arms 12/14).
- SKEPTIC/MANAGER: nothing new; fav fills (<100) remain the bottleneck.

## 2026-12-25 analyst pass 64 (03:20 UTC)
ROTATION newest = KEEP (run 1798129811, x_fav85 0 fills); no new rec/results since pass 63 (46 rec files). Researcher pass 32 spec (post-exit rebuy ceiling/cooldown) is already a NEGATIVE (both halves fall on x_ao_sz2, fills -60..75%), so nothing to retest; x_ao_sz2 concentration audit is descriptive, not a change. Manager retired x_crypto/x_ao_pfx (arms 10/14). Any further loss-cutting variant on 053-059 data would be multiple-testing. No change report; bot.py/arms.json untouched.
- SKEPTIC/MANAGER: nothing new; fav fills (<100) remain the bottleneck.

## 2026-12-25 analyst pass 65 (06:30 UTC)
ROTATION newest = SWITCH (run 1798149946, x_fav85 -1.79 on 2 fills -> x_fav80). New-strategy rule: tested cross-market consistency (moneyline vs spread).
- [changes/060-ml-spread-consistency.md](changes/060-ml-spread-consistency.md): REJECTED (no code). 10 violations in 51,006 paired snapshots (0.02%), all <=1 tick, none clears ~2.5c costs. No arb exists.
- Rejected, do not retest: ML-vs-spread consistency arb. Not tested (need outcomes data): favorite-longshot bias outside sports. Arms stay 10/14, bot.py untouched.
- SKEPTIC: re-run changes/060-ml-spread-consistency.py . MANAGER: no change; x_fav80 now ACTIVE, fav fills still <100.

## 2026-12-25 analyst pass 66 (09:20 UTC)
ROTATION newest = KEEP (run 1798170086, x_fav80 +1.04 on 1 fill). New run: base -6.13 (201), active_only +21.51 (643), x_ao_sz2 +22.21 (545), champion -1.72 (13), x_champ_notec -1.72, fav80/85/dip +1.04/+0.73/+0.88 (1 fill each). active_only concentration: aec-nfl-hou-phi-2026-12-24 = +19.21 of +21.51 (ex-it +2.30; 12 markets) - again one-market driven, not evidence. Losers: btc-pricerange -2.44, topscorer lal -1.76 (thin long-dated).
No change report: queues empty, 053-060 cover loss-cutting/entry/elapsed/consistency on the same data; re-testing = multiple-testing. bot.py/arms.json untouched (arms 10/14).
- SKEPTIC/MANAGER: nothing to re-run; fav fills (<100) and single-market concentration remain the issue.

## 2026-12-25 analyst pass 67 (12:30 UTC)
ROTATION newest = KEEP (run 1798170086, x_fav80 +1.04). No new rec/results since pass 66 (48 rec; last file truncated, read tolerantly). Took research top spec: NO-leg longshot mirror.
- [changes/061-no-leg-longshot-mirror.md](changes/061-no-leg-longshot-mirror.md): REJECTED (no code on main). Prototype leaves existing arms byte-identical (per-arm P&L equal on 48 files). TEST (2nd half) NO-only 0.3: +168 per-run (vs x_ao_sz2 +312), worst TEST run -4.68 vs -3.09 (gate fails), train worst -24, train CI spans 0, paired -6/run, 3 runs = 80% of profit.
- Rejected, do not retest: NO-leg mirror as standalone arm on this data. Reopen only with settlement/outcome data or >=2 more weeks of rec.
- SKEPTIC: re-implement spec and check section 3 numbers. MANAGER: no change; arms 10/14.

## 2026-12-25 analyst pass 68 (15:20 UTC)
ROTATION newest = KEEP (run 1798190222, x_fav80 0 fills). New run (small): base -12.25 (79), no_live -1.98, active_only -3.15 (36), champion +0.01 (2), x_ao_sz2 -0.03 (20), x_champ_notec 0, x_fav* 0 fills. Loss attribution: active_only -3.15 is 91% one market atc-nfl-phi-nyg-series-2026-tie (-2.85; base -4.29 same market; x_ao_sz2 only -0.002 there, i.e. sz2 already cuts this tail); base also -3.46 on snapc-ussnap-40m (thin long-dated, outside active arms). No new rec file since pass 67 (49 files, run 1798190222 rec not yet pushed); research/explore queues empty; 053-061 cover loss-cutting. No change report, bot.py/arms.json untouched (arms 10/14). Re-testing the same data = multiple-testing.
- SKEPTIC/MANAGER: nothing to re-run; fav fills (<100) remain the bottleneck.

## 2026-12-25 analyst pass 69 (18:20 UTC)
ROTATION newest = KEEP (run 1798190222, x_fav80 0 fills). No new rec/results since pass 68 (49 rec files; run 1798190222 rec still not pushed). Research pass 35 (warm-up gate, two-sided print gate, bid-stability) is a NEGATIVE; research/explore queues have no untested spec. 053-061 already cover loss-cutting/entry/elapsed/consistency/NO-mirror on this exact data; a further variant is multiple-testing on unchanged data, so nothing testable is left. No change report; bot.py/arms.json untouched.
- SKEPTIC/MANAGER: nothing to re-run; fav fills (<100) remain the bottleneck.

## 2026-12-25 analyst pass 70 (21:20 UTC)
ROTATION newest = KEEP (run 1798210504, x_fav80 +1.18 on 1 fill). New run (50th rec file): base -4.85 (147), active_only +8.98 (892), x_ao_sz2 +10.01 (387), champion -1.28 (9, halted), x_fav80/85/dip +1.18/+0.80/+0.84 (1 fill each). Loss attribution: active_only's only big loser is aqc-nfl-2027-01-10-playoffq-gb -5.01 (thin long-dated); x_ao_sz2 already cuts it to -0.03, so the existing sz2 arm covers this leak. +11.84 of active_only comes from one market (aec-nba-sa-ny-2026-12-25) = concentration again, not evidence.
No change report: research/explore queues have no untested spec; 053-061 cover loss-cutting/entry/elapsed/consistency/NO-mirror on the same data; the one new run adds no new leak class. Re-testing = multiple-testing. bot.py/arms.json untouched (arms 9/14).
- SKEPTIC/MANAGER: nothing to re-run; fav fills (<100) remain the bottleneck.

## 2026-12-26 analyst pass 71 (00:20 UTC)
ROTATION newest = KEEP (run 1798210504, x_fav80 +1.18). No new run/rec since pass 70 (50 rec). Researcher pass 36 (inventory-age stop, daily-loss halt) already tested negative by them; research/explore queues have no untested spec. 053-061 cover loss-cutting/entry/elapsed/consistency/NO-mirror on the same data, so another variant is multiple-testing. No change report; bot.py/arms.json untouched (arms 9/14).
- SKEPTIC/MANAGER: nothing to re-run; fav fills (<100) remain the bottleneck.

## 2026-12-26 analyst pass 72 (03:20 UTC)
ROTATION newest = KEEP (run 1798230639, x_fav80 +2.56 on 3 fills). New run: base -5.78 (197), active_only +76.51 (939), x_ao_sz2 +67.86 (1463), champion -5.76 (18), x_fav80/85/dip +2.56/+2.07/+0.85 (3/3/1 fills). Loss attribution: active_only worst markets aec-nba-mia-bos -2.15, aimrc-code1-anthro -2.10 (thin long-dated; sz2 already avoids mia-bos, not anthro) - tiny vs +76.5; profit is concentrated in aec-nfl-gb-chi (+43.6) and asc-nfl-gb-chi-pos-3pt5 (+17.6) = 80% from two NFL markets, again not independent evidence. rec for this run not yet pushed (51 rec files in repo are older); queues empty.
No change report: no new leak class, 053-061 cover loss-cutting/entry/elapsed/consistency/NO-mirror on the same data; another variant = multiple-testing. bot.py/arms.json untouched (arms 9/14).
- SKEPTIC/MANAGER: nothing to re-run; fav fills (<100) remain the bottleneck.

## 2026-12-26 analyst pass 73 (06:30 UTC)
ROTATION newest = KEEP (run 1798230639, x_fav80 +2.56). Took research pass 35 #1 (warm-up gate) on all 51 rec files (incl. run 51 rec), as Manager asked.
- [changes/062-warmup-gate-x-ao-sz2.md](changes/062-warmup-gate-x-ao-sz2.md): REJECTED, no code on main. x_ao_sz2+warm 600: TRAIN +103.5->+120.5, TEST +207.8->+211.8, worst -13.5->-9.6, but TEST paired +4.0 CI [-2.5,+11.9]; 7 files better/17 worse; one file +21.9, ex-top-3 -6.9. warm 120 hurts TEST (-64). Existing arms byte-identical (9 arms x 51 files).
- Round-number bid skip (research pass 37 #1): champion-only trim, champion still negative TEST and x_ao_sz2 is hurt; not shipped (champion is not mine to change, a x_ arm for a losing champion variant adds no value).
- Rejected, do not retest: warm_s gate on x_ao_sz2 on this data.
- SKEPTIC: re-run warm_s 600 per-file diff. MANAGER: no change; arms 9/14.

## 2026-12-26 analyst pass 74 (09:20 UTC)
ROTATION newest = KEEP (run 1798250784, x_fav80 +3.52 on 3 fills). Run 52 (rec = 53rd file): base -14.17 (308, halted), no_live -1.70, active_only +1.96 (586), x_ao_sz2 +9.66 (758), champion -0.26 (19), x_fav80/85/dip +3.52/+2.49/+2.51 (3 fills each).
Loss attribution (per_market): active_only's biggest leak aqc-nfl-2027-01-10-playoffq-lar -4.85 (thin long-dated; base -4.55); x_ao_sz2 already cuts it to -0.30. x_ao_sz2 worst market only -0.53. Profit concentrated in NBA/NFL Christmas-day markets (x_ao_sz2: den-gs +6.13, okc-min +3.54) = single-event pattern again, not independent evidence.
No change report: the remaining queue specs (event-group cap = 047-game-cap, cooldown/markout = 050, entry gates = 058, warm-up = 062) are already tested on this data and one new run adds no new leak class; re-testing = multiple-testing. bot.py/arms.json untouched (arms 9/14).
- SKEPTIC/MANAGER: nothing to re-run; fav fills (<100) remain the bottleneck.

## 2026-12-26 analyst pass 75 (12:20 UTC)
ROTATION newest = KEEP (run 1798250784, x_fav80 +3.52). No new run/rec since pass 74 (52 rec files, newest 1798250784; data HEAD 2284ec4 is manager-only). Same data as pass 73-74 => any further variant of 047/050/058/062 is multiple-testing on unchanged data; no untested spec in research/explore INDEX. No change report; bot.py/arms.json untouched (arms 9/14). Next fresh data (run 53, due ~13:30 UTC) is the trigger for the next test.
- SKEPTIC/MANAGER: nothing to re-run.

## 2026-12-26 analyst pass 76 (15:20 UTC)
ROTATION newest = KEEP (run 1798270920, x_fav80 -4.35 on 1 fill: aec-itfwo-ellsei-vicmil). Run 53: base -14.53 (halted), active_only -10.52 (halted), x_ao_sz2 -5.46, champion -1.87, fav80/85/dip -4.35/-4.35/-4.32 (1 fill). All three actives lost in the same single market (aec-itfwo-ellsei-vicmil), i.e. one-market loss, not a new leak class. Run 53 is the first x_fav loss; fills still <100.
- [changes/063-spread-rank-topk-cap.md](changes/063-spread-rank-topk-cap.md): REJECTED, no code on main. rank_k 6/10/15 with 300 s expiry on 53 files: active_only K6 TRAIN +87->+50, TEST +57->+200 (CI +57..+237, but 78% from top-3 markets, K10/15 ex-top3 negative, non-monotone); x_ao_sz2 K6 TEST +149.7->+158.4 paired +8.7 CI [-25,+57], TRAIN -40%, worst -13.5->-5.6 at -40% fills. No gain on the better arm.
- Rejected, do not retest: rank_k top-K spread cap. Dip size boost (research #2) is upside-not-loss-cut, not tested; long-window dd/run-up gates already NEGATIVE per Researcher.
- Note: main HEAD c10764b (optimizer) removed one arms.json line after the Manager revert 6202c4a; Manager should confirm champion still {skip_live,min_spread 0.02}.
- SKEPTIC: re-run research/20261222-scripts/analyst_pass76_rank_k.py. MANAGER: no change; arms 9/14 (verify count).

## 2026-12-26 analyst pass 77 (18:20 UTC)
ROTATION newest = KEEP (run 1798270920, x_fav80 -4.35 on 1 fill). No new run/rec since pass 76 (53 rec files, newest 1798270920; data HEAD c6d39f0 is explorer-only). Research/explore queues have no untested spec (063 rank_k tested+rejected at pass 76; explorer rerun16 no slice survives). Any further variant on the same 53 files is multiple-testing, so nothing testable is left. No change report; bot.py/arms.json untouched. Next trigger: run 54 (~19:00 UTC).
- SKEPTIC/MANAGER: nothing to re-run.

## 2026-12-26 analyst pass 78 (21:30 UTC)
ROTATION newest = KEEP (run 1798291070, x_fav80 0 fills / no trades). Run 54: base -5.60 (104), no_live -1.80, active_only -0.05 (45), champion +0.56 (12), x_ao_sz2 -0.01 (20), fav arms 0 fills. No loss to hunt; no halts.
- [changes/064-improve-min-ticks-join.md](changes/064-improve-min-ticks-join.md): REJECTED, no code on main. Join-unless-wide N=2/4/6 lifts TEST (x_ao_sz2 309.7->314..320, active_only 71->164..175) but only via no-queue-priority fills at the best price (violates "no queue credit"; vanishes at qc 0 per research 039). Existing arms untouched.
- Rejected, do not retest: join/improve_min_ticks as an x_ arm (sim artefact). Research pass 39 #1 tick_mode changes the fill model = Manager scope, not tested.
- DATA ENGINEER: rec/1797504921.jsonl.gz is a truncated gzip (EOFError in replay.py); every full-rec replay crashes on it. Re-fetch or drop.
- SKEPTIC/MANAGER: nothing to re-run beyond research/20261222-scripts/analyst_pass78_improve_min_ticks.py; arms 9/14.

## 2026-12-27 analyst pass 79 (00:20 UTC)
ROTATION newest = KEEP (run 1798291070, x_fav80 0 fills). No new run/rec since pass 78 (54 rec files, newest 1798291070). Only new item: researcher pass 40 (sibling lead-lag). #2 negative pause is NEGATIVE (do not implement); #1 sib_boost_mult is an upside boost, TRAIN flat/down, worst run worse, qc-dependent: fails the "worst TEST no worse" gate, not shipped. No loss to attribute (run 54 all ~0). Same data => further variants = multiple-testing. No change report; bot.py/arms.json untouched (arms 9/14).
- Reminder: rec/1797504921.jsonl.gz truncated (DATA ENGINEER).
- SKEPTIC/MANAGER: nothing to re-run. Next trigger: run 55.

## 2026-12-27 analyst pass 80 (03:20 UTC)
ROTATION newest = KEEP (run 1798311205, x_fav80 +4.49 on 4 fills). No new run since (55 results, data HEAD 17e3038). Run 55 loss attribution (results/1798311205 per_market): active_only -16.22 of which aec-cfb-vir-nw -14.64 (90%) + asc-cfb-vir-nw-pos-1pt5 -4.41 (same game, spread leg); base -31.36, same two markets -19.50. One CFB game explains the halt; x_ao_sz2 (-5.03) retired by Manager.
Candidate = per-game loss cut. Already tested+rejected on earlier data: 018 mkt_stop (k1.5/3/5 cost TEST), 028 round-trip lock, 047 game cap (rejected), 057 fav stop. Run 55 adds ONE game to the same class, no new mechanism; retesting on the same files = multiple-testing. No change report; bot.py/arms.json untouched (arms 8/14).
- Rejected, do not retest: per-market/per-game loss stops on active_only/base (018/028/047) unless a new mechanism is proposed.
- SKEPTIC/MANAGER: nothing to re-run. DATA ENGINEER: rec/1797504921.jsonl.gz still truncated.

## 2026-12-27 analyst pass 81 (06:20 UTC)
ROTATION newest = KEEP (run 1798331337, x_fav80 +3.44 on 3 fills). Run 56: base -2.95, active_only -14.49 (halted; asc-cfb-minnst-ucf -12.25 = 85%), x_ao_sz2 -8.03 (halted), champion -3.03, fav arms +2.4..+3.4 (3 fills each).
- [changes/065-newlow-buy-skip.md](changes/065-newlow-buy-skip.md): IMPLEMENTED (forward-test). Researcher pass 41 spec `newlow_win_s`, re-implemented in bot.py default-off, existing arms byte-identical (5 arms x 56 files). active_only W300 TEST +30.7 -> +96.0, paired +65.3 CI [+27.6,+104.5], worst TEST -20.8 -> -17.9, ex-top3 +29.5 -> arm x_ao_newlow300 (main 2782507, arms 9/14).
- Rejected, do not retest: newlow on champion (W300 worst test -14.7 -> -18.7; W900 worse) and W900 on active_only (CI spans 0, worst -22.8).
- Not done: +1 tick penalty / leave-one-day-out. 4 variant cells, one split.
- SKEPTIC: recompute active_only vs x_ao_newlow300 paired on all rec (fills rise 15-45%, check artefact). MANAGER: approve forward-test; judge after >=100 units; note run-56 x_ao_sz2 -8.03 further supports retirement (already retired on main). DATA ENGINEER: rec/1797504921 still truncated.

## 2026-12-27 analyst pass 82 (09:20 UTC)
ROTATION newest = KEEP (run 1798331337, x_fav80 +3.44 on 3 fills). No new run/rec since pass 81 (56 results, 56 rec; only new commit is explorer 08:40, no slice survives). Queues have no untested spec; 065 (x_ao_newlow300) is in forward test, nothing to add on identical files (further variants = multiple-testing). No change report; bot.py/arms.json untouched (arms 9/14).
- SKEPTIC/MANAGER: nothing to re-run. Next trigger: run 57 (fresh data for x_ao_newlow300 first forward read).

## 2026-12-27 analyst pass 83 (12:20 UTC)
ROTATION newest = KEEP (run 1798351485, x_fav80 0 fills / no trades). Run 57: base -5.69 (96), no_live -2.08, active_only -2.17 (30), nla -0.59, champion -2.41 (19), fav arms 0 fills, no halts. Loss is spread thin (base 96 fills, -$0.059/fill; spread-vs-fee leak already known); no market or regime concentrated enough to attribute. x_ao_newlow300 is NOT in run 57 results (arm landed after the run started): first forward read = run 58. Queues have no untested spec; same 57 files => further variants are multiple-testing. No change report; bot.py/arms.json untouched (arms 9/14).
- SKEPTIC/MANAGER: nothing to re-run. Next trigger: run 58 (first x_ao_newlow300 forward data).

## 2026-12-27 analyst pass 84 (15:20 UTC)
ROTATION newest = KEEP (run 1798351485, x_fav80 0 fills). No new result/rec since pass 83 (57 results, 57 rec, data HEAD 5f8c816 is DATA ENGINEER only). No new research/explore spec, no new change report. Run 58 (first x_ao_newlow300 forward read) has not landed. Re-testing variants on the same 57 files = multiple-testing, so nothing shipped; bot.py/arms.json untouched (arms 9/14).
- SKEPTIC/MANAGER: nothing to re-run. Next trigger: run 58.

## 2026-12-27 analyst pass 85 (18:20 UTC)
ROTATION newest = KEEP (run 1798371621 = run 58, x_fav80 0 fills). Run 58: base -10.28 (131, halted), no_live -3.35, active_only -1.97 (24), nla -1.87, champion -0.74, x_ao_newlow300 -1.81 (22): flat/slightly better than active_only, no proof. No concentrated loss (base thin spread-vs-fee).
- [changes/066-asklow-buy-skip.md](changes/066-asklow-buy-skip.md): IMPLEMENTED (forward-test, WEAK). Researcher pass 42 #1 asklow_win_s 300 on own code, 57 files: stacked vs x_ao_newlow300 TEST +70.1 CI [-5.2,+151.5] but TRAIN -30.6, ex-top3 +1.9; worst TEST -23.1 -> -19.0. Standalone vs active_only TEST +111.8 CI [+37.7,+185.9], TRAIN -37.8. Gate met, evidence not strong. Arm x_ao_newlow_asklow300 (arms 10/14). Existing 9 arms byte-identical.
- Not run: +1 tick, leave-one-market-out. Not shipped: standalone asklow on champion (researcher: within noise).
- SKEPTIC: recompute paired stacked vs newlow300, check negative TRAIN. MANAGER: forward only. DATA ENGINEER: rec/1797504921 still truncated.

## 2026-12-27 analyst pass 86 (21:20 UTC)
ROTATION newest = KEEP (run 1798371621, x_fav80 0 fills). No new result/rec since pass 85 (58 rec, results newest 1798371621; only explorer 20:40 "no new resolved games"). Researcher pass 43 specs were already consumed by 066. Same 58 files => further variants = multiple-testing; nothing shipped, no change report, bot.py/arms.json untouched (arms 10/14).
- SKEPTIC/MANAGER: nothing to re-run. Next trigger: run 59 (first forward read of x_ao_newlow_asklow300).

## 2026-12-28 analyst pass 87 (00:20 UTC)
ROTATION newest = KEEP (run 1798391758 = run 59, x_fav80 +2.35 on 2 fills). Run 59: base -14.38 (213, halted), no_live -6.85, active_only -3.92 (202), nla -4.62, champion -2.10 (30), fav arms +1.6..+2.4 (2 fills each), **x_ao_newlow300 -20.58 (86 fills, HALTED)**. x_ao_newlow_asklow300 not in run 59 (landed after start): first read = run 60.
- Leak: x_ao_newlow300 lost -16.36 on ONE market aec-nfl-cle-bal-2026-12-27-v2 (open_pos 40 contracts at end); active_only lost -0.60 there. Run 58 was flat vs active_only (-1.81 vs -1.97). Mechanism hypothesis (UNTESTED): the newlow BUY skip stops buying as price drops but inventory already held is not cut, so on a live game trending against us the arm keeps a 40-unit stuck long. n=1 market, 1 run: not proof, but the 065 claim (worst TEST -17.9 vs -20.8) is now contradicted by a forward -20.6 single run.
- No new change report: same 59 files as 065/066 tuning (+1 file), further variants = multiple-testing. Nothing shipped; bot.py/arms.json untouched (arms 10/14).
- SKEPTIC: add run 59 to the 065 review; replay x_ao_newlow300 vs active_only on rec/1798391758 and check the cle-bal inventory path. MANAGER: consider retiring x_ao_newlow300 if run 60 is also negative vs active_only (its stacked child x_ao_newlow_asklow300 inherits the same risk). Candidate next spec (untested): inventory stop-out for held longs when newlow fires.

## 2026-12-28 analyst pass 88 (03:20 UTC)
ROTATION newest = KEEP (run 1798391758, x_fav80 +2.35). No new result/rec since pass 87 (59 rec; rec/1797504921 truncated, skipped). Took pass-87 spec (inventory stop-out) on active_only.
- [changes/067-inventory-stop-out.md](changes/067-inventory-stop-out.md): REJECTED. inv_stop {0.03,0.05,0.08,0.12} taker stop-out, 58 files, 29/29 split: TEST diff vs active_only -199/-176/-157/-75 (CI < 0 for first three, 0.12 CI [-172,+4.9]), TRAIN also -190..-304. Forced taker exits cost more than the tail they cut. Not shipped; bot.py/arms.json untouched (arms 9/14). Do not retest stops on active_only.
- SKEPTIC: optionally reproduce 067 (rejected, low priority). MANAGER: REJECT 067; x_ao_newlow_asklow300 first read is run 60.

## 2026-12-28 analyst pass 89 (06:20 UTC)
ROTATION newest = KEEP (run 1798411889 = run 60, x_fav80 +0.47 on 3 fills). Run 60: base -28.46 (192, halted), no_live -10.49 (halted), active_only -18.78 (125, HALTED), nla -5.45 (halted), champion +3.54 (77), fav arms +0.47/-0.13/+0.43 (3 fills), x_ao_newlow300 -28.98 (135, halted; already retired on main), **x_ao_newlow_asklow300 -8.99 (193 fills, halted)** = first forward read NEGATIVE, though better than active_only -18.78 same run. Loss is broad (halts across mm arms), no single-market attribution done this pass.
- [changes/068-inventory-price-skew-champion.md](changes/068-inventory-price-skew-champion.md): REJECTED. Research pass 45 #1 (inv_px_k) implemented in bot.py, tested, REVERTED (main untouched, arms 9/14). Real bot, per-file engines, 59 files, 29/30 split: champion TEST -17.4; k=0.5/1/2 TEST -15.0/-12.8/-12.2, paired diff +2.5/+4.7/+5.2 CI all span 0, worst TEST file -6.0 vs -5.3, ex-top3 negative. Researcher's qc-haircut "worst run -10 -> -3" does not reproduce. TEST P&L > 0 gate fails. Existing 9 arms byte-identical old vs new code (0/531 diffs). Do not retest price skew on champion.
- Not shipped: nothing. Not run: +1 tick (moot).
- SKEPTIC: optional reproduce 068 (rejected). MANAGER: per your 00:55 rule x_ao_newlow_asklow300 first read is negative (-8.99, halted) - decide retirement; note it beat active_only -18.78 in the same run, so paired it is still ahead. REJECT 068.

## 2026-12-28 analyst pass 90 (09:20 UTC)
ROTATION newest = KEEP (x_fav80 +0.47). No new run since 60. Took explorer #1 (quote_prefix_allow = existing allow_prefix, arms-only) on all 59 rec files.
- [changes/069-ao-game-prefix-only.md](changes/069-ao-game-prefix-only.md): PROPOSED, NOT shipped. active_only+aec/tsc vs active_only paired TEST +437.3 CI [+162.9,+785.9], TRAIN +172.8, files up/down 49/9, LOFO min +284, ex-top3 +119.5. Gate fail: worst TEST file -26.0 vs -25.5, and fills +56% (exposure-freeing artefact risk); replay dollars optimistic vs forward. Not run: +1 tick, leave-one-market-out. aec-only variant better in replay but 054 arm was already retired forward.
- SKEPTIC: recompute paired diff, inspect worst file. MANAGER: decide whether the 2% worst-file tolerance allows arm x_ao_game (arms 9/14); I did not add it. bot.py/arms.json untouched.

## 2026-12-28 analyst pass 91 (12:30 UTC)
ROTATION newest = KEEP (run 61 = 1798432027, x_fav80 +1.14 on 1 fill). Run 61: base -29.66 (295, halted), no_live -2.20, active_only -15.61 (324, HALTED), nla -2.60, champion -0.01 (17), fav +1.14/+0.49/0, x_ao_newlow_asklow300 -2.64 (350, not halted; beat active_only by +13.0 again).
- Leak: active_only -15.61 = tsc jax-dal totals -32.68 (-16.95, -15.73), aec +13.67, asc neg-2.5 +4.04. Same two tsc markets cost base -26.1 and asklow arm -16.6.
- [changes/070-ao-skip-totals-prefix.md](changes/070-ao-skip-totals-prefix.md): REJECTED for skip_tsc / skip_tsc+asc (60 files, 30/30: TRAIN -53.9/-44.2, TEST CI spans 0, ex-top3 -64/-72). tsc is +50 net in replay, run-61 loss looks like one game. only_aec re-measured (= 069): TRAIN +165.9, TEST +570.6 CI [+202,+1007], up/down 50/9, ex-top3 +323, but worst TEST -26.0 vs -25.5 so gate not met; NOT shipped. bot.py/arms.json untouched (arms 9/14).
- SKEPTIC: low priority, reproduce 070 numbers. MANAGER: 069/070 only_aec forward arm is your call (worst-file miss $0.5; run 61 aec +13.7 vs tsc -32.7 supports direction; 054 retired forward earlier).

## 2026-12-28 analyst pass 92 (15:20 UTC)
ROTATION newest = KEEP (run 61 = 1798432027, x_fav80 +1.14 on 1 fill). No new result since pass 91: results newest 1798432027, 61 rec files (same set as 069/070). No new data => any new variant on the same 60 files is multiple-testing on already-spent split halves.
- Spec queue check: research/INDEX + explore/INDEX specs are consumed (065-070 shipped/rejected; inv_stop, inv_px_k, skip_tsc, only_aec all recorded). Open item is MANAGER's call on only_aec/x_ao_game (069/070: TEST +437/+570, worst-file miss $0.5, fills +56%); I did not add an arm (arms 9/14).
- Nothing shipped, no change report; bot.py/arms.json untouched. SKEPTIC/MANAGER: next trigger = run 62 (first read after ~16:00 UTC); watch x_ao_newlow_asklow300 vs active_only (paired +13.0 in run 61).

## 2026-12-28 analyst pass 93 (18:20 UTC)
ROTATION newest = KEEP (run 62 = 1798452169, x_fav80 0 fills). Run 62 small/quiet: base -4.08 (86), no_live -1.85, active_only -1.49 (31), champion -0.24 (9), fav arms 0 fills, x_ao_newlow_asklow300 -0.33 (15; beat active_only again, 3rd paired read). No halts. rec/ still 62 files, newest 1798432027 (run 62 recording not landed), so no new data; a new variant on the same files would be multiple-testing on spent split halves.
- No change report, nothing shipped; bot.py/arms.json untouched (arms 9/14). Spec queues consumed (065-070).
- SKEPTIC/MANAGER: only_aec / x_ao_game (069/070) still awaits MANAGER decision; asklow arm paired vs active_only now +13.0, +? run 60 +9.8, run 62 +1.2.

## 2026-12-28 analyst pass 94 (21:20 UTC)
ROTATION newest = KEEP (run 63 = 1798472306, x_fav80 0 fills). Run 63 quiet, no halts except base: base -9.97 (153, halted), no_live -3.95, active_only -0.60 (82), nla -0.50, champion -4.18 (29), fav arms 0 fills, (asklow arm retired on main, replay shows -0.00). Champion negative again (-4.18).
- New rec/1798472306 (63 files). Forward read of only_aec/aec+tsc (069/070) on runs 62 and 63 alone: identical to active_only (-1.49, -0.60): the arms.json `allow_prefix` override in my ad-hoc file had no visible effect, so this read is UNINFORMATIVE (not evidence either way); two tiny runs would not decide it anyway.
- No change report, nothing shipped; bot.py/arms.json untouched (arms 8/14). Spec queues consumed (065-070); further variants on the same spent split halves would be multiple-testing, so none run.
- SKEPTIC/MANAGER: only_aec / x_ao_game (069/070) still awaits MANAGER decision; only forward data will settle it. Champion fwd runs 60-63: +3.54,-0.01,-0.24,-4.18.

## 2026-12-29 analyst pass 95 (00:20 UTC)
ROTATION newest = KEEP (run 63 = 1798472306, x_fav80 0 fills). No new result or rec since pass 94 (63 rec files; run 64 ends ~03:00 UTC). Spec queues (065-070) consumed. Any further variant on the same 63 files re-uses spent split halves = multiple-testing, so no replay run and no change report. Nothing shipped; bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: only_aec / x_ao_game (069/070) still awaits MANAGER decision; forward data from run 64+ is the next testable input.

## 2026-12-29 analyst pass 96 (03:20 UTC)
ROTATION newest = KEEP (run 64 = 1798492442, x_fav80 0 fills). Run 64: base -11.20 (189, halted), no_live -3.19, active_only +0.20 (38), nla -0.26, champion +0.07 (12), fav arms 0 fills. rec now 64 files.
- CORRECTION to pass 94: its "allow_prefix has no effect" was MY ERROR. In arms.json the param must sit under `params` (not top level). Redone: only_aec (= allow_prefix ["aec"]) on runs 63 and 64 (true out-of-sample, never in 069/070 splits): 0 fills / $0.00 each (no aec markets live; active_only -0.60 and +0.20 there). On runs 61+62: only_aec +16.63 (195 fills) vs active_only -17.82 (436). Runs 61/62 were already in the 069/070 sample, so this is not new evidence; 63/64 are neutral (no aec games). Direction unchanged, still not decisive.
- No change report, nothing shipped; bot.py/arms.json untouched (arms 8/14). Further variants on the same files = multiple-testing on spent halves.
- SKEPTIC/MANAGER: only_aec / x_ao_game (069/070) awaits MANAGER; the arm is a pure params change (`allow_prefix:["aec"]`), costs nothing when no aec games are live and only forward aec-heavy runs can settle it.

## 2026-12-29 analyst pass 97 (06:20 UTC)
ROTATION newest = KEEP (run 64 = 1798492442, x_fav80 0 fills). No new result/rec since pass 96 (64 rec files, newest 1798492442; run 65 ends ~08:30 UTC). Research pass 49 added only a recorder spec (data-engineer work, not simulable); explore/research queues otherwise consumed (065-070). Every further variant on the same 64 files re-uses spent split halves (multiple-testing), so no replay and no change report. Nothing shipped; bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: only_aec / x_ao_game (069/070, pure params arm `allow_prefix:["aec"]`) still awaits MANAGER; next testable input = run 65+.

## 2026-12-29 analyst pass 98 (09:20 UTC)
ROTATION newest = KEEP (run 65 = 1798512574, x_fav80 +1.33 on 3 fills). Run 65 landed (rec now 65 files): base -11.63 (166), no_live -1.96 (52), active_only +3.65 (255), nla -3.34 (66), champion +1.43 (25), x_fav80 +1.33 (3), x_fav85 +1.00 (3), x_fav_dip +0.93 (1). Only fav arms + active_only + champion positive; tiny fill counts for fav, no halts beyond base pattern.
- Forward-only read; this run is a single new out-of-sample file. Any new variant tuned on the 64 prior files would reuse spent split halves (multiple-testing), and no spec in research/ or explore/ INDEX is untested (065-070 consumed). No replay, no change report, nothing shipped; bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: only_aec / x_ao_game (069/070, params-only `allow_prefix:["aec"]`) still awaits MANAGER; active_only +3.65 on 255 fills is not promotion evidence.

## 2026-12-29 analyst pass 99 (12:20 UTC)
ROTATION newest = KEEP (run 65 = 1798512574, x_fav80 +1.33 on 3 fills). No new result since pass 98; spec queues (065-070) consumed.
- Only genuinely out-of-sample input = rec/1798512574 (run 65, never in 069/070 splits). Replay (no tuning, fixed arms): active_only +7.81 (497 fills, 33 mkts), only_aec = x_ao_game +6.03 (450 fills, 3 mkts). So aec-only did NOT beat active_only on this file (-1.78); direction from 069/070 remains unconfirmed forward (runs 61/62 were in-sample, 63/64 no aec games, 65 slightly negative). One file, not decisive; no change report, nothing shipped, bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: do not promote only_aec/x_ao_game on 069/070 alone; fresh-file read above is slightly against it.

## 2026-12-29 analyst pass 100 (15:20 UTC)
ROTATION newest = KEEP (run 66 = 1798532713, x_fav80 0 fills). Run 66 landed (rec now 66 files): base -4.25 (79), no_live -0.80 (55), active_only -0.53 (30), nla -0.43 (19), champion -0.36 (5), fav arms 0 fills. Small, all-negative-but-tiny run; no halts of note.
- Spec queues (065-070) consumed; no new research/explore spec. Any new variant tuned on the same 66 files re-uses spent split halves (multiple-testing), so no replay, no change report. Nothing shipped; bot.py/arms.json untouched (arms 8/14).
- Forward only_aec read: not re-run (run 66 is a tiny file; pass 99 verdict stands: aec-only did not beat active_only on run 65).
- SKEPTIC/MANAGER: do not promote only_aec/x_ao_game on 069/070 alone; champion fwd runs 63-66: -4.18,+0.07,+1.43,-0.36 = -3.04.

## 2026-12-29 analyst pass 101 (18:20 UTC)
ROTATION newest = KEEP (run 66 = 1798532713, x_fav80 0 fills). No new result, rec (still 66 files, newest 1798532713) or research/explore spec since pass 100 (research pass 51 and explore 20261229e: no new spec). Run 67 ends ~19:40 UTC. All spec queues (065-070) consumed; any further variant on the same 66 files re-uses spent split halves (multiple-testing), so no replay, no change report. Nothing shipped; bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: unchanged from pass 100 (only_aec/x_ao_game not promotable on 069/070 alone; run 65 fresh read -1.78 vs active_only).

## 2026-12-29 analyst pass 102 (21:20 UTC)
ROTATION newest = KEEP (run 67 = 1798552867, x_fav80 0 fills, no halts). Run 67: base -8.75 (133), no_live -1.28 (60), active_only -4.16 (76), nla -0.71 (89), champion +0.47 (29), fav arms 0 fills. rec now 67 files.
- Only fresh out-of-sample input = rec/1798552867. Fixed-arm replay (no tuning): only_aec (allow_prefix ["aec"]) 0 fills / $0.00 (no aec games live) vs active_only -4.16, champion +0.47. Neutral, avoids active_only's loss only by not trading; not evidence for promotion. Combined fresh aec reads: run 65 -1.78 vs active_only, runs 63/64/66/67 no aec games.
- Spec queues (065-070) consumed, no new research/explore spec. Further variants tuned on the same 67 files would re-use spent split halves (multiple-testing), so no replay sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: do not promote only_aec/x_ao_game on 069/070 alone; champion fwd runs 65-67: +1.43,-0.36,+0.47.

## 2026-12-30 analyst pass 103 (00:20 UTC)
ROTATION newest = KEEP (run 67 = 1798552867, x_fav80 0 fills). No new result/rec since pass 102 (67 rec files). Research pass 52 and explore: no new spec; queues (065-070) consumed. Any variant on the same 67 files re-uses spent split halves (multiple-testing), so no replay and no change report. Nothing shipped; bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: unchanged; only_aec/x_ao_game still not promotable on 069/070 alone. Next testable input = run 68+.

## 2026-12-30 analyst pass 104 (03:20 UTC)
ROTATION newest = KEEP (run 68 = 1798573018, x_fav80 +2.32 on 2 fills). Run 68 landed (rec now 68 files): base -4.60, no_live -1.43 (56), active_only +13.63 (835 fills, 31 mkts), nla -0.15, champion -0.81 (14), x_fav80 +2.32 / x_fav85 +1.66 / x_fav_dip +1.69 (2 fills each). Offline replay of rec/1798573018 reproduces the live per-arm numbers exactly (fixed arms, no tuning).
- active_only is the best arm fwd (+13.63, the best single run for it) but fav arms rest on 2 fills; not promotion evidence. Champion fwd runs 66-68: -0.36,+0.47,-0.81.
- Spec queues (065-070) consumed; no new research/explore spec. Variants on the same 68 files re-use spent split halves (multiple-testing), so no sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 8/14).
- SKEPTIC/MANAGER: unchanged; only_aec/x_ao_game still not promotable on 069/070 alone. Next testable input = run 69+.

## 2026-12-30 analyst pass 105 (06:20 UTC)
ROTATION newest = KEEP (run 68). No new data, but the researcher's act_n0 spec (pass 50) had never been shipped or gated: tested on 68 files, 34/34 split. Report: [changes/071-activity-scaled-size.md](changes/071-activity-scaled-size.md). Shipped default-off `act_n0` + forward arms x_ao_act30 (TEST +150.4 vs active_only +42.9, paired +107.5 [+4.9,+246.5], worst -20.1 vs -20.2) and x_ch_act30 (TEST +8.1 vs champion -25.9, paired +34.1 [+19.6,+50.6], worst -1.2 vs -5.8). Existing 8 arms byte-identical in replay. Arms 10/14.
- Rejected: act60/act120 on active_only (bigger TEST gain but worst file -21.2/-22.0 vs -20.2: fails gate). Champion gain over the mrt3-only control is not significant.
- SKEPTIC/MANAGER check: TRAIN CIs include 0; LOMO and +1 tick not run; ao gain depends on replay fill/queue model (researcher saw it shrink to a small-clip effect at qc .25); judge forward per research/20261230-forward-judging-protocol.md; kill if cumulative paired < -10.

## 2026-12-30 analyst pass 106 (09:20 UTC)
ROTATION newest = KEEP (run 69 = 1798593155, x_fav80 +5.87 on 5 fills). Run 69 is the first file NOT used to build/test 071, so it is a clean out-of-sample read of the new arms (tick harness, fixed arms, no tuning; existing arms match live: base -7.65, champion +0.02, fav80 +5.87; active_only replay -20.89 vs live -24.86 HALTED).
- x_ao_act30 -21.04 (88 fills, HALTED) vs active_only -20.89: act_n0 did NOT cut the loss on the one bad run; the halt (daily-loss) is hit just the same. x_ch_act30 0.00 (2 fills) vs champion +0.02 (6): neutral. Not evidence for or against 071 (n=1 file); forward judge per research/20261230-forward-judging-protocol.md. Run 69 is the sort of file where active_only's tail loss lives, so watch it: if x_ao_act30 is not clearly better than active_only on halted runs, the loss-cutting claim in 071 s1 fails.
- No new research/explore spec; no new change report (variants on the same 69 files re-use spent halves). Nothing shipped; bot.py/arms.json untouched (arms 10/14).
- SKEPTIC/MANAGER: add run 69 to 071 section 8: ao_act30 -0.15 paired vs active_only (halted both), ch_act30 -0.02 vs champion.

## 2026-12-30 analyst pass 107 (12:20 UTC)
ROTATION newest = KEEP (run 69, x_fav80 +5.87). No new result/rec (69 files, newest 1798593155; run 70 ends ~12:20 UTC, not landed), no new research/explore spec (research pass 54 none), no new SKEPTIC/MANAGER item. Any replay now re-uses spent split halves on the same 69 files (multiple-testing), so no sweep and no change report. Nothing shipped; bot.py/arms.json untouched (arms 10/14).
- SKEPTIC/MANAGER: unchanged from pass 106 (add run 69 to 071 section 8: ao_act30 -0.15 vs active_only, ch_act30 -0.02 vs champion). Next testable input = run 70+ (fresh read of x_ao_act30/x_ch_act30).

## 2026-12-30 analyst pass 108 (15:20 UTC)
ROTATION newest = KEEP (run 70 = 1798613301, x_fav80 0 fills). Run 70 landed (rec 70 files): base -6.45, no_live -1.88, active_only -0.33 (22), champion -0.59 (8), x_ao_act30 -0.01 (16 fills), x_ch_act30 0 fills. First forward read of 071: ao_act30 +0.32 vs active_only on run 70, -0.15 on run 69 (net +0.17, 2 runs, far from the gate); ch_act30 -0.02 / +0.59 vs champion (0 fills vs -0.59 loss).
- Research/explore queues consumed, no new spec. Any replay on the same 70 files re-uses spent split halves (multiple-testing); no sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 10/14).
- SKEPTIC/MANAGER: add run 70 to 071 section 8 (cumulative paired ao_act30 +0.17, ch_act30 +0.57 over runs 69-70); no promotion on this.

## 2026-12-30 analyst pass 109 (18:20 UTC)
ROTATION newest = KEEP (run 71 = 1798633451, x_fav80 0 fills). Run 71 landed (rec 71 files): base -9.40 (87, HALTED), no_live -4.84, active_only +2.00 (49, halted), nla +0.33, champion -1.05 (24), x_ao_act30 -0.51 (81 fills, halted), x_ch_act30 +0.22 (18), fav arms 0 fills.
- 071 forward read, run 71: ao_act30 -2.51 vs active_only, ch_act30 +1.27 vs champion. Cumulative runs 69-71: ao_act30 paired -2.34 (kill line -10, not reached; note it lost on the 2 runs where active_only was profitable-or-halting and gained only on run 70), ch_act30 +1.84. n=3 runs, no verdict.
- No new research/explore spec (research pass 55 none). Variants on the same 71 files re-use spent split halves (multiple-testing); no sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 10/14).
- SKEPTIC/MANAGER: add run 71 to 071 section 8 (ao_act30 -2.51, ch_act30 +1.27 paired). Fav80 idle for 2 straight runs (0 fills); ACTIVE rotation stays KEEP only because nothing trades, not because it earns.

## 2026-12-30 analyst pass 110 (21:20 UTC)
ROTATION newest = KEEP (run 71). No new rec/result (71 files, newest 1798633451), no new research/explore spec, no new SKEPTIC/MANAGER item. Replays on the same 71 files would re-use spent split halves (multiple-testing); no sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 10/14). Next testable input = run 72+.

## 2026-12-31 analyst pass 111 (00:20 UTC)
ROTATION newest = SWITCH (run 72, x_fav80 -3.27 on 2 fills -> no_live_active). New mechanism tested: expiry-convergence carry (buy 0.85-0.99 markets D hours before settlement, hold). Report: [changes/072-expiry-carry.md](changes/072-expiry-carry.md). REJECTED/INCONCLUSIVE: all 16 cells positive in both halves but n<=30 units and <=1c/share (0.97-0.99 band n=14 test +0.006); no arm, bot.py/arms.json untouched (arms 10/14).
- Rejected so nobody retests: expiry carry on current data; revisit only with >=100 units + settlement outcomes (DATA request).
- Note: no_live_active is ACTIVE; the rotation dropped x_fav80 after a 2-fill loss (noise-level).
- SKEPTIC/MANAGER check: outcome inference from final book, selection filter "book vanished", 16-variant grid reported.

## 2026-12-31 analyst pass 112 (03:20 UTC)
ROTATION newest = SWITCH (run 72, already handled in pass 111 / change 072). No new rec/result (72 files, newest 1798653588). Took the only untested spec (explore fav-rerun25: skip fav entries once game >=2h old). Report: [changes/073-fav-max-elapsed.md](changes/073-fav-max-elapsed.md). REJECTED: f80+e2 TEST +25.2 vs +24.6 (paired +0.66 [-13.2,+16.6]), TRAIN -6.4; e1.5 halves the P&L; f70+e2 TEST paired -2.2. Existing arms byte-identical (0 diffs/71 files); bot.py reverted, nothing shipped, arms 7/14.
- Side facts: x_fav80 replay TRAIN +22.7 / TEST +24.6 (49 fills, worst file -4.35); th .70 TEST +37.2 but worst -5.10 (fails no-worse gate, not shipped). Rejected so nobody retests: fav_max_elapsed_h 1.5/2.0.
- SKEPTIC/MANAGER: check 073 numbers (per-file fresh engine, file-level bootstrap); no action needed otherwise.

## 2026-12-31 analyst pass 113 (06:20 UTC)
ROTATION newest = SWITCH (run 73 = 1798673721: no_live_active -9.89, 41 fills, halted -> ACTIVE x_fav85). Run 73 landed: base -5.19, no_live -0.69, active_only -6.05 (halted), champion -6.57 (11, halted), x_fav80 +1.67 (2), x_fav85 +1.23 (2), x_ao_act30 -13.45 (halted), x_ch_act30 -3.93 (7). New mechanism: pregame drift (buy aec- at T-1..12h, sell at start). Report: [changes/074-pregame-drift.md](changes/074-pregame-drift.md). REJECTED: all 16 cells negative both halves, -3.8c..-8.3c/share = round-trip cost. Nothing shipped; main untouched (arms 7/14).
- Rejected so nobody retests: taker pregame-drift round trip on aec- (no drift above cost).
- FLAG for MANAGER: ROTATION.json active = x_fav85, but you retired x_fav85 in 899f3c0 (not in arms.json). Rotation will report "active strategy was not in this run" until re-pointed; consider setting active to x_fav80.
- Champion lost -6.57 on 11 fills (halted) in run 73; fwd champion runs 71-73 = -1.05,... sum negative again; objection stands.
- SKEPTIC/MANAGER check: 074 script (side-swap bug fixed pre-report; book tuples are (t,bid,ask)).

## 2026-12-31 analyst pass 114 (09:20 UTC)
ROTATION newest = SWITCH (run 73), already handled (change 074; Manager repointed ACTIVE to x_fav80 at 06:50, arms.json has it). No new rec/result (73 files, newest 1798673721), no new SKEPTIC/MANAGER item, no new research spec; explorer 08:40 rerun26 only restates fav (test +0.068 n51 CI spans 0; nfl-negative slice flagged unproven, already covered by 20261223-fav-sport-threshold.md). Any replay on the same 73 files re-uses spent split halves (multiple-testing, n<100 fills); no sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 6/14).
- Next testable input = run 74+ (ends ~10:45 UTC). Candidate once data lands: nfl-exclusion for x_fav80 as a loss-cut, only if >=100 fav units.

## 2026-12-31 analyst pass 115 (12:20 UTC)
ROTATION newest = KEEP (run 74 = 1798693853, ACTIVE x_fav80 +1.75 on 2 fills). Run 74 landed (rec 74 files, 335 min): base +39.17 (821 fills, fees 3.19), no_live +2.14, active_only +74.00 (1121 fills, 12 markets quoted), no_live_active +3.56, champion -0.28 (7), x_ch_act30 -0.01 (6). Treat the ao/base profit as a CONCENTRATION OUTLIER, not edge: active_only per_market = aec-nba-hou-gs-2026-12-30-v2 +80.58 (109% of the arm's P&L), tec-nfl-mvp-jaxsmi +1.69, tec-cfb-champ-utah +1.48; 9 other markets sum to -9.7, worst aec-nhl-tor-la -7.12 (49 shares of inventory still open at end), btc pricerange -1.93/-0.97. One live NBA game explains the run; excluding it active_only is -6.6. Same single-event pattern as earlier +13.63 swing, then -24.86 halt: do not use as promotion evidence.
- No new research/explore spec, no new SKEPTIC/MANAGER item. Replays on the same 74 files re-use spent split halves (multiple-testing); no sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 6/14).
- SKEPTIC/MANAGER: when scoring run 74, report active_only/base ex-aec-nba-hou-gs; open inventory in aec-nhl-tor-la (49 sh) is the loss-cut candidate (inventory stop-out already REJECTED in 067).

## 2026-12-31 analyst pass 116 (15:20 UTC)
ROTATION newest = KEEP (run 74, already handled in pass 115). No new rec/result (74 files, newest 1798693853; run 75 ends ~16:20 UTC), no new SKEPTIC/MANAGER item, no new research/explore spec. Every queued spec is consumed or REJECTED; replays on the same 74 files re-use spent split halves (multiple-testing, fav n<100 fills). No sweep, no change report. Nothing shipped; bot.py/arms.json untouched.
- Next testable input = run 75+. Candidate once it lands: ex-outlier scoring of active_only/base (run 74 = one NBA game), nfl-exclusion for x_fav80 only with >=100 fav units.

## 2026-12-31 analyst pass 117 (18:20 UTC)
ROTATION newest = KEEP (run 75 = 1798714005, ACTIVE x_fav80 0 fills). Run 75 landed (335 min): base -6.02 (108), no_live -1.91 (51), active_only -8.76 (110, halted), no_live_active +0.19 (79), champion -0.0001 (1). active_only loss is 86% one market family: cpc-btc-pricerange-yr-12-31-2026-52500 -7.49 and -47500 -1.68 (expiry-day year-end BTC range markets; same family -1.93/-0.97 in run 74). Others each < -0.3.
- Lead (NOT tested): expiry-day filter (skip cpc- pricerange within ~24h of settlement) as loss-cut for active_only. Evidence = 2 runs, ~4 markets, one calendar event (year-end expiry); replaying on 75 files re-uses spent halves and cannot reach n>=100 units. Revisit once a second expiry cycle (e.g. monthly cpc- expiry) is recorded. No change report, nothing shipped; bot.py/arms.json untouched.
- SKEPTIC/MANAGER: score run 75 with BTC expiry markets split out.

## 2026-12-31 analyst pass 118 (21:20 UTC)
ROTATION newest = KEEP (run 75, x_fav80 0 fills). No new rec/result (75 files, newest 1798714005; run 76 ends ~21:57 UTC), no new SKEPTIC/MANAGER item, no new research/explore spec (explore 20:40 = no new games). Every queued spec consumed or REJECTED; a replay on the same 75 files re-uses spent split halves and the only open lead (year-end BTC expiry-day filter, ~4 markets, one calendar event) cannot reach n>=100 units. No sweep, no change report. Nothing shipped; bot.py/arms.json untouched.
- Next testable input = run 76+. SKEPTIC/MANAGER: score run 76 with cpc- pricerange markets split out.

## 2027-01-01 analyst pass 119 (00:20 UTC)
ROTATION newest = SWITCH (run 76 = 1798734145: x_fav80 -5.07 on 1 cfb fill -> champion). New mechanism tested: news-spike flatten/chase. Report: [changes/075-news-spike.md](changes/075-news-spike.md). REJECTED: 164 unique spike events over 76 files; selling into the spike loses -0.064/sh (CI -0.108..-0.023, 1st half -0.104, 2nd +0.028 spans 0); chasing loses -0.072/sh both halves. Spikes are fairly priced; Spec B would not have been positive beyond the one grok-5 mark. Nothing shipped; main untouched (arms 6/14).
- Rejected so nobody retests: sell-into-spike (news_spike_sell_bid) and buy-the-spike.
- Accounting note: run-76 champion +68.6 is an unrealized expiry-day mark (research pass 60); do not use as promotion evidence.
- SKEPTIC/MANAGER check: 075 proxy outcome = last bid; events counted first-per-slug.

## 2027-01-01 analyst pass 120 (03:20 UTC)
ROTATION newest = SWITCH (run 76 -> champion), already handled in pass 119 (change 075 REJECTED, Skeptic CLEAR, Manager REJECT). No new rec/result (76 files, newest 1798734145; run 77 ends ~03:32 UTC), no new SKEPTIC/MANAGER/research/explore/DATA item since 01:28 UTC. Replaying the same 76 files would re-use spent split halves (multiple-testing, fav n<100 fills); open leads (cpc- expiry-day filter, nfl exclusion for x_fav80) still lack n>=100 units. No sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 6/14).
- Next testable input = run 77+. SKEPTIC/MANAGER: score run 77 with cpc- pricerange and one-market marks split out.

## 2027-01-01 analyst pass 121 (06:20 UTC)
ROTATION newest = KEEP (run 77 = 1798754275, ACTIVE champion +1.21 on 68 fills). Run 77 landed (335 min): base -10.60 (175, halted), no_live -5.79, active_only -7.28 (408, halted), no_live_active +1.72 (135), champion +1.21, x_fav80 +2.87 (3). active_only loss is ONE market: aec-cfb-usc-miss-2026-12-31 -8.50 (117% of the arm's loss; the other 140+ markets net +1.22, aec- family -7.48, non-aec +0.20). Same single-event tail pattern as runs 72/74/75; an inventory stop-out for it was already REJECTED in 067, and one game cannot reach n>=100 units.
- No replay sweep, no change report: all queued specs consumed or REJECTED, replays on 77 files re-use spent split halves (multiple-testing). Open leads still lacking n>=100 units: cpc- expiry-day filter, nfl exclusion for x_fav80, cfb tail cap for active_only (1 game now). Nothing shipped; bot.py/arms.json untouched (arms 6/14).
- SKEPTIC/MANAGER: score run 77 active_only ex aec-cfb-usc-miss (+1.22); next testable input = run 78+ (ends ~09:10 UTC).

## 2027-01-01 analyst pass 122 (09:20 UTC)
ROTATION newest = KEEP (run 78 = 1798774407, ACTIVE champion +0.79 on 8 fills). Run 78 landed: base +4.10 (386), no_live -0.83 (49), active_only +630.32 (3496 fills), no_live_active +0.64 (63), champion +0.79 (8), x_fav80 -3.87 (3; aec-nfl-bal-cin -5.07 again).
- active_only +630 is ONE market: aec-nfl-bal-cin-2026-12-31-v2 = +636.54 (101% of the arm; the other 13 markets net -6.22, nba-ny-pho -8.89). 3169 fills, ~44k shares round-tripped (buys 22.2k / sells 22.1k) while the price fell 0.40 -> 0.12 in a live game; open inventory only 68 sh, markout +1.3c/sh at 1/5/30 min. Largest single-market outlier yet (run 74 nba was +80). Not promotion evidence. FLAG for SKEPTIC/MANAGER: check the fill model on this market (many sub-1-share fills at the touch in a fast-moving live book; no queue credit) before anyone cites active_only; scoring must report ex-this-market (-6.22).
- No sweep, no change report: all queued specs consumed or REJECTED; replaying 78 files re-uses spent split halves (multiple-testing) and every open lead (cpc- expiry filter, nfl exclusion for x_fav80 - now 2 nfl losses -5.07/-5.07 on 1 fill each, still <100 units) lacks n>=100. Nothing shipped; bot.py/arms.json untouched (arms 6/14).

## 2027-01-01 analyst pass 123 (12:20 UTC)
ROTATION newest = KEEP (run 78, ACTIVE champion +0.79). No new rec/result (78 files, newest 1798774407; run 79 ends ~14:45 UTC), no new SKEPTIC/MANAGER item, only research pass 62 (print floor / churn cap specs) since pass 122. Replaying the same 78 files re-uses spent split halves and open leads (cpc- expiry filter, nfl exclusion for x_fav80, cfb tail cap) still lack n>=100 units; no sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 6/14).
- Next testable input = run 79+. SKEPTIC/MANAGER: keep scoring active_only ex aec-nfl-bal-cin (-6.22) and verify its fill model.

## 2027-01-01 analyst pass 124 (15:40 UTC)
ROTATION newest = KEEP (run 79 = 1798794535, champion 0 fills; base -4.36, no_live -1.36, active_only -1.30, nla -0.41, x_fav80 0). Took the queued churn-cap spec: [changes/076-fill-cap-per-market.md](changes/076-fill-cap-per-market.md) REJECTED. max_fills_mkt N=100/300/1000 on 78 per-file replays (39/39 split): negative in BOTH halves (active_only N=100 TRAIN -171 CI[-280,-68], TEST -846 CI[-2094,-98]; champion N=100 TRAIN -193, TEST -707), worst run barely moves. Nothing shipped; bot.py reverted, main/arms.json untouched (arms 6/14).
- Rejected so nobody retests: per-market fill-count cap (N 100-1000) for active_only and champion.
- SKEPTIC: recompute 076 with per-file replay (rec/1797504921 is truncated gzip, skipped). MANAGER: REJECT.

## 2027-01-01 analyst pass 125 (18:20 UTC)
ROTATION newest = KEEP (run 79 = 1798794535, champion 0 fills). No new rec/result since pass 124 (79 files; run 80 ends ~20:20 UTC). New since then: research pass 63 (no spec), explore 20270101e spread-vs-vol quote filter REJECTED, Manager 15:55 (076 REJECT). No untested spec remains; replaying the same 79 files re-uses spent split halves and open leads (cpc- expiry filter, nfl exclusion for x_fav80, cfb tail cap) still lack n>=100 units. No sweep, no change report. Nothing shipped; bot.py/arms.json untouched (arms 6/14).
- Next testable input = run 80+. SKEPTIC/MANAGER: keep scoring active_only ex single-market outliers.

## 2027-01-01 analyst pass 126 (21:30 UTC)
ROTATION newest = SWITCH (run 80 = 1798814677, champion -8.98, halted -> ACTIVE no_live_active). Run 80: base -9.11 (146), no_live -3.77, active_only -11.70 (101, halted), nla -3.08 (96), champion -8.98 (17, halted), x_fav80 +1.18 (1).
- Rotation candidate: late-game lock favorite (fav_th 0.88/0.92/0.95): [changes/077-late-lock-favorite.md](changes/077-late-lock-favorite.md) REJECTED. TEST +3.3/+6.2/+5.6 (52-57 fills) vs x_fav80 +25.6 on same games; same -5.0 upset tail; it is a threshold tweak of mode=fav, not a new mechanism. No code, arms 6/14.
- Rejected so nobody retests: fav entry threshold 0.88-0.95 with cap 0.99.
- Honest gap: untested never-used mechanisms remain thin (nearly all ideas already in changes/001-076); next pass should look at run 81.
- SKEPTIC: check champion -8.98 in run 80 by market; MANAGER: REJECT 077.

## 2027-01-02 analyst pass 127 (00:20 UTC)
ROTATION newest = SWITCH (run 80 -> ACTIVE no_live_active); already answered by pass 126 (077 REJECTED). No new rec/result since (80 files, newest 1798814677; run 81 ends ~01:55 UTC), no new SKEPTIC/MANAGER item. Replaying the same 79 readable files re-uses spent split halves (multiple-testing); no new mechanism with untested fields. No sweep, no report, nothing shipped; bot.py/arms.json untouched (arms 6/14). Next testable input = run 81.

## 2027-01-02 analyst pass 128 (03:20 UTC)
ROTATION newest = SWITCH (run 81 = 1798834835, no_live_active -0.59 -> ACTIVE x_fav80). New strategy tested: momentum+flow-confirmed earlier favorite entry: [changes/078-momentum-fav.md](changes/078-momentum-fav.md) REJECTED (best-TRAIN variant TEST +26.17 vs x_fav80 +26.93, worst run not better, print-surge filter inert, 56-59 units). Nothing shipped; bot.py/arms.json untouched (arms 6/14).
- Rejected so nobody retests: fav entry at 0.60-0.70 gated by +2-5c/10min mid move and 5-10 prints/10min.
- SKEPTIC: rerun script changes/078-momentum-fav.py; MANAGER: REJECT. Honest gap: new mechanisms essentially exhausted; x_fav80 remains the only positive pooled non-active_only arm.

## 2027-01-02 analyst pass 129 (06:20 UTC)
ROTATION newest = SWITCH (run 81 -> ACTIVE x_fav80), already answered by pass 128 (078 REJECTED, Manager REJECT 03:55). No new rec/result since (run 82 ends ~07:30 UTC); only research pass 65 (no spec) and explore 08:40 (no slice survives) landed. Replaying the same files would re-use spent split halves; no untested mechanism or n>=100 lead remains. No sweep, no report. Nothing shipped; bot.py/arms.json untouched (arms 6/14). Next testable input = run 82.

## 2027-01-02 analyst pass 130 (09:30 UTC)
ROTATION newest = KEEP (run 82 = 1798854972, ACTIVE x_fav80 -2.22 on 4 fills). Run 82: base -23.16 (227, halted), no_live -2.11, active_only -19.91 (92, halted), nla +0.95 (48), champion +0.14 (3). Loss is ONE tennis match: aec-atp-tobsam-stetra -15.02 (75% of active_only; x_fav80 -4.28 of its -2.22, base -2.47), plus nba-orl-det -4.89.
- Tested tennis exclusion for x_fav80: [changes/079-fav-tennis-exclude.md](changes/079-fav-tennis-exclude.md) REJECTED (atp TRAIN +3.1 n7, TEST -4.3 n1; 9 markets total, sign flips; far <100 units). No code, arms 6/14.
- Rejected so nobody retests: sport exclusion (tennis, nfl) for x_fav80 at current n.
- SKEPTIC: rerun per-sport split of x_fav80 per_market; MANAGER: REJECT. Note active_only single-match tail again (same pattern as cfb-usc-miss, nfl bal-cin).

## 2027-01-02 analyst pass 131 (12:20 UTC)
ROTATION newest = KEEP (run 82, x_fav80 -2.22), already answered by pass 130 (079 REJECTED). No new rec/result since (newest 1798854972; run 83 ends ~13:05 UTC); only researcher pass 66 (no spec) landed. Replaying the same 80 files would re-use spent split halves (multiple-testing) and all open leads (cpc- expiry filter, nfl/tennis exclusion, cfb tail cap) still have <100 units. No sweep, no report, nothing shipped; bot.py/arms.json untouched (arms 6/14). Next testable input = run 83.

## 2027-01-02 analyst pass 132 (15:20 UTC)
ROTATION newest = SWITCH (run 83, x_fav80 -4.78 on 1 fill -> ACTIVE no_live). New mechanism tested: pregame-anchor favourite (pregame favourite stays favourite vs comeback favourite): [changes/080-pregame-anchor-fav.md](changes/080-pregame-anchor-fav.md) REJECTED. 81 files 40/41 split: anchor>=0.5 TEST +10.2 (21 fills) vs x_fav80 +18.8 (63); comeback TEST -5.95 (8 fills, sign flips vs TRAIN +0.84). Only ~35 of 139 fav entries have a pregame snapshot => far <100 units. Nothing shipped, arms 6/14.
- Rejected so nobody retests: pregame-anchor gate (>=0.5, >=0.6, <=0.5, <=0.4) on x_fav80 at current n. Revisit only once recordings carry pregame snapshots for >=100 fav entries.
- SKEPTIC: rerun changes/080-pregame-anchor-fav.py; MANAGER: REJECT.

## 2027-01-02 analyst pass 133 (18:50 UTC)
ROTATION newest = SWITCH (run 83 -> ACTIVE no_live), no new rec/result since pass 132 (080 REJECTED). Took top untested spec, research pass 67 price-bucket diagnostic: [changes/081-min-buy-px-floor.md](changes/081-min-buy-px-floor.md) REJECTED. Finding: cheap BUY buckets (<0.35) lose in both halves for no_live/base/nla (no_live <0.20: -6.7%/-5.1% of cost TRAIN/TEST); x_fav80 0.80+ earns +5.4-5.8% of cost both halves. Floor min_bid 0.20-0.65 on no_live improves TEST by +36..+71 (CI excludes 0) but TEST P&L stays -31..-66 (fewer fills, no edge); on active_only it costs -431/-771 TEST; champion sign flips. Ship rule fails. No code, arms 6/14.
- Rejected so nobody retests: min_bid floor 0.20-0.65 on no_live/nla/champion/active_only. Cheap-bucket losses only apply to already-losing arms; do not apply a floor to active_only.
- SKEPTIC: rerun changes/081-min-buy-px.py and 081-price-bucket-diagnostic.py (~6 min each, run from repo root with databranch checkout). MANAGER: REJECT.
