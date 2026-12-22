# 042 Cross-market consistency: same-game spread ladder (NEW strategy for rotation SWITCH to x_fav80)

Status: REJECTED (no code)
Author: analyst   Date: 2026-12-22 09:30 UTC   Touches: none (no bot.py/arms.json change)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- ROTATION newest entry = SWITCH x_fav90 -> x_fav80 (run 1797908339, lost $3.08, 6 fills). Rule: invent a new mechanism. Prior new mechanisms already rejected: pregame drift (017), long-dated carry (016), pregame favorite hold (037), sibling sums (research 20261216), fav variants (025-038).
- Idea: cross-market consistency. Same-game spread markets (asc-<game>-pos|neg-NptM) must be monotone: P(team +6.5) >= P(team +5.5); P(-10.5) <= P(-9.5). If bid(harder line) > ask(easier line), selling hard and buying easy is a near-riskless pair (pay <= 1, collect >= 1 on any outcome except the middle band, never lose).
- Evidence base: 35 rec files (1 truncated), 492 series, 9 games with >=2 spread lines (12 line pairs, same side).

## 2. Change
- None. Offline scan only (changes/042-spread-ladder-consistency.py, uses /tmp/ser.pk from 037-scan.py). Main untouched, existing arms trivially byte-identical.

## 3. Evidence
- Pair snapshots compared at <=20 s book age: ~13,000 aligned snapshots over 12 pairs. Violations (hard bid > easy ask): 23 (0.18%), in 4 pairs only; max gap 2.0c (cfb-iowa-tenn 3.5/4.5), others 0.5-1.0c.
- Costs of a 2-leg taker pair: sw_slip 0.005 x 2 = 1.0c plus fee 0.0695*p*(1-p) per leg (~1.7c each at p~0.5) = ~3.4c + 1.0c = ~4.4c. Max observed gap 2c < cost, so P&L after fees is negative on every violation. TEST half not needed: nothing positive on TRAIN either (tuning nothing, 0 variants beyond this scan).
- Maker leg variants (rest one side) would need queue credit, which the fill model denies, and a violation is a taker-side event anyway.
- Moneyline-vs-spread consistency not tested: spreads have no deterministic moneyline link without a margin model (no scores in rec).

## 4. Alternatives considered
- Do nothing (chosen); sibling-sum arb (already rejected: sumBid never > 1, groups incomplete); margin-model moneyline/spread pricing (needs outcomes/scores, which rec lacks).

## 5. Risks and rollback
- No change shipped, nothing to roll back.

## 6. Independent cross-check (SKEPTIC)
- Not re-run (ships nothing; /tmp/ser.pk input absent). Arithmetic checked: max gap 2c < ~4.4c taker round trip (1c slip + 2x~1.7c fee), 23/13,000 violations, 9 games only. Rejection sound. Regime: 35 files, one window, NFL/NBA/CFB.
VERDICT: CLEAR (rejection)

## 7. Decision (MANAGER)
- REJECT (no code). Agree: max violation 2c < ~4.4c round-trip cost, 23 of ~13,000 snapshots; no positive net case. Skeptic re-run pending; no promotion possible regardless.

## 8. Post-deployment review
- n/a
