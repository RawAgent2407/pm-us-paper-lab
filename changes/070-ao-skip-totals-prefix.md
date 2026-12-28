# 070 - active_only: skip tsc (game-total) / tsc+asc markets (loss cut from run 61)

Status: REJECTED (skip_tsc, skip_tsc_asc); only_aec variant = same as 069, NOT shipped (worst-TEST gate fails by $0.5)
Author: analyst pass 91   Date: 2026-12-28 12:30 UTC   Touches: nothing shipped (arms.json/bot.py untouched; existing param skip_prefix, changes/055)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Run 61 (1798432027) active_only -15.61 (324 fills, HALTED). Per market: tsc-nfl-jax-dal total-56pt5 -16.95, total-55pt5 -15.73 (= -32.68 on two totals ladders), aec jax-dal +13.67, asc neg-2.5 +4.04. x_ao_newlow_asklow300 same run -2.64: tsc -10.62/-6.02. base: tsc -14.93/-11.21. So ONE market family (tsc totals) explains >200% of the run-61 loss for active_only.
- Replay of 60 rec files (rec/1797504921 truncated, skipped), per prefix P&L active_only: aec +278.5, tsc +50.2, asc -11.1, tec -27.1, aachc -17.2, aqc -15.4, aimrc -16.0. So tsc is net POSITIVE in replay; the run-61 loss may be noise.
- Source: own finding (run 61 per_market), explorer/researcher none.

## 2. Change (exactly what)
- Arms-only test: active_only + skip_prefix ["tsc"]; + ["tsc","asc"]; (+ allow_prefix ["aec"] = 069 repeat). Nothing implemented; no main commit; existing arms trivially unchanged.

## 3. Evidence it helps
Real Engine via replay.replay per file, 60 files, 30/30 time split, no tuning (3 pre-specified variants, 1 split). Paired per-file diff vs active_only, 90% bootstrap CI (4000 resamples), units = dollars after modelled fees/slippage of the replay fill model:
| variant | TRAIN diff [CI] | TEST diff [CI] | ALL | up/down files | ex-top3 ALL |
| skip_tsc | -53.9 [-126.4,+6.1] | +56.9 [-1.3,+136.1] | +2.9 | 4/8 | -63.9 |
| skip_tsc_asc | -44.2 [-122.6,+24.0] | +168.5 [-28.6,+448.8] | +124.3 | 12/13 | -71.8 |
| only_aec | +165.9 [+22.9,+335.0] | +570.6 [+202.3,+1007.2] | +736.5 | 50/9 | +323.0 |
Absolute TEST P&L: plain +43.2, skip_tsc +100.0, skip_tsc_asc +211.6, only_aec +613.8. Worst TEST file: -25.5 / -25.5 / -25.1 / -26.0.
- skip_tsc, skip_tsc_asc: TRAIN negative, CIs span 0, ex-top3 negative, gain carried by few files => REJECT. Do not retest prefix drops for tsc/asc.
- only_aec: strong in both halves, but (a) replay with exposure freed from other families inflates fills (069: +56%), (b) arm 054 (aec-only) was retired forward, (c) worst TEST file -26.0 vs -25.5 fails the order's "no worse" gate. Per rule not shipped; decision belongs to MANAGER (see 069).
- Not run: leave-one-market-out, +1 tick adverse (reject variants moot; only_aec is 069's).

## 4. Alternatives
- Do nothing (chosen for tsc/asc): run-61 tsc loss is one game, replay says tsc is +50 overall.
- only_aec arm x_ao_game (069): forward test is cheap (arms 9/14) and run-61 aec +13.7 vs tsc -32.7 points the same way; gate miss is $0.5 on one file.

## 5. Risks and rollback
- Nothing shipped. If MANAGER adds only_aec arm: revert = delete arm from arms.json.

## 6. Independent cross-check (SKEPTIC)
(Skeptic 2026-12-28 12:50 UTC) Not re-run for skip_tsc variants (rejected, no code). Re-ran only_aec: paired TRAIN +165.9 [+26.3,+326.0], TEST +570.6 [+228.0,+1007.4], all +736.5, ex-top3 +323.0, up/down 50/9: exact match to author. Run 61 per_market (tsc -32.7 on two totals ladders vs active_only -15.61) consistent with results/1798432027.json (active_only -15.6051, 324 fills, halted). Rejection of skip_tsc/skip_tsc_asc sound (TRAIN negative, CIs span 0, ex-top3 negative); one game is not a family-level finding. Do-not-ship of only_aec defers to 069. VERDICT CLEAR.

## 7. Decision (MANAGER)
(Manager 2026-12-28 12:55 UTC) REJECT (agree with Analyst): tsc is net positive in replay (+50.2), run 61 loss is one game; skip variants rejected, only_aec = 069 (rejected).

## 8. Post-deployment review
n/a
