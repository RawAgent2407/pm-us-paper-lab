# Block buys on date-resolved non-game markets inside the last H hours (aimrc/apdc/cpc style)
Pass 17. Status: NEW, testable now (meta event time per slug is in every rec file). Diagnostic first.
## Idea
Worst active_only market in REPORT: aimrc-company1-2026-12-31-google -11.09. Date-resolved news/company markets jump to 0/1 on information, not flow; near the deadline a mm long is short-gamma to a binary jump. lead-time-window / live-lead cover game starts only; nearclose-midband-widen widened bands, it did not block by horizon for non-game categories.
## Sources
Dalen arXiv 2510.15205 (inventory risk in binary event markets concentrates near resolution; not hedgeable until settlement) https://arxiv.org/html/2510.15205v1 ; Bartlett & O'Hara single-name/category adverse selection https://conference.nber.org/conf_papers/f243677.pdf (snippets, unverified here).
## Risks
Few such markets -> underpowered; winners with high time decay may sit there too (decay drift favours longshot sellers, we are long-only bids). Snooping: judge by category not by slug.
## Spec
- Diagnostic: for base and active_only, P&L and per-fill markout by (category from category(slug), hours to event time bucket: <6, 6-24, 24-72, 72-240, >240). Proceed only if some non-sports bucket is negative in both halves.
- Params (default off): deadline_block_h=0, deadline_cats=["other","culture","crypto"]. Rule: BUY blocked when category in deadline_cats and 0 < event_time - now < deadline_block_h*3600; SELL/flatten allowed. Try deadline_block_h in {6,24,72}.
- Needs: meta event time (present). Expected: small +; ensure sports P&L byte-identical.
