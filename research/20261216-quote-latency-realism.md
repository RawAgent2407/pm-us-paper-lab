# Quote-latency realism test (robustness, not a new alpha)
Priority 1 for decision quality. Status: UNTESTED.
## Idea
The engine requotes on every snapshot with zero latency and fills on any print at/through our price. A real bot reacts to a book move only after poll+network delay, so stale quotes get picked off. If arms only profit with 0 latency, the profit is simulation artefact.
## Sources
- Stale-quote picking-off, cancel latency vs adverse move: https://arxiv.org/html/2502.18625v2 ; cancel-on-move threshold tied to latency: https://arxiv.org/pdf/2607.11888 (preprints, general LOB theory, not prediction-market specific; read as search snippets only)
## Why it matters here
Fee drag already exceeds total loss; any hidden optimism in fills makes champion/nla look better than reality. Cheap to bound.
## Risks
Only makes the sim more pessimistic; does not by itself create profit. Latency value is a guess (poll interval of the bot is the natural floor).
## Spec
- Param `quote_latency_s` default 0 (off). Try {5, 15, 60}.
- Rule: orders produced at time t from snapshot S_t become active at t+L; during [t, t+L) the previous orders (priced from the older snapshot) stay resting and can be filled by prints/snaps (Paper.rest keeps them until activation). Implementation: in Engine, keep per-(arm,slug) pending list with activation time; at snap time replace Paper.rest for that slug with the pending set whose activation <= now.
- Data: rec 'b'/'t' rows with timestamps suffice.
- Expected: P&L falls monotonically with L; report P&L(L)/P&L(0) per arm. Arms whose sign flips at L=15s are not trustworthy. No P&L gain expected.
