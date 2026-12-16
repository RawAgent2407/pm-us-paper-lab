# Per-event (sibling) exposure cap
Priority 2. Status: UNTESTED.
## Idea
Slugs like tec-nfl-champ-2027-02-14-w-saners / -w-bufbil are mutually exclusive outcomes of ONE event; a long-only maker holding several siblings holds a correlated book (one resolves 1, the rest 0). Cap USD inventory per event group, not just per slug (max_pos_usd 10) and total (max_exposure_usd 25).
## Sources
- Sum-to-one structure of related outcomes on Polymarket: https://arxiv.org/abs/2508.03474 (Saguillo et al., AFT 2025: mispricing across dependent markets)
- Single-name markets show higher informed price impact than broad markets: Bartlett & O'Hara, Kalshi, https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ (abstract only read; full text host blocked)
## Why it might work
REPORT worst markets are NFL MVP/DPOY winner slugs (single-name futures). Correlated inventory + max_pos caps per slug lets 2.5 slugs max out exposure in one event. Cuts tail, probably not mean.
## Risks
Reduces fills/volume; with <100 units the tail benefit is invisible. Group key heuristic may merge unrelated slugs.
## Spec
- `max_event_usd` default 0 (off); try {5, 10}.
- group key: slug with last '-w-<x>' suffix stripped (regex `^(.*)-w-[^-]+$`; else the slug itself). Buy only if sum over group of held*last_bid + order_usd <= max_event_usd.
- Data: slugs in rec already; no new recording.
- Expected: lower variance / smaller worst-market loss; mean P&L ~0 to slightly + . Evaluate on worst-market loss and per-run stdev, not total.
