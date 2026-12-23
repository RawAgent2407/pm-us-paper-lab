# ms_add_k: adding to an open position needs a wider spread than opening one
Researcher pass 27, 2026-12-23. PAPER ONLY. Same replay/caveats as 20261223-inventory-size-taper.md (pass27_proto.py).

## Idea
Hard no-avg-down (039) was rejected; try the soft version: first entry uses min_spread, but a BUY while held > 0 needs spread >= ms_add_k * min_spread. Idea: when we already hold and still get filled, an added fill is more likely adverse (Bartlett & O'Hara NBER f243677 https://conference.nber.org/conf_papers/f243677.pdf , snippet-level support only).

## Spec
- New param `ms_add_k` (default 0 = off). In strategy(): `if ms_add_k and held > 0 and (s.ask - s.bid) < ms_add_k * min_spread: no BUY` (sell still posted). Try k in {1.5, 2, 3}. Data: 'b' rows only.

## My numbers (TRAIN/TEST, worst run)
champion qc1: control +17.7/+11.4 -10.1; k1.5 +21.2/+14.4 -10.1; k2 +21.4/+12.1 -10.1; k3 +19.6/+13.5 -10.1. qc .25: control +11.8/-0.6; k1.5 +12.6/+1.6; k2 +12.7/-0.3; k3 +9.6/+4.1 (worst -8.2).
x_ao_sz2 qc1: +44/+124 -> k1.5 +45/+97, k2 +44/+116, k3 +32/+101 (worse); qc .25 mixed (k2 TEST 80 -> 69, k3 105).
active_only qc1: k3 +38/-27 (TEST -43 -> -27, TRAIN down), k1.5/k2 TEST -49/-43; qc .25 not finished.
## Verdict
Champion gain is +1..+3 per half, same sign in both halves, but worst run unchanged: it is not a loss cut. Noisy and non-monotone on ao. Rank LOW; test only if cheap.
