# x_fav fill-price realism: slip / spread breakeven (validity + loss-cut for the winners)
Pass 17. Status: NEW, testable now on rec/ (replay only). Priority 1 this pass.
## Idea
x_fav* enters as a TAKER at ask + sw_slip (flat 0.005, full fee). A flat 0.5c slip ignores that the real cost is half-spread plus depth. If the edge disappears at 1-2c, the "winner" is a sim artifact and must not be sized up; if it survives, the losses are only the ~4-13% reversals. Own quick scan (rec 30 files, aec- games, first in-game entry price in [0.80,0.985], outcome = last book >=0.98 / <=0.02; n=51, DESCRIPTIVE ONLY, one-sided, no fees/slip): entry spread <=1c: n=30, win 86.7%, avg +0.022 per $; 1-2c: n=12, 91.7%, +0.131; >2c: n=9, 100%. Edge at the tightest spreads is thin (+2c/$ before fee ~0.0695*p*(1-p)=0.9c at p=.85, plus 0.5c slip), so 1c extra slip would plausibly kill it. NOTE the same scan gives NO support for a spread cap (wide spread did not lose more).
## Sources
No external source; own measurement. Context (unverified snippets): Bartlett & O'Hara https://conference.nber.org/conf_papers/f243677.pdf (taker flow in sports contracts pays spread + adverse selection).
## Risks
n small; resolution proxy (last book) can be wrong for unresolved games (the scan dropped them); survivorship in "decided" games.
## Spec (no new strategy code; arms-only sweep + one reporting field)
- Params already exist: sw_slip. Run x_fav80/85/90/x_fav_dip with sw_slip in {0.005, 0.01, 0.015, 0.02}. Optional new default-off param fav_slip_spread_k=0 (extra slip = k*(ask-bid)), try k in {0.5,1.0}.
- Report per arm: P&L, n games, hit rate, breakeven slip (linear interpolation where TRAIN and TEST P&L cross 0), worst game, per-$100 volume, 50/50 file split, paired vs slip=0.005.
- Decision rule: if TEST P&L <= 0 at slip 0.01 for an arm, flag it as "sim-fragile" in NOTES (do not promote, do not size up). If positive at 0.015, call it robust to realistic cost.
- Needs: rec b rows (ask/bid) only. Expected effect: not new profit; removes false profit, so reported P&L drops by roughly n_games*0.005..0.015*$5.
