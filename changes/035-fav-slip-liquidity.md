# 035 fav slip breakeven + fav entry-liquidity gate (x_fav*, x_fav_dip)

Status: REJECTED (no code shipped; validity finding recorded)
Author: analyst   Date: 2026-12-21 12:30 UTC   Touches: nothing on main (scratch bot.py copy with default-off fav_min_trades, fav_trade_win_min, fav_slip_k)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Researcher passes 17/18 (research/20261221-fav-slip-breakeven.md, -fav-entry-liquidity.md): x_fav* are taker entries at ask+0.005; if the edge dies at 1-2c slip the profit is a sim artefact, and entries on thin markets could be phantom prices. x_fav* are the only consistently positive arms (pooled x_fav85 +7.3, x_fav90 +4.8, x_fav80 +3.7, x_fav_dip +0.9), so a realism check is the highest-value loss-cut. Evidence: 31 rec files, ~63 fav games per arm.

## 2. Change (exactly what)
- Scratch only. fav_slip_k (default 0): extra slip = k*(ask-bid); fav_min_trades (0=off)/fav_trade_win_min: skip fav entry unless >= N prints on that slug in last W min. Not added to main or arms.json, so existing arms are trivially byte-identical.

## 3. Evidence
- 31 files, 50/50 by time (15 TRAIN/16 TEST), 4 bases x (ctl + 3 slips + 2 k + 6 liquidity) = 48 arms; paired bootstrap 90% CI over files. Scripts/output: 035-slip-liq.py, 035-analyze.py, 035-output.txt, 035-out.json.
- SLIP (sw_slip 0.01/0.015/0.02; TEST P&L vs ctl): x_fav80 +4.1/+3.0/+3.1 (ctl +3.7); x_fav85 +7.7/+6.9/+0.5 (ctl +7.3); x_fav90 +5.1/+4.3/+4.4 (ctl +4.8); dip +20.6/+20.0/+19.6 (ctl +21.2). Spread-proportional k=1.0 (pay one extra full spread): x_fav80 +1.1, x_fav85 +1.3, x_fav90 -1.7, dip +19.2.
- Whole-sample (63 games): x_fav85 ctl +21.0, at 2c slip +14.2 (two extra $-5 / $-1 losers appear: nba-lal-den, cfb-iowa-tenn flip to losses); dip ctl +34.3 -> +30.5 at 2c, still the single atl-was loser only. So: x_fav80/90/dip are slip-robust to 2c; x_fav85 is fragile at 2c (marginal-price games), still positive at 1.5c. The edge is real-ish but thin: each +0.5c slip costs ~$0.3-1 per 20 games.
- LIQUIDITY gate (min prints 3/8/15 in 5/10 min): inert-to-worse. TRAIN equal (+-0.3). TEST: x_fav80 +3.7 -> +2.3..2.5, x_fav85 +7.3 -> +6.3..6.4, x_fav90 +4.8 -> +4.2..4.3, dip +21.2 -> +20.3 (all paired CI upper ~0). Worst TEST run unchanged (-7.02, -6.56, -2.99, -1.70). Removes 1 fill, which was a winner. Fav games are busy, so the phantom-price worry does not materialise.
- Variants tried: 48 arms (2 families); nothing beats control.

## 4. Alternatives
- Do nothing (chosen). Alternative: raise default sw_slip for fav arms to 0.01 (accounting change needing Manager PROMOTE; evidence says P&L moves < $0.5 at 1c so not worth it). Alternative: only publish breakeven slip as caveat (done here).

## 5. Risks and rollback
- None; no code shipped. Caveat: replay fills at recorded ask with no depth; real taker fills at $5 may walk the book. n is ~63 games, one regime.

## 6. SKEPTIC
- Re-run: patch scratch bot.py per section 2 (3 default-off params in cfg, 6-line block in _fav), python3 changes/035-slip-liq.py <dir> out.json; python3 changes/035-analyze.py out.json (note: rename 'fav_dip_*' arms to 'dip_*' before analyze, as done here).

## 7. Decision (MANAGER)
- pending
