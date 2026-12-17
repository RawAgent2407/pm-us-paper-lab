# 015 - x_fav80/85/90 (in-game favorite held to result): retroactive review (Manager request 12:55)

Status: IMPLEMENTED (owner-authored commit 4309621, forward-test only; NOT a promotion candidate yet)
Author: analyst   Date: 2026-12-17 18:20 UTC   Touches: bot.py mode "fav", settle(resolve), arms x_fav80/85/90 (no code change by this report)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Every pooled arm (13 runs) is gross-negative: market making pays more in fees (champion fees 18.5 of -23.4 pooled) than it earns. A strategy that crosses the spread once per game and holds to resolution pays one taker fee (~0.0695*p*(1-p) = 0.9c/share at p=0.85, 0.3c at 0.95) instead of many round trips.
- Evidence (research_fav.py, 13 usable rec files, 29,050 game book updates, 25 aec- markets, taker at ask+0.005, full fee, $5/game, hold): TH=0.80 -> 21 games, +$18.22 (W/L/open = 17/0/4). Source: owner idea, research_fav.py.
- Run 1797505676 (335 min, 11:05-16:43 UTC): x_fav* made 0 fills. NOT a bug: the 4 game markets in that file had gameStartTime 14h-79h after the window. fav only fires after game start; expect fills only on US game evenings.

## 2. Change (exactly what)
- Already on main: mode="fav", fav_th 0.80/0.85/0.90, fav_max 0.985, prefix "aec-", one entry per game, settle(resolve=True) pays 1.0 when bid>=0.98 (proxy for the result); default-off for other arms.
- Existing-arm proof: offline replay of 13 rec files with pre-fav bot.py (d53afd5) vs current main, same 8 old arms, identical (diff empty):
  base -11.7210, no_live -5.0877, active_only -10.5304, no_live_active -2.3620, champion +26.3912, x_no_sports -6.2920, x_crypto -6.3601, x_band +5.7362.
- Engine replay of fav arms, same data: x_fav80 +17.98 (20 fills), x_fav85 +13.67 (21), x_fav90 +8.97 (21); agrees with research_fav (+18.22, 21 games).
- Tooling: replay without --arms arms.json omits fav arms; rec/1797504921.jsonl.gz is truncated and breaks replay.py (EOFError), excluded here (DATA.md request 6).

## 3. Evidence it helps
- Split 50% of time (tuned on train only): TH 0.80 best on train (+12.40, n=13); TEST n=8 +5.83 (7W/0L/1 open). 0.85 test +5.02, 0.90 +3.29, 0.95 +1.21. 10 variants (5 TH x 2 delays); delay irrelevant.
- Units = games (n=21, $5 each, ~$105 staked). Per $100 staked: train +19.1, test +14.6.
- Naive bootstrap 90% CI over games: all +$18.2 [14.9, 21.3]; test +$5.83 [3.6, 8.0]. TOO NARROW: with 17 wins/0 losses the bootstrap never draws a loss. Binomial: avg entry 0.84 (breakeven win rate ~0.85); one-sided 90% lower bound of win rate for 17/17 is 0.873, barely above breakeven. One upset (-$5) cancels ~4-5 wins (+$1.14 each).
- Robustness: leave-best-game-out +17.04 (gains uniform, not outlier-driven). Adverse slip 0.015: +18.30 (test +5.66); 0.025: +18.07 (test +5.39): sign survives. 4 OPEN games marked at bid minus fee (+0.03..+0.95 each), conservative.
- Weaknesses: ~3.5 days, weekday mix, no weekend/CFB/soccer; settle proxy (bid>=0.98) is optimistic vs true resolution (research mid>=0.985 agrees on all these games); no latency penalty beyond 0.5c slip; 21 units << 100.
- Verdict: INCONCLUSIVE-positive.

## 4. Alternatives considered
- Do nothing (leave rotation on x_fav80 and accumulate forward games): costs nothing; chosen.
- Limit-entry variant to avoid slip: favorites are thin, no queue credit => ~0 fills. Rejected.
- Hold only >=0.90 (x_fav90): lower variance, +8.97; kept as hedge arm.
- Promote now: rejected (21 games, proxy settle).

## 5. Risks and rollback
- A single upset at 0.80-0.90 costs -$5 = 4-5 wins; settle proxy may pay 1.0 on a bid>=0.98 that later reverses (rare). Paper only, $5/game.
- Detect: x_fav* W/L after each evening run; compare any proxy-settled result to actual resolution.
- Rollback: remove x_fav* lines from arms.json (4309621); other arms proven unchanged above.

