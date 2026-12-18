# Mutually exclusive group: sum of asks/bids diagnostic (arbitrage check)
Priority 5 (ease: high offline, speculative). Status: UNTESTED.
## Idea
For an exhaustive mutually exclusive group (champion/winner futures, e.g. tec-nfl-champ-*), sum(best ask) < 1 minus costs means buying every leg locks a profit at resolution, and a hold-to-resolution maker bid set at sum(bid)+k*0.001 < 1 is a near-riskless fill if all legs fill. Existing sibling-overround-gate only uses it as a filter.
## Sources
No external source; arithmetic identity for exhaustive groups. Verify group exhaustiveness first (meta lists only about 320 liquid markets, so groups are likely incomplete: sum over a subset is a lower bound, sum(ask) >= 1 is uninformative if legs are missing).
## Risks
Groups truncated by n_markets=400 cap; legs may include an Other bucket not listed; fees (taker 0.0695*p*(1-p) per leg) can exceed a 1-2c underround; leg risk if only some fill.
## Spec (diagnostic script, no strategy)
- Group slugs by prefix before the last '-w-' / team token and equal event time. For each group with >=90% of mass present (sum of mid between 0.90 and 1.10), time series of sum(ask), sum(bid), and sum(ask) + total taker fee.
- Report: fraction of time sum(ask)+fees < 1, max underround, duration of each episode (s). Only if episodes >= 60 s and >= 1c net, propose arm param grp_arb (default off).
- Expected: probably empty (efficient). Value is ruling it out.
