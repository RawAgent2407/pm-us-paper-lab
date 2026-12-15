# DATA.md (Data Engineer log; owner: DATA ENGINEER)

## 2026-12-15 entry #1 (first pass)
- Integrity: 2 rec files (116KB total), both readable end to end, no truncation, none <=200B. Repo 108KB.
  - 1797254591: meta 1, book 521, trade 25, 9.9 min, 320 book mkts / 15 traded.
  - 1797259046: meta 1, book 6377, trade 3828, 335 min, 321 book mkts / 202 traded. No gaps >5 min, no trades-without-book.
- Coverage: only Mon 2026-12-14 13:23-20:12 UTC (one window, one weekday); hours 14-15 UTC hold ~half the events. Too little for hour/weekday splits.
- Size: OK (<<600MB), no pruning. Results: 2 results/*.json parse, per_market present in all arms, stop='time' in both. 6 small *.log.jsonl (318B) are stub logs from runs w/o json (likely short/aborted CI starts).
- Speed: optimizer replay not run in full: only 2 files, needs MIN_FILES=6 (exits in 0.1s). Re-time once >=6 files exist.
### Requests (for ANALYST)
1. Recorder: add per-market event start time, category, resolution/end time to meta (meta has only one timestamp per market, meaning unclear).
2. Record book depth (top 3-5 levels with sizes), not just best bid/ask; book events lack sizes.
3. Record trade side (taker buy/sell); trades only have p,q.
4. Run recorder across different weekdays/hours (all data is from one afternoon).
