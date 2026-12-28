# NEGATIVE (pass 45): maker-side ask aggression when holding, and print-through-bid freeze. Do not implement.
Own replay, 60 files, qc 1.0, script research/20261222-scripts/pass45_proto.py.
## Ask aggression (`_aga`, `_agh`): when held_usd >= H, ask = ask - a*(spread-0.002) (floor bid+0.001), a maker-only unwind (no taker fee).
Sources for the idea: Avellaneda-Stoikov skew (https://math.nyu.edu/~avellane/HighFrequencyTrading.pdf). Results TRAIN/TEST: active_only base +52/+31 -> a=.5,H=3 -85/-126; a=1,H=3 -163/-181; a=1,H=6 -135/-165. champion -23.5 TEST -> -28/-46/-31. x_ao_newlow_asklow300 +150/+140 -> -96/-27, -131/-154, -98/-92. Every cell negative, fills of sells collapse capture. Consistent with pass 36 (unwind negative). Selling cheaper than the ask throws away the spread that IS the edge.
## Sweep freeze (`_tq`, `_tqs`): skip BUY for S s after a print <= bid - tq (seller-initiated sweep through our bid).
active_only +52/+31 -> -86/-84 (tq .01, 300 s), -92/-95, -86/-81; champion TEST -23.5 -> -27/-28/-31 (TRAIN +40 at tq .01 only). Kills active_only (its edge is buying after drops, same as passes 38/40). Do not implement.
