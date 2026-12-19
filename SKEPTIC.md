# SKEPTIC log

## 2026-12-14 18:35 UTC
Change 001 (all candidates rejected): recomputed from results/1797254591.json and rec/ (1 file, 547 lines): 25 trades, 0 fills, P&L 0.0 in all 4 arms. Matches author. Rejection sound, no code touched. VERDICT CLEAR.
Champion/arms audit: no fills anywhere, so no champion can be established; any ranking of arms is noise. Regime: single 10-min window. No arm has evidence yet.

## 2026-12-15 00:50 UTC
Change 002 (4 specs rejected): recomputed from results/1797259046.json + replay on main. Table matches to 4 decimals. Objections to wording only: 'fees' = flatten_fee on open inventory (hypothetical), so 'fee drag > loss' is unproven; champion loss is 222% one market (joebur -1.894; rest +1.04). VERDICT CLEAR (rejection sound, nothing to promote).
Champion/arms audit: champion==no_live (identical, 48 fills, 12 market-units, -0.852). Replay reproduces base/no_live/champion/no_live_active exactly; active_only replay -9.538/498 fills/unhalted vs live -9.707/304/HALTED (halt path not replayable; investigate before trusting active_only). Single regime (NFL futures weekend), 1 fill file: no arm has evidence; ranking is noise.

## 2026-12-15 06:40 UTC
Change 003 (no_live_active vs champion, no code): recomputed from both fill results. Totals match author (champion -0.852/-2.250; nla -0.822/+4.599; active_only -9.707 HALTED/+1.652). Paired diff +6.879 over 36 units matches; my bootstrap 90% CI [-0.06,+16.4], spans 0. Run B +4.631 is ONE market (howlut, thin, wide 0.25/0.32, prints 0.02-0.32) where champion had no position; in run A howlut was champion +1.749 / nla none, so sign flips by run. Ex-howlut diff ~ +2.2 spread thin. Adverse-tick and 5s-delay tests not run (book sizes/side not recorded). VERDICT CLEAR (no promotion; rejection as evidence sound).
Champion/arms audit: champion==no_live again (45 fills, 21 units, -2.250; run total over 2 runs -3.10, fees-marked). base -7.44. active_only +1.65 in run B but HALTED -9.71 in run A (one market -9.61): high variance, do not rank. Still 2 fill runs, one weekend/regime; no arm has significant evidence.

## 2026-12-15 12:40 UTC
Change 004 (run 3, pooled nla vs champion, no code): recomputed pooled paired diff +9.585 over 53 units, bootstrap 90% CI [+1.03,+19.36] (matches author within seed). Drop top-3 units still +4.67. New decomposition: where both arms quote diff ~0; entire gain = champion's P&L on markets nla skips (+0.82 run1, -2.38 run2, -4.27 run3), i.e. 'avoid inactive markets', sign reversed in run 1; units not independent (same markets recur, howlut flips sign). No adverse-tick/delay/day-out tests possible. VERDICT CLEAR (rejection sound, no promotion).
Champion/arms audit: run 3 all arms LOSS (champion -4.34, nla -1.64, base -6.12, active_only -13.97 HALTED, 98% from 3 live-sport units). 3 runs, one weekend: no arm has significant evidence. active_only halt replay discrepancy still open. Main unchanged.

## 2026-12-15 18:35 UTC
Changes 005/006/007 reviewed (details in each section 6). Replays at main a3fcaf6 vs f0cdc79 on all 6 rec files: existing 5 arms byte-identical (ex new markout key); author tables reproduce exactly. New run 6 (out-of-sample): champion -1.60, x_band -1.59, x_no_sports -5.62 (one market -2.85), x_boring -5.76, nla -0.33, active_only -2.21. Pooled 6 runs: base -30.32, champion -9.98, nla +1.63, active_only -5.84, x_band -6.69, x_livefix -35.39, swing -7.56/-10.99. VERDICT CLEAR x3 for forward-test; no arm has validated evidence (single weekend, no side/size in rec so adverse-tick/delay/LOMO tests impossible). Standing objection: do not promote x_band/x_no_sports/nla on current data. 14 arms exceed 8 cap. Hand-derived P&L of 2 markets not done (no fill log).

