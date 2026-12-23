# 051 convex spread-scaled size with dust drop (x_ao_sz2)

Status: IMPLEMENTED (forward arm only; fragile, see section 3 caveats)
Author: analyst pass 52   Date: 2026-12-23   Touches: bot.py (params spread_size_pow default 1, spread_size_drop default 0), arms.json (+x_ao_sz2)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- active_only (the only arm with big volume that has not been proven) loses on unseen data: ctl TEST -42.99 (no penalty) / -140.35 (+1 tick), worst run -20.20, 4934 fills TEST. base: TRAIN -110.5 / TEST -181.9, fees 96 on 3370 TEST fills. Fee drag is large: base fees 96 vs net -182; narrow-spread dust clips pay full-size fee ratio with no edge.
- Evidence: 40 rec files, 20/20 split by time. Source: research/20261223-quad-size-drop-dust.md (pass 26 #1). Extends 048 (x_sprsz05, floor of 1 share kept).

## 2. Change
- `spread_size_pow` (default 1) and `spread_size_drop` (default 0). With spread_size_s0>0: q = int(q*min(1,spread/s0)**pow); if q<1: drop=1 skips the BUY, else q=1. Sells unchanged; order USD never above old order; no risk limit changed.
- Arm `x_ao_sz2` = active_only + s0 0.05, pow 2, drop 1. Arms now 13/14.
- Existing arms byte-identical (non-halting replay of all 40 files, main before vs after, [pnl, fills, fees]): base -292.4653/6953/180.5352; no_live -112.1969/2193/64.7555; active_only -1.553/12029/26.8625; no_live_active -29.2894/1745/25.6788; champion 29.0398/691/16.7782; x_crypto -16.8295/173/5.0651; x_fav80 20.1901/75/0.2641; x_fav85 21.9415/74/0.1555; x_fav_dip 34.6454/53/0.0405; x_depth03 102.7272/1939/6.9027; x_depth05 154.4354/1011/3.2142; x_sprsz05 41.5795/768/12.6576 - before = after, IDENTICAL. New arm through real bot.py: 168.4821 (= script TRAIN+TEST 44.05+124.44).

## 3. Evidence
- 20/20 split by file time; spec (s0 .05, pow 2, drop) fixed in advance by research, NOT tuned on TEST. 5 variants run in total (p2s05, p2s08, p3s05 plus robustness p2s04, p2s06). Halting 30 s tick, fees + sw_slip included. Script changes/051-quad-dust.py, output changes/051-output.txt.
| active_only | TRAIN | TEST | worst TEST run | fills TEST | fees TEST | dTEST vs ctl [90% CI] | ex-best-market |
|---|---|---|---|---|---|---|---|
| ctl | +41.44 | -42.99 | -20.20 | 4934 | 13.9 | - | - |
| **p2s05 (x_ao_sz2)** | +44.05 | +124.44 | -13.46 | 8707 | 4.0 | +167.4 [+61.8,+290.9] | +138.2 |
| p2s08 | +44.14 | +97.16 | -5.08 | 4804 | 2.7 | +140.2 [+44.9,+240.8] | +107.0 |
| p3s05 | +45.41 | +94.81 | -11.06 | 4966 | 3.2 | +137.8 [+52.6,+228.0] | +114.3 |
- With +1 tick adverse penalty on BUY fills: ctl -129.2/-140.4; p2s05 +9.5/-16.3 (d +124 [+81,+169]); p2s08 +3.4/+1.4; p3s05 +16.7/+3.4. Improvement vs control survives in every cell; absolute TEST is only ~0 under the penalty.
- base (not shipped): ctl -110/-182 -> p2s05 +47/+95 (+1 tick: +4/-28.5). champion: p2s08 d +6.2 [-0.3,+13.4], p2s05 d +2.7 [-5.1,+10.3] (CI spans 0, not shipped; x_sprsz05 covers it).
- Fragility (honest): p2s04 TRAIN only +9 (+1 tick -48/-32) and p2s06 TEST +101, so the result depends on the int() rounding boundary around s0; s0 0.05..0.08 fine, 0.04 breaks. Fills rise (8707 vs 4934) because many small clips fill; per-fill edge in the sim has no queue, so tiny clips may be over-credited. Ship rule met without penalty (TEST>0, worst -13.5 vs -20.2) but NOT with +1 tick for s0 .05 (-16.3). Leave-one-day-out not done.

## 4. Alternatives
- Do nothing: active_only keeps -43/-140 TEST and worst -20. Rejected: forward test is cheap, arm is isolated.
- Hard min_spread 0.03/0.05 (research controls): worse on TRAIN and worst run (-22); 046 band min_spread rejected. 
- x_sprsz05-style linear floor-1 (048): dust kept; research shows linear/floor variants lose.

## 5. Risks and rollback
- Over-credited dust fills (no queue); forward P&L may be ~0 or negative. Detect: x_ao_sz2 forward vs active_only over >=100 fills; if forward <= active_only or negative with the same fills, REVERT by removing the arm from arms.json (bot.py params stay default-off).

## 6. Independent cross-check (SKEPTIC)
- Re-ran changes/051-quad-dust.py on main 4ba9665 with 41 rec files (author had 40; split 20/21 so TEST gained one file). TRAIN IDENTICAL to author in every cell. TEST differs only by the added file: ao ctl -42.99 -> -48.85, p2s05 +124.44 -> +122.64 (d +171.5 [+62,+294]), p2s08 +95.6, p3s05 +93.2; +1 tick: ao ctl -149.7, p2s05 -18.4 (d +131 [+91,+175]), p2s08 -0.3, p3s05 +1.6. Author numbers reproduce.
- NEEDED: yes. active_only TEST -49 (-150 penalised), worst -20.2; base fees 102 of -192.
- ENHANCES (native arm, bot.py x_ao_sz2 vs active_only, 41 files, no halting): total ao -7.4 -> sz2 +166.7; d>0 in 32/41 files; leave-one-file-out d +114..+197; odd/even files d +76/+98; only 20/41 files positive for sz2, worst -13.5; top-3 files = +136.5 of +166.7 (82%). Multiple testing: 5-6 variants on one split, spec fixed a priori, all positive d; but p2s04 TRAIN +9 / pen -48 shows rounding-boundary fragility. Fills 12,964 tiny clips (8,740 TEST vs 4,972): no queue model, 5 s fill delay NOT tested, absolute TEST under +1 tick is about 0 or negative (p2s05 -18.4). Replay P&L is likely over-credited on dust clips.
- SAFE: git diff f1afa9f..4ba9665 bot.py: new params default pow=1/drop=0 and the old branch is taken unchanged, so the 12 existing arms are byte-identical by code path; arm only reduces BUY qty (q<=old q), held*bp<max_pos_usd and exposure checks untouched, no risk limit/accounting change, SELL untouched. Not re-hand-derived two markets this pass (accounting code unchanged since 048 check).
- REGIME: one ~9-day window, NFL/NBA/CFB dominated; 3 files carry 82% of P&L; one CFB game = -19.4 of active_only's worst run. Mid-December only, no weekday/sport split proven.
- Standing conditions: forward-only, no promotion until >=100 forward x_ao_sz2 fills beat active_only AND absolute forward P&L >0, plus a 5 s-delay replay.
VERDICT: CLEAR (forward test only; objection to any promotion)

## 7. Decision (MANAGER, 2026-12-23 15:55 UTC)
- (18:55 UTC update: Skeptic CLEAR forward-only -> APPROVE forward test only, no promotion.) HOLD forward-only. Needed: yes (active_only TEST -43, worst -20.2). Enhances: unproven (replay only, no queue model, fragile at s0 0.04, absolute TEST ~0 with +1 tick). Skeptic section 6 empty, so NO promotion and nothing beyond the isolated paper arm. If Skeptic returns OBJECTION or recomputation disagrees, remove x_ao_sz2 from arms.json. Paper-only, no risk limit touched (checked).

## 8. Post-deployment review
- (pending, >=100 forward x_ao_sz2 fills)
