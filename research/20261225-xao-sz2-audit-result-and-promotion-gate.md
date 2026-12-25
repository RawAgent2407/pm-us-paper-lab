# RESULT: x_ao_sz2 concentration audit (pass 33) + concentration promotion gate
Pass 33, 2026-12-25. I ran the pass-32 audit myself (own replay of 47 rec files, halting 30 s tick, qc 1.0 and 0.25, halves by file, fixed seed bootstrap). Scripts: 20261222-scripts/pass33_audit_proto.py, pass33_audit_report.py, pass33_event_boot.py; outputs pass33_audit_output.txt, pass33_event_boot_output.txt.
## Findings (x_ao_sz2)
| | qc 1.0 | qc 0.25 |
|---|---|---|
| total / TRAIN / TEST | +211 / +65 / +146 | +140 / +39 / +100 |
| runs positive / negative / flat | 22 / 20 / 5 | 19 / 22 / 6 |
| top-3 runs share of total | 72% | 92% (ex-top-3 runs: +10.8) |
| ex-top 1 / 3 / 10 markets | +168 / +98 / **-9** | +99 / +39 / **-33** |
| TEST-only ex-top 1 / 3 / 10 markets | +105 / +49 / -21 | +65 / +21 / -17 |
| ex-top 1 / 3 events | +167 / +89 | +101 / +37 |
| event-bootstrap 90% CI (166 events) | [+83, +355] | [+39, +256] |
| total with top-5 events removed | +57 | +18 |
Top winners: SF-LAC alt spread line (12-17), boxing JakPau-CedDou (12-25, a fresh non-NFL event), TexTech-Mia CFB spread+moneyline. Worst: the neighbouring alt spread line of the same SF-LAC game (-13.5/-14.5), a company market (aimrc, -10), CHI-BUF spread (-10).
## Reading (honest)
- NOT a pure lottery: event bootstrap CI excludes 0 at both queue haircuts and the ex-top-3 events remain positive. But the bootstrap on a heavy-tailed sample understates uncertainty, there is no true out-of-sample, and I looked at ~12 variants this week on these same files.
- It IS tail-dependent: roughly half of runs lose, median market/event ~0, remove top-10 markets and the total is negative. At qc 0.25 the margin after removing the top 5 events is only +18 over 164 events.
- Same-game neighbouring lines carry opposite signs (SF-LAC -9.5 wins +43, -10.5 loses -13.5): the edge is "a few games where the line moved through our quotes", not a per-market maker spread.
## Spec (Manager/Analyst, no engine code; a promotion rule)
- Promotion gate `conc_gate`: for any candidate arm, report at qc 1.0 AND 0.25: (a) event-bootstrap 90% CI lower bound > 0, (b) total ex-top-5 events > 0 at qc 0.25, (c) positive-run count >= 40% of runs. x_ao_sz2 passes (a),(b) barely and (c) at 47%/40%. champion/x_champ_notec should be put through the same script (not run by me).
- Forward evidence rule: count ONLY runs recorded after 2026-12-25 04:00 UTC; require >= 100 fills in markets outside the top-5 events, and a positive ex-top-3 event total, before treating x_ao_sz2 as better than active_only.
- Expected effect on P&L: none (no strategy change); prevents promoting a tail-dependent arm on P&L alone. Rank: HIGH value, zero code (reuse scripts).
## Sources
Bartlett & O'Hara 2026 (Kalshi adverse selection, snippet only; single-name markets show larger informed price impact): https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ . Web search found nothing on Polymarket US in-play making; unverified.
