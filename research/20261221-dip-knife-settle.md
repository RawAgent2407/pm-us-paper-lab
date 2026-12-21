# x_fav_dip: skip entries while the price is still making new lows (falling-knife check)
Status: spec (pass 19), LOW prior, likely inert/negative; run as a cheap falsification. Aimed at x_fav_dip loss tail.

## Idea
Buying a favourite on a scare is safest after the price stops falling. Entry only if mid is not at its low of the last N seconds, or has rebounded >= r from it.

## Own measurement (descriptive, same 42 dip entries as 20261221-dip-both-sides-peak)
Feature d = mid_now - min(mid, last 300 s). d=0 (still at the 5-min low) occurs in ~12 of 39 winners and in 2 of 3 losers; the third loser had d=0.67 (rebound, then reversed). So d=0 does NOT separate losers; a settle filter would remove ~12 winners (+0.8 each) to save at most 2 losers (-5.05 each): about break-even before noise, likely negative. Mean of this sample is too small to decide.

## Spec
Parameters: `dip_settle_s` (default 0 = off) in {60, 180, 300}; `dip_rebound_min` (default 0.0) in {0.0, 0.01, 0.02}. Rule: for the key's mid series (Engine.mids already holds 3 h of (t, mid) per slug; NO key = 1-mid), require mid_now - min(mid over last dip_settle_s) >= dip_rebound_min. dip_rebound_min=0 with settle>0 means "not strictly below the window low" (always true, so use >0.0 values: grid {0.005, 0.01, 0.02}).
Data: rec 'b' rows only. Judge: fills removed, winners vs losers removed, worst run, paired per file. Reject if it removes more P&L than it saves in TRAIN or TEST.
Risks: reduces entries 25-40%; selection noise. Included mainly to close the question so it is not retried.
