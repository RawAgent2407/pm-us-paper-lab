# Tilt order size toward price extremes (where active_only winners live)
Pass 16. Status: NEW, testable on existing rec/ with a size-only change. Gain-side, but includes a tail check; not a repeat of extreme-band-extend (024 widened the BAND and was rejected; this keeps the band and changes SIZE inside it).
## Idea
Analyst findings 022/024: active_only winners sit at price extremes (live band 0.25-0.75 removed them). Fee theta*p*(1-p) is ~0.0695*0.09=0.006 per share at p=0.10/0.90 vs 0.017 at 0.50, so fee drag per $ is much lower at extremes. Size up there, size down mid-book where base/active_only lose.
## Sources (unverified for Polymarket US)
- Favourite-longshot / taker-loss asymmetry: a 2026 sports-PM paper reported (search snippet) taker losses rising nonlinearly as win probability falls and positive maker returns laying favourites; paper not identified from snippet (candidates: https://arxiv.org/html/2604.10005v1, https://arxiv.org/html/2605.00864v1).
- Own measured fee formula in bot.py (taker_theta*p*(1-p)).
- Variance-scaled sizing idea (pass 4, A-S for binaries): 20261216-variance-scaled-sizing.md.
## Why it might work
Binary variance p(1-p) is smallest at extremes, so same dollar risk is bought with more shares and less fee drag; size down where variance and fee are largest. Uses only existing price.
## Risks
Concentrates in the same few extreme-price games (outlier dependence; active_only gain is 2-3 games per run). Longshots at 0.03-0.10 can go to 0 (payoff asymmetry the other way). Must NOT touch max_pos_usd / max_exposure_usd; with order_usd 5 and max_pos 10 only mult <=2 fits and cap by max_pos naturally.
## Spec
- Params (default off): size_tilt_mid=1.0 (no change), size_tilt_ext=1.0, ext_lo=0.15, ext_hi=0.85. Rule in strategy BUY: usd = order_usd * (size_tilt_ext if bid<=ext_lo or bid>=ext_hi else size_tilt_mid); qty = max(1,int(usd/bp)); still gated by held*bp < max_pos_usd and exposure limit.
- Grid: (ext, mid) in {(1.5,1),(2,1),(1,0.5),(1.5,0.5)} x (ext_lo, ext_hi) in {(0.15,0.85),(0.10,0.90)}. 8 variants on base and active_only.
- Judge: 50/50 by file, pick on TRAIN, report TEST paired vs stock; also P&L per $100 volume (to separate scale from edge), worst run, worst market, and ex-top-3-markets TEST (if gain disappears ex-top-3 it is outlier luck: reject).
- Needs: rec b rows only. Expected: scale effect +25..+50% of current active_only P&L if edge is real; ~0 per $100 change. Mid-down variant (1,0.5) is the loss-cut piece for base.
