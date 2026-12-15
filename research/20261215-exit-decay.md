# Passive exit with decay instead of full taker-fee flatten
Priority 2 (cheap, targets a known cost line).
## Idea
Settle charges theta*p*(1-p) on all open inventory at last bid (1.7c/share at p=.5), plus selling at the bid gives away the spread. Once a lot has been held a while, walk the SELL ask down one tick per N seconds toward the bid so exits are executed as passive fills (no taker fee in the sim) rather than left to the final flatten.
## Sources
- Inventory-aware quoting for binary contracts (skew grows with inventory, vanishes near resolution): https://arxiv.org/pdf/2607.17991 ; logit A-S handbook https://arxiv.org/pdf/2510.15205 (preprints, not replicated)
- Fee form fee=C*rate*p*(1-p), makers 0: https://docs.polymarket.com/trading/fees (global platform, US schedule unconfirmed; secondary: https://www.actionnetwork.com/news/polymarket-fees-explained-how-polymarket-trading-fees-work-in-2026)
## Why it might work here
REPORT shows base loses ~1c per $ volume; worst markets are inventory held to the end. Faster exit shrinks the fee-bearing flatten and adverse drift.
## Risks
Selling at a worse price crystallises loss; if fills are mainly adverse, exit at bid is just a realised loss earlier. Sim gives exits credit only on prints (conservative).
## Spec
- Engine must remember per-slug first-fill time (Paper._fill sets s.t0[slug] when pos goes 0->>0; needs `now` passed in).
- `exit_decay_s` default 0 (off); `exit_decay_ticks_max` default 3. Held h seconds: ask_price = max(bid, ap - 0.01*min(ticks_max, floor(h/exit_decay_s))). Try exit_decay_s in {120, 300, 900}.
- Data: rec 'b' + 't' rows suffice.
- Expected: lower flatten fee and smaller inventory-at-end; effect +0.2-0.5c/share on held lots, unverified.
