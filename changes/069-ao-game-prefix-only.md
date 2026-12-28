# 069 active_only restricted to game prefixes aec+tsc (allow_prefix, arms-only)

Status: PROPOSED (shipping gate failed by $0.5 on worst-TEST file; NOT added to arms.json; Manager may override)
Author: analyst   Date: 2026-12-28 UTC   Touches: arms.json only (would add x_ao_game = active_only + allow_prefix ["aec","tsc"]); bot.py untouched (allow_prefix exists since 054)   Paper-only: yes

## 1. Problem
- explore/20261228-ao-prefix-filter.md (forward paper per_market, 58 runs): non-aec/tsc markets lose in BOTH halves (train n131 -72.8, test n98 -50.4, CI [-.96,-.03]); aec+tsc +100.3 / +120.2. Winners are outlier driven (test -21.9 ex top-3 markets).
- Replay on 59 rec: active_only TRAIN +148.3 / TEST +62.7; 14.9k test fills. Non-game markets are the loss side. Forward active_only runs 56-60 were -14.5,-2.2,-2.0,-3.9,-18.8, so the leak is real and ongoing.
- Prior: 054 x_ao_pfx (aec only) retired by Manager; 020 game_markets_only rejected on 9-ish files. This is a larger-data re-test with the forward evidence added.

## 2. Change
- Arm only: active_only {min_recent_trades 3} + allow_prefix ["aec","tsc"]. BUY blocked elsewhere, exits unchanged. No code change, so existing arms are byte-identical by construction (bot.py not modified; same 9 arms).

## 3. Evidence
- 59 rec files (rec/1797504921 truncated, skipped), 29/30 chronological split, per-file engines, existing fill model + fees + slip. 1 variant main (aec+tsc), 1 extra (aec only) -> 2 variants, 1 split. Nothing tuned (cut pre-registered by explorer).
| | TRAIN | TEST | fills train/test | worst TEST file |
|---|---|---|---|---|
| active_only | +148.3 | +62.7 | 18798/14913 | -25.5 |
| ao + aec,tsc | +321.1 | +499.9 | 29326/23986 | -26.0 |
| ao + aec | +310.8 | +601.1 | 29999/24107 | -26.0 |
- Paired TEST diff aec+tsc vs active_only +437.3, 90% bootstrap CI [+162.9,+785.9] (units = files, USD); TRAIN diff +172.8. aec-only +538.5 [+175.7,+978.1].
- Robustness: files up/down 49/9; TEST ex-top-3 files +119.5; leave-one-file-out min TEST diff +284.2; full diff +610.0, ex-top-3 +280.4. Not run: +1 tick adverse, leave-one-market-out (replay only gives per-file).
- Caveats: replay fill model is optimistic (active_only is +211 in replay but negative forward), so absolute dollars are NOT credible; only the paired sign is. Fills RISE 56% when markets are removed (frees exposure cap), so part of the gain is more game-market trading, an artefact risk. Worst TEST file -26.0 vs -25.5 (different files: ao worst -25.5 becomes -19.7; new arm's worst file -26.0 had ao -16.0 with 4173 vs 1915 fills) -> tail not reduced.
- Champion + aec/tsc: 0 train fills (champion skips live games), TEST +18.2 on 22 fills: meaningless.

## 4. Alternatives
- Do nothing: keeps the -0.5/market non-game bleed (forward CI<0 both halves).
- aec-only (054 x_ao_pfx): higher replay TEST but already retired forward; same worst-file issue.
- Hard skip_prefix list of losers: needs enumerating prefixes, same effect, more snooping.

## 5. Risks and rollback
- Larger fills/volume on game markets (more exposure turnover; worst-file -26.0). Detect: forward per-run halts. Revert: remove arm from arms.json.

## 6. Independent cross-check (SKEPTIC)
(pending) Recompute paired diff; check the 4173-fill worst file for inventory leak; check fills +56%.

## 7. Decision (MANAGER)
(Manager 2026-12-28 09:55 UTC) HOLD: not approved without Skeptic section 6 and a recomputation; similar 054 (aec only) was retired forward and replay is known optimistic for active_only. Will decide after Skeptic. Analyst note follows. Gate "worst TEST no worse than arm improved" fails by $0.5 (2%); everything else passes with two independent evidence sources (forward per_market + replay). Recommend APPROVE forward-test as x_ao_game if you accept the 2% tolerance; arms 9/14.
