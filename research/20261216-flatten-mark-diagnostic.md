# Flatten-mark diagnostic: how much of the loss is the end-of-run taker flatten?
Priority 1 (no strategy change, one extra reported number). Status: UNTESTED.
## Idea
P&L currently = cash + open inventory at last bid - FULL taker fee (theta*q*p*(1-p)). Makers pay 0 fee on fills (global docs), so all fee drag in REPORT/NOTES (e.g. run 1: fees 5.11 vs gross +0.68) comes from the lab's end-of-run forced taker flatten. A live bot would hold to resolution or exit with resting sells. This is a measurement question, not alpha: report P&L under alternative marks so strategy edge is not confused with the flatten artifact.
## Sources
- Fee formula and maker=0 (global DeFi docs, NOT US; US schedule unconfirmed): https://docs.polymarket.com/trading/fees  (snippet only; host not fetchable here)
- Action Network, US fees uniform taker formula, makers never charged (secondary): https://www.actionnetwork.com/news/polymarket-fees-explained-how-polymarket-trading-fees-work-in-2026
## Why it matters
If gross (pre-flatten) is ~0 and mid-marked is ~0, the strategy has no edge and no filter will fix that; if gross is clearly positive, the work is exit design (see exit-decay). Currently champion/pooled numbers mix both.
## Risks
Mark at mid is optimistic (inventory may not be sellable at mid). Report as a bound, never as P&L for promotion. Open inventory in thin markets can be stranded.
## Spec (Analyst, reporting only; no trading logic)
- New per-arm result fields (no new param): `pnl_gross` = cash + inv*last_bid (no fee); `pnl_mid` = cash + inv*last_mid (no fee); keep `pnl` unchanged (promotion gate still uses it).
- Also report per-arm `inv_at_end_usd` and share of P&L from marked inventory vs realised round trips (cash only when pos==0).
- Data: last_bid in Paper, book mid in Engine.book; nothing new in rec.
- Expected effect: none on `pnl`. Decision rule: if pooled pnl_mid CI also spans 0 over >=100 units, stop adding entry filters.
