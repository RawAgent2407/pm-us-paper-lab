# Validity audit (no code): is x_ao_sz2's edge concentrated in a few markets / one third?
Pass 32, 2026-12-25. Motivation: pass 31 shows x_ao_sz2 thirds -4.0 / +179.6 / -7.1 (qc1) and -11.5/+124.5/-9.5 (qc .25): ~all P&L in ONE third, with 14k fills but worst run only -13.5. Every loss-cut spec for it (dshock, rebuy ceiling, ttl) is judged against a base that may be 2-3 lucky games.
## Spec (Analyst, diagnostic only; reuse changes/ scripts)
1. For x_ao_sz2 at qc 1 and .25: per-market P&L, then P&L ex-top-1 / ex-top-3 markets, and ex-top-1 EVENT (group slugs by event date + teams). Report the middle-third top markets and their fill counts.
2. Per-run (file) P&L sign count: how many of 46 runs positive. A real maker edge shows many small positive runs; a lottery shows 2-3 big ones.
3. Decision rule: if ex-top-3 TEST <= 0 at qc .25, MANAGER should treat x_ao_sz2 as unproven and not promote on P&L alone; keep forward arm and require >=100 NEW-run fills outside the top events.
Expected effect: no P&L change; prevents promoting on a concentrated sample. Rank: HIGH value, zero code.
