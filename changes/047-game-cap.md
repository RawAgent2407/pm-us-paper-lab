# 047 per-game exposure cap (game_cap_usd) for active_only / base
Status: REJECTED (no code on main; patch lived only in the test script via a strategy wrapper)
Author: analyst   Date: 2026-12-23 03:30 UTC   Touches: none (would be bot.py game_cap_usd + arm x_ao_gamecap)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Run 1797968736 (38th rec file): active_only -$20.20 (71 fills, halted). $19.39 of it is ONE game: aec-cfb-del-miaoh (-9.79) + asc-cfb-del-miaoh-neg-3pt5 (-9.60) = moneyline and spread of the same game, perfectly correlated, each at max_pos 10 so ~$20 in one game vs max_exposure 25. Every other ao market that run: <= -0.76.
- Lever not tested before (grep of changes/research/explore: no per-game cap). Idea: cap USD held per game across sibling markets.

## 2. Change (exactly what)
- game_cap_usd (default 0 = off): suppress BUY_LONG when held cost across markets sharing a game key (slug minus prefix, through the yyyy-mm-dd date) >= cap. Sells untouched. Not committed. Existing arms byte-identical by construction (default off).

## 3. Evidence
- Script changes/047-game-cap.py, output changes/047-output.txt. 38 rec files, halting 30 s tick, TRAIN first 19 / TEST last 19, bases ao and base, caps {5,7.5,10,12.5,15} = 10 variants (+ control), paired 90% bootstrap over files, +1 tick BUY penalty run too.
- ao no penalty: TEST ao -34.33 -> cap5 -10.28 (d +24.1 [+2.1,+48.2], ex-best-market +9.9) BUT TEST P&L stays NEGATIVE; caps 7.5/10/12.5 d -5..-7.6 (worse); 15 inert. Not monotonic = noise-like.
- ao +1 tick penalty: cap5 TEST -108.9 vs -136.3, cap7.5 -109.8 (d +26.5 [+2.0,+54]); still deeply negative. base: caps no effect/CI spans 0.
- Ship rule (TEST P&L after fees > 0) FAILED in every cell: the cap trims a loss, it does not make active_only profitable on files 20-38 (ao TEST is negative here even uncapped; the earlier ao profits are in the first half).

## 4. Alternatives considered
- Do nothing (chosen): the Miami OH loss is a single game; a cap at 5 also removes winning second-market fills (fills +10% at cap5 as quoting shifts), and the effect is non-monotonic.
- Cap on x_fav*: already one entry per game (no sibling stacking).
- Revisit only if ao is re-promoted on halting-aware evidence; then cap5 is the first thing to test.

## 5. Risks and rollback
- None (no code shipped).

## 6. Independent cross-check (SKEPTIC, 2026-12-23 UTC)
- NEEDED: -19.39 of -20.20 is one game (two correlated markets); one-game outlier, not a systemic problem. Not re-executed (no code; patch unshipped), author output tail reads consistent (ao cap5 TEST -108.9 vs -136.3 penalised; caps 10-15 ~inert; non-monotonic).
- ENHANCES: no. 10 variants one split, ship rule (TEST>0) failed in every cell, effect non-monotonic = noise-like. Rejection sound.
- SAFE: nothing shipped. REGIME: single 9-day window (Dec 14-22), CFB/NFL/NBA mix.
VERDICT: CLEAR (rejection)

## 7. Decision (MANAGER)
- 2026-12-23 03:55 UTC MANAGER: REJECT (no code). Problem is one game (-19.39 of -20.20); effect non-monotonic (cap5 helps, 7.5/10/12.5 worse), TEST P&L still negative in every cell, so it fails the ship rule. Skeptic section 6 still empty; rejection needs no code so nothing is blocked. Revisit only with halt-aware active_only evidence.
