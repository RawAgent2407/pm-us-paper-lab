# Quote-hours window (UTC time-of-day filter)
Priority 3 (trivial code; data coverage is the limit).
## Idea
DATA.md: trades cluster 20-04 UTC (US evening). Off-peak hours may have fewer uninformed takers but the same informed/news flow, or wider-but-staler books. Test whether P&L per $100 volume differs by hour.
## Sources
No primary evidence found: search for intraday spread/liquidity patterns on Polymarket/Kalshi returned nothing specific (only lifecycle effects, e.g. https://dspace.networks.imdea.org/bitstream/handle/20.500.12761/2065/Polymarket_Initial_Liquidity-3.pdf?sequence=1). Pure data-driven hypothesis.
## Risks
Highest snooping risk of the set: 24 hour buckets x ~2 days of data, one regime/weekend. Do not act on fewer than ~7 distinct days. Hour effect confounded with live sports (evening games).
## Spec
- Param `quote_hours_utc` default [] (off); list of [start,end) pairs, wrap past midnight allowed. In allowed(): hour = datetime.utcfromtimestamp(now).hour; False if list set and hour not inside any pair.
- First step is REPORTING ONLY: add markout/pnl per UTC-hour bucket to results (like markout by category) to see if any hour is consistently negative across >=3 days. Then arms: [[13,24],[0,4]] vs [[4,13]].
- Expected: none until days>=7.
