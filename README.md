# pm_us_bot: Polymarket US paper lab (PAPER ONLY, no order code exists)

Streams read-only market data, runs several strategy variants ("arms", `arms.json`) on the SAME feed, and reports
exact P&L per arm. Fills use real trade prints (conservative). Open inventory is flattened at the bid with a full taker fee.

    python bot.py --minutes 30 --record     # local run; results/<run>.json, rec/<run>.jsonl.gz
    python replay.py "rec/*.jsonl.gz"       # re-test arms offline in seconds
    python analyze.py results > REPORT.md   # aggregate report with bootstrap confidence intervals

Needs `.env` (POLYMARKET_KEY_ID / POLYMARKET_SECRET_KEY, only for the price stream). Stop a run: create a file named KILL.

## Cloud (GitHub Actions, free on a public repo)
`.github/workflows/paper.yml` runs ~5.5 h per job and chains itself. Data lands on the `data` branch (results/, rec/, REPORT.md).
Needs repo secrets POLYMARKET_KEY_ID and POLYMARKET_SECRET_KEY (set by the owner). Stop early: add a file STOP to the `data` branch.
Change `arms.json` on `main` to change what the next job tests.

## Roles (plain scripts, no extra model calls)
trader/recorder = bot.py - tester = replay.py - analyst + risk auditor = analyze.py (paired bootstrap, convention check, halts).
