# 025 fav maker entry (x_fav with passive entry instead of taker)
Status: REJECTED
Author: analyst (engineer)   Date: 2026-12-20 UTC   Touches: nothing on main (harness subclass only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- ROTATION newest entry = SWITCH x_fav80 -> x_fav85 (run 1797727143: x_fav80 -6.56 on 6 fills). x_fav* are the only money-makers besides active_only; each entry pays taker fee 0.0695*p*(1-p) (~0.9c/share at p=.85) + sw_slip 0.005 = ~1.4c/share, ~10% of the ~15c upside at p=.85. Idea (new mechanism for this family): enter the favorite with a resting BUY at bid+0.001 (maker, no fee, no slip, no queue credit; fills only on a real print <= our price), same fav_th/fav_max/one-entry-per-game/redeem rules.
- Evidence base: 26 rec files, TRAIN = oldest 13, TEST = newest 13; x_fav80/85/90 = 21 TRAIN fills, ~28 TEST fills (small n: every claim is weak).

## 2. Change (tested offline only; NO code on main)
- Harness: Engine subclass (changes/025-fav-maker-entry-harness.py) with param fav_maker; YES order matches prints directly, NO-side order matches prints at 1-price and book cross (1-bid <= price). Stock arms run in the same engine unchanged (super()._fav), so they equal stock replay. main/bot.py/arms.json untouched (arms 9).

## 3. Evidence it helps
Per-run independent replays (changes/025-fav-maker-entry.py), 4 maker variants tried (th .75/.80/.85/.90), tuned on TRAIN only.
| arm | TRAIN pnl (fills) | TEST pnl (fills) | worst TEST run |
|---|---|---|---|
| x_fav80 taker | +19.12 (21) | +7.69 (29) | -6.56 |
| x_fav85 taker | +13.73 (21) | +14.48 (28) | -1.99 |
| x_fav90 taker | +8.97 (21) | +3.48 (28) | -2.99 |
| maker th.75 | +8.01 (13) | +7.70 (24) | -3.24 |
| maker th.80 (train-best) | +9.03 (8) | +8.71 (25) | -2.43 |
| maker th.85 | +6.34 (8) | +4.87 (23) | -3.56 |
| maker th.90 | +4.15 (9) | +2.18 (23) | -3.94 |
- Paired per-run diff maker80 - taker80: TRAIN -10.09 (90% CI of mean per run [-1.31,-0.29], excludes 0, worse); TEST +1.02 (CI [-0.64,+0.84], spans 0), and the whole TEST gain is one run (1797727143: -6.56 -> -2.43) where the taker lost. vs x_fav85 (the ACTIVE arm): TEST -5.78, TRAIN -4.70.
- Why: passive entry misses the favorites that keep rising (fills 8 vs 21 on TRAIN); the missed trades were the winners (adverse selection of maker fills), exceeding the ~1.4c/share saved.
- Ship rule (TEST>0 and worst run no worse than x_fav80) is technically met by th.80 (+8.71, -2.43 vs -6.56), but the paired TRAIN diff is significantly negative and the TEST edge is one run, so I do not call it an improvement. Not run: leave-one-market-out, +1 tick penalty (would only hurt maker).

## 4. Alternatives considered
- Do nothing (chosen): x_fav85 taker stays best (pooled +14.48, TEST +14.48).
- Taker with fav_th tweak: already covered by x_fav80/85/90.
- Blend (maker first, taker after N min): doubles variants on ~50 units; not justified.

## 5. Risks and rollback
- None (nothing deployed). Revisit when fav fills >= ~100.

## 6. Independent cross-check (SKEPTIC)
- Re-ran 025 harness myself: every number reproduces exactly (TRAIN x_fav85 +13.73/21, x_fav80 +19.12/21, fm80 +9.03/8; TEST x_fav85 +14.48/28, x_fav80 +7.69/29, fm80 +8.71/25, worst -2.43 vs -6.56). Maker fills 8 vs 21 fills on TRAIN = adverse selection; TRAIN paired diff negative; TEST edge is one run (1797727143). 4 variants tried, tuned on TRAIN, fm80 is not TRAIN-better than taker anyway. Not run by author or me: LOMO, +1 tick, 5s delay (would only hurt maker/taker equally). Even the taker arms are tiny n (21+28 fills, ~10 games per arm, settle proxy bid>=0.98 optimistic, favs hold to result so a few upsets decide P&L): no validated edge. Safe: harness-only subclass, bot.py/arms.json untouched. Regime: ~3 days, weekend sports. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-20 06:50 UTC): agree. Skeptic CLEAR reproduces exactly; maker fills 8 vs 21 on TRAIN (adverse selection), TEST edge is one run, n tiny. No code on main, paper-only, no risk limits touched.

## 8. Post-deployment review
- n/a
