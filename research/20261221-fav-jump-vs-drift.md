# x_fav*: distinguish entries reached by a one-step jump (news) from gradual drift
Pass 18. Status: NEW, testable now on rec/ (b rows give mid history; Engine already keeps in-game peak for dip). Sign unknown; a diagnostic decides.
## Idea
Sports prices move in steps (touchdown, goal). A fav entry reached by a single jump of >= J within <= 60s is buying right after a news step that may be partly overshoot or may be fully informed; an entry reached by gradual drift over many minutes reflects accumulated game control and is less exposed to one more swing. Reversal risk of the held position (the loss source for x_fav) may differ by path type. Related: step-like calibration near the end of sports markets (Moshrefi) and CFTC comment on 20-40c gapping in event markets.
## Sources
https://arxiv.org/html/2607.14430v1 ; CFTC comment https://downloads.regulations.gov/CFTC-2026-1686-0046/attachment_1.pdf (advocacy, not measurement) ; practitioner "event outcomes jump in one step" https://predictreport.io/blog/prediction-market-market-making . Unverified for Polymarket US.
## Risks
n of fav entries is small (tens of games) so any split is underpowered; a threshold fit on TRAIN will be noise. Only accept if both halves agree in sign. Distinct from rejected fav_elapsed, fav_take, last_trade_age, ask-staleness (price age, not path shape).
## Spec
- Diagnostic: for every x_fav entry compute jump = fav_px_at_entry - mid 60s earlier and drift = mid 60s earlier - mid 600s earlier. Bucket jump (<0.03, 0.03-0.08, >0.08); report win rate and P&L. Reporting only.
- Params (default off): fav_jump_max=1.0 (off), fav_jump_win_s=60. Rule: skip entry if (px_now - mid[now - fav_jump_win_s]) > fav_jump_max, i.e. wait until the step has settled (entry still allowed later if price stays above fav_th). Try fav_jump_max in {0.03,0.06,0.10}. Mirror variant fav_jump_min (only buy after a step) as a sign check.
- Expected: if jump entries are the losers, worst run improves by dropping 10-30% of entries; if both buckets look alike, REJECT quickly.
