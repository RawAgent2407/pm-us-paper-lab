# Widen required spread for near-50% prices close to settlement
Priority 3 (ease high: arms only after small engine change). Status: UNTESTED; literature disagrees on direction.
## Idea
Binary-settlement control models say optimal quotes WIDEN near settlement when price is near 0.5 (largest jump risk, little time to unwind); logit Avellaneda-Stoikov instead compresses near 0/1. A Polymarket 5-min-market report says makers cut depth when the outcome is too close to call near close. Our sim flattens inventory with a taker fee and marks to last bid, so a late 50/50 fill is costly.
## Sources
- Binary-settlement MM control (spreads widen near settlement at mid prices): https://arxiv.org/pdf/2607.17991 (Feil & Nendel, snippet, illustrative parameters)
- Logit kernel / A-S compresses near boundaries, suggests tick-based floors: https://arxiv.org/pdf/2510.15205
- Volatility peaks at 50/50 and rises toward resolution: https://www.alphaxiv.org/abs/2607.08199.md
- Tartu thesis: logit A-S spread 1.8-5.4x observed Polymarket spread (model overstates): https://dspace.ut.ee/items/b6ff7a3f-17e4-4009-86f6-899560034b3a
All search snippets, unverified for Polymarket US.
## Spec (Analyst)
- `nc_widen_k` default 0.0 (off); try {0.5, 1.0}. `nc_hours` default 6.
- Let tte = hours to event_time(m) (use gameStartTime/endDate already in meta), c = 1 - abs(2*mid - 1) (1 at 50%, 0 at extremes).
- If 0 < tte <= nc_hours (or event started, live): required_spread = min_spread + nc_widen_k * c * 0.01 * (1 + (nc_hours - tte)/nc_hours) ; skip buy if (ask-bid) < required_spread.
- Only meaningful in arms that quote live/near-event markets (not skip_live champion): run on base and active_only, k in {0.5,1}.
- Needed from rec: b rows + meta event time (have).
## Expected effect
Fewer 50/50 near-event fills; likely small. Sign uncertain because Tartu result says observed spreads are already tighter than the models imply. Cheapest honest outcome: null.
## Risks
Overlaps skip_live / live_lead_hours; may simply recreate skip_live. Compare against it, not against base.
