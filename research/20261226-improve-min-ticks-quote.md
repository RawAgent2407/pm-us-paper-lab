# improve_min_ticks: join the best price unless the spread is wide enough to pay for improving
Priority 2 (realism-compatible quoting rule; ease HIGH, 3 lines in strategy()). Source: my own replay (pass 39, same limits as 20261226-tick-grid-measured-validity.md: 53 files, no CIs, qc 1.0/0.25, tick unverified). No external source; economics: improving by 1 tick costs one tick of edge on each of the two legs, joining costs queue priority.
## Idea
Under a real 0.01 grid, quote at best bid/ask (join) unless spread >= N ticks, then improve by 1 tick. N is a monotone dial; the sim shows more joining = better.
## Spec (default off)
- Param `improve_min_ticks` (default 0 = current +/-0.001 behaviour). If >0: tick = inferred per-market tick (>=99% grid rule, else 0.01); BUY = bid+tick if (ask-bid) >= improve_min_ticks*tick else bid; SELL = ask-tick under the same test else ask. Keep qty = order_usd/price. Try N in {2, 4, 6, 99(=join)}.
- Judge under qc 1.0 and 0.25, TRAIN/TEST thirds, worst run, fills, fees.
## Measured (P&L $ TRAIN/TEST = sum)
x_ao_sz2: qc .25: N2 +20.7/+12.1 = +33 | N3 +114 | N4 +136 | N6 +150.5/+100.1 = +251 | join +281 | off +223. qc 1.0: N2 +27 | N3 +113 | N4 +176 | N6 +189.6/+123.8 = +313 | join +374 | off +315.
active_only: qc .25: N2 -270 | N3 -32 | N4 +58.3/+55.4 = +114 | N6 +113 | join +143 | off +81. qc 1.0: N2 -218 | N3 +74 | N4 +191 | N6 +283 | join +288 | off +144.
Worst single run (x_ao_sz2): off -13.5/-12.9 (qc1/.25), N6 -11.7/-13.7, join -13.2/-11.5: no real loss-tail cut. active_only worst: off -20.2/-21.7, N6 -24.4/-25.8 (slightly worse).
## Expected effect / risks
- Not an alpha lever: it removes the cost of whole-tick improving if the venue tick is 0.01. Under that tick, N>=6 keeps x_ao_sz2 at ~+250..313 vs +33 for naive improve. Under tick 0.001 it is neutral to slightly negative for fill rate in reality (sim shows join >= off because the sim does not penalise lost priority; that part is a SIM ARTEFACT, do not promote 'join' for the +58 over off).
- Depends on qc: at qc 0 the join edge is gone (see validity doc). Treat results as upper bound.