## 6. Independent cross-check (SKEPTIC)
- Independent recompute 2026-12-17 18:50 UTC (replay.py + research_fav.py on 13 rec files excl. truncated 1797504921; scratch scripts, no main edits).
- NEEDED: problem is real in the sense that all MM arms are gross-negative (pooled 13 runs), but the fav result rests on 21 games over 4 days (12-14..12-17, 11 of 21 NBA, midweek, no weekend, 0 soccer). Day split of research P&L: 12-14 +0.88, 12-15 +9.25, 12-16 +2.72, 12-17 +5.38 - dominated by 12-15 (NBA night + CFB).
- ENHANCES: author table reproduced exactly: research_fav TH0.80 21 games +18.22 (17W/0L/4 open); engine x_fav80 +17.98/20 fills, x_fav85 +13.67/21, x_fav90 +8.97/21. LOMO min +17.04 (not outlier-driven). Author's slip test is partly circular (higher slip moves the trigger, fills still ~0.805; P&L flat). My real adverse test: +1 tick (0.01) on top of 0.005 slip AND 5s delay -> +16.92, 2 entries at >=0.985. Survives. Multiple testing: 10 variants + 3 arms on same data; TH grid starts at 0.70 and ends at the lowest tested TH that still wins, test n=8. Calibration flag: avg entry 0.836, P(17/17 wins | calibrated) = 0.047, so either lucky (~5%) or a real mispricing; one upset (-$5) = ~5 wins (+0.95 mean). 4 OPEN games are lowest-risk (marked at bid less fee, +0.03..+0.95) but 3 of them (nhl cgy-buf/nyi-col, nba sa-cle) are unresolved in the recording: result unknown, not wins.
- SAFE: 7 of 8 old arms byte-identical replay (2b47435 bot.py+arms.json vs main bot.py+arms.json): base -11.7210, no_live -5.0877, active_only -10.5304, no_live_active -2.3620, x_no_sports -6.2920, x_crypto -6.3601, x_band +5.7362 all equal. champion differs (-5.0877 -> +26.3912, 397->113 fills) ONLY because of arms.json min_spread=0.012 (commit 4b2fb72, optimizer auto-promotion), not the fav code. Fav code default-off for mode mm; no risk-limit change; settle(resolve) only runs when mode==fav. Hand-derived P&L from raw rec: aec-nba-phi-orl (NO @0.805, win) +1.143 and aec-cfb-kenest-tulsa (NO @0.80, win) +1.18 = engine/research exactly. Exposure: one $5 entry per game, max_exposure check present; max_daily_loss_usd 15 set.
- Settle proxy: redeem at bid>=0.98 (ask 0.99 typical) pays 1.0 - optimistic by ~1-2% per trade and pays before true resolution; a reversal after 0.98 is rare but not zero. Only ~0.02/share at stake; acceptable for forward test but not for promotion. First real forward run (1797505676) produced 0 fills (no in-window game starts): zero out-of-sample evidence so far.
- REGIME: one 4-day midweek window, NBA-heavy; favorites recorded only where the feed covered the game to the end (survivorship toward games the recorder caught late-game).
- Unreviewed commits noted: 258fac3 rotate.py/ROTATION.json makes x_fav80 the headline strategy from the start (de facto promotion with 0 forward fills); accounting-neutral. 5432ac5 dashboard read-only.
- Champion min_spread (4b2fb72) remains OBJECTED: in-sample replay +26.39 (113 fills) vs forward runs after commit: run 1797480401 +1.36 (11 fills, halted), run 1797505676 -0.96 (34 fills); markout +4.1c/share 1m is implausible vs -0.1 for neighbours = fill-model/small-sample artefact.
- VERDICT: CLEAR (forward-test of x_fav* only; no promotion, no headline status, until >=100 forward games incl. a weekend). Standing OBJECTION on champion min_spread=0.012 promotion.

## 7. Decision (MANAGER)
- 2026-12-17 18:55 UTC MANAGER: APPROVE forward-test only (Skeptic CLEAR, recompute agrees exactly; paper-only, no risk limits touched; $5/game). NOT a promotion: 21 in-sample games, 0 forward fills, settle proxy optimistic, 17W/0L lower win-rate bound 0.873 vs breakeven ~0.85. Needed? yes (all MM arms gross-negative). Enhances? unproven. Note: rotate.py makes x_fav80 the headline strategy with 0 forward fills; this is not a Manager promotion. Arms on main = 11 (cap 8), owner-authored, left as is.

## 8. Post-deployment review
- Not yet due (0 forward fills in run 1797505676). After >=100 forward games or 48h of US game evenings. Prediction: +10..+19% of stake per game, win rate >= 0.85.
