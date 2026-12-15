# Fee-aware minimum spread
Priority 4 (arms/param-level, tiny code).
## Idea
Fixed min_spread=0.008 ignores that expected cost of a held share includes theta*p*(1-p) flatten fee, which varies 0.5c (p=.1/.9: 0.63c) to 1.7c (p=.5). Require spread >= m*theta*p*(1-p)+margin so only markets paying for the expected fee are quoted.
## Sources
- Fee shape: https://docs.polymarket.com/trading/fees (global, US unconfirmed); Burgi/Deng/Whelan makers vs takers Kalshi: https://www.ifo.de/en/cesifo/publications/2026/working-paper/makers-and-takers-economics-kalshi-prediction-market (already in INDEX)
## Why it might work here
Complements favourite-band; makes the spread filter price-dependent. Mid-prices need >=1.7c+; favourites need less.
## Risks
Most quoted spreads are 1-2 ticks so filter may kill nearly all quoting at p~.5; overlaps favourite-band results.
## Spec
- `fee_spread_mult` default 0 (off); rule: skip BUY unless ask-bid >= fee_spread_mult*0.0695*bid*(1-bid) + min_spread. Try {0.5,1,1.5}.
- Data: existing rec.
- Expected: fewer fills in mid-price markets; P&L per $100 volume up; total uncertain.
