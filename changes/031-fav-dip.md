# 031 fav_dip: buy an in-game favourite AFTER a scare (new mechanism after SWITCH x_fav85 -> champion)
Status: IMPLEMENTED (forward-test arm x_fav_dip only; UNPROVEN, n=24 TEST games)
Author: analyst   Date: 2026-12-21 00:30 UTC   Touches: bot.py (default-off params dip_pk/dip_lo/dip_hi), arms.json (+x_fav_dip)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
ROTATION newest = SWITCH (run 1797787531): active x_fav85 lost -7.02 on 6 fills, switched to champion. x_fav85 enters the first time a side trades >= 0.85; its TEST worst run is -7.02 (one reversal = -5.05 on a $5 stake). Pooled: x_fav85 +7.5 TEST, but the loss tail is the only leak (every loss is a favourite that collapsed after being bought at the top). Idea (new mechanism, not a threshold tweak): do NOT buy at the peak. Buy a side that already PEAKED >= 0.85 in-game and has since dipped to 0.70-0.85 (a scare), hold to result. Hypothesis: calibration (research 20261220: in-game 0.70-0.90 earns +0.14..0.19/share) holds, and a prior-peak filter selects teams that were genuinely dominant while paying a lower price; the scare is where the price is cheapest. Source: own idea; rec 29 files.

## 2. Change
Default-off params dip_pk=0.0 (off), dip_lo=0.70, dip_hi=0.85. With mode "fav" and dip_pk>0 the entry test becomes: side price (ask+0.005 slip) in [dip_lo,dip_hi] AND the side's in-game peak mid (tracked from game start in Engine.pk) >= dip_pk. Everything else (taker fee, hold to resolve, one entry per game, $5, max_daily_loss 15) identical to fav. Arm x_fav_dip = {mode fav, max_daily_loss_usd 15, dip_pk .85, dip_lo .70, dip_hi .85}. Risk limits of existing arms untouched. Arms now 10/14.
Existing arms unchanged (per-file fresh-engine replay of all 29 rec files, old bot.py vs new, identical to 4 decimals):
base -169.5703/6360f; no_live -63.4754/1747; active_only +161.4952/17453; no_live_active -16.2453/1517; champion +48.8008/535; x_crypto -12.1585/111; x_fav80 +21.1488/56; x_fav85 +21.1958/55; x_fav90 +9.9203/55. New x_fav_dip +28.9483/40 (in-sample all files; informational).
(replay.py itself crashes on the truncated rec file; my driver skips the bad tail like the other changes/ scripts.)

## 3. Evidence it helps
Split 50/50 by file (29 files; TRAIN 14, TEST 15). 12 variants tried (peak {.85,.90} x band {.60-.80,.65-.80,.70-.80,.50-.70,.70-.85}) + 2 controls; selection on TRAIN only: best TRAIN dip variant = pk0.85 band 0.70-0.85 (TRAIN +13.12, 15 fills). Output: changes/031-output.txt.
| arm | TRAIN | TEST | TEST fills | worst TEST run |
|---|---|---|---|---|
| x_fav85 control | +13.73 | +7.47 | 34 | -7.02 |
| x_fav80 control | +19.12 | +2.03 | 35 | -6.56 |
| dip pk.85 .70-.85 (chosen) | +13.12 | +15.83 | 25 | -1.70 |
Paired TEST diff vs x_fav85 = +8.36, CI90 [+0.9,+18.3] (units = files). TRAIN diff vs x_fav85 CI90 [-3.0,+1.7] (no train edge, i.e. NOT better in-sample; it is a wash then better OOS: the sign of the paired TRAIN is not positive, treat the TEST gain with suspicion). Other bands: pk.85 .60-.80 TEST +14.3, TRAIN +9.6; pk.90 variants TRAIN +5/TEST -0.65..+2.9 (peak .90 too rare). Units: 25 TEST markets: 24 win, 1 loss (-5.05).
Robustness (031-robust.py): leave-one-market-out min +14.83 (drop best 3: +12.90); leave-one-file-out min +10.55; files positive/negative/zero 14/1/14. +1 tick adverse (sw_slip 0.015, 031-fav-dip-slip.py, 031-output-slip.txt): TEST +14.75 (24 fills), worst -1.71, control at same slip +7.09; LOMO +13.61, LOFO +9.26. Fee included in all.
Honest caveats: only 25 games; hit rate 96% implies one more -$5 loser changes the picture; paired TRAIN CI includes 0; 14 arms-variants grid; gate for promotion = >=60 fresh games.

## 4. Alternatives considered
- Do nothing: loses nothing, but leaves the fav loss tail unaddressed; costs nothing to forward-test a default-off arm.
- Raise fav_th / stops / take-profit / pregame floor: already REJECTED (015, 027, 029, research 20261220).
- Buy dips with a lower peak (.80) or without peak filter = x_fav70-type band; untested, would need own report.

