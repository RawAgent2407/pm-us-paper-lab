# Tick-grid realism, MEASURED (pass 39): most of the sim edge is the 0.001 penny-improve
Priority 1 (validity gate, HIGH). Turns the untested 20261219-tick-grid-realism.md spec into numbers. Own replay, 53 rec files, halting 30 s tick, halves by file order (TRAIN 26 / TEST 27), no CIs, same files for every row (selection risk). Script: research/20261222-scripts/pass39_tickgrid.py (args: arm qc mode [json overrides]); outputs pass39_*.txt.
## Sources / uncertainty
- Venue tick for Polymarket US sports is NOT verified (docs.polymarket.us / polymarketexchange.com not fetchable). CFTC filings only give permitted ranges (QCX LLC d/b/a Polymarket US sports contract: tick between $0.0001 and $0.01; crypto contracts $0.001-$0.01): https://www.cftc.gov/filings/orgrules/rules09222628812.pdf , https://www.cftc.gov/filings/orgrules/rules0618266872.pdf. International docs: some markets moved to 0.0025 tick (https://docs.polymarket.com/changelog.md). Not confirmed for US.
- Own measurement (earlier pass, 6 files): 67% of bid/ask rows on a 0.01 grid, 33% finer. This pass infers tick per market per file = coarsest of {0.01, 0.005, 0.0025} with >=99% of that market's quotes on the grid (uses the whole file = metadata-style look-ahead for the tick only, not for prices).
## Rule simulated (engine strategy() output re-priced; default code unchanged)
- off: current (BUY bid+0.001, SELL ask-0.001).
- grid: BUY = bid+tick if spread >= 2 ticks else JOIN bid; SELL = ask-tick if spread >= 2 ticks else JOIN ask.
- join: always post at best bid / best ask, never improve.
- Fills: print strictly through our price fills fully; print AT our price fills qc x qty (qc = queue haircut, as in passes 32-38); snap-cross fill unchanged. Qty re-sized to keep $5 notional.
## Result (P&L $, TRAIN/TEST; sum)
| arm | qc | off (now) | grid (improve 1 tick) | join |
|---|---|---|---|---|
| x_ao_sz2 | 1.0 | +165.8/+149.7 = +315 | +20.3/+7.0 = +27 | +216.3/+158.0 = +374 |
| x_ao_sz2 | 0.25 | +115.6/+107.1 = +223 | +20.7/+12.1 = +33 | +137.8/+142.8 = +281 |
| active_only | 1.0 | +87.1/+57.1 = +144 | -65.5/-152.3 = -218 | +193.3/+94.5 = +288 |
| active_only | 0.25 | +36.6/+44.4 = +81 | -86.0/-183.6 = -270 | +101.4/+41.1 = +143 |
| champion | 1.0 | +29.6/-16.2 = +13 | -24.5/-49.1 = -74 | +31.6/-14.0 = +18 |
| champion | 0.25 | +15.5/-14.3 = +1 | -26.5/-50.3 = -77 | +17.2/-12.5 = +5 |
(An earlier run of this table used a buggy tick inference that picked 0.0025 for every market; discarded. The numbers above are after the fix.)
## Findings
1. If the venue tick is 0.01 and the bot really improves a whole tick, x_ao_sz2 falls ~90% (+315 -> +27, both halves still barely +) and active_only/champion turn clearly negative. The 0.001 improve is a simulator privilege on 0.01-grid books.
2. If instead the bot JOINS the best price (what a 0.01 book forces whenever spread = 1 tick), results hold or improve in the sim. But that only holds if prints AT our price give a fill share >= ~0.1: queue-credit cliff, join mode, x_ao_sz2: qc 1.0 +374, 0.25 +281, 0.1 +230, 0.0 -0.2; active_only: +288, +143, +25, -205. (off mode at qc 0.0: x_ao_sz2 -11, active_only -228.) So P&L is essentially 100% "fills of prints at our price"; zero edge from strictly-through prints.
3. Rows in findings 1-2 say the winners are valid ONLY IF (a) quoting at the best price is allowed with a >=10% effective queue share, or (b) the venue tick is <=0.001 on these markets. Neither is verified.
## Spec for the Analyst (default OFF, engine option, no live code)
- Param `tick_mode`: "off" (default) | "grid" | "join" exactly as above; per-market tick inferred from rec (needs only b/a in rec/, already there).
- Report every arm on main (x_ao_sz2, active_only, champion, x_fav*) under off / grid / join at qc {1.0, 0.25, 0.1}. 
- Decision rule I propose to the Manager: promote or keep a winner only if TEST P&L > 0 AND worst run not worse than off in `join` at qc 0.1 and in `grid`. Today x_ao_sz2 meets it (join qc0.1 +141.7 TEST; grid +7..+12 TEST is marginal), active_only does NOT (grid -152/-184 TEST; join qc0.1 TEST -26).
- Expected effect on P&L: none on the bot (validity only); removes phantom P&L if grid is the truth.
## Needed from DATA (open, repeatedly requested)
Book depth with sizes, so queue position can be simulated instead of a blanket qc. Without it the qc cliff above cannot be resolved offline; a short LIVE/paper probe on the real venue (post at best bid, log whether prints at our price fill us) would settle both the tick and the queue question.
