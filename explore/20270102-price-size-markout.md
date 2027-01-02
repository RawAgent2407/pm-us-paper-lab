# 2027-01-02 00:40 — family (g'): maker proxy markout by quote-price bucket and print size
Method: 80 rec files, same proxy fill as 20270101e/f (print at/below bid or at/above ask, book<=5s old, spread>=1c, 0.05<=p<=0.95; 5-min mid markout, maker fee 0, UPPER BOUND). Train older 60% / test newer 40%; market-cluster bootstrap 90% CI. Script 20270102-price-size-markout.py.
Overall: train +0.12c, test +0.72c, both CI incl 0.
Price buckets (train | test): .05-.2 +1.83c [+.03,3.07] | +1.20c [-.86,3.82]; .2-.35 -0.67 | -0.35; .35-.5 -1.86c [-3.8,-.11] | -0.47 [-2.2,2.2]; .5-.65 +1.14c [+.39,1.93] | +0.23 [-.9,1.9]; .65-.8 -0.59 | +2.85c [+.7,5.1]; .8-.95 +1.19 | +2.86c [+.23,7.4]. Signs flip between halves; no bucket CI>0 in both.
Print size (quartile cuts 4/20/68/200): no size bucket CI>0 in both; big prints (>q90) not worse for the maker (+0.7/+0.4c), so "skip quoting after big prints" has no support.
Verdict: REJECTED. No spec for the ANALYST. Fav drill rerun (20261221b-fav-slices.py) unchanged in substance: thirds by start +.097/+.003/+.069, nba test +0.156 CI>0 but train CI incl 0, nfl negative both halves; fav_max_elapsed_h=2 stays the only (unproven) filter. Queue unchanged.
