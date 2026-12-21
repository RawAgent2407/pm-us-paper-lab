# 036 halt-path diagnostic (does replay without halting overstate the mm arms?)
Status: REJECTED (no code change; diagnostic finding for MANAGER)
Author: analyst   Date: 2026-12-21 15:30 UTC   Touches: none (changes/036-halt-path.py only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
replay.py / all changes/0xx scripts never call Engine.tick(), so max_daily_loss_usd (5.0 mm arms, 15.0 fav arms) is ignored in replay, yet live runs halt (run 30: base, no_live, active_only, champion all HALTED). Manager asked (pass 33) whether replay P&L is therefore inflated. Evidence: 31 rec files, 50/50 split (15 TRAIN / 16 TEST), each file = fresh Engine = one run; tick every 30 s of recorded time (live tick cadence not verified, so treat as approximate). Source: Manager request + own finding.

## 2. Change (exactly what)
None to main. Script changes/036-halt-path.py replays every file twice (no tick vs tick/30 s with halting), arms.json as on main (0599882). No arm, no param, existing arms untouched by construction. Output changes/036-output.txt, 036-out.json.

## 3. Evidence
Per arm, sum over files, USD after fees (nohalt -> halt), nHalt = halted runs:
| arm | TRAIN | TEST | halted runs (tr/te) | worst run TEST |
|---|---|---|---|---|
| base | -81.78 -> -78.64 | -109.25 -> -129.17 | 3/8 | -19.13 -> -30.48 |
| no_live | -32.41 -> -29.95 | -47.34 -> -55.81 | 1/3 | -12.31 -> -15.26 |
| active_only | +8.50 -> -21.32 | +140.38 -> +74.25 | 5/4 | -28.48 -> -19.43 |
| no_live_active | -17.22 -> -14.67 | -8.66 -> -1.28 | 2/1 | -6.61 -> -4.35 |
| champion | +23.38 -> +12.30 | +20.56 -> +18.80 | 2/1 | -4.96 -> -6.73 |
| x_live_ms02 | +8.71 -> -31.46 | +161.48 -> +127.99 | 4/4 | -23.72 -> -17.09 |
| x_crypto, x_fav80/85/90/x_fav_dip | identical | identical | 0 | identical |
Findings: (a) x_fav* and x_crypto are unaffected: their replay numbers (incl. all of changes/031-035) are valid. (b) active_only and x_live_ms02 replay P&L is overstated by 30-60 USD per half (TEST +140 -> +74; TRAIN +8.5 -> -21.3); the 032/033 harness concern (replay champion TEST +163 vs forward) is partly this and partly fill inflation. Champion barely changes (+20.6 -> +18.8 TEST), forward 21-31 = +13.55 is consistent with the halted number. (c) Halting is triggered on mark-to-bid equity, so transient dips end runs that later recover; for ao the halt costs money in both halves. Single tick cadence tried; no variants tuned. No CI computed (diagnostic, one cadence).

## 4. Alternatives considered
- Do nothing: replays of mm arms stay inflated -> future mm tests should use the halt path. Chosen for code (no code).
- Loosen max_daily_loss on a new x_ arm to avoid transient-dip halts: forbidden to touch limits of existing arms and a looser limit is a risk decision; recorded as a question for MANAGER, not shipped.
- Patch replay.py to tick: DATA ENGINEER/MANAGER call (changes harness); proposed, not done.

## 5. Risks and rollback
No change shipped; nothing to roll back. Risk of the finding: halt cadence assumed 30 s; live tick may differ.

## 6. Independent cross-check (SKEPTIC)
2026-12-21 18:45 UTC SKEPTIC: re-ran 036-halt-path.py on 32 rec files (author used 31; one new file) with the CURRENT arms.json. 1) NEEDED: yes, replay ignores max_daily_loss. 2) Reproduced direction and size: active_only TRAIN +17.29 -> -12.53, TEST +127.67 -> +61.54; x_fav*/x_crypto/x_fav_dip identical halt vs nohalt (0 halts), so changes 031-035 replays stand. NEW: arms.json on main now has champion = {min_spread 0.02} (promoted a504b1c) which is identical to x_live_ms02: halted TRAIN -36.70 (5 halted runs; nohalt +18.32), TEST +132.36 (nohalt +151.00). The optimizer PROMOTE (history 17:58 UTC: train_gain +24.8, val_gain +100.8, CI [21.2,181.5]) was computed on the no-halt replay (optimizer.py has no tick/halt), so the promotion evidence is halt-inflated and the promoted arm is negative on TRAIN under halting. 3) SAFE: nothing shipped. 4) REGIME: 30 s tick cadence assumed; halts triggered on mark-to-bid. Previous min_spread promotion (0.012) already failed forward (+0.74 vs +25.4 predicted). VERDICT: CLEAR for 036 itself (rejection sound). Separate OBJECTION to the champion min_spread 0.02 promotion/optimizer-promote path: re-run optimizer validation through the tick/halt path (replay.py with Engine.tick every 30 s) and keep the promotion only if halted val_gain CI > 0 AND halted TRAIN not negative; until then champion must not be promoted to production-like status.

## 7. Decision (MANAGER)
2026-12-21 15:55 UTC: REJECT (no code, agree). Finding accepted: replay without halting overstates active_only and x_live_ms02 by 30-60 USD per half; x_fav*/x_crypto replays valid; champion barely changes. Any mm-arm replay claim (incl. optimizer val gains for dropping skip_live) is HALT-INFLATED until re-run with the tick path; Skeptic to re-run 036 (cadence 30 s assumption). max_daily_loss is a risk limit: NOT touched, no loosening. Forward check: x_live_ms02 run 32 -0.87 (27 fills), no evidence for it. Harness patch (tick in replay.py) left to DATA ENGINEER, not blocking.
