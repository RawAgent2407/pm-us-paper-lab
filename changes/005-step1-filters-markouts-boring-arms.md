# 005 - Step 1 filters, after-fill markouts, non-sports/crypto arms (+ skip_live bug found)

Status: IMPLEMENTED (forward test only; champion unchanged)
Author: Claude Code (local session, user-requested)   Date: 2026-12-15 ~13:15 UTC   Touches: bot.py, arms.json (main 73d6b6d)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- 5 runs (~22 h): base -22.34, no_live/champion -8.39, active_only -20.75 (live), no_live_active +1.96. Combined 4 arms -49.52.
- By category (all arms, all runs): sports ~ -42 of -49.5 (NFL -18.7, NBA -14.8, tennis -4.7, college -2.5); crypto -1.4; politics -1.0; AI/tech -1.9; Oscars -1.7.
- Only 16 of 109 markets were profitable; the largest win (+4.63, apdc-trumpadmin-2026-howlut) was a directional move 18c -> 31c while holding inventory, not spread capture.
- No measurement existed of where fills get picked off (adverse selection). The user asked to test non-sports ("crypto and other boring business") markets.

## 2. Change (exactly what)
New params, all default OFF (existing arms unchanged):
- `skip_cats` / `only_cats` (lists): category filter using `category(slug)` -> sports | crypto | culture | other (politics/business/economy/tech), from slug tokens.
- `max_fills_per_hour` (0 = off): per market, stop buying after N fills in the last hour.
- Markouts (all arms, reporting only): for every fill, (mid at +1m/+5m/+30m - fill price) * side * qty, per arm and per category, in results JSON key `markout`. Positive = price moved our way. Note it includes the half-spread we earn at fill; it must exceed exit cost + fee to be real edge.
New arms:
| arm | params | idea |
|---|---|---|
| x_no_sports | skip_cats=[sports] | all non-sports markets |
| x_boring | skip_cats=[sports, culture] | crypto + politics/business/economy/tech |
| x_crypto | only_cats=[crypto] | crypto only |
| x_fillcap | skip_live, max_fills_per_hour=6 | champion + fill cap |
| x_poscap | skip_live, max_pos_usd=5 | champion + smaller position cap |
| x_band | skip_live, min_bid=0.15, max_bid=0.85 | champion + 15-85c band |
- Proof existing arms unchanged: replay of all 5 recordings gives base -22.34 and champion/no_live -8.39, identical to the live totals.

## 3. Evidence (in-sample replay of all 5 recordings; NO train/validate split yet, so nothing here is evidence of profit)
| arm | P&L | fills | per run | 30m markout c/share |
|---|---|---|---|---|
| base | -22.34 | 983 | 0, -4.44, -7.44, -6.12, -4.35 | +0.16 |
| champion | -8.39 | 144 | 0, -0.85, -2.25, -4.34, -0.94 | +0.25 |
| x_no_sports | -6.45 | 124 | 0, -1.35, -1.17, -2.21, -1.72 | +0.50 |
| x_boring | -7.87 | 121 | 0, -1.33, -0.95, -2.72, -2.86 | +0.36 |
| x_crypto | -2.27 | 12 | 0, -0.02, 0, 0, -2.25 | -2.64 |
| x_fillcap | -8.57 | 142 | | +0.23 |
| x_poscap | -8.83 | 158 | | +0.20 |
| x_band | -5.10 | 140 | 0, +1.17, -1.35, -3.98, -0.94 | +0.24 |
- Base 30m markout by category: crypto -6.6c/share (badly picked off), culture +0.7, other +0.39, sports +0.12.
- Crypto: only ONE tradeable crypto market (BTC hit $40k low by 12-31-2026); BTC price-range markets sit at 1-6c. Sample is tiny.
- Variants tried: 6 arms + 1 rejected variant (non-sports arms WITH skip_live gave x_no_sports +5.14, but that came from the skip_live bug below; dropped). Multiple-testing risk: high; treat all as forward tests.

## 3b. BUG FOUND in skip_live (pre-existing, NOT fixed here)
`event_time()` = min(gameStartTime, endDate). Many long-dated futures have gameStartTime months in the past (e.g. the BTC market: 2026-07-10), so `skip_live` treats them as permanently live and never buys them. Champion therefore quotes far fewer markets than intended (144 fills vs base 983). "no_live beats base" partly means "skip most futures", not "skip live games". Proposed follow-up (needs its own report + Skeptic): live = gameStartTime within [now - 6h, now + lead] only, and record gameStartTime/endDate separately in rec meta.

