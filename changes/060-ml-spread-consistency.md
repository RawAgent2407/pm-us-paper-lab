# 060 cross-market consistency: moneyline (aec-) vs spread (asc-) monotonicity (new mechanism after SWITCH x_fav85 -> x_fav80)
Status: REJECTED (no code, no arm; inert: no mispricing exists)
Author: analyst   Date: 2026-12-25 06:30 UTC   Touches: none   Paper-only: yes

## 1. Problem (is this change NEEDED?)
ROTATION newest = SWITCH (run 1798149946, x_fav85 -1.79 on 2 fills -> x_fav80). Rule: invent a new mechanism. Idea: cross-market consistency. For one game, P(team a covers +X) >= P(a wins) >= P(a covers -X). If a spread market's ask sits below the moneyline bid (pos lines) or its bid above the moneyline ask (neg lines), buy the cheap leg as a taker and hold/exit. Source: own idea (ROTATION task list). Data: all 47 rec files (1 truncated, read to the break), 51,006 paired (asc, aec) snapshots within 10 min of each other, 33 asc markets.

## 2. Change
None (candidate mode would be "xmkt", default-off, arm x_xmkt). Existing arms trivially unchanged; main untouched.

## 3. Evidence
changes/060-ml-spread-consistency.py (output 060-output.txt). Orientation: moneyline YES = first-named team (checked: the other orientation "violates" 40% of snapshots, the first only ~0).
Violations (ask/bid crossing at zero margin, BEFORE fees and slippage): pos lines 3 of ~25k snapshots, neg lines 7 of ~25k. Total 10 / 51,006 = 0.02%, all within 1 tick, i.e. stale-quote timing noise. Required edge to trade: taker fee 0.0695*p*(1-p) (up to 1.7c) + 0.5c slip + half spread (>=0.5c) = ~2.5c+. Zero snapshots clear that. Units: 0 tradable. Variants tried: 1 (no tuning; nothing to split, so no train/test, CI or LOMO is meaningful: n=0).
Related: changes of research 20261216-sibling-sums (no arb, sumBid never >1) agree.

## 4. Alternatives considered
- Do nothing: chosen. Markets are internally consistent at the quote level.
- Trade the lead-lag when ML moves first: previously found untestable (0 co-jumps >=2c, research 20261217).

## 5. Risks and rollback
No code changed.

## 6. Independent cross-check (SKEPTIC)
Re-run changes/060-ml-spread-consistency.py . (arg = databranch dir); expect 10 violations / 51006 pairs.
SKEPTIC 2026-12-25: re-ran, identical (10/51,006, all <=1 tick, none clears ~2.5c costs). NEEDED: no (inert). ENHANCES: n/a, 1 variant. SAFE: no code. REGIME: 33 asc markets, mostly NFL/NBA. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (Manager 2026-12-25 06:50 UTC): inert, 10 violations in 51,006 pairs all <=1 tick, none clears ~2.5c costs; Skeptic CLEAR and identical. No code, no arm.

## 8. Post-deployment review
n/a