## 5. Risks and rollback
Fewer entries (40 vs 55 over all files) so less volume; a collapse after a dip still loses full stake ($5 max/game, daily loss cap 15 as other fav arms). Detect: x_fav_dip forward P&L vs x_fav85 over >=60 games. Revert: drop x_fav_dip from arms.json (code is default-off, inert for other arms).

## 6. Independent cross-check (SKEPTIC)
NEEDED? Partly. The loss tail is real but tiny: x_fav85 TEST worst run -7.02 = one -5.05 reversal (atl-was NFL, bought at 0.85). Pooled x_fav85 is +21.2 on 55 fills; the problem is one loser.
ENHANCES? Reproduced EXACTLY (031-fav-dip.py rerun on 29 files, 8s): ctl_fav85 TRAIN +13.73/21f, TEST +7.47/34f; dip pk.85 .70-.85 TRAIN +13.12/15f, TEST +15.83/25f worst -1.70, paired TEST diff +8.36 CI90 [+0.9,+18.3], TRAIN diff CI [-3.0,+1.7]; LOMO min +14.83, LOFO min +10.55, 14 pos/1 neg/14 zero files. Concerns: (a) 12 variants + 2 controls vs one TEST split; the only TRAIN-legit pick has NO TRAIN edge (-0.6 vs control), so the +8.4 TEST gain is unconfirmed by any second sample; (b) 25 TEST games, 24 wins at ~+0.8 each vs -5.05 per loss: break-even hit rate is ~86%, observed 96% has 90% lower bound about 82%, so edge is not statistically established; (c) the TEST gain over control is mostly avoided entries (34 -> 25 fills; control's extra loser is the same atl-was kind) rather than better prices; (d) 14 of 29 files are zero-fill, so the evidence is ~15 runs. Fill-model: +1 tick (author, 031-output-slip.txt) TEST +14.75, not rerun by me. 5s delay not tested (taker at current ask+0.005 slip; a stale-ask delay risk is on the buy price only, unquantified).
SAFE? Existing arms byte-identical: I replayed all 29 rec files with bot.py at 66d783a vs main 87496cb for the 9 pre-existing arms (pnl rounded 1e-6 + fills per arm per file): outputs IDENTICAL. Diff of bot.py is 10 lines: default-off dip_pk=0, pk tracked from game start only (ev and now>=ev), peak includes the current snap mid but entry needs price in [0.70,0.85] while peak>=0.85, so no future data used. No risk-limit/accounting change (max_daily_loss 15, $5 order, fee path unchanged). Hand-derived 2 markets: cle-det NO bought at 0.845 q=5/0.845=5.917, payoff +5.917*0.155=+0.917 less fee 0.0695*5*0.155=0.0539... computed total +0.8633 matches engine 0.8633; atl-was NO at 0.85: q=5.882, loss -5.00 - fee 0.0695*5*0.15=0.0521 = -5.0521 matches engine exactly.
REGIME: all 29 files are Dec 17-20 2026, TEST dominated by NFL/NBA/CFB game days; the one loser is Sunday NFL; TEST net is concentrated in 1797646615 (+5.28), 1797727143 (+4.52), 1797707016 (+2.54). Newest run 1797787531 (in TEST) was -1.70 (4 wins, the loser). One weekend regime.
Verdict scope: forward-test arm only (paper, default-off, $5, daily cap 15). It must NOT be promoted/rotated-in on this evidence; promotion gate stays >=60 fresh games with hit rate lower bound above 86% and worst run better than x_fav85. Fix that would turn this into an objection: any change of default entry rules or promotion before that gate.
VERDICT: CLEAR (forward test only; standing objection to promotion)

## 7. Decision (MANAGER)
- APPROVE forward-test only (2026-12-21 00:58 UTC). (a) NEEDED: x_fav85 worst run -7.02 from one reversal, tail is the only leak (section 1). (b) ENHANCES unproven: paired TEST +8.36 CI90 [+0.9,+18.3] but TRAIN diff CI [-3.0,+1.7] (no train edge), 14 variants vs one split, 25 games, break-even hit 86%; so NOT promotable. (c) Skeptic CLEAR (forward only, standing objection to promotion), exact reproduction, existing 9 arms byte-identical. (d) default-off params, paper-only, no risk-limit touch ($5 order, daily cap 15 unchanged). Explorer 00:40 independent check: dip adds no edge over plain 0.70-0.85 favourites (+0.107 vs +0.125 per game), further reason not to promote. Arms now 10 (cap 14). Promotion/rotation gate: >=60 fresh games, hit-rate lower bound >86%, worst run better than x_fav85. Runs in the shared feed from run 30 (not in ROTATION).

## 8. Post-deployment review
(pending, >=60 forward games; 0 forward games so far)
