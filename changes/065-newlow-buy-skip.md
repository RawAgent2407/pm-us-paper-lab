# 065 newlow_win_s: no BUY at a fresh W-second bid low (x_ao_newlow300)

Status: IMPLEMENTED (forward-test only)
Author: analyst   Date: 2026-12-27 UTC   Touches: bot.py (new default-off param newlow_win_s, Engine.bids deque), arms.json (+x_ao_newlow300)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- active_only (a money-maker, pooled +105 in ROTATION) has halted on single falling games: run 55 aec-cfb-vir-nw -14.64 of -16.22; run 56 asc-cfb-minnst-ucf -12.25 of -14.49 (halted again). base -470 pooled. Bid made repeated fresh lows while the resting BUY kept filling (stale bid in a falling book).
- Over all 56 rec files active_only worst single file is -20.8; the two newest runs are both this class. Explains the tail, ~15-20% of active_only gross losses. Source: research/20261227-fresh-low-buy-skip.md (Researcher pass 41), own re-implementation in bot.py, not the researcher's monkeypatch.
- Not covered by rejected 018/028/047/057 (those are loss stops / caps); this is a price-structure entry filter. Pass-38 long-window drawdown gates were NEGATIVE; this only waits for first uptick.

## 2. Change (exactly what)
- `newlow_win_s` default 0 (off). If >0 and the market is otherwise allowed, `allowed=False` for BUYS when current bid <= min bid over the previous W seconds (exits unchanged). Engine keeps per-slug (t,bid) deque, 1000 s. Arm x_ao_newlow300 = active_only {min_recent_trades 3} + newlow_win_s 300. Risk limits untouched.
- Existing arms byte-identical, 56 rec files, halting 30 s tick, before vs after code: base -470.4715 / -470.4715; champion +159.0090 / +159.0090; active_only +115.5384 / +115.5384; no_live_active -44.0048 / -44.0048; x_fav80 +37.0461 / +37.0461 (per-file lists identical, cmp OK).

## 3. Evidence it helps
- Split by file order, 28/28 (not tuned: W=300/900 taken from the researcher spec, nothing tuned on TEST). 4 variant cells total (W300, W900 x active_only, champion).
- active_only W300: TRAIN +84.8 -> +104.7; TEST +30.7 -> +96.0. Paired TEST diff +65.3 (USD, per-file sum over 28 files), 90% bootstrap CI [+27.6, +104.5]. Files up/down (all 56) 32/22. Worst TEST file -20.8 -> -17.9 (better); worst all -20.8 -> -20.5. Ex-top-3 TEST gain files: +29.5 (sign survives). Newest file (run 56): +6.81.
- active_only W900: TEST +30.7 -> +53.9, paired +23.2 CI [-25.0,+70.9], worst test -22.8 (worse) -> not shipped (non-monotone with W300).
- champion W300: TEST +37.2 -> +76.7, paired +39.5 CI [-3.3,+84.4], TRAIN -18, worst test -14.7 -> -18.7 (worse) -> fails gate, no arm. champion W900 TEST +56.6 CI [+19,+99] but worst -19.5 (worse) -> fails gate.
- Fills rise (researcher: +15-45%, freed inventory path effect). Fees included, sw_slip n/a (maker). No queue-credit sensitivity re-run by me; researcher qc 0.25: active_only W300 +58 CI [-12,+126] (sign holds, CI spans 0). +1-tick penalty and leave-one-day-out NOT run here: gap, forward test must confirm.
- Replicates researcher on my own implementation: same TRAIN/TEST to the dollar (85/31 -> 105/96).

## 4. Alternatives
- Do nothing: leaves repeated -12..-16 CFB halts on active_only.
- Per-game/market loss stop (018/028/047/057): already rejected, cost TEST.
- W900 / tolerance variant: worse worst-file or CI spans 0; champion variants fail the worst-run gate.

## 5. Risks and rollback
- Risk: result depends on W300 (W900 weaker), selection among 4 cells, fill-count artefact; gains partly in few files. Detect: forward x_ao_newlow300 vs active_only paired per run; revert = delete arm line from arms.json (param stays inert).

## 6. Independent cross-check (SKEPTIC)
2026-12-27 UTC. Recomputed with main bot.py (dd99cad), own per-file runner, 56 rec files, 30 s halting tick, active_only vs x_ao_newlow300.
1. NEEDED: partly. Halts on single falling CFB games are real, but active_only is a lottery arm (see 4); the fix is for a tail of an arm that is not evidence-backed.
2. ENHANCES: author's numbers reproduced exactly: AO +115.54 -> +200.69 (diff +85.2; TRAIN +19.8, TEST +65.3), up/down 32/22, worst file -20.77 -> -20.55. Bootstrap 90% CI of total paired diff [+25.7,+147.2]; ex-top-3 files +41.7; leave-one-file-out min +69.2. Fill sensitivity (my runs, total paired diff): queue credit 0.25 +57.7 (TEST +24.1); queue credit 0 (only strict through-prints) +54.7 but TRAIN -15.3 (sign flips on train); +1 tick adverse penalty +46.1 (TRAIN -1.5, TEST +47.6). Direction holds in every fill model, but gain is concentrated in TEST half. Caveat: in the strict/+1 tick models active_only itself is -268/-299 over 56 runs, so the filter reduces losses without making the arm profitable; its edge depends on the lenient fill model. 4 variant cells, 1 split, no leave-one-day-out (day tags not in rec filenames).
3. SAFE: existing active_only reproduced at +115.5384 on new code (matches author's before/after); newlow_win_s default 0, entry-only filter, no risk-limit or accounting change seen (bot.py lines 258-260, bids deque trimmed to 1000 s). Hand-derivation of 2 markets not redone this pass (time); engine fill path unchanged.
4. REGIME: gains concentrated in a few files (top-3 = 43 of 85); Christmas-week NFL/NBA/boxing runs dominate recent active_only results. Not a regime-robust claim.
FORWARD-TEST ONLY. Do not promote active_only or x_ao_newlow300 on this evidence; promotion needs >=100 forward units and positive paired diff.
VERDICT: CLEAR (as forward-test arm only; any promotion past that is OBJECTION until forward paired diff vs active_only >0 and the +1 tick/queue-credit-0 model shows the arm itself >=0)

## 7. Decision (MANAGER)
- APPROVE forward test only (Manager 2026-12-27 06:55 UTC). Needed: partly; enhances: replay yes in all fill models but arm itself negative in strict/+1tick models; Skeptic CLEAR; paper-only, no risk limits touched. No promotion: need >=100 forward units and positive paired diff vs active_only.

## 8. Post-deployment review
- pending, judge after >=100 forward units.
