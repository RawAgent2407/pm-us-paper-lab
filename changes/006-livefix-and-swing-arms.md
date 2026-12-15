# 006 - skip_live age fix (x_livefix) and Polymarket swing mode (x_swing_mom, x_swing_fade)

Status: IMPLEMENTED (forward test only; champion unchanged)
Author: Claude Code (local session, user-requested)   Date: 2026-12-15 UTC   Touches: bot.py, arms.json   Paper-only: yes

## 1. Problem (NEEDED?)
- changes/005 found skip_live treats long-dated futures (gameStartTime months in the past) as permanently live, so champion skips most futures. Unknown whether champion's gain vs base comes from skipping live games or from skipping futures.
- The only large win so far (+4.63, apdc-trumpadmin-2026-howlut) was a directional hold during an 18c -> 31c move. User asked to test swing (directional, hold for hours) on Polymarket.

## 2. Change
- `live_max_age_hours` (0 = off = old rule): with skip_live, an event time older than N hours is treated as a long-dated future, not live. Arm x_livefix: skip_live, live_max_age_hours=6.
- `mode="swing"` (default "mm"): taker entry at ask + sw_slip (0.5c) when mid moved >= sw_move (3c) over sw_lookback_min (30 min) and the book spread <= 3c; exit at bid - slip on +5c take / -4c stop / 240 min / halt; 120 min cooldown per market; full taker fee on both legs; $5 per trade, exposure and daily-loss limits unchanged. No book depth is recorded, so taker fills assume enough size (optimistic) offset by slippage (conservative).
  - x_swing_mom: buy after a rise; x_swing_fade: buy after a drop; both skip sports.
- Existing arms unchanged: replay of all 5 recordings reproduces base -22.34, champion -8.39 and all 005 arms exactly.

## 3. Evidence (in-sample replay of 5 recordings; no validate split)
| arm | P&L | fills | per run |
|---|---|---|---|
| champion | -8.39 | 144 | 0, -0.85, -2.25, -4.34, -0.94 |
| x_livefix | -27.42 | 492 | 0, -6.37, -7.44, -8.68, -4.93 |
| x_swing_mom | -6.42 | 11 | 0, -0.48, -1.06, -4.87, 0 |
| x_swing_fade | -10.98 | 14 | 0, -2.08, -2.01, -5.27, -1.63 |
- x_livefix is WORSE than base (-27.42 vs -22.34): champion's advantage comes from skipping long-dated futures (MVP, season-win markets), not from skipping live games. Suggest a follow-up arm that skips futures explicitly.
- Swing: round-trip cost on a 20c contract is ~5c (spread + 2 x 0.5c slip + 2 x taker fee ~1.1c) = ~25% of price, far more than typical 30-min moves. Both swing arms lost in 4 of 4 active runs; momentum whipsawed on the Lutnick market (-2.63) that market making profited from.
- Tiny samples (11 and 14 trades). Forward test only.

## 4. Alternatives
- Swing with maker (limit) entries to avoid taker fees: needs queue modelling; later.
- Fix skip_live in the champion: rejected, the fix makes results worse.

## 5. Risks and rollback
- Swing taker fills ignore depth (optimistic). Revert: delete the 3 arms from arms.json, or git revert the commit on main.

## 6. SKEPTIC
- 2026-12-15 18:35 UTC SKEPTIC. Replay at a3fcaf6: x_livefix -35.39 pooled (-7.97 run 6), x_swing_mom -7.56 (-1.15), x_swing_fade -10.99 (0.00) vs champion -9.98; per-run numbers match author for runs 1-5. Existing arms byte-identical (see 005). Swing: 3 and 0 fills in run 6, total ~28 trades pooled -> no inference possible; fills assume infinite depth (optimistic) and taker fee included. Inventory/exposure check present in swing entry. Conclusion 'champion wins by skipping futures, not live games' follows from x_livefix worse than base, but champion==no_live conflates futures filter with the bug; fine as stated. Needs-wise: problem real but one weekend, sports-heavy.
VERDICT: CLEAR (forward-test only; no promotion basis).
## 7. MANAGER: 2026-12-15 15:55 UTC: APPROVE (forward-test only, NO promotion). Author's own evidence says x_livefix and both swing arms are WORSE than champion (-27.42/-6.42/-10.98 vs -8.39), tiny samples (11/14 trades), swing fills assume infinite depth. Skeptic pending. Expect retirement of x_livefix and swing arms once >=100 units or 48h forward data confirm the prediction in section 8. Arm count 14 > 8 cap: needs pruning next pass.
## 8. Post-deployment review: pending. Prediction: x_livefix loses more than champion; swing arms lose.

- 2026-12-15 18:55 UTC MANAGER update: Skeptic CLEAR. Pooled replay x_livefix -35.39 vs base -30.32 vs champion -9.98; swing -7.56/-10.99, <30 trades. Prediction (worse than champion) holds in replay, so arms RETIRED on main (2b47435) to meet 8-arm cap; this is not a forward confirmation (replay, same weekend). Post-deploy section 8: retired, no revert needed (code is default-off).
