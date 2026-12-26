# NEGATIVE: hours-to-event cap and slug-token blacklist
Pass 37, 2026-12-26. Do NOT implement.
## Ideas
(a) `max_lead_hours` {48,96,168}: no BUY if event start/end more than N h away (long-dated markets were the recent losers: aqc-nfl playoffq, tec-mvp). (b) skip slugs containing tie/series/playoffq/pricerange/mvp.
## Result (51 rec files, qc1, halves by file, NO CIs; pass37_proto.py)
- (a) x_ao_sz2: +103.5/+207.8 -> +89.3/+171.5 (48 h), +167.9 at 168 h; worst -13.5 -> -10.7 but P&L loses ~15%. champion: kills almost everything (fills 829 -> 22 at 48 h; at 168 h TEST -9.4, same as base) because skip_live already keeps it in far-dated markets.
- (b) x_ao_sz2 +107.4/+209.1 (+4/+1, inert), champion +26.1/-7.0 (inert). Token list was chosen from known losers = in-sample anyway.
## Why
Long-dated thin markets are where the maker edge lives for x_ao_sz2; the named losers are small vs the winners. Consistent with prefix/market-blacklist negatives. Only a diagnostic remains: worst run -13.5 is not explained by horizon.