## 2026-12-16 00:40 UTC
Change 008 (run 7 pooled re-check, 4 specs rejected, no code): recomputed pooled totals exactly (base -38.59, champion -13.59, nla -8.36, active_only -30.40). Paired vs champion: nla 95 units +5.22 CI [-16.6,+21.3], ex top-3 units -2.26; active_only 138 units -16.81 CI [-45.2,+9.3]. Author's retraction of the 007 significance claim is correct. Adverse-tick/delay/LOMO/day-out still untestable (no side/size in rec). VERDICT CLEAR.
Champion/arms audit: run 7 all arms LOSS except x_crypto +0.19 (6 fills, noise); champion -3.60; nla and active_only HALTED. x_fillcap and x_poscap are byte-identical in outcome to champion (-3.60): dead arms, prune. 14 arms vs cap 8 still. Six fill runs, one weekend/regime, main unchanged since f0cdc79: no arm has validated evidence; standing objection to promoting any arm stays.

## 2026-12-16 06:40 UTC
Change 009 (run 8 pooled re-check, no code): pooled totals reproduce exactly; paired CIs reproduce (nla +8.82 [-12.2,+25.5], ex top-3 +1.33; active_only -30.29 [-66.7,+3.5]; x_no_sports +4.15 ex top-3 +1.11; x_crypto +7.24 = abstention on 1 market). Author's rejection sound. VERDICT CLEAR.
Champion/arms audit: run 8 champion -4.13 (95 fills, 43 mkts), nla -0.53, base and active_only HALTED (-11.52/-17.61). All arms LOSS again; 8 runs, one weekend, 14 arms vs cap 8, x_fillcap/x_poscap still dead duplicates of champion (-3.60 pooled). Standing objection to promoting any arm stays: no validated evidence.

## 2026-12-16 12:40 UTC
Change 010 (run 9 pooled re-check + fee/gross split, no code): pooled totals reproduce exactly (champion -22.06, nla -13.91, base -57.42, active_only -49.44; 9 runs). Paired: nla 135u +8.16 CI [-12.3,+26.0]; active_only 185u -27.38 [-65.2,+7.2]; x_no_sports 79u +4.04 [+0.3,+8.3] ex-top-3 +1.01. Fee/gross split (gross -8.25 champion) not independently verified. VERDICT CLEAR.
Champion/arms audit: run 9 champion -4.35 (49 fills), all arms LOSS or no trades, nothing halted. Pooled 9 runs: champion -22.06, every arm negative; x_fillcap/x_poscap still dead duplicates (-3.60). 14 arms vs cap 8. One weekend/regime, main unchanged: standing objection to promoting any arm stays.

## 2026-12-16 18:40 UTC
Change 011 (run 10 pooled re-check, no code): pooled totals reproduce exactly (champion -23.04, nla -14.83, base -64.95, active_only -50.81). nla paired +8.21 CI [-12.8,+26.8] ex-top-3 +17.4 (fragile, no signal); x_no_sports +3.57 [-0.5,+8.0]; x_crypto = abstention. Rejection sound. VERDICT CLEAR.
Champion/arms audit: run 10 champion -0.98 (55 fills), all arms LOSS except x_crypto +0.30 (1 market). Pooled 10 runs: every arm negative; one weekend/regime; main unchanged (2b47435). Standing objection to promoting any arm stays: no validated evidence.

## 2026-12-17 00:45 UTC
Change 012 (run 11 pooled re-check, no code): pooled totals reproduce exactly (champion -24.44, nla -5.82, base -71.51, active_only -52.74). nla run-11 +9.01 is one market (+9.72 vs -0.38 in champion); ex-outlier -0.71. Rejection sound. VERDICT CLEAR.
Champion/arms audit: run 11 champion -1.40 (90 fills), nla +9.01 (outlier-driven), nothing halted. Pooled 11 runs: every arm negative; main unchanged (2b47435); x_fillcap/x_poscap dead duplicates (-3.60) still in results though pruned from main. Standing objection to promoting any arm stays: no validated evidence.

