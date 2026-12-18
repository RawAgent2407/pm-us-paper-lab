# 016 long-dated taker carry (favorite-longshot bias, quiet long-dated markets)
Status: REJECTED
Author: analyst   Date: 2026-12-18 00:30 UTC   Touches: none (no code, no arm)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
ROTATION newest entry = SWITCH (x_fav80 -> x_no_sports, run 1797525828, -1.59). Rule: invent one new mechanism.
Idea: favorite-longshot bias in quiet long-dated non-game markets (champions, politics, oscars, btc yearly): buy the favorite (YES ask or NO at 1-bid) in a price band as a taker, hold H hours, exit at bid. Source: own idea; data = all 16 rec files (2026-12-14 13:23 -> 12-17 22:18 UTC, 434 markets, 271k events; truncated file handled).

## 2. Change (exactly what)
None. Offline script explore/20261218-longdated-carry.py (+load.py). Candidate would have been mode "carry" default-off + arm x_carry. Not implemented, so existing arms trivially unchanged.

## 3. Evidence it helps
Rules: skip aec-/asc- game markets and anything with event time < 14 days from first sight; first time price (ask+0.005 slip, or 1-bid+0.005) is in band, buy $5, one entry per market; exit at bid-0.005 after H hours (or last obs); taker fee 0.0695*q*p*(1-p) both legs; no queue credit. Split 50/50 by time (cut = midpoint 2026-12-16 05:50 UTC). Units = markets. 15 variants tried (5 bands x H in 6h/24h/end of data), none tuned: all reported.
| band | H | ALL n / P&L | TRAIN | TEST (reported) |
|---|---|---|---|---|
| 0.80-0.90 | 24h | 143 / -192.4 | 86 / -57.7 | 57 / -134.7 |
| 0.88-0.97 | 24h | 199 / -165.0 | 130 / -42.5 | 69 / -122.6 |
| 0.90-0.985 | 24h | 236 / -231.5 | 151 / -44.0 | 85 / -187.4 |
| 0.03-0.12 (longshots) | 24h | 189 / -509.3 | 147 / -343.8 | 42 / -165.6 |
| 0.10-0.30 | 24h | 189 / -304.5 | 133 / -135 | 56 / -170.0 |
All 15 cells negative on both halves (~ -$0.8 to -$1.0 per $5 unit even for the best); H=6h and end-of-data give the same picture. Champion comparison not needed: sign is negative everywhere, so no CI, LOMO or +1-tick test can rescue it (a +1 tick penalty only makes it worse).
Diagnosis: round trip pays full spread (entry at ask, exit at bid) plus 2 taker fees plus 2x0.005 slip; over <=3 days, drift in quiet long-dated markets is ~0, so the cost is never earned back. Carry only pays if the bias resolves (needs outcomes: recordings contain none, 3.5 days only).

## 4. Alternatives considered
- Do nothing: chosen.
- Maker version (quote inside spread, hold): that is the existing mm arms, which are gross-negative pooled (NOTES 013/014).
- Hold-to-resolution favorite: needs resolution outcomes; only fav80/85/90 (in-game) can be settled, already forward-testing.

## 5. Risks and rollback
No code changed; nothing to roll back.

## 6. Independent cross-check (SKEPTIC)
(pending) Re-run explore/20261218-longdated-carry.py (needs rec/ from data branch).

## 7. Decision (MANAGER)
(pending)

## 8. Post-deployment review
n/a
