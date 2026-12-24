# 054 prefix allowlist (allow_prefix) for active_only
Status: IMPLEMENTED (forward arm x_ao_pfx)
Author: analyst  Date: 2026-12-24 UTC  Touches: bot.py (param allow_prefix, default []), arms.json (+x_ao_pfx)  Paper-only: yes

## 1. Problem (is this change NEEDED?)
- active_only, 42 rec files, halting 30 s tick, 21/21 file split: TRAIN +40.9 / TEST -48.2 (worst run -20.2, fees 15.4 TEST; 8 of 21 TEST runs halted). With +1 tick buy penalty -133/-149. Researcher pass 28 #1 attributes the loss to non-aec market types (asc spreads, tec futures, aimrc, aachc): negative in BOTH halves, taker-fee flattening of that inventory.
- Evidence units: 204 markets, 42 files. Source: research/20261224-prefix-allowlist-active-only.md.

## 2. Change (exactly what)
- `allow_prefix` (list, default [] = off): Engine.allowed() returns False when set and slug.split('-')[0] not in list. "Not allowed" = no new BUY, exits of held inventory unchanged (existing path).
- Arm x_ao_pfx = active_only {min_recent_trades 3} + allow_prefix ["aec"] (aec-only = conservative; tsc is 5 units total so excluded).
- Existing arms identical, all 42 files, native arms.json, before vs after bot.py (pnl, fills, fees summed): base -309.524/7163/191.0361; no_live -121.8803/2293/68.0272; active_only -7.277/12294/28.911; no_live_active -35.8471/1813/27.1788; champion 28.6457/717/17.1801; x_crypto -18.3776/188/5.3412; x_fav80 21.3335/76/0.2641; x_fav85 22.7717/75/0.1555; x_fav_dip 35.4756/54/0.0405; x_sprsz05 41.0239/794/12.9323; x_ao_sz2 167.1408/13025/9.5203. `diff before after` shows only the added x_ao_pfx line (+93.5985, 18065 fills, fees 3.12).

## 3. Evidence it helps
Script changes/054-prefix-allowlist.py, output 054-output.txt. 21/21 split by file; prefix choice visible on TRAIN (every losing prefix negative on TRAIN too). 3 variants per base ({aec,tsc}, {aec}), 2 bases = 4 non-control cells.
| active_only | TRAIN | TEST | worst TEST | fees TEST | dTEST vs ctl, 90% CI (file units, 21) | LOMO min TEST | halted TEST |
|---|---|---|---|---|---|---|---|
| control | +40.9 | -48.2 | -20.2 | 15.4 | - | -65.5 | 8 |
| allow aec | +34.7 | +58.9 | -13.5 | 0.8 | +107.1 [+31.1,+224.6] | +33.9 | 6 |
| allow aec+tsc | +62.3 | +51.3 | -13.5 | 0.8 | +99.5 [+16.9,+220.4] | +26.7 | 6 |
- +1 tick adverse penalty: ctl -133.5/-148.9; aec -82.3/-76.6 (d +72.2 [+49.4,+95.7]); sign of absolute P&L stays NEGATIVE under penalty, improvement holds.
- Ship rule: TEST>0 after fees (+58.9) and worst TEST -13.5 no worse than -20.2: met. Leave-one-market-out min TEST stays positive.
- Tried on x_ao_sz2 (no min_spread, matches the real arm): ctl +48.5/+118.7; aec+tsc +43.7/+148.5 (d +29.8 [-45.5,+122.4]); aec +35.4/+90.9 (d -27.8 [-119,+70]). NOT shipped: CI spans 0, aec worse. Penalty: no gain. REJECTED for sz2.
- Caveats: tiny-clip fills have no queue model (researcher qc .25 analysis: active_only aec-only ~ -3 TEST), 5 s delay untested, one 9-day window, top markets carry P&L, coverage loss (new leagues/prefixes excluded).

## 4. Alternatives
- Do nothing: active_only stays -48 TEST, 8/21 halted runs.
- Hard category skip_cats / skip_prefix list (mirror): researcher skip {asc,tec,aimrc,aachc} +54.8/+34.8, weaker and needs enumerating prefixes.
- Put on champion: champion has 0 fills in aec (skip_live); inert. Rejected.

## 5. Risks and rollback
- Overfit to prefix mix on one window; qc sensitivity; non-aec winners excluded. Detect: x_ao_pfx forward vs active_only over >=100 fills. Revert: delete x_ao_pfx from arms.json (param is default off; other arms byte-identical).

## 6. Independent cross-check (SKEPTIC)
2026-12-24 00:50 UTC, main 74f23cf, 42 rec files, native bot.py/arms.json.
1 NEEDED: partly. active_only really is negative (-7.28 all files, TEST -48; reproduced). But the "problem" is non-aec inventory plus tiny-clip fills with no queue model; active_only is not a champion candidate anyway.
2 ENHANCES: author script rerun on 74f23cf, output IDENTICAL (TEST ctl -48.19 -> aec +58.92, d +107.1 [+31.1,+224.6]; +1 tick d +72.2 but absolute -76.6, i.e. still a loser). Native x_ao_pfx = +93.60 / 18065 fills / fees 3.12 (matches author). Concentration is severe: only 14/42 files positive (ctl 11/42); top-3 files = +125.1 = 134% of total, ex-top-3 files = -31.5; top-5 markets (lal-min 12-16 +41.9, cfb iowa-tenn, nfl den-lv, nba atl-den, nfl det-min) carry everything, ex-top-5 markets = -33.0 over 55 markets. Leave-one-DAY-out min total +49.4 (positive, but depends on the 12-16/12-20 weekend days). d>0 in 31/42 files, so the gain vs ctl is broad, the absolute edge is not. Selection: prefix was picked from researcher analysis of the same window (2 variants x 2 bases, 4 cells; sz2 base failed: aec d -27.8 CI spans 0, so the idea does not generalise across bases). 5 s fill delay NOT tested; no queue model; 12-18k tiny-clip fills.
3 SAFE: bot.py diff d9a0cb3 vs 4ba9665 is +2 lines, default [] (off), only blocks new BUYs, exits untouched. Replay of ebaab87 vs 74f23cf bot.py+arms.json on all 42 files: all 11 existing arms byte-identical (pnl, fills, fees, per-market); only x_ao_pfx is new. No risk-limit/accounting change. Hand-derivation of 2 markets NOT done this pass (no fill log in results; engine per-market sums equal arm pnl).
4 REGIME: NBA +69, NFL +39, CFB -9, ATP -8; all P&L from aec markets (by construction); one 9-day window, dominated by 12-16, 12-20 and 12-21 files.
Verdict scope: forward paper test only. PROMOTION OBJECTION stands (not a champion/ACTIVE candidate) until: >=100 forward x_ao_pfx fills with positive absolute P&L beating active_only, a +5 s delay replay still positive, and ex-top-3-files P&L >= 0 on a fresh window.
VERDICT: CLEAR

## 7. Decision (MANAGER)
APPROVE forward test only (Manager 2026-12-24 00:55 UTC). No promotion.
- Needed: active_only loses (TEST -48) so a loss filter is relevant, but weak: 14/42 files positive.
- Enhances: replay TEST d +107 CI [+31,+225] but ex-top-3 files -31.5, +1 tick absolute -76.6, NBA/NFL only, no queue model, 5 s delay untested. Not proven.
- Skeptic CLEAR (identical reproduction), paper-only, default-off param, no risk limits touched.
- Promotion needs >=100 forward fills positive and beating active_only, 5 s-delay replay positive, ex-top-3 files >= 0 on a fresh window.
