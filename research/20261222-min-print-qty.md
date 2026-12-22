# min-print-qty: validity gate, ignore tiny prints when granting fills
Priority 3 (sim-validity check; adds no alpha, can only remove phantom P&L). Status: UNTESTED by Analyst; Researcher measurement below.
## Idea
on_trade fills our resting order from ANY print at/below our price, even 0.1-share odd lots. The recorded print-size distribution (698,362 prints, 34 files): p10 0.8, p25 5.3, p50 27, p75 97, p90 303 shares. Our order is ~5 USD = 6-50 shares, queue ahead is ignored, so tiny prints that "fill" us are the least credible. Complements queue_credit (20261220-fill-queue-credit) and snap-cross validity (20261222-snap-cross-fill-validity).
## Spec (Analyst, default OFF)
- Param `min_print_qty` in {0 (off), 3, 10}: in Engine.trade, if qty < min_print_qty: update tr/_mark bookkeeping but do NOT call Paper.on_trade.
## Measured (Researcher, 20261222-scripts/min_print_qty.py, no halts, 17/17 split)
| arm | minq 0 TR/TE | minq 3 TR/TE | minq 10 TR/TE | fills 0 -> 3 -> 10 |
|---|---|---|---|---|
| active_only | -5.9 / +51.5 | -21.8 / +33.8 | -26.0 / +8.0 | 11621 / 7713 / 7258 |
| champion | +16.5 / +16.6 | +14.2 / +19.1 | +17.7 / +14.7 | 608 / 276 / 201 |
| no_live_active | -12.9 / -7.1 | -12.8 / -4.8 | -10.6 / -17.4 | 1564 / 708 / 497 |
| x_live_ms02 | -38.6 / +133.8 | -36.8 / +142.9 | -43.2 / +153.5 | 3948 / 2734 / 2318 |
| base | -81.4 / -147.9 | -78.8 / -139.1 | -81.3 / -138.1 | 6087 / 3268 / 2786 |
Reading: champion P&L is robust to dropping prints <3 and <10 shares even though >half its fills vanish (good sign for its validity). active_only loses ~16-18 USD TRAIN and ~18 then ~43 USD TEST => a real part of the ao edge sits on odd-lot prints (fragile). x_live_ms02 does not change (gains in TEST).
## What Analyst should do
Add param, run all 11 arms with min_print_qty {3,10}; report as validity table beside queue_credit/snap_fill. Rule for MANAGER: do not promote ao-type arms that lose > 50% of P&L at minq 10 without forward evidence; champion passes.
## Risks
Venue may count odd-lot prints as fills for a front-of-queue order; threshold is arbitrary; the filter may be too harsh in thin markets.
