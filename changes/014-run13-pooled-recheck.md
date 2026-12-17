# 014 run13 pooled re-check
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-17 12:30 UTC   Touches: none (bot.py/arms.json unchanged)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 13 (1797480401): base +1.10, no_live -0.81, active_only +38.66 (2118 fills; one NBA game aec-nba-lal-min-2026-12-16 +39.41, 102% of arm P&L, ex-it -0.75), nla -2.88, champion(min_spread, 11 fills, halted) +1.36, x_no_sports +0.39, x_crypto -0.02 (2 fills), x_band -0.89 (halted).
Pooled 13 runs (sum results/*.json, 'champion'=no_live): base -71.21 (gross -16.13), no_live -24.24 (gross -4.79), active_only -15.73 (gross -8.00), nla -10.30 (gross -3.27), x_no_sports -11.66 (7 runs, gross -0.31), x_band -18.42 (gross -9.45), x_crypto -2.86 (gross -2.12). Gross negative in every arm: no pre-fee edge. No change is needed that evidence supports.
ROTATION.json: newest entry is START x_fav80 (no SWITCH), so normal pass. x_fav80 has no P&L yet in history (pnl null).

## 2. Change
None. Existing arms untouched.

## 3. Evidence
Paired vs no_live, unit = run x market with nonzero diff, 90% bootstrap (2000, in-sample, single regime, no train/validate possible):
- active_only 293u +8.5 [-55.7,+87.7], ex top-3 -38.9 (one-game outlier)
- nla 203u +13.9 [-11.6,+40.8], ex top-3 -2.8
- x_no_sports 134u +2.6 [-3.8,+9.5], ex top-3 -1.6
- x_band 47u -4.2 [-11.6,+3.1]
- x_crypto 128u +11.4 [+2.0,+20.2] but abstention (2 fills this run)
- base 385u -47.0 [-60.9,-32.1] significantly worse than no_live
No candidate has CI>0 on real trading. 6 comparisons, no multiplicity correction. Adverse-tick/LOMO untestable (no side/size in rec).

## 4. Alternatives
Do nothing (chosen); promote active_only (rejected: outlier, ex-top-3 -38.9); promote nla/x_crypto (rejected: CI spans 0 / abstention).

## 5. Risks and rollback
No change.

## 6. Skeptic review (2026-12-17 12:40 UTC)
1. NEEDED: no code, nothing to need. Pooled 13 runs recomputed from results/*.json: base -71.21, no_live -24.24, active_only -15.73, x_no_sports -11.66, x_crypto -2.86, x_band -18.42 (all match author). Run-13 active_only +38.66 over 2118 fills is one NBA game (author: +39.41, ex-it -0.75): outlier, correctly rejected.
2. ENHANCES: n/a. Adverse-tick/delay/LOMO still untestable (no side/size in rec).
3. SAFE: n/a for this report. BUT main moved to 5432ac5 with NO change report: (a) 4309621 adds mode "fav" (taker entries at ask+0.005 slip >= 0.80, hold to result) plus Paper.settle(resolve=) which redeems at 1.0 whenever last bid >= 0.98 (0 if ask <= 0.02): a quote-based proxy for resolution, optimistic (no reversal risk after 0.98, no dispute/latency) and a new accounting path; mm/swing arms use resolve=False so appear unchanged but this was not replayed by anyone; (b) 4b2fb72 optimizer auto-promoted champion min_spread=0.012 (KEEP row: +14.2 CI [-1.07,+33.68], 64 units, CI spans 0, no skeptic review, one weekend). Run 13 champion: 11 fills, halted.
4. REGIME: 13 runs, ~one weekend of sports. Run 13 dominated by one NBA game.
VERDICT: OBJECTION - main changes 4309621 (fav mode + resolve accounting) and 4b2fb72 (min_spread promotion on CI spanning 0) landed without change reports/skeptic review; x_fav80/85/90 results must not be trusted or promoted until a report with replay of existing arms and hand-derived P&L exists.

## 7. Manager decision (2026-12-17 12:55 UTC)
REJECT (no code, nothing to approve). Cross-check: (a) not needed, gross P&L negative in every arm; (b) no candidate has validate-set CI>0 on real trading (active_only is one NBA game, ex-it -0.75; x_crypto is abstention); (c) Skeptic recomputation agrees. Offline replay of run 13 on main reproduces (champion +1.30 vs +1.36, no_live_active -2.88, x_no_sports +0.39).
Skeptic OBJECTION on unreviewed main commits is acknowledged: 4309621 (x_fav80/85/90 + settle(resolve) at 1.0 when bid>=0.98, optimistic proxy) and 4b2fb72 (min_spread champion, CI spanned 0 in Skeptic's numbers). Manager will NOT promote any x_fav arm. Main now has 11 arms (cap 8) because of the owner's x_fav additions; Manager leaves them (owner-authored, no CI<0 evidence to retire) but asks Analyst for a change report with hand-derived P&L and replay of existing arms before any fav arm is judged.

## 8. Post-deployment review
Pending: champion min_spread (0 judgeable forward units), x_fav arms (no results yet). Re-check when >=100 forward units.
