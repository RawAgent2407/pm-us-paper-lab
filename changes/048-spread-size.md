# 048 spread-scaled BUY size (x_sprsz05)

Status: IMPLEMENTED (forward arm only)
Author: analyst pass 49   Date: 2026-12-23   Touches: bot.py (param spread_size_s0, default 0 = off), arms.json (+x_sprsz05)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Champion (skip_live + min_spread .02) is the only consistent maker winner (+15.3 TRAIN / +16.4 TEST over 38 files) but pays fee p(1-p)*0.0695 on every clip regardless of how thin the quoted edge is: ctl TEST fees 8.4 on +16.4 net (about half of gross). Narrow-spread quotes carry the same fee and size but little edge.
- Source: research/20261223-spread-scaled-size.md (researcher pass 25 #1). Evidence is 38 files / ~800 fills; modest dollars (+6..+7 per 19 files), so this is a small-edge refinement, not a game changer.

## 2. Change
- `spread_size_s0` (default 0 = off). BUY qty = max(1, int(base_qty * min(1, spread/s0))). Sells unchanged. Order USD never exceeds the old order, so no risk limit changes (order_usd/max_pos/max_exposure/daily loss untouched).
- Arm `x_sprsz05` = champion params + spread_size_s0 0.05.
- Existing arms byte-identical: before/after replay of all 38 rec files (per-file EOF tolerant) — non-halting replay of 38 files, [pnl,fills,fees] before = after for all 11 arms (main commit f1afa9f):
  active_only 29.8558/6328/0.8302; base -12.7479/1718/0.7741; champion 29.7985/245/0.4489; no_live 5.1048/1269/0.6537; no_live_active -4.1868/1389/1.1385; x_crypto -24.3452/188/0.0; x_depth03 71.1228/1773/0.4296; x_depth05 94.9069/896/0.7452; x_fav80 31.4764/39/0.1539; x_fav85 36.3129/61/0.1384; x_fav_dip 31.0379/49/0.0404 - all IDENTICAL. New x_sprsz05 (same replay): 44.796/394/0.5153 vs champion 29.80/245.

## 3. Evidence
- Split: first 19 files TRAIN, last 19 TEST (by time). s0 grid {0.03,0.05,0.08} = 3 variants (+ctl); s0 not tuned beyond that; chosen 0.05 because worst run improves (s08 TRAIN is marginally higher, +20.5 vs +20.0, but its worst run is worse). Halting 30 s tick used, fees + sw_slip included.
| variant | TRAIN | TEST | worst run | fills TEST | fees TEST | dTEST vs ctl [90% paired bootstrap CI] | d ex-best-market |
|---|---|---|---|---|---|---|---|
| ctl champion | +15.33 | +16.43 | -6.73 | 406 | 8.4 | - | - |
| s0=0.03 | +17.39 | +22.62 | -6.73 | 422 | 8.0 | +6.19 [+1.9,+11.8] | +3.97 |
| **s0=0.05** | +20.04 | +23.73 | -5.63 | 428 | 6.7 | +7.30 [+2.8,+12.5] | +5.06 |
| s0=0.08 | +20.48 | +22.68 | -7.57 | 422 | 5.3 | +6.25 [+0.3,+12.8] | +3.87 |
- +1 tick adverse penalty on BUY fills (ctl +3.9/+3.2): s05 TRAIN +10.90 / TEST +13.83, worst run -6.77 vs ctl -7.79, dTEST +10.61 [+5.6,+16.5], ex-best-market +8.51. Sign survives.
- Units: 19 files x markets; fees fall 20%. Script: changes/048-spread-size.py, output changes/048-output.txt (args: main_repo databranch_dir; monkeypatches bot.strategy, equals the bot.py rule).
- Not done: leave-one-day-out (files are ~1 day each, 19-file halves cover it coarsely); no queue credit in sim (as for all arms).

## 4. Alternatives
- Do nothing: loses +7 per 19 files and fee drag stays.
- Hard min_spread floor on champion bands (046): REJECTED, worse worst run. Size-only shrink avoids that.
- Apply to base/active_only: researcher's numbers there were erratic; not tested for shipping (no new arm).

## 5. Risks / rollback
- Many tiny 1-2 share clips at high prices; fill model gives no queue credit so tiny clips may be over-credited. Forward fills are the real test. Rollback: delete x_sprsz05 from arms.json (param is inert when 0).

## 6. Independent cross-check (SKEPTIC)
(pending)

## 7. Decision (MANAGER)
(pending: APPROVE forward only)
