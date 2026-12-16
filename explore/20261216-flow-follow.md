# 20261216 flow-follow / trade-sign drift (hypothesis a)  VERDICT: REJECTED
Data: 7 rec files (1797254591..1797359662, ~5.6h each, 320 markets). 75,826 trades classified by aggressor side (price >= last ask -> buy, <= last bid -> sell; rec has no side field). Split: files 1-4 train, 5-7 test. Unit = (file, market).
Naive signed markout (side * (mid[t+h]-mid[t])) is +1.1c..+1.6c, CI excludes 0 in train AND test (e.g. h=300 train +0.89c [0.76,1.05], test +1.43c [1.16,1.74]). BUT it is mostly a stale-quote artefact: rec 'b' rows are change-only, so the "last quote" before a print lags and the mid then catches up.
Realistic follower (enter at ask/bid seen delay d after the print, non-overlapping per market, exit at future mid or at the opposite touch, taker fee 0.0695*p*(1-p) on each taker leg):
- all prints, d=5s, h=300: gross -1.35c, net(mid exit) -2.37c CI[-2.92,-1.92], net(taker exit) -4.73c CI[-5.41,-4.15]; same sign in test (-2.16c, -4.74c); d=30 worse.
- big prints q>=100: net(mid exit) h=900 -0.84c CI[-2.25,+0.97]; test-only +3.0c CI[-0.5,+8.3] on 27 units = noise.
Verdict: no tradable edge; spread+fee exceeds the drift. Large prints give no better result. Do not implement. (Also means 'signed-flow filter' in research needs the quote-staleness caveat: any flow signal measured vs stale mid is inflated.)
