# Halve quote size after clustered fills (sweep detector) for active_only/base
Pass 17. Status: NEW, testable now on rec/. Size-only; not fill_cooldown (which blocks quoting, pass 3, never run) and not roundtrip-loss-lock (rejected: realized-loss conditioning showed no autocorrelation).
## Idea
Several buy fills in one market within a couple of minutes mean someone is walking the book down (informed/toxic sweep, or news). Keep quoting but at half size for a while, so we still earn the reversion when it is noise and lose half when it is news. Conditioning is on fill TIMING (an observable at quote time), not on P&L.
## Sources
Adverse selection from clustered informed flow: Bartlett & O'Hara https://conference.nber.org/conf_papers/f243677.pdf ; Kyle-lambda style impact (snippets only, unverified for Polymarket US).
## Risks
Active_only wins might come from exactly the hot markets (inverse of trade-burst-cap logic). Could be inert at max_pos $10 (2 fills of $5 already hit the cap). Real test is whether the SECOND fill is worse than the first.
## Spec
- Diagnostic first (no code): for base/active_only BUY fills, bucket by number of same-market fills in prior 120s (0,1,2+); report markout at +1/+5/+30 min and P&L per fill, 50/50 file split.
- Params (default off): burst_n=0 (off), burst_win_s=120, burst_size_mult=1.0, burst_hold_s=600. Rule: if >= burst_n fills in this market within burst_win_s, order qty *= burst_size_mult for burst_hold_s. Try burst_n in {2,3} x burst_size_mult in {0.5, 0.0 (=block)} x burst_win_s in {120, 600}.
- Needs: per-market fill-time deque in Engine (fill_cb exists). Expected: fewer large losses in worst market (aec-atp-matalv-juafic -13.1); gross small. Accept only if worst run and paired CI90 TEST not worse.
