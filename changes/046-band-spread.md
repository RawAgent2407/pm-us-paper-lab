# 046 band min_spread (ms_mid/ms_ext) for champion
Status: REJECTED (no code on main; patch lived only in scratch bot.py)
Author: analyst   Date: 2026-12-23 00:40 UTC   Touches: none (would be bot.py ms_* params + arm x_band_spread)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Source: research/20261223-band-min-spread.md (pass 24 #1): mid-band floor wider, extreme band looser to cut fees. Champion on 37 rec files, 30s halting tick, TEST = newer 50% of files: +17.5 after fees, 400 fills, fees 7.8. Fee is only 7.8 of ~17.5 net, so even a perfect fee cut is bounded; evidence is ~400 fills, <100 independent market units per half. Marginal need.

## 2. Change (exactly what)
- Params ms_mid, ms_ext (default None = off), ms_lo/ms_hi; need = ms_mid if ms_lo<=bid<=ms_hi else ms_ext. Not committed (rejected). Existing arms would be untouched by construction (None = old path).

## 3. Evidence
- Script changes/046-band-spread.py, output changes/046-output.txt. 37 files (truncated file kept partial), tune on first 18 / report last 19, 5 variants + control (grid taken from researcher, so the 5 are all of the variants tried), paired bootstrap 90% CI over per-file TEST diffs, +1 tick adverse buy penalty, drop-best-market-diff.
- No penalty, TEST: ctl +17.51; best b03_02_30 +19.10 (d +1.59, CI [-2.0,+5.8]); the researcher's pick b03_015_25 +17.23 (d -0.28 [-6.3,+5.6]); the other three -2..-4. Researcher's +24.9 did NOT reproduce (different engine/definition of champion, no CI).
- With 1-tick penalty: ctl +4.62; b03_02_30 +8.21 (d +3.59 [-0.5,+8.4], ex-best-market +1.57). Still CI includes 0.
- Worst TEST run: ctl -6.73; every variant -7.81..-10.59 = WORSE. Fails the "worst run no worse" gate.
- Variants TRAIN is higher (+17..+20 vs +15.5) but TEST flips, i.e. no stable gain.

## 4. Alternatives
- Do nothing (chosen). Raise min_spread to 0.03 flat: already within champion tuning history (optimizer), not retested.

## 5. Risks and rollback
- None, nothing shipped.

## 6. Skeptic
- Re-run: python3 changes/046-band-spread.py <dir with bot.py containing ms_* patch> <databranch dir>. Patch = `_need_spread()` helper replacing cfg["min_spread"] in strategy().
- Skeptic 2026-12-23 00:50 UTC: NEEDED? fee 7.8 of +17.5 bounds any gain; weak. ENHANCES? author output (046-output.txt) consistent: no-penalty TEST d -3.98..+1.59, every CI spans 0; +1 tick best d +3.59 [-0.5,+8.4], ex-best-market +1.57; worst run worse in all 5 variants (-7.81..-10.59 vs -6.73); 5 variants on one 18/19 split, one regime window. Not re-executed (scratch patch not shipped, nothing on main). SAFE: nothing shipped, main unchanged (e891905). Rejection sound.
- VERDICT: CLEAR

## 7. Decision
- Pending MANAGER; recommendation REJECT. Do not retest band min_spread.
