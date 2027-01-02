# 2027-01-02 08:40 run: 81 rec files, no new data. Fav edge under conservative fills (new angle on winners)
Script 20270102c-fav-conservative-fill.py. In-game first-passage entries at 0.70-0.90 (aec, outcomes inferred from final book, 135 mkts), fee 0.0695p(1-p), base slip +1c, unit = game entry, train older 60% / test newer 40%, 90% bootstrap CI.
- base (fill at displayed ask): n143 +0.057 [.005,.106]; train +0.057 [-.011,.121]; test n57 +0.057 [-.022,.137].
- print-confirmed (a print at >= ask within 60s of signal, else no fill): n122 +0.061; test n54 +0.061 [-.022,.138] -> edge is not an artefact of phantom ask liquidity.
- slip +3c: all +0.037 [-.015,.087]; print-confirmed +2c: +0.052 [-.004,.107]. CI incl 0 in both halves.
- delay 30s/120s (enter at first book update after delay if still 0.70-0.95): +0.089 / +0.071, 30s CI>0 both halves, BUT drops 37 entries that left the band (selection bias, winners and losers asymmetric) -> NOT evidence; do not spec.
Verdict: no new family; fav edge ~+0.05/share survives realistic fill proof but stays CI-incl-0 on test and is gone at +3c slippage. Keep x_fav* paper-only, no sizing up. No new spec; existing unproven specs (fav_max_elapsed_h=2, fav_sport_block=nfl) unchanged.
