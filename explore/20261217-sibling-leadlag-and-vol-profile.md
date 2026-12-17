# 20261217 sibling lead-lag (e) + spread-vs-5min-move profile (b,d-lite)  VERDICT: lead-lag UNTESTABLE/REJECTED; vol profile = descriptive only, no new spec
Data: 11 rec files (>200B), train = files 1-6, test = 7-11. Script not committed (~50 lines stdlib).
## 1. Sibling lead-lag in 'tec-*-w-*' groups (>=3 siblings)
Idea: when one team's mid jumps (>=J c between consecutive book rows <=60s apart), do siblings lag (taker edge) or are they toxic (maker pull)? 
Result: groups are quiet. Events (J=5c): 0 ; J=3c: 0 ; J=2c: 0 ; J=1c: 7 sibling observations in 3 (file,group) units, all train, none in test. Short-sibling taker net after half-spread+fee = -2.2..-2.4c (CI [-3.3,-1.4]) on those 3 units, i.e. no edge and n far too small. Futures-style groups simply do not co-jump in this data (jumps happen in other, non-grouped markets). 
Verdict: REJECTED / untestable. Sibling-pull (group toxicity cooldown) has no events to act on, so it would be inert.
## 2. 5-min |mid move| vs quoted spread (windows non-overlapping 300s, 2163 windows, 354 (file,market) units)
| spread bucket | n | mean abs 5-min mid move | half-spread |
|---|---|---|---|
| <1.1c | 735 | 2.75c | 0.43c |
| 1.1-2.1c | 395 | 1.08c | 0.98c |
| 2.1-4c | 254 | 0.83c | 1.59c |
| >4c | 779 | 1.61c | 8.06c |
By mid price: P(|move|>=10c in 5min) 0.9% (<.1), 4.2% (.1-.3), 6.3% (.3-.7), 1.9% (.7-.9), 0.9% (>.9). Tail (>=15c) = 2.0% of windows, concentrated mid-price 0.3-0.7.
Train/test mean abs move 1.67c / 1.97c (stable-ish). 
Reading: tight-spread markets (<1.1c) are the volatile/active ones: half-spread 0.43c vs 2.75c abs move => quoting them is structurally -EV, consistent with the earlier markout finding (spread<0.015 negative). In the 1.1-4c band abs move <= half-spread (ratio ~1), the only bucket where the spread covers the move; but this is ABSOLUTE move, not adverse-to-fill move, spread-selection overlaps heavily with min_spread which did NOT replicate under the per-print fill model (20261216-min-spread-robustness). Units are bootstrapped nowhere here (descriptive); no CI claimed.
Verdict: no new surviving hypothesis. Supports only the already-queued min_spread arm sweep (expected edge ~0, unproven).
## Data requests (unchanged)
aggressor side, bid/ask sizes, settlement outcomes; more days (only 11 files ~2 days) and sports pregame/live coverage.
