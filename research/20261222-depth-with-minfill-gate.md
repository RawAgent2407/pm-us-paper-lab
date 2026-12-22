# depth-wide-spread-only: apply bid depth only when spread is wide, keep top-of-book when tight
Priority 2 (loss cut for active_only / champion; follows quote-bid-depth). Status: UNTESTED; spec only, no prototype of the gate itself (prototype of plain depth in 20261222-quote-bid-depth.md).
## Idea
A uniform 0.02 offset on a 1c-spread market puts the bid outside the book and almost never fills, while on a 10c spread top-of-book is already deep into the toxic zone. Make the offset adaptive so tight markets keep top-of-book (cheap flow) and wide markets quote lower. This is the spread-relative variant (k) with a floor, motivated by the k 0.75 result (champion +31/+52, worst -18 -> -11) and the measured spread percentiles from rec (25/50/75/90% = 1c / 2c / 4c / 11c).
## Sources
Same as quote-bid-depth (Moallemi queue value https://moallemi.com/ciamac/papers/queue-value-2016.pdf; Cont & Kukanov https://arxiv.org/pdf/1210.1625). Unverified for Polymarket US.
## Spec (Analyst, default OFF)
- Params: `depth_k` {0.5, 0.75}, `depth_min_spread` {0.02, 0.04}, `depth_cap` {0.03, 0.05}.
- Rule: if (s.ask - s.bid) >= depth_min_spread: offset = min(depth_cap, depth_k*(s.ask - s.bid)) else offset = 0. bp = round(s.bid + 0.001 - offset, 3). Everything else unchanged.
- Data: rec/ b rows only.
## What Analyst should do
Run on active_only, champion, base, halting + nohalt, 50/50 and thirds, plus queue_credit 0.5. Compare against plain depth {0.01, 0.02} from spec 1 so the gate is only kept if it is better in BOTH halves.
## Risks
Extra parameters on 34 files (snooping): pick one setting before looking at TEST. If spec 1 dies under queue_credit this one dies with it.
