# 075 news-spike flatten / chase (research spec B, run 76 switch)
Status: REJECTED
Author: analyst   Date: 2027-01-01 00:20 UTC   Touches: none (no main change)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
ROTATION newest = SWITCH (run 76: x_fav80 -5.07, 1 fill, aec-cfb-fl-nebr) so a new mechanism was required. Spec B (research 20270101-run76-grok5): a long that spikes >=2.5x in 30 min should be sold into the spike (champion +68.6 in run 76 is one unrealized aimc-xai-grok-5 mark). Evidence base: 1 market. Tested the mechanism over all 76 rec files (1 truncated gzip tolerated).

## 2. Change
None shipped. Offline study only (changes/075-news-spike.py): event = bid rises >=2.5x and >=+0.15 from a low <=0.30 within 1800 s; 174 events, 164 unique slugs (first event per slug), 1st half = files 0-37, 2nd = 38-75. Proxy outcome = last recorded bid (near 0/1 for games; a mark for long-dated). main/arms.json untouched, so existing arms are byte-identical by construction.

## 3. Evidence
Per share, sell at spike bid -0.005 slip vs holding to final bid (gain of flattening):
- all n164 -0.064 (90% CI -0.108..-0.023); 1st half n114 -0.104 (-0.150..-0.058); 2nd half n50 +0.028 (-0.054..+0.106, spans 0). bid>=0.7: 1st -0.102 (n15), 2nd n1.
Mirror (chase: buy spike at ask, hold, sell final bid-0.005, fee 0.0695p(1-p) on entry): all -0.072 (-0.113..-0.031); 1st -0.054; 2nd -0.114 (-0.190..-0.031). Negative in BOTH halves.
Reading: spikes are fairly priced. Flatten loses on average (spikes tend to continue), chase loses (cost + reversal). No variant tuned on test (1 threshold pair, 2 directions). Bootstrap over events, not files; leave-one-market/+1 tick not run because the primary sign already fails.

## 4. Alternatives
Do nothing (chosen). Accounting haircut (spec A) is report-only, no arm needed. cfb fill cap (spec B2) untested: x_fav80 has ~1 fill/run, underpowered.

## 5. Risks and rollback
Nothing deployed; no rollback.

## 6. SKEPTIC: Reran 075-news-spike.py on 76 rec files: 174 events, 164 unique, flatten all -0.0639 (CI -0.106..-0.023), 1st half -0.104, 2nd +0.028 (spans 0); chase all -0.0723, both halves negative. Reproduces the author's table exactly. NEEDED: the trigger (champion +68.6 run 1798734145) is ONE unrealized mark, aimc-xai-grok-5-2026-12-31 = +68.79; other champion markets sum -0.17, so the problem is a single-market outlier. ENHANCES: nothing shipped; proxy outcome is last bid (survivorship/mark), no +1 tick or LOMO, moot as sign fails. SAFE: no main change, arms byte-identical by construction. REGIME: 1st half carries 114 of 164 events, 2nd half flips sign. Agree with rejection.
VERDICT: CLEAR (nothing to promote)

## 7. MANAGER: (pending)  ## 8. n/a
