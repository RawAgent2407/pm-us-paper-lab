# Tick-rule sell-flow imbalance pause (signed flow without a side field)
Priority 2. Status: UNTESTED by Analyst; Researcher prototype below.
## Idea
Rec has no trade side (that blocked signed-flow-filter 20261215), but a print at/below the prevailing bid is seller-initiated (tick rule; same inference as the queue-credit measurement). Pause BUY when the rolling share of print volume at/below the bid is high: persistent sell pressure = adverse selection against a resting bid. Different from big-print-pause (single large print, REJECTED): this is a rolling share, size-independent.
## Sources
Bartlett & O'Hara Kalshi adverse selection (one-sided flow predicts maker losses): https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ (snippet only, unverified for Polymarket US).
## Prototype (20261222-scripts/pass24_proto.py, 20261222-scripts/pass24_output.txt)
champion TRAIN/TEST qc1 | qc.25 vs base +15.5/+17.5 | +8.3/+5.3:
- flow(300s,0.7): +19.4/+20.0 | +8.8/+6.0; flow(300s,0.85): +19.4/+21.3 | +8.8/+6.8; flow(900s,0.7): +18.4/+17.3 | +7.2/+5.7. Fills -5..-7%, worst run unchanged. Effect small (+2..+4 per half), same sign in both halves, no CI. active_only: no consistent sign (do not use).
## Spec
Params: flow_win_s (0=off) {300,900}, flow_sell_max {0.7,0.85}, flow_min_qty 20. Per slug keep prints (t,q,p) and last (bid,ask) at print time; sell_flag = p <= bid+0.0005. Skip BUY if sum(q of sell prints in window)/sum(q) > flow_sell_max and total q >= flow_min_qty. Cheap, 20 lines.
## Risks
Our own fills are at-bid prints, so this conditions on the fill mechanism; small effect may be noise. Judge only on champion, require both halves and qc .25 agreement.
