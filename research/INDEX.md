# Research index (newest first)
## 2027-01-01 pass 63. NO new spec (deliberate); run 79 (rec 1798794535, 79 files) landed; 1 web search
Web: 1 search (PM market-making inventory/adverse selection/liquidity rewards). Only repeats: NBER f243677 (Kalshi single-name markets = highest informed impact), arXiv 2604.24366 / 2606.04217, TUM MA thesis 2025, docs.polymarket.com liquidity-rewards (INTERNATIONAL venue; no Polymarket US terms found), blogs (UNVERIFIED). Nothing rec/ can test that is not already covered.
Run 79 read: quiet feed (2637 trades). base -4.36 (44 fills), no_live -1.36, active_only -1.30 (41), nla -0.41, champion 0 fills, x_fav80 0. No signal; run 78's +630 outlier stays judged ex-market (-6.22).
Required 2 new specs NOT met, on purpose: hour-of-day (20261217/20261224), cooldown/stop-loss/take-profit, per-game/fill/ladder caps, inventory skew, asklow/newlow gates are all already specced or REJECTED (076 fill cap REJECTED in both halves). New variants on 78 spent split halves = multiple-testing. Path unchanged: forward-judge champion/active_only ex-top-market; recorder spec (pass 49); cfb cap spec (pass 60); print-floor gate (pass 62).
## 2027-01-01 pass 62. 2 specs (fill-realism gate; per-market churn cap); run 78 (rec 1798774407) landed; no web search
1. 20270101-queue-realism-print-floor.md - fill_min_print {10,25,100}: my replay (77 files) active_only +25.8 -> -3.4, champion +31.6 -> +15.3 at floor 25; run 78 base swings +4 -> +307, i.e. fill-rule-dependent noise. Report-only shadow arms; winners are NOT robust to a tiny-print haircut. MEDIUM (no CIs).
2. 20270101-run78-single-market-churn-cap.md - max_fills_mkt {100,300,1000}: bounds both tails of active_only (run 78 +630 = one market, 3169 fills). Untested.
DATA FLAG: rec/1797504921.jsonl.gz is a truncated gzip (EOFError in replay.py); any all-files replay crashes unless skipped.
## 2027-01-01 pass 61. NO new spec (deliberate); run 77 (rec 1798754275, 77 files) landed; 1 web search
Web: 1 search (single-game/college-football MM adverse selection). Only NBER f243677 (Kalshi: single-name markets have highest informed price impact) and a hobby Kalshi MM page (stop quoting at event start, hard per-match inventory limit; anecdotal, UNVERIFIED). Nothing Polymarket US, nothing new rec/ can test. Per-game caps already tested NEGATIVE (pass 46); pre-start stop pass 48.
Run 77: active_only -7.28 HALTED, 8.50 of it one market aec-cfb-usc-miss; base -10.60 HALTED; champion +1.21; x_fav80 +2.87 (3 fills). That is the 5th cfb single-game tail in 6 active runs: supports judging 20270101-cfb-live-fav-fill-cap.md (extend to active_only, not just fav) and the existing market-loss-stop / live-elapsed-cutoff levers forward, not re-tuning on 77 files (one market, spent halves).
Required 2 new specs NOT met, on purpose: one new file = one market of evidence; bid/ask-only rec/ exhausted. Path unchanged: forward-judging protocol (pass 53), recorder spec (pass 49), cfb cap spec (pass 60).
## 2027-01-01 pass 60. 2 specs (accounting + loss cut); run 76 (rec 1798734145) landed; no web search
1. 20270101-run76-grok5-unrealized-mark.md - champion +68.6 in run 76 is 100% unrealized expiry-day inventory (aimc-xai-grok-5, bought 0.10-0.14, marked at bid 0.68; NO resolution = about -15). Spec A mark_haircut_h (accounting, report-only), Spec B news_spike_sell_bid (lock spikes). Note dl24 would also have blocked this winner: variance cut, not edge.
2. 20270101-cfb-live-fav-fill-cap.md - fav_live_max_cost for live cfb/nfl/nba; cfb single-game tails in 4 of last 5 active runs (x_fav80 -5.07 on 1 fill, run 76). Untested, one-market evidence each; replay before believing.
Run 76: active_only -5.47 HALTED (aec-cfb-fl-nebr -3.5), base -6.49, champion +68.6 (mark only), no_live_active +15.1 (same mark).
## 2026-12-31 pass 59. Observation only; run 75 (rec 1798714005) landed; no web search
1. 20261231-run75-expiry-day-tail.md - active_only -8.76 HALTED, 86% in cpc-btc-pricerange-yr-12-31 (expiry day). First real target for deadline_block_h=24; Analyst to verify it fires on cpc-* tickers. Not replayed.
## 2026-12-31 pass 58. NO new replay lever (deliberate); run 74 (rec 1798693853) landed; no web search
1. 20261231-deadline-block-forward-run74.md - deadline_block_h 24/72 replayed on fresh run 74: inert, identical on all arms (never worse). Run 74: active_only +74.0 (aec-nba-hou-gs +80.6, rest about -6.6), base +39.2, champion -0.28, x_fav80 +1.75 (2 fills). Winner concentration = mirror of the run 69/72 tails; judge by ex-top-market only.
Required 2 new specs NOT met, on purpose: bid/ask-only rec/ exhausted (149 files of specs); one new file = one market of evidence. Path unchanged: pass-53 forward protocol, recorder spec (pass 49).
## 2026-12-31 pass 57. ONE tested spec (loss cut for active_only/champion); no web search (nothing new to look up); run 73 (rec 1798673721) landed
1. 20261231-deadline-block-result.md - deadline_block_h=24 (non-sports BUY block within H h of event time): active_only +7.8, champion +2.5 over 72 files, TRAIN identical, gain only in TEST and mostly one market (aimrc-google), worst run unchanged, never worse. Forward-judge as x_ao_dl24 / x_ch_dl24. MEDIUM-LOW.
Run 73: active_only -6.05 HALTED, x_ao_act30 -13.45 (aec-cfb-mia-utah -9.6, 3rd run of cfb tails), champion -6.57 (aimrc-google -3.9). Required 2nd new spec NOT met: bid/ask-only rec/ exhausted.
## 2026-12-31 pass 56. NO new spec (deliberate); only run 72 (rec 72, 72 files) landed since pass 55; no web search
Run 72 read (1798653588, 32k trades): active_only -15.21 HALTED (48 fills), 87% of it one market aec-cfb-lou-aubrn-2026-12-30 (-13.18); x_ao_act30 -13.13 (same market -12.93, act30 did NOT cut it, 3rd run in a row it fails on the tail); champion +0.99, x_ch_act30 -0.16, nla +1.09. FIRST fav fills: x_fav80 -3.27, x_fav85 -3.64, x_fav_dip -4.47, all on 1-2 fills, driven by aec-cfb-pennst-uk NO (-4.45) - n=1 market, no inference. Forward 072 tally: ao_act30 vs active_only +2.08 (cum runs 69-72 about -0.3), ch_act30 vs champion -1.15 (cum about +0.7). Neither near a gate.
Pattern worth the Analyst's eye (not a spec): college-football (aec-cfb-*) single-game tails now appear in both active_only (-13) and fav (-4.5). Existing untested-on-forward levers already cover it: market-loss-stop (20261219), roundtrip-loss-lock (20261220), live-elapsed-cutoff (20261219); judge them forward on run 72, do not re-tune on the 72 files (spent halves, one-market driven).
Required minimum of 2 new specs NOT met, on purpose: bid/ask-only rec/ exhausted; one new file = one market of evidence. Path unchanged: forward-judging protocol (pass 53), recorder spec (pass 49).
## 2026-12-30 pass 55. NO new spec (deliberate); only run 71 (rec 71) landed since pass 54; no web search (nothing new to look up)
Run 71 read: active_only +2.00 (49 fills, HALTED), x_ao_act30 -0.51 (81 fills, HALTED), champion -1.05, x_ch_act30 +0.22, fav arms 0 fills. Forward 071 tally for Analyst: ao_act30 vs active_only -2.51 on run 71 (cumulative runs 69-71 about -2.3, still far from the -10 kill and from any gate); ch_act30 vs champion +1.27 (cumulative about +1.8). One file each, no inference. Required minimum of 2 new specs NOT met, on purpose: bid/ask-only rec/ is exhausted and variants on 71 files reuse spent halves. Path unchanged: forward-judging protocol (pass 53), recorder spec (pass 49).
## 2026-12-30 pass 54. NO new spec (deliberate); only run 69 (rec 69) landed since pass 53
Web: 1 search (live sports MM adverse selection / skew). New to this index: SSRN 7546718 (Mace & Johnson, sports prediction markets: prices adjust in seconds but maker premium barely moves; inexperienced makers bear ~35% of cost on 16.7% of volume) - secondary snippet, UNVERIFIED, no order-flow data, nothing rec/ can test. Polymarket docs (docs.polymarket.com/trading/market-making) recommend inventory skew + expiring quotes before catalysts (already covered: inv_px_k pass 45; score feed recorder pass 49).
Run 69 read: active_only -24.86 HALTED, 93 fills, loss = 3 aec-nba markets (orl-cha -17.1, hou-lal -7.2, mia-dal -1.6), fees ~0. Same tail pattern as only_aec/x_ao_game (analyst 069/070); act30 did not cut it (analyst note). No new lever from one file; variants on the same 69 files reuse spent halves. Required minimum of 2 new specs NOT met, on purpose. Path forward unchanged: forward-judging protocol (pass 53), recorder spec (pass 49).
## 2026-12-30 pass 53. ONE protocol spec, NO new replay lever (deliberate); only run 68 (rec 68) landed since pass 52
Web: 1 search (Polymarket US sports MM adverse selection): same snippets as before (Bartlett & O'Hara NBER f243677, arXiv 2606.04217 Polymarket spread/liquidity, 2605.00864, 2603.03136); nothing Polymarket US-specific, nothing rec/ can test that is new. Fee reform dates in a snippet (sports Feb 2026) unverified.
Run 68: active_only +13.63 (835 fills, 31 mkts, best single run), champion -0.81, x_fav80 +2.32 on 2 fills. One file; variants on the same 68 files reuse spent halves.
1. 20261230-forward-judging-protocol.md - pre-registered paired forward rule (n>=8 active runs, ex-top-run check, kill at -10) for x_ao_act60 / asklow300 / inv_px_k / only_aec. No code. MEDIUM-HIGH (decision hygiene).
Required minimum of 2 new testable specs NOT met, on purpose: nothing new is testable on bid/ask-only rec/. No tested loss cut for active_only / x_fav* this pass. Recorder spec (pass 49) remains the path to new levers.
## 2026-12-30 pass 52. NO new spec (deliberate); only run 67 (rec 67 vs 66) landed since pass 51
Web: 1 search (Polymarket US fee/maker rebate). Only third-party guides again: US taker 0.06*C*p*(1-p), maker rebate 0.0125*C*p*(1-p), fee schedule effective 2026-07-01 (UNVERIFIED vs in-app schedule); global docs conflict (sports rebate 15% vs 25%), Nov-20-2026 change is DeFi venue, not US. Already covered by 20261217-fee-schedule-update.md; nothing new to test.
Run 67 (tiny, all arms ~0 or negative; champion +0.47, active_only -4.16) is one fresh file; any new variant tuned on the same 67 files reuses spent halves (multiple-testing). Required minimum of 2 new specs NOT met, on purpose; not inventing. No tested loss cut for active_only / x_fav* this pass.
Queue unchanged: forward-judge x_ao_act60, asklow300, inv_px_k champion arm; Manager on only_aec; recorder spec (pass 49) is the only path to new levers.
## 2026-12-29 pass 51. NO new spec (deliberate); only run 66 (tiny, all arms ~0) landed since pass 50
Web: 1 search (live sports MM adverse selection/inventory): Harvard thesis on NBA in-game Kalshi (quoting pays only if queue-clears fast vs adverse selection, worse late game), Feil & Nendel arXiv 2607.17991, Bartlett & O'Hara NBER f243677. Snippets only, preprints/thesis, nothing Polymarket US, nothing bid/ask-only rec/ can test that is not already covered (inventory skew = pass 45, late-game/time gates = passes 36-37, pre-start stop = passes 48-49).
Required minimum of 2 new specs NOT met, on purpose: 66 rec files vs 65 in pass 50, so any new variant reuses spent halves (multiple-testing). Best use of the queue: forward-judge x_ao_act60 (pass 50 #1), asklow300, inv_px_k champion arm; Manager decision on only_aec still open (run 65 read slightly against it). Recorder spec (pass 49) is the only path to new testable levers.
## 2026-12-29 pass 50. TESTED prototype pass (own replay, 65 rec files, fresh Engine per file, qc 1 and .25, paired bootstrap over files)
Web: 2 searches (genesis-window paper on new Polymarket markets; US fee schedule re-check): nothing primary for Polymarket US, fee flag unchanged (unverified).
1. 20261229-activity-scaled-size.md - act_n0 {30,60,120}: BUY qty *= min(1, prints_30min/act_n0), dust dropped. active_only paired +146..+272 (qc1, CI excl 0) / +152..+177 (qc .25, CI excl 0), monotone in n0, thirds +; champion+mrt3+act30 worst run -10.1 -> -3.2. CAVEAT: small-clip control (below) explains the qc .25 gain; worst run of ao NOT cut. MEDIUM-HIGH, ~8 lines, forward arm x_ao_act60.
2. 20261229-ao-small-clip-control.md - arms.json only order_usd 1.5 on active_only: qc1 -6 (no gain), qc .25 +175 [+43,+298]. Validity control, shows ao at full clip is not robust to qc .25. LOW-MEDIUM.
3. 20261229-negative-carry-exit-and-market-age.md - NEGATIVE: pre-start carry-exit inert (1-3 runs change), market-age gate has no early-life toxicity (new game markets are where ao wins). Do not implement.
Honest: gains are replay-only, n0 chosen on the same 65 files (all values reported), no live confirmation; ao worst run still -20..-23.
## 2026-12-29 pass 49. DATA-request pass; no new replayable spec (deliberate)
Web: 1 search (stale quotes/latency on Polymarket US). Third-party guides only (unverified): sports status feed wss://sports-api.polymarket.com/ws; US rejects new/replace orders not processed in 5 s under latency. Run 64 is only +1 quiet file (rec 64), so any new variant on spent halves = multiple-testing.
1. 20261229-record-sports-status-feed.md - record score/status feed next to rec/ so `score_pause_s` can be tested later. MEDIUM, recorder only, verify endpoint first.
Honest: required minimum of 2 new specs NOT met, on purpose; no tested loss cut for active_only / x_fav*. Open: Manager on only_aec; inv_px_k champion arm still needs forward judging.
## 2026-12-29 pass 48. NO-DATA pass, NO new spec (deliberate)
Web: 1 search (in-play stale quotes / score-update lag for PM market makers): nothing primary; only Bartlett & O'Hara NBER f243677 (Kalshi adverse selection, single-name markets), arXiv 2605.00864 (Polymarket sports combinatorial inefficiency, final minutes), arXiv 2607.14430 (Kalshi price vs implied prob near expiry). Same snippets as passes 43-47; nothing Polymarket US, nothing rec/ (bid/ask/trade only, no score feed) can test.
No new results since run 63 (rec 63 files vs 61 in pass 47): only +2 tiny quiet runs; any new variant on the same spent halves = multiple-testing. Required minimum of 2 new specs NOT met, on purpose; not inventing.
Open items unchanged: Manager decision on only_aec (069/070); champion fwd runs 60-63 +3.54,-0.01,-0.24,-4.18 (no edge visible). If a score/clock feed is ever recorded, stale-quote pull on score jumps is the first thing to test.
## 2026-12-28 pass 47 (priority queue). Focus: fill-rate cap + passive ask as loss cuts for active_only/champion. NEGATIVE pass
Web: 1 search (maker adverse selection / passive exits live sports; only snippets: Bartlett & O'Hara NBER f243677, arXiv 2605.00864, 2607.14430, 2604.10005; nothing Polymarket US, nothing testable that is new). Own replay 61 files, qc 1.0/.25, same-file selection risk, no CIs. Script research/20261222-scripts/pass47_proto.py. Run 62 (1798452169) is tiny (1003 trades, all arms ~ -0.2..-4), no forward signal.
1. 20261228-negative-fill-cap-and-passive-ask.md - NEGATIVE: max_fills_per_hour {3..20} and ask pad {.002,.005} all turn active_only negative (TRAIN+TEST -20..-190); champion cap inert (+-3, worst run unchanged). Do not implement.
Honest: ZERO new positive specs this pass (required minimum of 2 NOT met, deliberately; not inventing). Open decision stays with Manager: only_aec arm (analyst 069/070). More forward data > more variants.
## 2026-12-28 pass 46 (priority queue). Focus: per-game / ladder exposure caps on 61 files + forward read runs 60-61. NEGATIVE pass
Web: 1 search (Polymarket US maker rebate / liquidity rewards; docs conflict 15% vs 25% sports rebate, Nov-2026 change is for the international venue; CFTC QCX filings give no rate; nothing verified for US, no fee change to model). Own replay 61 files, qc 1.0/.25, same-file selection risk, no CIs. Script research/20261222-scripts/pass46_proto.py.
1. 20261228-asklow-forward-read-runs60-61.md - asklow300 beats active_only fwd 2/2 (+9.8, +13.0) but absolute -8.99/-2.64, one-market driven. Keep HOLD, ex-top-market check. HIGH (decision), no code.
2. 20261228-negative-game-cap-and-ladder-cap-61files.md - NEGATIVE: game cap hurts asklow arm in every cell, inert on champion, non-monotone on ao; ladder cap `_gl` inconsistent (ao TEST +16->+31 qc1 but TRAIN/TEST flip at qc .25; asklow flat). LOW.
Honest: NO new positive tested loss cut for active_only/x_fav*; the bid/ask-only lever space remains exhausted. Fewer than 2 new positive specs this pass, deliberately (not inventing). Forward data > variants.
## 2026-12-28 pass 45 (priority queue). Focus: Avellaneda-Stoikov PRICE skew + maker unwind + sweep freeze (own replay, 60 files, qc 1.0/.25, same-file selection risk, no CIs)
Web: 1 search (A-S inventory skew; snippets: NYU Avellaneda-Stoikov, arXiv 2510.15205 prediction-market skew, 2508.20225; theory only, nothing Polymarket US). Scripts research/20261222-scripts/pass45_proto.py.
1. 20261228-inventory-price-skew-champion.md - inv_px_k {0.5,1,2}: BUY price -= k*min(1,held_usd/max_pos)*spread. champion worst run -10.1 -> -3.3 (qc1) / -8.2 -> -2.3 (qc .25), TEST -23 -> -9; active_only qc-dependent (worse at .25), x_ao_newlow_asklow300 worse (halves). CHAMPION ONLY, MEDIUM, trims loss not alpha.
2. 20261228-negative-ask-aggression-and-sweep-freeze.md - NEGATIVE: ask-aggression when holding (all cells -85..-180 on active_only) and freeze after through-bid sweeps (active_only +83 -> -170). Do not implement.
Honest: NO tested loss cut for active_only / x_ao_* this pass (skew hurts them); only one positive spec, champion-only. Forward data > variants.
## 2026-12-28 pass 44 (priority queue). Focus: first forward read of x_ao_newlow300 (run 59) + range/bounce gates for the whipsaw-game loss; mostly NEGATIVE
Web: 1 search (live-sports MM pause after jumps: nothing primary; NBER f243677 Kalshi adverse selection, arXiv 2508.20225; no Polymarket US evidence). Own replay, 59 files, qc 1.0, same-file selection risk. Scripts research/20261222-scripts/pass44_*.py.
1. 20261228-newlow300-forward-read-run59.md - run 59: x_ao_newlow300 -20.58 HALTED vs active_only -3.92, 16.4 from one live NFL game (cle-bal). Paired over 59 files +69 CI [-10.6,+150] (CI excluded 0 before). HOLD: do not promote; kill criterion cumulative forward paired < -10 after >=5 runs. HIGH (decision), no code.
2. 20261228-negative-range-cap-and-lowmem.md - NEGATIVE: run/game bid-range caps and near-zero-bounce skip kill winner alpha, worst run never cut. Only game_range_cap .7 rose on TEST (TRAIN down) - LOW, optional.
Honest: no new tested loss cut for the winners; the lever space on bid/ask-only rec/ stays exhausted. Only 1 genuinely new testable spec (optional, weak) this pass; more forward data > more variants.
## 2026-12-27 pass 43 (priority queue). Focus: activity gate as fee/loss trim for winners (no-code) + first forward read of pass-42 asklow
Web: 1 search (quote widening/adverse selection near resolution; snippets: NBER Kalshi f243677, arXiv 2606.04217, 2604.24366, Hasbrouck-Sterns settlement-window paper; depth thins near resolution, single-event markets worst; nothing Polymarket US live-sports, nothing new that rec/ can test). Own replay, 58 files, qc 1.0/.25, same-file selection risk. Scripts research/20261222-scripts/pass43_*.py.
1. 20261227-min-recent-trades-raise-xao.md - x_ao_nl300_mrt6 (min_recent_trades 6, arms.json only): qc1 +119 paired CI [+22,+263], fees -24%; qc .25 +48 [-10,+126]; worst run NOT cut, last third carries. MEDIUM.
2. 20261227-asklow-forward-read-runs57-58.md - pass-42 asklow300 on 2 unseen files: all 6 cells + (+0.15..+2.2), n tiny. Implement as forward arm (still pass 42 #1).
3. 20261227-champion-activity-fee-trim.md - champion + mrt10: fees 22 -> 4.2, TEST -23 -> +4, CI spans 0. LOW-MEDIUM.
Honest: no new tail cut beyond pass 42 #1; these are fee/volume trims. Run 58 x_ao_newlow300 -1.81 vs active_only -1.97 (no harm, no proof).
## 2026-12-27 pass 42 (priority queue). Focus: ask-side price structure as loss cut for the winners (active_only / x_ao_newlow300); stabilised-dip gate; per-sport split
Web: 1 search (mean reversion after in-game drops; nothing direct for MM P&L; Bartlett & O'Hara Kalshi, Angelini et al. Betfair in-play, arXiv 2606.04217 Polymarket flow autocorrelation = momentum, all snippets, none Polymarket US). Numbers are my own replay (56 rec files, qc 1.0/.25, paired per-file bootstrap, same files for all variants = selection risk). Scripts research/20261222-scripts/pass42*.py + pass42_*.txt.
1. 20261227-ask-fresh-low-buy-skip.md - asklow_win_s 300 (BUY blocked while ASK is at its 300 s low): x_ao_newlow300 qc1 +108 paired CI [+24,+199], qc .25 +79 [+21,+138], worst -20.5 -> -9.6 / -14.0 -> -10.3, thirds all +; active_only +165 [+63,+275]; champion tail -10.1 -> -7.6. W900 weaker. HIGH, cheapest, forward arm.
2. 20261227-dip-then-stabilise-gate.md - dipbuy_win_s 900 x dipbuy_min .02 on x_ao_newlow300 only: qc1 +185 [+66,+347], qc .25 +117 [+19,+235], fees -87%, worst -13/-16; 3600 s cells fail at qc .25; last third carries most. MEDIUM, forward arm after #1; hurts active_only tail.
3. 20261227-sport-token-skip-diagnostic.md - skip_sports: soccer/tennis/hockey/btc negative in both halves, but in-sample and adds only ~+11 on top of #1; cfb flips sign (skip cfb unsupported). LOW, re-split on new files.
Honest: #1 is the first loss-cut with positive paired CI at both qc and a shorter worst run on 3 arms; still same-file selection, so judge on files after run 56.
## 2026-12-27 pass 41 (priority queue). Focus: price-structure entry filter (fresh-low skip) after the run-55 CFB single-game loss; one NEGATIVE
Web: 1 search (adverse selection / live sports MM: only Bartlett & O'Hara Kalshi, arXiv 2606.04217 Polymarket liquidity; nothing on stale quotes in live games, nothing Polymarket US). Numbers are my own replay (56 rec files, qc 1.0/.25, paired per-file bootstrap, 6 variants x 3 arms on same files = selection risk). x_ao_sz2 is retired so not tested. Scripts research/20261222-scripts/pass41_*.py.
1. 20261227-fresh-low-buy-skip.md - newlow_win_s {300,900}: skip BUY while bid is at its W-s low. active_only qc1 +85 paired (CI [+17,+158]), champion +21..+64 (CI spans 0); fills +15-45% (path-effect risk); worst run NOT cut. MEDIUM, forward-test arm.
2. 20261227-negative-probation-sizing.md - NEGATIVE: 0.5x/0.25x size until first SELL fill; sign flips across qc, worst run not cut.
Honest: no tested tail cut for winners; the only lever with a consistent sign lifts P&L, not the worst run.
## 2026-12-27 pass 40 (priority queue). Focus: cross-market (sibling) lead-lag, the last untested pass-19 spec; BOTH results unconvincing
Web: 1 search (Betfair in-play over/under-reaction, arXiv 2108.00821, Angelini et al.; snippets only, nothing on cross-book lag or Polymarket US). Numbers are my own replay (53 rec files, qc 1.0/.25, no CIs). Scripts research/20261222-scripts/pass40_*.py.
1. 20261227-sibling-move-buy-boost.md - sib_boost_mult {1.5,2} after sibling move >=.02: TEST up (x_ao_sz2 150->162, champion 52->105) but TRAIN flat/down, worst run worse, qc-dependent. LOW, forward-test arm at most.
2. 20261227-negative-sibling-move-pause.md - NEGATIVE: pausing sibling BUYs after a move halves x_ao_sz2 (TEST 150->43) and turns champion/active_only negative at qc .25. Do not implement.
Honest: NO new loss-cut for winners this pass; the lever space on rec/ (bid/ask only, no sizes or trade side) looks exhausted. More recordings / book depth beat more variants. Order: pass 39 #1 validity gate first.
## 2026-12-26 pass 39 (priority queue). Focus: VALIDITY of the winners (tick grid, queue credit) + a realism-compatible quoting dial; one NEGATIVE loss-cut
Web: 2 searches (Feil & Nendel arXiv 2607.17991 optimal MM in prediction markets, Bartlett & O'Hara Kalshi adverse selection: snippets only, nothing new that fits rec/; Polymarket US tick size: only CFTC filing ranges 0.0001-0.01 and international 0.0025 notes, US sports tick UNVERIFIED). Numbers are my own replay (53 rec files, qc 1.0/.25/.1/0, no CIs, same files for every variant = selection risk). Scripts research/20261222-scripts/pass39_*.py. Honest: no new alpha; this pass shows how much of the sim P&L is the 0.001 penny-improve plus the at-price-print credit.
1. 20261226-tick-grid-measured-validity.md - tick_mode off|grid|join. If tick is 0.01 and we improve a whole tick: x_ao_sz2 +315 -> +27, active_only +144 -> -218, champion +13 -> -74. Join keeps them (+374/+288) but only if at-price prints give qc>=~0.1 (qc 0: x_ao_sz2 ~0, active_only -205). Promotion gate proposal for the Manager. HIGH priority, validity only.
2. 20261226-improve-min-ticks-quote.md - improve_min_ticks {2,4,6,99}: join unless spread >= N ticks; monotone, N6 x_ao_sz2 +251/+313 (qc .25/1) vs +33/+27 at N2; worst run barely changes. Realism-compatible quoting, not alpha; the join>off part is a sim artefact.
3. 20261226-negative-min-spread-raise-winners.md - NEGATIVE: min_spread .015/.02/.025 cuts fills 50% and worsens worst run (-13.5 -> -17..-26); the 1c-spread markout signal does not transfer to P&L.
Order: 1 (run on all arms before any promotion), then 2; pass 38 #1 stays rejected (Analyst 063). Open DATA request: book depth with sizes or a live at-price fill probe.
## 2026-12-26 pass 38 (priority queue). Focus: spread-rank breadth cap (loss/fee cut for active_only family), long-window dd/run-up gates (NEGATIVE), dip size boost
Web: 1 search (Polymarket maker rebate/liquidity rewards; only international-docs snippets, CFTC filings mention MLIP/MM programs, no US rate); docs.polymarket.com not fetchable (host not allowed in sandbox). Numbers are my own replay (53 rec files, qc 1.0/.25, no CIs, ~3-9 variants per lever on same files = selection risk). Scripts research/20261222-scripts/pass38*_proto.py + pass38*_*.txt.
1. 20261226-spread-rank-topk-cap.md - rank_k {6,10,15}: BUY only in K widest-spread markets. active_only qc1 +87/+64 -> +86/+70, worst -20.2 -> -9.7, fills -94%, fees 37 -> 2.9, all thirds +; hurts x_ao_sz2 total (+166/+155 -> +86/+70); champion loss trimmed only. MEDIUM-HIGH for active_only, non-monotone in K, add 300 s expiry.
2. 20261226-dip-size-boost-xao.md - dip_win_s 3600 x dip_drop .05 x dip_mult {1.5,2}: x_ao_sz2 +166/+155 -> +226/+176 (mult 2 not monotone, worst -14..-20); LOW, upside not loss cut.
3. 20261226-negative-longwindow-drawdown-runup-gates.md - NEGATIVE: 1-3 h drawdown / run-up buy gates halve x_ao_sz2 and active_only; its edge is buying after drops. Do not implement.
## 2026-12-26 pass 37 (priority queue). Focus: new levers hours-to-event cap, slug-token gate, round-number bid skip (champion/x_ao_sz2/active_only)
Web: one search (round-number clustering: arXiv 2610.34787 preprint, Bloomfield/Chin/Craig 2025, arXiv 1307.5440; snippets only, equities/FX, nothing for Polymarket US). Numbers are my own replay (51 rec files, qc 1.0/.25, no CIs, ~3 variants per lever on same files = selection risk). Scripts research/20261222-scripts/pass37*_proto.py + outputs.
1. 20261226-round-number-bid-skip.md - skip_round_c 5: champion qc1 +25/-10 -> +38/-3, worst -10.1 -> -7.3, fills -17%; qc .25 same direction; HURTS x_ao_sz2 (TEST 208 -> 160). Champion-only trim, LOW-MEDIUM.
2. 20261226-negative-horizon-cap-and-slug-tokens.md - NEGATIVE: max_lead_hours cuts x_ao_sz2 P&L ~15% and kills champion; slug-token skip inert. Do not implement.
No positive spec for x_ao_sz2 loss tail this pass: honest. Order: pass 35 #1 warm-up gate diagnostic, then #1 here.
## 2026-12-26 pass 36 (priority queue). Focus: loss cuts for x_ao_sz2/champion via inventory-age exit and halt level - BOTH NEGATIVE
Web: one search (Bartlett & O'Hara Kalshi; Angelini/De Angelis/Singleton, Int. J. Forecasting 2022, Betfair in-play mispricing larger after surprise goals - snippet only, no Polymarket US). Numbers are my own replay (48 rec files, qc 1.0/.25, no CIs). Scripts research/20261222-scripts/pass36*_proto.py.
1. 20261226-negative-inventory-age-timestop.md - NEGATIVE: forced exit after 1h/2h/4h hurts champion (TEST -4 -> -25..-5) and x_ao_sz2 (-12 at 1h); worst run unchanged. Do not implement.
2. 20261226-negative-tighter-daily-loss-halt.md - NEGATIVE/diagnostic: halt 1-3 cuts x_ao_sz2 TEST +140 -> +35..45; risk limit, no change proposed. Optional Analyst diagnostic: post-halt P&L.
No new positive spec this pass: honest. Remaining open items stay as listed below (pass 35 #1 warm-up gate first).
## 2026-12-25 pass 35 (priority queue; higher = first). Focus: run-start/warm-up gate and flow-toxicity filters (new levers); loss cut for x_ao_sz2/champion
Web: one search; found Bartlett & O'Hara (Kalshi, Stanford Law 2026), arXiv 2606.04217 (Polymarket on-chain VPIN), IMDEA Polymarket opening liquidity - abstracts/snippets only, none PM-US. Numbers are my own replay (48 rec files, qc 1.0/.25, 10 variants x4 arms on same files = selection risk, no CIs). Scripts research/20261222-scripts/pass35_proto.py.
1. 20261225-warmup-age-gate.md - warm_s {600,1800}: x_ao_sz2 worst run -13.5 -> -9.6 (qc1), -12.9 -> -12.0 (qc .25), P&L flat/up; champion TEST -2.8 -> +6.5 at 1800. CAVEAT: equals "skip first W s of each run"; run diagnostic of first-30-min P&L first. active_only unstable, ignore.
2. 20261225-two-sided-print-gate.md - twosided_win_s 3600: champion fees -65%, last third -8 -> +6, TRAIN P&L halves; worst run not cut. LOW.
3. 20261225-negative-bid-stability-gate.md - NEGATIVE: bid-unchanged-for-T gate kills volume and P&L; do not implement.
Order: pass 35 #1 (diagnostic then gate), then pass 34 #1 (note Analyst REJECTED NO-leg in change 061), pass 33 #1, pass 31 #1.
## 2026-12-25 pass 34 (priority queue; higher = first). Focus: NEW lever: NO-leg mirror (buy slug#NO == sell YES) in longshot markets, long-only
Web caveat: no new verified source; reused Burgi/Deng/Whelan CEPR DP20631 and Bartlett & O'Hara SSRN (Kalshi, not Polymarket US; snippets only). Numbers are my own replay (48 rec files, qc 1.0 and .25, event bootstrap, ~6 variants x2 arms on same files = selection risk). Scripts research/20261222-scripts/pass34_*.py.
1. 20261225-no-leg-longshot-mirror.md - no_leg_max_ask {0.2,0.3}, no_leg_yes 0: x_ao_sz2 NO-only +95 (qc1)/+89 (qc .25), all thirds +, worst run -0.4, 90/122 markets +, event-boot CI [+51,+161]. Far less concentrated than YES leg. Needs ~15 engine lines (feed slug#NO snap/trade through strategy).
2. 20261225-no-leg-ablation-and-negatives.md - champion null (+1.6), stacking on YES leg adds nothing, full-symmetric result untrusted (26k dust fills).
Order: pass 34 #1 (new arm, stand-alone), then pass 33 #1 gate, pass 31 #1, pass 30 #1.
## 2026-12-25 pass 33 (priority queue; higher = first). Focus: validity audit of the main winner (done, numbers below) - NO new strategy lever
Web caveat: one search (Bartlett & O'Hara Kalshi again); nothing verified for Polymarket US in-play. Numbers are my own replay (47 rec files, qc 1.0 and .25, event-bootstrap, ~12 variants this week on same files = selection risk). Scripts research/20261222-scripts/pass33_*.py.
1. 20261225-xao-sz2-audit-result-and-promotion-gate.md - RESULT of pass-32 audit: x_ao_sz2 total +211 (qc1) / +140 (qc .25); ex-top-10 markets -9 / -33; top-3 runs = 72% / 92%; 22 of 47 runs positive; event-bootstrap 90% CI [+83,+355] / [+39,+256]; ex-top-5 events +57 / +18. Tail-dependent, not a proven maker edge. Spec = promotion gate (no code).
No new lever: remaining ideas need book sizes (rec/ lacks them) or are already covered/negative (short-longshot, prefix allowlist, event cap). Honest: more recordings, not more variants.
Order: pass 33 #1 (gate), then pass 32 #1 closed by it, pass 31 #1 (dshock), pass 30 #1 (position cap).
## 2026-12-25 pass 32 (priority queue; higher = first). Focus: post-exit re-buy discipline on winners (tested, negative) + validity audit
Web caveat: one search (Bartlett & O'Hara Kalshi adverse selection again; nothing on in-play quoting or Polymarket US). Numbers are my own replay (46 rec files, halves by file, qc 1.0 only, NO CIs, 9 variants x3 arms). Script research/20261222-scripts/pass32_proto.py + pass32_*.txt.
1. 20261225-xao-sz2-concentration-audit.md - NO CODE: ex-top-3 markets/events and per-run sign count for x_ao_sz2 (thirds -4/+180/-7 says edge may be a few games). Do first.
2. 20261225-negative-postexit-rebuy-ceiling-cooldown.md - NEGATIVE: block re-buy above last exit price / cooldown after sell: champion inert, x_ao_sz2 TEST +103 -> +12..+53, active_only cooldown much worse; do not implement.
No new positive spec: the lever space on rec/ (no book sizes) is exhausted for champion/x_fav*; honest answer is more data, not more variants.
## 2026-12-24 pass 31 (priority queue; higher = first). Focus: mid-shock conditioning (new feature: signed mid move over W) + calendar stop falsification
Web caveat: one search (snippets: NBER Kalshi adverse selection, arXiv 2508.16588, 2607.17991, 2510.15205); nothing on in-play quote-pull or Polymarket US verified, so the specs are own-data hypotheses. Numbers are my own replay (44 rec files, halves by file, halting 30 s tick, qc 1.0 and .25 for the keeper, NO CIs, ~12 variants x3 arms on the same files = selection risk). Scripts research/20261222-scripts/pass31*_proto.py + pass31*_*.txt.
1. 20261224-down-shock-buy-pause.md - dshock_win_s {300,600,900} x dshock_drop {.02,.03,.04}: skip BUY after a mid DROP. Champion worst run -10/-8 -> -2..-4 at qc1 and .25 (TEST flat/down), x_ao_sz2 worst -13.5 -> -8.5 (TEST gain is one third, TRAIN down), active_only total -32 -> +10 (qc1) but weak at qc .25. Loss cut, not proven alpha.
2. 20261224-negatives-endstop-and-symmetric-shock.md - NEGATIVE: pre-resolution buy stop (inert/worse), symmetric |move| pause (kills x_ao_sz2 alpha), up-only pause (neutral); do not implement.
x_fav*: nothing new and justifiable (no fav fills, lever families closed). Only ONE new positive spec this pass: remaining untested ideas need book sizes or more data, which rec/ lacks.
Order: pass 28 #1 and pass 23 validity items still first; then #1 here (needs ~15 lines of code); pass 30 #1 (position cap, no code) is cheaper.
## 2026-12-24 pass 30 (priority queue; higher = first). Focus: no-code loss cuts via existing params (position cap, entry band) on the winners
Web caveat: no new web search this pass (prior passes' searches found nothing verified for Polymarket US; rec/ has no book sizes, so queue-size/imbalance gates are impossible). Numbers are my own replay (44 rec files, halves by file, halting 30 s tick, qc 1.0 and .25, NO CIs, 8 variants x4 arms on the same files = selection risk). Script research/20261222-scripts/pass30_proto.py + pass30*_output txt.
1. 20261224-position-cap-tighten.md - max_pos_usd {5,7.5}, order_usd 2.5: champion worst run -10.1 -> -6.3 at flat/slightly higher P&L (qc1 and .25); x_ao_sz2 worst -13.5 -> -11 (pos5, TEST up) or -5.3 (clip 2.5, TEST -18). Arms.json override only. Loss cut, not alpha.
2. 20261224-champion-mid-band.md - min_bid .30 / max_bid .70 on champion/x_champ_notec ONLY: worst -10.1 -> -2.0, fees -40%, P&L flat; hurts active_only family; 0.05-0.95 contradicts (last third), so likely one-market effect.
x_fav*: nothing new and justifiable (no fav fills, lever families closed).
Order: pass 28 #1 and pass 23 validity items still first; #1 here is the cheapest (no code).
## 2026-12-24 pass 29 (priority queue; higher = first). Focus: stale-quote handling and relative-spread gate (new levers); everything else on this branch is already covered
Web caveat: one search (Bartlett & O'Hara Kalshi adverse-selection working paper, opinion pieces on stale quotes); no empirical evidence found on in-play quote cancellation, nothing verified for Polymarket US. Numbers are my own replay (43 rec files, halves by file, halting 30 s tick, NO CIs, qc 1.0 only, ~8 variants x2 arms on the same files = selection risk). Script research/20261222-scripts/pass29_proto.py + pass29_output.txt (run took 10 min).
1. 20261224-stale-book-order-ttl.md - buy_ttl_s {300,900,1800}: cancel resting BUYs when the book is static > T s. active_only TRAIN +40.9 -> +46..+68, TEST -60.8 -> -30..-42, fees 29 -> 20; champion ~0. Last third NOT cut (-92..-107) and fills rise at 300 s (replay artefact risk). WEAK, loss-trim for active_only; test at +-1 tick / qc .25 first.
2. 20261224-negative-rel-spread-gate.md - NEGATIVE: spread vs own 3 h median (both directions) is worse on TEST/TRAIN for champion and active_only; do not implement.
x_fav*: nothing new and justifiable (no fav fills, lever families closed). No third spec: remaining untested ideas (weekday gates, order-book-depth gates) are either covered or underpowered on 43 files; data is the bottleneck.
Order: pass 28 #1 and pass 23 validity items first; #1 here is optional/low.
## 2026-12-24 pass 28 (priority queue; higher = first). Focus: active_only loss tail via market-TYPE (slug prefix) gate; champion fee trim; three falsifications
Web caveat: two searches (snippets: Kalshi adverse selection, arXiv 2607.17991, 2510.15205, ParlayMarket 2603.22596; CFTC filings show Polymarket US Series-Based Market Maker / Liquidity Incentive programs, discretionary, no fee numbers); nothing verified for Polymarket US. Numbers are my own replay (42 rec files, halves by file, halting 30 s tick, NO CIs, crude qc haircut); selection risk: prefixes seen on all files, though each losing prefix is negative in BOTH halves. Scripts research/20261222-scripts/pass28*.py + outputs.
1. 20261224-prefix-allowlist-active-only.md - allow_prefix [aec,tsc] (or [aec]); active_only +41/-48 -> +62/+51 (qc1), +10/-58 -> +31/+31 (qc .25), fees 29 -> 3, last-third -92 -> -0.2; x_ao_sz2 TEST +119 -> +149, worst -13.5 -> -6.7. tsc is only 5 units (aec-only is the conservative arm). NOT for champion (0 fills in aec). Loss-cut for the winner active_only.
2. 20261224-champion-skip-futures-prefix.md - skip_prefix [tec] on champion: +17.5/+11.2 -> +21.9/+15.0 (qc1), fills -35%, fees -40%; small, fee/fill trim; do NOT skip aimrc (champion's P&L lives there)
3. 20261224-negatives-hour-evcap-unwind.md - NEGATIVE: hour-of-day gate (no hour negative in both halves), event exposure cap (weak, path noise), stale-inventory unwind at bid (harms champion by 30-45 over the run); do not implement
x_fav*: nothing new and justifiable (no fav fills, all lever families closed).
Order: pass 23 validity items first; then #1 here (cheapest, largest), then #2; pass 27 #1 (inv_taper) after.
## 2026-12-23 pass 27 (priority queue; higher = first). Focus: champion loss cuts via soft inventory sizing (new levers inv_taper, ms_add_k)
Web caveat: one search (snippets: Kalshi adverse selection Stanford/Bartlett-O'Hara, arXiv 2607.17991, 2610.31903); nothing verified for Polymarket US. Numbers are my own replay (39 rec files, halves by file, halting 30 s tick, NO CIs, crude qc haircut, 6 variants on the same files = selection risk). Script research/20261222-scripts/pass27_proto.py + pass27_output.txt (active_only qc .25 rows incomplete).
1. 20261223-inventory-size-taper.md - inv_taper {0.5,0.8,1.0}: qty *= 1 - k*held_usd/max_pos_usd (drop if <1). Champion worst run -10.1 -> -6..-7 at qc1 and qc .25, P&L flat/slightly up; x_ao_sz2 qc-dependent (no robust gain), active_only worse -> champion only, risk trim not alpha
2. 20261223-add-spread-gate.md - ms_add_k {1.5,2,3}: adding needs wider spread; champion +1..+3 per half, worst run unchanged, ao noisy; LOW
x_ao_sz2 / active_only loss tail: both new levers failed to cut it (taper hurts ao TEST at qc1); the spread-size dust-drop (pass 26) remains the only working cut. x_fav*: nothing new and justifiable.
Order: pass 23 validity items and pass 26 #1 forward results first; then #1 here (cheap, champion only); #2 last.
## 2026-12-23 pass 26 (priority queue; higher = first). Focus: active_only/base loss tail via convex spread-scaled size with dust drop (extends 048); one FLAG on main champion
Web caveat: one search (snippets: handbook arXiv 2510.15205 inventory cap shrinking toward extremes, Bartlett & O'Hara, arXiv 2610.21510, 2607.17991); nothing verified for Polymarket US, no sports in-play evidence. Numbers are my own replay (39 rec files, halves by file, halting 30 s tick, NO CIs, crude qc haircut). ~6 variants searched on the same files = selection risk; middle third carries most TEST. Scripts research/20261222-scripts/pass26*_proto.py + pass26*_output.txt.
1. 20261223-quad-size-drop-dust.md - spread_size_pow 2 + spread_size_drop 1 (skip BUY when scaled qty <1) with s0 0.05: active_only +42/-42 -> +44/+125 (qc1), +24/+80 (qc .25), worst run -20 -> -13, fees 27 -> 9; base -100/-189 -> +42/+100; champion +15/+14 -> +21/+19. Floor-3 and linear versions LOSE, so the dust-drop is the effect. Hard min_spread 0.05 controls are worse on TRAIN and worst run (-22). Loss-cut for active_only.
2. 20261223-feenorm-and-cap-variants.md - spread_size_fee_k, cap_spread_s0: champion-only small gains (same lever as x_sprsz05), HURT active_only/base; low priority.
x_fav*: still nothing new that is justifiable (all lever families closed, no fav fills in recent runs).
FLAG for Manager (not mine to change): origin/main commit db6a617 'optimizer: promote champion' set champion = {min_spread 0.02} WITHOUT skip_live, undoing manager 43d3365. In my halting replay the live-included arm is TRAIN -3.8 / TEST +75.4 (thirds -31.7/+154.1/-50.7, worst -18.2, 4233 fills) vs skip_live+ms .02 +15.3/+13.7 (worst -10.1, 689 fills). Looks like another halt-blind/one-window promotion.
Order: pass 23 validity items (queue_credit, x_depth05) first; then #1 here (most upside, targets ao loss tail), then pass 25 #2; #2 here last.
## 2026-12-23 pass 25 (priority queue; higher = first). Focus: champion/active_only loss cuts via SIZE shaping (new levers: spread-scaled clip, live-game size multiplier)
Web caveat: two searches (snippets only: Bartlett & O'Hara NBER, iGaming Business MM piece; US fee page still only the oddsshopper secondary 0.06 taker/0.0125 maker rebate vs bot 0.0695); nothing verified for Polymarket US, no in-play quote-pull evidence found. Numbers are my own replay (38 rec files, halves by file, halting 30 s tick, NO CIs, crude qc haircut); script research/20261222-scripts/pass25_proto.py, output pass25_output.txt.
1. 20261223-spread-scaled-size.md - spread_size_s0 {0.03,0.05,0.08}: qty *= min(1, spread/s0); champion +15.3/+16.4 -> +20.0/+23.7 (qc1), +8.3/+4.4 -> +11.7/+8.5 (qc .25), all thirds up, fees -25%; base loss shrinks a lot; size-only so keeps trades Analyst 046 lost with a hard floor
2. 20261223-live-size-mult.md - live_size_mult {0.5,0.25} after event start on active_only: worst run -20/-22 -> -11/-12, but TRAIN alpha also gone; risk knob not alpha, likely REJECT as P&L
3. 20261223-prestart-buy-stop.md - NEGATIVE: inert on champion, worse on ao/base; do not implement
x_fav*: nothing new and justifiable (n too small, dead recent window). Order: pass 23 validity items (queue_credit, x_depth05) stay first; then #1, then #2.
## 2026-12-23 pass 24 (priority queue; higher = first). Focus: champion loss cuts via NEW features (price-band spread floor, tick-rule sell flow) + one falsification
Web caveat: one search (snippets only: Feil & Nendel arXiv 2607.17991 skew/terminal inventory, Bartlett & O'Hara Kalshi adverse selection, Dalen arXiv 2510.15205, axiomatic MM arXiv 2606.09454); nothing verified for Polymarket US; no live-sports evidence found. Numbers are my own replay (36 rec files, halves by file, halting 30 s tick, NO CIs, crude qc haircut); script research/20261222-scripts/pass24_proto.py, output pass24_output.txt. Grids searched on the same files = selection risk.
1. 20261223-band-min-spread.md - ms_mid/ms_ext/ms_lo/ms_hi: champion +15.5/+17.5 -> +18.0/+24.9 (qc1) and +8.3/+5.3 -> +10.3/+10.5 (qc .25) at (0.03 mid,0.015 ext,.25-.75), all thirds up, fees -24%; active_only erratic, ignore
2. 20261223-sell-flow-imbalance-pause.md - flow_win_s x flow_sell_max (tick-rule sell share): champion small + in both halves (+2..+4), no CI; champion only
3. 20261223-fav-sport-threshold.md - fav_th_sport; step 0 = calibration table by sport; power-limited, likely REJECT (loss cut for x_fav*)
4. 20261223-min-recent-qty-activity.md - NEGATIVE: share-volume activity gate kills champion P&L (edge is thin-market); do not promote, falsification only
Order: queue_credit validity and x_depth05 from pass 23 still first; then #1 here (cheapest, loosens ext spread so check it does not add tail risk), then #2.
## 2026-12-22 pass 23 (priority queue; higher = first). Focus: queue-credit validity MEASURED for champion/ao/x_depth03; depth beyond 0.03
Web caveat: two searches, snippets only (PredictionMarketBench arXiv 2602.00133, Market Maker's Dilemma arXiv 2502.18625, Polymarket tennis arXiv 2612.08019, polymarket-kernel logit A-S crate, Tartu/TUM theses); nothing verified for Polymarket US. All numbers are my own replay (36 rec files, 18/18 split, halting 30 s tick, NO CIs, crude queue haircut); scripts in research/20261222-scripts/ (queue_credit_proto.py, depth_variants_proto*.py). Grid for depth was widened AFTER seeing 0.03 = selection risk.
1. 20261222-queue-credit-measured.md - implement queue_credit {1,.5,.25,0} properly; my curve: champion +32 -> +13 (qc .25) -> negative (qc 0); active_only TEST negative at every qc; x_depth03 keeps TEST sign at all. Down-weight champion/ao (this is the loss-cut for the winners: stop trusting phantom edge)
2. 20261222-deep-bid-depth-005.md - x_depth05 = base + bid_depth 0.05 (0.07): all thirds positive at qc 1 and .25, TEST +47..+118 even at qc 0 (0.01-0.02 negative at qc 0); only ~1000 fills; judge ex-top-3 and markout
3. 20261222-depth-shape-variants.md - vol-scaled depth / two-level ladder; not better than fixed 0.05; robustness only
x_fav*: no untested loss-cutter left that I can justify (all closed by 025-041); not inventing one on 36 files with a dead recent window. Order: #1 -> #2 -> older validity items (snap_fill, min_print_qty).
## 2026-12-22 pass 22 (priority queue; higher = first). Focus: BUY-side placement (new lever) after pass 21 filters were rejected by Analyst (041 big-print-pause REJECTED, 039 no-avg-down REJECTED)
Web caveat: two searches (snippets only: Whelan Betfair late-game 'Yogi Berra' longshot overpricing; Feil & Nendel arXiv 2607.17991; Moallemi queue value; Cont & Kukanov); nothing verified for Polymarket US. Prototype numbers are my own replay (34 rec files, halting 30 s tick, halves/thirds, NO CIs, NO queue credit); scripts in research/20261222-scripts/sell_buy_reprice.py. NOTE: my control for champion (skip_live + min_spread .02 from current main arms.json) is -38.6/+124.1, unlike the +16.5/+16.6 in pass 21 (champion definition changed in main since).
1. 20261222-quote-bid-depth.md - bid_depth {0.005..0.03} or bid_depth_k {0.25,0.5,0.75}: post the BUY below the best bid; base/ao/champion positive in BOTH halves at depth 0.02-0.03, worst run roughly halves, fees fall 5-15x; MUST be re-run with queue_credit {0.5,0.25} + tick grid (deep fills have no queue in sim); middle third dominates
2. 20261222-depth-with-minfill-gate.md - depth only when spread >= depth_min_spread, capped; follow-up of #1, same validity gates
3. 20261222-sell-side-negative.md - sell_frac / wider ask both LOSE; do not test
Order: #1 first (run before queue_credit-free promotion of anything), then queue_credit validity, snap_fill, min_print_qty.
## 2026-12-22 pass 21 (priority queue; higher = first). Focus: champion/ao loss cuts via print SIZE and drawdown taper (NEW features) + a validity gate; each has a Researcher prototype (34 rec files, 17/17 split, halting 30 s tick)
Web caveat: one search (Brown UEA working paper on Betfair in-play adverse selection; sharpbetsclub / STX practitioner posts); no source gives sizes or numbers for Polymarket US; nothing verified. All numbers below are my own replay, preliminary, no CIs; scripts in research/20261222-scripts/. Note: replay.py ignores halts and one rec file is truncated (EOFError), my harness ticks every 30 s and tolerates it.
1. 20261222-big-print-pause.md - bigprint_q {100,300} x bigprint_pause_s {300,900}: pause buys after a big print at/below bid; champion TRAIN +16.5->+35, TEST +16.6->+19, worst run -10->-3; kills ao/live arms (champion-only filter); check why fills rose
2. 20261222-dd-taper.md - dd_taper_start {0,.3,.5} x dd_taper_floor {.25,.5}: size taper before max_daily_loss; small +, worst run barely moves; weak
3. 20261222-min-print-qty.md - min_print_qty {3,10}: validity gate; champion robust, active_only loses 30-85% of TEST P&L at minq 3/10 (odd-lot fragility)
Order vs pass 20: big-print-pause (champion) and min-print-qty join queue_credit + snap_fill as validity-first; dd-taper last.
## 2026-12-22 pass 20 (priority queue; higher = first). Focus: stacking loss of active_only, sim validity of ao, comeback entries of x_fav*
Web caveat: one search (Betfair in-play efficiency: Angelini et al. IJF 2022, Croxson&Reade 2014 snippets); no study gives late-game reversal rates or any Polymarket US evidence; nothing verified. Own code reading: Paper.on_snap fills full qty when ask touches our bid with no print (new validity path, not covered by queue_credit).
1. 20261222-snap-cross-fill-validity.md - snap_fill {1,2,0}: share of ao/base P&L from print-less snapshot-cross fills; validity gate, adds no alpha
2. 20261222-no-avg-down.md - avg_down_tol {0,0.01,0.02,0.04}: no buys below own avg cost; aimed at worst ao markets; diagnostic (markout of stacked fills) first
3. 20261222-fav-pregame-underdog.md - fav_pre_min {0.35,0.45,0.55}: skip pregame-underdog favourites; diagnostic split first, power-limited
Order vs pass 19: queue_credit + snap_fill validity first, then dip-both-sides-peak, own-markout-pause, no-avg-down.
## 2026-12-21 pass 19 (priority queue; higher = first). Focus: loss tail of x_fav_dip / x_fav* (new lead-flip feature) + one active_only liquidity signal
Web caveat: one search (snippets: Angelini et al. in-play under/overreaction, GWU Kalshi favourite-longshot paper, OddsShopper comeback blog); no source gives a reversal rate by lead flips or any Polymarket US evidence; polymarketexchange.com fee page still NOT fetchable (host not in allowed network list) so the fee flag from pass 9 stays open. NEW own measurement (31 rec files, 42 resolved first dip entries, descriptive only): losers' opposite-side in-game peak = 0.85/0.92/0.40 vs winners <=0.84; 5-min-low feature does not separate losers.
1. 20261221-dip-both-sides-peak.md - fav_opp_pk_max {0.70,0.80,0.85} on x_fav_dip/80/85/90; removes 2 of 3 dip losers and 0 winners in-sample (n=2, snooping risk); testable now, judge worst run + both halves
2. 20261221-spread-widen-shock-pull.md - wide_k {1.5,2,3}, wide_block_s 120; diagnostic (fill markout by spread/median bucket) first; active_only/base; judge with halting replay (036)
3. 20261221-dip-knife-settle.md - dip_settle_s x dip_rebound_min; falsification only, likely inert/negative
Order vs pass 18: queue_credit validity, own-markout-pause stay first; this pass #1 is the cheapest new test.
## 2026-12-21 pass 18 (priority queue; higher = first). Focus: loss cuts of active_only / x_fav with NEW conditioning signals (post-fill path, entry liquidity, entry path shape)
Web caveat: two searches, snippets only (arXiv 2610.21510 maker spread/selection, 2612.15568 766M Polymarket trades, 2607.14430, CFTC comment, practitioner blogs); nothing verified for Polymarket US; no source gives an in-game 90%+ favourite reversal rate. All three specs testable on existing rec/, each with a no-code diagnostic first; reject if diagnostic shows no sign split.
1. 20261221-own-markout-pause.md - mo_pause_s {300,900,3600} x mo_th {0.01,0.02}: pause buys after our fill's 60s markout is adverse; aimed at active_only/base worst markets; judge worst run with <40% fills removed
2. 20261221-fav-entry-liquidity.md - fav_min_trades {3,8,15} x fav_trade_win_min {5,10}: validity + loss cut for x_fav*; likely inert, a P&L collapse would mean sim-fragile winners
3. 20261221-fav-jump-vs-drift.md - fav_jump_max {0.03,0.06,0.10}: skip entries reached by a one-step jump; sign unknown, n small, need both halves agreeing
Order vs pass 17: queue_credit validity (pass 15 #1) and fav-slip-breakeven stay first; then this pass's #1.
## 2026-12-21 pass 17 (priority queue; higher = first). Focus: validity + loss cuts of x_fav / active_only
Web caveat: one search (complement/merge hedging, binary MM inventory): only Dalen arXiv 2510.15205 and Bartlett & O'Hara surfaced, snippets only; no Polymarket US evidence; unverified. NEW own measurement (30 rec files, n=51 aec- first in-game entries, descriptive): x_fav-style entries at spread<=1c win 86.7% for only +0.022/$ before fee+slip, so thin; wide spread did NOT lose more (a spread cap is not supported).
1. 20261221-fav-slip-breakeven.md - sw_slip {0.005,0.01,0.015,0.02} on x_fav*; flag sim-fragile arms (validity, run with queue_credit)
2. 20261221-burst-fill-size-cut.md - burst_n {2,3} x burst_size_mult {0.5,0}; diagnostic by prior-fills bucket first; aimed at active_only worst market
3. 20261221-fav-ask-staleness.md - fav_conf_tol/fav_ask_gap; price-agreement (not age) gate for x_fav; likely null
4. 20261221-deadline-block-nongame.md - deadline_block_h {6,24,72} for non-sports; diagnostic by category x hours-to-event first
Still open from before: queue_credit validity (pass 15 #1), bid-uptrend gate, extreme-size-tilt, open-market-breadth-cap (pass 16), realized-vol, tick-grid realism.
## 2026-12-21 pass 16 (priority queue; higher = first). Focus: loss cuts + size/breadth, not repeating rejected exits/bands/floors
Web caveat: one search, snippets only; no Polymarket US evidence; the favourite/maker snippet's paper is unidentified (arXiv 2604.10005 / 2605.00864 / Angelini et al. candidates). Nothing verified. Analyst has rejected: ladder, live band, elapsed cutoff, extreme band, max_spread, fav_take, rt_loss_lock, fav floor/max_open, fav maker entry. Still open from before: queue_credit validity (pass 15 #1, run first), last-trade recency, realized-vol, activity-scaled size, mkt_buy_cap, fav loss-equalized size, tick-grid realism.
1. 20261221-bid-uptrend-gate.md - trend_win_s {120,300,900} x trend_up_max {0.02,0.04,0.08}; diagnostic (markout by prior-bid-change bucket) first, sign unknown; targets active_only/base entries after spikes
2. 20261221-extreme-size-tilt.md - size_tilt_ext/mid with ext_lo/hi; size-only, keeps band; judge ex-top-3 and per $100 volume; mid-down variant cuts base losses
3. 20261221-open-market-breadth-cap.md - max_open_mkts {3,5,8}; aimed at halted runs/worst run of active_only/base; judge worst run + halts, not total
## 2026-12-20 pass 15 (priority queue; higher = first). Focus: validity of mm winners + loss tails
Web caveat: one search, snippets only (Williams College NBA comeback paper, Harvard Sports Analysis); nothing for Polymarket US; unverified. NEW measured finding (own rec scan, 529k prints): 45% of prints are <= bid+0.001 but only 3.6% strictly below the bid, so most sim buy fills are prints AT the bid with no queue credit; inverted-price prints only 0.03% (convention OK).
1. 20261220-fill-queue-credit.md - queue_credit {0.5,0.25,0} in Paper.on_trade; validity gate for base/active_only/champion (run before trusting any mm P&L)
2. 20261220-market-memory-blacklist.md - mem_loss_usd {0.5,1,2} walk-forward; diagnostic (per-slug sign agreement across runs) first; likely null
3. 20261220-fav-max-open.md - fav_max_open {2,4,6}, fav_pregame_floor {0.35,0.45}; x_fav tail control, judge worst run not total
4. 20261220-halt-path-diagnostic.md - reporting only: active_only P&L with vs without halt in replay (no limit change)
Carry-over: market-buy-turnover-cap, fav-loss-equalized-size, win-cycle-size-boost (REJECT if rt-lock diagnostic said so: it did, corr<=0), last-trade-recency-gate, activity-threshold-sweep, realized-vol-gate, tick-grid-realism.
## 2026-12-20 pass 14 (priority queue; higher = first). Focus: loss tails of active_only / x_fav winners; no repeats of rejected ideas
Web caveat: two searches, snippets only (Meister Kelly arXiv 2412.14144; Feil & Nendel arXiv 2607.17991; MM without regret 2411.13993); nothing found on late reversals of 90c+ sports favourites or Polymarket US inventory rules; all unverified. Analyst has rejected max_spread (026); rt_loss_lock, fav_take, recency gate still untested.
1. 20261220-market-buy-turnover-cap.md - mkt_buy_cap_usd {20,40,80}; diagnostic (P&L by turnover decile) first; aimed at active_only/base worst markets; likely null on active_only
2. 20261220-fav-loss-equalized-size.md - fav_loss_usd {1.5,2.5,3.5} for x_fav80/85; risk knob, judge worst game and std not total
3. 20261220-win-cycle-size-boost.md - cyc_size_win/loss; shares the autocorrelation diagnostic with roundtrip-loss-lock (run that first; reject both if corr<=0)
Carry-over order: roundtrip-loss-lock (pass 13 #1), fav-take-profit, last-trade-recency-gate, activity-threshold-sweep, realized-vol-gate, tick-grid-realism (validity gate).
## 2026-12-20 pass 13 (priority queue; higher = first). Focus: cutting losses of active_only / x_fav winners, new levers
Web caveat: search snippets only (Glosten-Harris, Lester et al., CEPR Kalshi column, Moshrefi arXiv 2607.14430); no direct evidence for Polymarket US; no reversal-rate data for 95c+ sports favourites found. All four specs testable on existing rec/. Analyst already REJECTED mkt_stop, ladder, live band, live elapsed cutoff, extreme band.
1. 20261220-roundtrip-loss-lock.md - rt_loss_lock_usd {0.1,0.25,0.5} x rt_lock_min {30,120,run}: block re-buys after a REALIZED losing cycle; diagnostic (next-cycle P&L after loss) first. Aimed at active_only loss markets
2. 20261220-max-spread-cap.md - max_spread {0.03,0.05,0.10,0.20}; fill-by-spread-bucket diagnostic first; never tested (only min_spread was)
3. 20261220-fav-take-profit.md - fav_take {0.93,0.96,0.98} for x_fav*: prices the insurance against late reversal; prior is it costs money; variance control only
4. 20261220-last-trade-recency-gate.md - last_trade_max_age_s {60,180,600}; run after activity-threshold-sweep
Order vs older open items: activity-threshold-sweep, activity-scaled-size, realized-vol-gate, tick-grid-realism (validity gate) remain open.
## 2026-12-20 pass 12 (priority queue; higher = first). Focus: validating/cutting losses of active_only
Web caveat: one search, only snippets (Bartlett & O'Hara, DraftKings adverse-selection note); nothing found on live-sports quote pulling. Nothing verified for Polymarket US. Analyst already REJECTED mkt_stop, ladder, live band, game_markets_only on active_only; these avoid exits.
1. 20261220-activity-threshold-sweep.md - min_recent_trades/window_min grid; plateau check of the champion gate (no code)
2. 20261220-extreme-band-extend.md - min_bid {0.10,0.05,0.03} x max_bid {0.90,0.95,0.97}; follows 022 (winners at extremes; fee p(1-p) cheaper there); tail risk
3. 20261220-activity-scaled-size.md - act_size down-scaling by recent trade count (needs small engine change)
Still open from earlier: realized-vol gate, live-elapsed-cutoff, fav-price-cap, tick-grid-realism (validity gate).
## 2026-12-19 pass 11 (priority queue; higher = first). Focus: cutting losses of active_only / x_fav winners, new mechanisms
Web caveat: only search snippets (A-S binary handbook arXiv 2510.15205, Gill late-game reversals, NFL calibration blog); no Polymarket US evidence; blog numbers unverified. Items 1-3 testable on existing rec/ (b rows + trades + meta); mkt_stop_usd already REJECTED by Analyst so these avoid exits and target stacking / regime instead.
1. 20261219-buy-ladder.md - ladder_step {0.01,0.02,0.04}: no re-buy unless bid is lower than last buy fill by step; blocks averaging down, keeps first entry
2. 20261219-live-price-band.md - live_min_bid/live_max_bid (0.25,0.75),(0.30,0.70),(0.20,0.80) applied only after event start
3. 20261219-live-elapsed-cutoff.md - live_stop_min {120,150,180}, live_start_min 15; markout-by-elapsed report FIRST
4. 20261219-fav-price-cap.md - fav_max {0.93,0.95,0.97}; payoff-asymmetry audit first (risk control, n too small for alpha)
Carry-over order after these: realized-vol-gate, fav-sport-split, tick-grid-realism (validity gate).
## 2026-12-19 pass 10 (priority queue; higher = first). Focus: cutting losses of active_only / x_fav winners
Web caveat: only search snippets (NBA comeback rates, Kalshi adverse selection); nothing verified for Polymarket US; blog claims unverified. active_only gains are 2-3 live games per run, so tail control matters more than new alpha.
1. 20261219-market-loss-stop.md - mkt_stop_usd {1.5,3,5}: per-market latched sell-only after mtm loss; paired vs same arm, judge ex-top-3 and later half
2. 20261219-realized-vol-gate.md - rv_win_s 300, rv_max {0.03,0.06,0.10}; run markout-by-rv-bucket diagnostic FIRST (winners may live in volatile games)
3. 20261219-fav-sport-split.md - per-sport report for x_fav*, thresholds only if >=15 games/sport
Earlier still-top items: tick-grid-realism (validity gate), fav-redeem-proxy-audit.
## 2026-12-19 pass 9 (priority queue; higher = first). Focus: simulator validity + cross-market adverse selection
Caveat: docs.polymarket.com, polymarketexchange.com, arxiv.org still DNS-blocked here (need allow-listing); all sources are search snippets. Nothing verified for Polymarket US.
1. 20261219-tick-grid-realism.md - tick_mode "grid": rec shows 67% of quotes on a 0.01 grid yet sim quotes bid+0.001; removes phantom fills. Validity gate before any promotion
2. 20261219-sibling-leadlag-pull.md - diagnostic first (moneyline vs spread/total lead-lag, fill markout), then sib_move_th {0.02,0.04} / sib_pull_s {30,120}
3. 20261219-nearclose-midband-widen.md - nc_widen_k {0.5,1}; literature conflicts, likely null, compare against skip_live
FEE FLAG (needs human check, not a spec): one search snippet describes https://www.polymarketexchange.com/fees-hours.html as US taker fee AND maker rebate of 0.10% of contract premium, min $0.001, rounded to $0.001. That contradicts bot theta 0.0695*p(1-p) (and the 0.06/0.0125 secondary claim in 20261217-fee-schedule-update). If true, fee drag (63% of loss) is far smaller. Page not fetchable here; please open it and confirm. Stale until then.
Not done (covered/low value): VPIN-style one-sided flow (Bartlett & O'Hara, https://conference.nber.org/conf_papers/f243677.pdf) is already signed-flow-filter; behavioural YES-overbet maker edge needs short side (short-longshot).
## 2026-12-18 pass 8 (priority queue; higher = first). Focus: validity and entry quality of fav mode
Caveat: arxiv.org / docs.polymarket.* not fetchable (DNS); sources are search snippets. Nothing verified for Polymarket US. New in this pass: Moshrefi (arXiv 2607.14430) on step-like calibration in final 10 min of sports markets; Polymarket UMA dispute/reversal precedent (global venue, not US).
1. 20261218-fav-redeem-proxy-audit.md - reporting only: does bid>=0.98 later reverse? stricter redeem rule; run BEFORE trusting fav +18
2. 20261218-fav-entry-confirm.md - fav_confirm_s {15,45,120}, fav_max_spread {0.04,0.02}; entry-price quality, judge paired per game
3. 20261218-fav-min-elapsed.md - calibration by minutes since start (diagnostic), then fav_min_elapsed_min {30,60,90}; sign unknown
4. 20261218-fav-stop-loss.md - fav_stop {0.15,0.25,0.35}; likely null, needs >=3 losing games to say anything
Earlier pass-7 queue below still applies (fav-calibration-diagnostic next after #1).
## 2026-12-18 pass 7 (priority queue; higher = first). Focus: fav mode (the only arm family not gross-negative)
Caveat: docs.polymarket.com and arxiv.org still DNS-blocked (need allowing in session network settings); sources are search snippets. Nothing verified for Polymarket US. Note contrary evidence: reverse favourite bias in EPL markets (Angelini et al).
1. 20261218-fav-calibration-diagnostic.md - win rate vs entry price by bucket, exact intervals, events needed (~380 to see +3c); reporting only; do BEFORE promoting any fav arm
2. 20261218-fav-horizon-window.md - fav_max_days_to_event {1,3,30}, fav_min_lead_min {0,30,120}; P&L per dollar-day
3. 20261218-fav-bid-depth.md - fav_bid_depth_ticks {0,2,5}; entry price is the lever when holding to resolution
4. 20261218-fav-event-cap.md - fav_max_event_usd {5,10}; correlated legs, risk control only
5. 20261218-complete-set-group-sum.md - exhaustive-group sum(ask) diagnostic; likely empty, rules out arbitrage
Caveat: web access in this sandbox was limited (docs/blog/university hosts not resolvable via fetch); sources read mostly as search snippets. No profit claim here is verified for Polymarket US. Paper-only lab.
## 2026-12-17 pass 6 (priority queue; higher = first)
Caveat: docs.polymarket.com / oddsshopper / arxiv still not fetchable (DNS); snippets only. Nothing verified for Polymarket US.
1. 20261217-fee-schedule-update.md - replay sensitivity theta {0.0695,0.06} x rebate {0,0.208}; secondary source says US taker 0.06, maker rebate 0.0125*p(1-p). Needs human check of US fee page.
2. 20261217-last-trade-anchor.md - anchor_slack {0,0.01}; skip buys when last print is below our bid; judge by markout/per-$100
3. 20261217-run-end-cutoff.md - end_cutoff_min {20,45}; isolates flatten-fee artifact; no edge claim
Reminder: flatten-mark-diagnostic and markout-diagnostic remain ahead of all filters; rec still lacks side/sizes.
## 2026-12-17 pass 5 (priority queue; higher = first)
1. 20261217-trade-burst-cap.md - max_recent_trades {15,40}; inverse of min_recent_trades (active_only is worst arm; hot markets look toxic)
2. 20261217-spread-persistence.md - spread_persist_s {120,600}; avoid fresh/transient gaps; judge by markout
3. 20261217-quote-hours.md - quote_hours_utc; report per-hour buckets first; needs >=7 days, high snooping risk
4. 20261217-sell-floor.md - sell_min_edge; likely negative, included to rule out
Context found (snippets only, unverified): "How Efficient Are Prediction Markets? 766M Polymarket trades" https://arxiv.org/pdf/2612.15568 reports passive MM positive only at micro scale (<=$15/market) and deeply negative at scale after spreads/fees/adverse selection; lab sizes ($5/$10) are already micro, so a null gross edge here is consistent with it. Feil & Nendel optimal MM in prediction markets https://arxiv.org/pdf/2607.17991 has inventory/time-to-resolution quotes but illustrative parameters. arxiv.org still not fetchable. Priority reminder: the earlier flatten-mark-diagnostic and markout-diagnostic (no strategy change) remain the top items before any filter, since pooled gross is negative in every arm.
## 2026-12-16 pass 4 (priority queue; higher = first)
1. 20261216-flatten-mark-diagnostic.md - report pnl_gross / pnl_mid beside pnl; separates edge from lab's forced taker flatten (reporting only)
2. 20261216-maker-rebate-sensitivity.md - maker_rebate_frac {0.1,0.2} break-even rebate (US terms unverified)
3. 20261216-variance-scaled-sizing.md - var_size_k {0.5,1}; size-only A-S for binaries; judge per $100 vol
Caveat: arxiv.org and docs.polymarket.com were NOT fetchable (DNS blocked); sources are search snippets only. Dubach v1 vs v2 conflict noted (59% trade-direction agreement; depth-near-close effect contested). Bartlett & O'Hara: resolution loss can exceed spread in single-name markets (supports category-filter caution).

## 2026-12-16 pass 3 (priority queue; higher = first)
1. 20261216-quote-latency-realism.md - quote_latency_s {5,15,60}: robustness check, bounds sim optimism (no alpha)
2. 20261216-event-group-cap.md - max_event_usd per sibling group (tail control)
3. 20261216-sibling-overround-gate.md - group_sum_max; skip buys when sibling bids sum >1 (data already in rec)
4. 20261216-fill-cooldown.md - fill_cooldown_s; weak evidence, likely inert at max_pos 10
Sources this pass: search snippets only (nber/docs hosts not fetchable; conference.nber.org needs allowing). Bartlett & O'Hara (Kalshi adverse selection) and Burgi/Deng/Whelan (maker vs taker) read as abstracts. Unverified for Polymarket US. Still the top-priority prior item: 20261215-markout-diagnostic.md.


## 2026-12-15 pass 2 (priority queue; higher = first)
1. 20261215-markout-diagnostic.md - measure post-fill markouts by bucket BEFORE testing more filters (no strategy change)
2. 20261215-short-longshot.md - mirrored short quote when bid<=0.20/0.30 (favourite-longshot; Kalshi evidence only; needs Engine negative inventory)
3. 20261215-signed-flow-filter.md - flow_window_min/flow_sell_frac_max from inferred aggressor side (rec already sufficient)
4. 20261215-category-filter.md - slug_deny_prefix, high snooping risk, out-of-sample by run only
Then the earlier queues below. Note: sizes (bid_sz/ask_sz) STILL not in rec 'b' rows; Snap carries bidDepth/askDepth so recording them is a 1-line change (imbalance-gate A).

## 2026-12-15 additions (priority queue: higher = first)
A. 20261215-imbalance-gate.md - imb_min; needs bs/as in rec (1-line change) so START RECORDING SIZES NOW
B. 20261215-exit-decay.md - exit_decay_s, cut flatten fee/adverse drift
C. 20261215-quote-depth.md - bid_depth_ticks, ask_depth_ticks
D. 20261215-fee-aware-spread.md - fee_spread_mult
Then older queue below. Sources this pass: search snippets only (docs.polymarket.us not reachable via search; US fee schedule still unconfirmed). Still no profit claim verified.

## Priority queue (EV x ease)
1. 20261214-toxicity-cooldown.md - cooldown_s / drop_ticks filters (needs bid history in Engine)
2. 20261214-favourite-band.md - min_bid/max_bid/min_spread sweep, arms only (zero code)
3. 20261214-inventory-skew.md - inv_skew_k (likely inert at max_pos 10$ unless raised)
4. 20261214-lead-time-window.md - live_lead_hours sweep + max_lead_hours

## Not simulable now (notes only)
- Polymarket US Market Liquidity Incentive Program / Series-Based MM program (CFTC filing https://www.cftc.gov/filings/orgrules/rules12032662223.pdf): rewards resting size; participants excluded from maker/taker rebates; discretionary. rec has no book depth ('b' rows lack sizes) so reward share cannot be modelled; consider recording bid_sz/ask_sz.
- Fee facts: docs.polymarket.com (DeFi platform, NOT US) say makers pay 0, fee = C*rate*p*(1-p); US schedule unconfirmed (bot assumes theta 0.0695).
- Data gap: no recording yet has enough units (<100), so every test above is underpowered.