## 2026-12-17 07:00 UTC
Change 013 (run 12 pooled re-check, no code): pooled totals reproduce exactly (champion -23.43, nla -7.42, base -72.31, active_only -54.39). nla paired 190u +16.0 CI [-10.6,+44.0], ex top-3 positive units -0.76 (author's +11.2 is too generous; still no signal). x_crypto +10.6 CI>0 is abstention. active_only -31.0 [-68.7,+3.8]. Run-12 champion +1.01 is one market (howlut +2.20, ex-it -1.19). Rejection sound. VERDICT CLEAR.
Champion/arms audit: run 12 champion +1.01 (89 fills), all other arms LOSS, nothing halted. Pooled 12 runs: every arm negative, gross negative everywhere (champion gross -4.94, fees dominate). main unchanged (2b47435). Standing objection to promoting any arm stays: no validated evidence.

## 2026-12-17 12:40 UTC
Change 014 (run 13 pooled re-check, no code): pooled totals reproduce exactly (no_live -24.24, base -71.21, active_only -15.73); run-13 active_only +38.66 is one NBA game (ex-it -0.75). Rejection sound. Section 6 was missing; added. VERDICT OBJECTION, not on 014 itself but on unreviewed main commits: 4309621 (new fav mode, taker entries >=0.80, new settle(resolve) redeeming at 1.0 when bid>=0.98: optimistic proxy, new accounting) and 4b2fb72 (optimizer auto-promoted champion min_spread=0.012 with CI [-1.07,+33.68], 64 units, spans 0). Neither had a change report; existing-arm replay not done. Do not promote fav arms or trust their P&L until reviewed.
Champion/arms audit: run 13 base +1.10, no_live -0.81, champion(min_spread) +1.36 on 11 fills (halted), active_only +38.66 (outlier), nla -2.88. Pooled 13 runs: every arm still negative, gross negative everywhere. x_fav* have no results yet. Standing objection stays.

## 2026-12-17 18:50 UTC
Change 015 (x_fav80/85/90 retro review): author numbers reproduce exactly (research +18.22/21 games 17W/0L/4 open; engine x_fav80 +17.98, x_fav85 +13.67, x_fav90 +8.97). 7 old arms replay byte-identical vs 2b47435; champion differs (-5.09 -> +26.39) only via arms.json min_spread=0.012 (4b2fb72). Own stress (+1 tick + 5s delay) +16.92; LOMO min +17.04; hand-derived 2 markets match (+1.143, +1.18). Cautions: 21 games/4 days/NBA-heavy, 12-15 = +9.25 of 18.2; P(17/17 | avg entry 0.836 calibrated)=0.047; settle proxy bid>=0.98 optimistic; 0 forward fills so far. VERDICT CLEAR for forward-test only.
Champion/arms audit: run 1797505676 (335 min) champion -0.96 (34 fills), base -7.44 (halted), x_band -4.96 (halted), x_fav* 0 fills. Champion min_spread: in-sample +26.39 vs forward +1.36 (11 fills) then -0.96: overfit, objection stays (no promotion). rotate.py (258fac3) makes x_fav80 headline with zero forward fills = de facto promotion; flagged. Pooled MM arms all negative (champion -23.0, base -78.7).

## 2026-12-18 01:00 UTC
Change 016 (long-dated taker carry, no code): all 15 cells reproduce exactly (0.80-0.90/24h 143 mkts -192.38, train -57.71, test -134.67). All negative so multiple-testing is moot. Author missed that entries are mostly dead books (mean spread 0.19-0.24); with spread<=0.03 the loss is only -25 to -28 on 94-158 markets (about -$0.2/unit, still negative). Rejection sound; 'no bias' is untested (no outcomes in 3.5 days). VERDICT CLEAR.
Champion/arms audit: run 1797525828 (335 min): base +12.21 is one market (aec-atp-gonvil-sanfue +15.71; ex-top-3 -6.19, open inventory 368); champion +0.85 is howlut +4.63 (ex-top-3 -3.73); x_no_sports +1.00 (howlut +3.71; ex-top-3 -2.91). x_fav80/85/90 1 fill each (-1.59/-1.99/-1.99, 1 market) so no forward evidence. ROTATION switched x_fav80 -> x_no_sports on that n=1 result. Another outlier-driven positive; main unchanged (2b47435). Standing objection to promoting any arm stays: no validated evidence.

## 2026-12-18 06:35 UTC
Change 017 (pregame favorite drift, no code): script re-run reproduces exactly; max 6 units in any cell (H1h), 0-2 elsewhere vs 100 required; best cell +2.44 (6u) while dogs -11.85 and other fav cells negative: sign flips, 48 variants, no testable claim. Rejection sound. VERDICT CLEAR.
Champion/arms audit: run 1797545960: champion +2.28 (52 fills, top market anthro +0.97, no outlier); active_only +6.67 (405 fills) is driven by one NFL game (sf-lac -13.5 +3.57, -10.5 +1.37) plus nfl-mvp +1.56, a one-game/one-day regime; ex-top-3 about +0.2. x_no_sports -9.03 (halted). x_fav80/85/90 3 fills each (+2.49/+1.86/+1.27, 3 markets): still no forward evidence. ROTATION switched x_no_sports->active_only after n=1 -9.03, noted. main unchanged. Standing objection to promoting any arm stays: no validated evidence.

## 2026-12-18 12:50 UTC
No new change reports since 017 (section 6 already complete); main head 5432ac5 (dashboard docs only, no bot.py change since reviewed fav/rotation commits). Not re-reviewing.
Champion/arms audit: run 1797566096 (run 17): champion -0.37 (37 fills, no outlier), base -5.38, no_live -2.57, x_no_sports -2.46, x_band -2.34, nothing halted. active_only +52.44 (953 fills, 16 mkts) is two markets: nfl sf-lac total-50.5 +32.07 and nba atl-den +20.29 = +52.36, i.e. the other 14 markets net +0.08: one-day/one-game outlier, fees tiny (0.04) because it is passive fills in a few live books; not evidence (and 17 earlier runs pooled were negative). x_fav80/85/90 2 fills each (+2.21/+1.47/+0.93): cumulative ~8 fills each, still no forward evidence (n tiny, settle proxy bid>=0.98 optimistic). Standing objection to promoting any arm stays.

## 2026-12-18 18:40 UTC
No new change reports (001-017 section 6 complete); main head 5432ac5 unchanged, no bot.py change since the reviewed commits. Not re-reviewing.
Champion/arms audit: run 1797586228 (run 18, 335 min): every arm LOSS, no outlier-driven positives. base -13.53 (108 fills, halted), x_no_sports -11.12 (28 fills, halted; one market snapc-ussnap -4.23), active_only -5.03 (64 fills; snapc-ussnap -3.72, so the run-17 +52 NFL/NBA game outlier did not recur: one-game regime confirmed), no_live -5.06, x_band -4.78, x_crypto -1.72 (1 market), champion -0.20 (11 fills, fees 0.20 = gross ~0). x_fav80/85/90 0 fills (no live games): still no forward evidence, ~8 fills each cumulative. Pooled 18 runs: every MM arm negative, fees dominate. Standing objection to promoting any arm stays: no validated evidence.

## 2026-12-19 00:40 UTC
No new change reports (001-017 section 6 complete); main head 5432ac5 unchanged, no bot.py change since the reviewed commits. Not re-reviewing.
Champion/arms audit: run 1797606362 (run 19): every MM arm LOSS, no positive outliers: base -10.20 (94 fills, halted), x_no_sports -6.08, no_live -5.18, nla -4.35, champion -2.01 (22 fills, fees 1.02 so gross about -1.0), x_band -1.90, x_crypto -1.25 (4 fills), active_only -0.11 (153 fills). x_fav80/85/90 1 fill each (+1.18/+0.80/+0.49): cumulative ~9 fills each, still no forward evidence (single fill, settle proxy bid>=0.98 optimistic). Champion forward (manager figure) +0.96 on 189 fills vs +25 predicted: in-sample min_spread gain not reproduced; beating no_live is a relative, not absolute, result (both negative). Section 8 promotion decision is due at the 48h mark; no validated evidence for promoting any arm, so standing objection stays.
