# Price-band min_spread (fee-aware floor, concrete form)
Priority 1. Status: UNTESTED by Analyst; Researcher prototype below (own replay, no CIs).
## Idea
Flatten/exit fee scales ~p(1-p) (about 1.7c/share at p=0.5, 0.6c at p=0.1/0.9), but champion uses one min_spread=0.02 everywhere. Raise the floor in the mid band, loosen it at the extremes. Earlier fee-aware-spread spec (20261215) was rejected only for <100 units / no split; this is a 2-parameter form that fits the engine.
## Sources
Fee shape: https://docs.polymarket.com/trading/fees (global docs; US fee table not verified). Optimal spread widening under adverse selection: https://arxiv.org/pdf/2607.17991 (Feil & Nendel, snippet only). No Polymarket US profit evidence; all unverified.
## Prototype (research/20261222-scripts/pass24_proto.py, output 20261222-scripts/pass24_output.txt)
champion, ('band', ms_mid, ms_ext, lo, hi): TRAIN/TEST (qc 1 | qc .25), base +15.5/+17.5 | +8.3/+5.3
- (0.03,0.02,.3-.7): +16.3/+21.9 | +8.9/+9.2, fills 667->630, fees 15.5->13.1
- (0.03,0.015,.25-.75): +18.0/+24.9 | +10.3/+10.5, fills 586, fees 11.8; thirds +16.4/+13.5/+13.1 (all up vs +14.4/+11.1/+7.6); worst run unchanged -10.1
- (0.04,0.02): positive but TEST at qc .25 only +6.1 (weaker). active_only: erratic (fills drop 3x; TEST swings -26..+155), do NOT read as evidence for ao.
## Spec
Params: ms_mid (default = min_spread, i.e. off), ms_ext (default = min_spread), ms_lo=0.30, ms_hi=0.70. Rule in strategy(): need = ms_mid if ms_lo <= s.bid <= ms_hi else ms_ext; skip BUY if s.ask - s.bid < need. Grid: ms_mid {0.03,0.04} x ms_ext {0.015,0.02} x band {(.3,.7),(.25,.75)}. Champion params: skip_live, min_spread 0.02 -> replace min_spread by the pair.
Data: b rows only (existing rec/). Expected: fees -15..-25%, P&L +3..+8 per 18 files at qc 1; keep only if it holds at queue_credit .25 and ex-top-3.
## Risks
Grid searched on same 36 files (selection); gain is mostly fewer fills in mid band (fee saving), unverified out of sample; worst run not improved.
