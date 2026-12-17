# Sell floor: never ask below average cost + edge (LOW priority, probably negative)
Priority 4.
## Idea
Current SELL quote = ask-0.001 on the whole held qty irrespective of entry; inventory bought adversely gets dumped at a loss. A floor `max(ap, avg_cost + e)` holds losers longer to allow mean reversion (inventory skew by cost).
## Sources
Textbook Avellaneda-Stoikov / Feil & Nendel, Optimal Market Making in Prediction Markets: https://arxiv.org/pdf/2607.17991 (inventory + time-to-resolution dependent quotes; parameters illustrative, not calibrated). Not a direct test of cost floors.
## Risks
Disposition-effect trap: unsold losers end at the lab's forced taker flatten (fee ~theta*p*(1-p) per share) and can resolve to 0. Flatten drag is already 63% of pooled champion loss, so this likely adds loss. Run only AFTER flatten-mark-diagnostic shows gross>0.
## Spec
- Param `sell_min_edge` default None (off); Paper tracks avg cost per slug (cash basis from fills). SELL price = max(ap, avg_cost + sell_min_edge), cap < ask. Try e in {0.0, 0.01}; e=0 means "never sell below cost".
- Expected: fewer realized losses but more inventory at flatten; I expect net P&L <= 0. Include to rule out.