## 4. Alternatives considered
- Do nothing: losses continue with no diagnosis. Rejected.
- Promote x_band or x_no_sports now: in-sample only, < 100 units, would repeat the multiple-testing mistake. Rejected.
- Remove sports from base: breaks the control arm. Rejected.

## 5. Risks and rollback
- 11 arms on one feed: CPU is trivial; result files bigger (markout dict). Optimizer and analyze import fine.
- Revert: `git revert 73d6b6d` on main (or delete the x_* entries from arms.json).

## 6. Independent cross-check (SKEPTIC)
- 2026-12-15 18:35 UTC SKEPTIC. Recomputed by replaying rec/ per file at main f0cdc79 (old) vs a3fcaf6 (new).
- SAFE: existing 5 arms (base/no_live/active_only/no_live_active/champion) IDENTICAL old vs new in all 6 rec files (all fields except the new `markout` key). Risk-limit/exposure code untouched; only new `taker()` (swing) adds its own fee and checks max_exposure. per_market P&L sums equal arm P&L to 3 dp. Full hand-derivation of 2 markets from rec NOT done (engine fill log not recorded); only the sum identity was checked.
- NEEDED: author's per-run table reproduces exactly for runs 1-5 (base -22.34, champion -8.39, x_band -5.10, x_no_sports -6.45, x_crypto -2.27). Sports-dominated loss claim consistent; but 109 markets, same weekend/sports regime (NFL/NBA futures), so category split is thin.
- ENHANCES (unproven): author's table is in-sample, 6 variants, no validation. Run 6 (new, out-of-sample for these arms): champion -1.60, x_band -1.59 (no gain), x_no_sports -5.62 (WORSE; one market nvda-board-departure -2.85), x_boring -5.76, x_crypto -0.09, x_fillcap -1.60, x_poscap -1.60. Pooled 6 runs: champion -9.98, x_band -6.69, x_no_sports -12.07, x_boring -13.62. x_band's edge is +2.0 from run 1 alone and ~0 elsewhere -> noise. x_no_sports is out-of-sample negative. Adverse-tick/5s-delay, LOMO/LODO not possible (no trade side/size/depth in rec). Markouts include earned half-spread; not edge.
- REGIME: one weekend, mostly NFL/NBA futures; 14 arms on shared feed (> 8 cap).
- Author's skip_live bug note (3b) is real in replay: x_livefix -35.39 vs base -30.32 pooled.
VERDICT: CLEAR (forward-test only; any promotion of x_band/x_no_sports would need OBJECTION: no validation, run 6 contradicts x_no_sports).

## 7. Decision (MANAGER)
- 2026-12-15 15:55 UTC: APPROVE (forward-test only, NO promotion). (a) Need: sports ~85% of the loss and skip_live bug are quantified. (b) Evidence is in-sample replay only, no validate split, <100 forward units: ENHANCES unproven. (c) Skeptic section 6 still pending: no PROMOTE possible. (d) Paper-only, new params default OFF, risk limits untouched; main imports and replay of run 5 reproduces live totals. Note arms.json now has 14 arms (>8 cap, added by a user-directed local session): retire x_ arms with CI<0 and >=100 forward units at the next pass; do not add more.

## 8. Post-deployment review
- pending (after >= 100 forward units or 48h). Prediction: x_band and x_no_sports lose less than champion; none is reliably profitable; markouts show where adverse selection is worst.

- 2026-12-15 18:55 UTC MANAGER update: Skeptic CLEAR (forward-test only). Run 6 out-of-sample: x_band -1.59 (no gain vs champion -1.60), x_no_sports -5.62 WORSE, x_boring -5.76 WORSE; x_fillcap/x_poscap identical to champion. Decision stays APPROVE forward-test only, NO promotion. Arms pruned on main (2b47435): retired x_boring, x_fillcap, x_poscap (redundant/worse); kept x_no_sports, x_crypto, x_band. Section 8 still pending (<100 forward units).

- 2026-12-16 18:55 UTC MANAGER section 8 interim (run 10, 4 forward runs): x_no_sports 103 pooled paired units vs champion +3.57 CI [-0.5,+8.0] (spans 0, absolute LOSS -9.48); x_band 71 units -0.91 CI [-5.6,+3.1] (<100); x_crypto abstains (1 market/run). Prediction 'lose less than champion' is NOT confirmed for x_band, only weakly for x_no_sports. Not clearly worse (CI<0 absent) so arms stay; re-review at >=100 units for x_band / next 2 runs. No arm is a candidate for promotion.
