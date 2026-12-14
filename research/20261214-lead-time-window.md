# Lead-time window: quote only far from event start, tune live_lead_hours and min spread
Priority 4 (existing params; sweep rather than new code).

## Idea
Informed flow rises as event nears and during play (sports odds update on game info). Current skip_live uses lead 2h. Test longer leads and an upper bound (markets with event far away are quiet -> few fills).
## Sources
Bartlett/O'Hara adverse-selection work (above, unverified detail); general MM theory https://arxiv.org/pdf/2508.16588. No venue-specific evidence found for the 2h cutoff; this is a hypothesis.
## Spec
- Arms: `skip_live=true` with `live_lead_hours` in {2,6,12,24}.
- NEW `max_lead_hours` default 0 (off): when >0, disallow if event_time - now > max_lead_hours*3600; try {48,96}. Put in Engine.allowed().
- data: rec meta m (event time per slug) already recorded.
- Expected: P&L per fill up with longer leads; volume down. Tradeoff to read from paired CI. Sample size is the limiter (currently 1 recording).
