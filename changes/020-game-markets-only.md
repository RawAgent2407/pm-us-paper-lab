# 020 game_markets_only filter for active_only (explore 20261219-winner-drill ITEM A)

Status: REJECTED (no code on main, no arm)
Author: analyst   Date: 2026-12-19 15:30 UTC   Touches: none shipped (tested a 3-line default-off param in a scratch copy of bot.py, reverted)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Explorer found (results per_market, 20 runs) that non-game markets (slug prefix not aec/asc/tsc) lose in active_only in both halves (-19.9 / -17.6). Candidate: quote only game slugs. Source: explore/20261219-winner-drill.md.
- Evidence level: ~300 (run, market) units, but the loss-avoidance is only ~$1/run and active_only itself is a 3-outlier-game arm.

## 2. Change (tested, not shipped)
- `game_markets_only` (default False) + `game_prefixes=[aec,asc,tsc]` in Engine.allowed(). Tested as scratch arms t_ao_gmo (active_only+gmo), t_base_gmo, t_nla_gmo.
- Existing arms identical before/after on all 23 rec files (per-arm full results JSON compared: identical = True). Harness tolerates the truncated rec/1797504921 (stops at EOF).

## 3. Evidence
Per-run offline replay (fresh Engine per rec file, fees+slip included by simulator), 23 files, 50/50 by time: tuned nothing (1 variant per base arm, 3 arms total). Train = oldest 11, test = newest 12.
| arm | TRAIN | TEST |
|---|---|---|
| active_only | -19.56 | +124.08 |
| active_only+gmo | -24.62 | +157.82 |
| base | -70.89 | -62.86 |
| base+gmo | -26.19 | +123.10 |
| no_live_active | -3.23 | -19.26 |
| nla+gmo | +0.66 | -1.16 |
- Paired (file,market) units, active_only+gmo minus active_only: TRAIN -5.06 CI90 [-48.3,+33.7] (156 units); TEST +33.74 CI90 [+6.1,+66.0] (144 units); TEST ex best unit +20.5.
- Worst single run: TEST -14.35 vs -8.88 (WORSE; run 1797460280: -1.65 -> -14.35 with 1496 fills, game-only quoting concentrated risk in live games). Worst TRAIN -10.99 vs -9.54. Ship criterion (worst TEST run no worse) FAILS.
- TEST gmo: +157.8, of which ex-top-3 markets (lal-min +41.9, sf-lac +32.1, atl-den +20.3) = +63.6; the arm is still the same outlier-game lottery. Fees TEST 9.55 -> 1.91, fills 7166 -> 8588 (more passive fills in games).
- Sign is not stable: hurts train (-5.1), helps test (+33.7); the explorer's train gain (+19.9) came from results/per_market and did not reproduce under replay on the 23 rec files. Per-run diff in TEST: positive in 7 runs, negative in 2 (first test file -12.7).
- +1 tick adverse / leave-one-day-out not run: ship criterion already failed.

## 4. Alternatives considered
- Do nothing (chosen): active_only already has the same outlier-driven profile with or without the filter.
- Shrink exposure in game markets instead of filtering non-game ones: not tested here; would alter existing arm behaviour.
- nla+gmo: ~0 on both halves (+0.66 / -1.16), i.e. just abstention.

## 5. Risks and rollback
- None (nothing shipped). Re-test when rec/ holds >=2x units and a stop on live-game inventory exists.

## 6. Independent cross-check (SKEPTIC)
- NEEDED? Problem is weak: baseline active_only recomputed (fresh Engine per rec file, 22 readable files; 1797504921 is truncated gz and unreadable by plain replay): TRAIN -19.56, TEST +124.14 (author +124.08, tolerated-truncation diff). Matches. TEST positive is the 3-game lottery (lal-min, sf-lac, atl-den), so the 'non-game loses' premise is a small slice of an outlier-driven arm.
- ENHANCES? No. Author's own table: gmo hurts TRAIN (-5.06), helps TEST (+33.7), worst TEST run worse (-14.35 vs -8.88), ex-top-3 +63.6 of +157.8. Sign flip + failed ship criterion; 3 variants, no multiple-testing issue since none ships. base TRAIN/TEST -70.89/-62.87 reproduced exactly. Not re-run: LOMO / +1 tick / 5s delay (moot, rejected).
- SAFE? Nothing shipped; main head 5432ac5 has no bot.py change. Control arms reproduce stock (newest file base -2.4844, active_only -2.2513, champion -0.0004 match results/1797666747.json).
- REGIME: TEST dominated by one NFL Sunday + NBA game day; 22 files over ~5 days.
VERDICT: CLEAR (rejection sound; nothing may be promoted)

## 7. Decision (MANAGER)
- REJECT (agree). Not needed (~$1/run); does not enhance: train -5.1, worst test run worse (-14.35 vs -8.88), gain is top-3-run lottery; Skeptic CLEAR, recomputation matches. No code shipped, paper-only, no risk-limit change. (Manager 2026-12-19 18:55 UTC)
