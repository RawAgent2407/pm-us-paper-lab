# Run-end buy cutoff: separate edge from the forced flatten artifact
Priority 2 (one tiny param; pairs with flatten-mark-diagnostic). Status: UNTESTED.
## Idea
Fees (63% of pooled champion loss; gross -4.94 vs net -23.43) come from the taker flatten at run end, applied to inventory just bought. Inventory accumulated in the last N minutes has had no time to exit via resting sells. A cutoff measures whether the strategy's P&L on positions with a full exit window is better than on end-stranded ones. Also a legitimate live-bot behaviour only if resolution/hold is not an option.
## Sources
- None external; internal diagnosis (NOTES pass 7, 10, 13). Settlement-window quoting literature (Hasbrouck-group paper https://pages.stern.nyu.edu/~jhasbrou/SternMicroMtg/SternMicroMtg2026/Program%20Papers%20SMC%202026/70%20settlement%20in%20pred%20mkts.pdf, snippet only) suggests makers shade quotes near settlement, consistent with not adding risk near a hard stop.
## Spec
- Param `end_cutoff_min` default 0 (off). In strategy: if minutes_to_run_end <= end_cutoff_min treat market as not allowed (exit only). Try {20, 45} on champion. Needs Engine to know planned run end (run duration arg).
- Also report per arm: P&L from fills with >= N min before run end vs rest (reporting only).
- Expected: net P&L improves by roughly the share of fees on last-window fills; gross unchanged by construction apart from lost fills. Zero edge claim: if gross stays negative it confirms no pre-fee edge.
## Risks
Run-length artifact: results depend on run duration (all 13 runs ~310 min); cut off may just reduce activity. Do not promote on this alone.
