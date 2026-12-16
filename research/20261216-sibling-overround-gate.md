# Sibling overround gate (skip buying when group bids sum > 1)
Priority 3. Status: UNTESTED.
## Idea
Exclusive-outcome groups should price to ~1. When the sum of best bids over the group's siblings exceeds 1+eps, YES prices are inflated, and a long-only maker buying at the bid is buying overpriced contracts (favourite-longshot / optimism premium sits on the YES side; takers pay it, makers capture it only if they SELL YES, which long-only cannot do except from inventory).
## Sources
- Sum-to-one mispricing: https://arxiv.org/abs/2508.03474 ; NBA arbitrage paper https://arxiv.org/pdf/2605.00864
- Takers lose ~32% vs makers ~10% on Kalshi, bias stronger on cheap contracts; working paper, partly secondary: https://www.ifo.de/en/cesifo/publications/2026/working-paper/makers-and-takers-economics-kalshi-prediction-market
## Why it might work
Uses only recorded data. Complements short-longshot (needs negative inventory); this one needs none. Hypothesis: fills in overround groups mark down more. Verify with the markout diagnostic first.
## Risks
Group may be incomplete in our 400-market sample (missing siblings => sum under 1, gate never fires, or wrongly fires with partial). Only use groups where all siblings of the key present in rec meta and count>=3. Overround may be mere spread noise.
## Spec
- `group_sum_max` default 0 (off); try {1.03, 1.08}. Group key as in event-group-cap.
- Rule: if sum(bid_i over siblings, latest snapshot) > group_sum_max, no BUY for the slug (sell side still allowed).
- Data: latest bid per slug per snapshot (already in rec 'b').
- Expected: modest fewer fills, less negative per-fill markout; effect unknown sign, maybe +0.1-0.3c/share. First report fraction of snapshots affected; if <5%, drop.
