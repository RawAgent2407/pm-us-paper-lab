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

## 2026-12-15 entry #2 (12:55 UTC)
- Integrity: 4 rec files (884KB), all readable end to end, none <=200B, no gaps >5 min (max 47s), no trades-without-book. New: 1797279170 (book 10547/trade 19502, 335 min, 321 book mkts/225 traded) and 1797299290 (book 17363/trade 43590, 335 min, 320/263).
- Coverage: now Mon 13:23 UTC -> Tue ~07:00 UTC (still ~1 day, no weekday split possible). Trades cluster 20-04 UTC (US evening/night, peaks 01-03 UTC). Concentration: 1797279170 top-3 markets = 90% of trades (likely a live game/event); 1797299290 = 57%. Recorder only covers ~320 markets, all tec-nfl-champ-style slugs seen so far (verify category mix).
- Size 884KB rec, OK. Results: 4 json parse, per_market present, stop='time' in all; no crashes.
- Speed: optimizer still needs MIN_FILES=6 (have 4); exits in 0.1s. Re-time at >=6 files.
### Requests (for ANALYST) - unchanged: 1-4 from entry #1 (event start/category/resolution time in meta; book depth w/ sizes; trade side; record other weekdays/daytime hours). Add 5: per-market trade-share cap or stratified logging flag so single-event bursts (90% in 3 mkts) are identifiable; include event id in meta.

## 2026-12-16 entry #3 (00:55 UTC)
- Integrity: 7 rec files (1.1MB), all readable end to end, none <=200B, no trades-without-book; max gap 135s (no stalls >5 min). New: 1797319414 (book 3078/trade 3329), 1797339540 (1949/3800), 1797359662 (4391/4233).
- Coverage: Mon 12-14 13:23 -> Wed 12-16 00:09 UTC, ~1.5 days; 319-323 book mkts/file, 126-263 traded/file. Top-3 markets = 44-90% of trades per file (1797279170 90%, 1797319414 80%). Still only 2 weekdays seen; no weekday split possible.
- Size: rec 1.1MB, results 1.7MB, repo 220KB tracked; OK, no pruning. Results: 7 json parse, per_market in every arm, stop='time' in all (no crashes). 6 *.log.jsonl stubs (318B) remain, harmless.
- Speed: optimizer.py replay of all 7 files on a copy: 3.8 s (well under 20 min). Output: KEEP skip_live+min_spread 0.012, val gain +8.3 but CI [-6.9,+24.9] over 42 units (needs >=100 units).
### Requests (for ANALYST) - unchanged: items 1-5 from entries #1/#2 (event start/category/resolution time in meta; book depth w/ sizes; trade side; other weekdays/hours; event id / per-market trade-share cap).

## 2026-12-16 entry #4 (12:55 UTC)
- Integrity: 9 rec files (1.6MB), all readable end to end, none <=200B, no trades-without-book; max gap 135s (no stalls >5 min). New: 1797379784 (book 14587/trade 31188, 84% in top-3 mkts) and 1797399905 (3066/4781, 76%). Recorder schema: k=meta/b/t, fields t,s,b,a (trade p,q).
- Coverage: Mon 12-14 13:23 -> Wed 12-16 11:20 UTC (~2 days, 3 weekdays touched but Mon/Tue/Wed only partially); 318-323 book mkts/file, 126-263 traded/file; trades still bursty (top-3 = 44-90%/file).
- Size: rec 1.6MB, repo 2.5MB; OK, no pruning. Results: 9 json parse, per_market in every arm, stop='time' in all (no crashes). 6 *.log.jsonl stubs remain, harmless.
- Speed: optimizer.py replay of all 9 files on a copy: 4.4 s. Output: KEEP skip_live+min_spread 0.012, val gain +15.9, CI [-2.4,+36.4] over 75 units (needs >=100 units).
### Requests (for ANALYST) - unchanged: items 1-5 from entries #1/#2 (event start/category/resolution time in meta; book depth w/ sizes; trade side; other weekdays/hours incl. Thu-Sun; event id / per-market trade-share cap).

## 2026-12-17 entry #5 (00:55 UTC)
- Integrity: 11 rec files (1.7MB), all readable end to end, none <=200B, no trades-without-book; max gap 139s (no stalls >5 min). New: 1797420028 (book 3862/trade 1481, top-3 19%) and 1797440156 (6771/2388, 23%).
- Coverage: Mon 12-14 13:23 -> Wed 12-16 22:30 UTC (~2.4 days; Mon/Tue/Wed only); 317-323 book mkts/file, 126-263 traded/file. Newest files are far less bursty (top-3 19-23% vs 44-90% earlier). Still no Thu-Sun.
- Size: rec 1.7MB, results 2.9MB; OK, no pruning. Results: 11 json parse, per_market in every arm, stop='time' in all (no crashes). 6 *.log.jsonl stubs remain, harmless.
- Speed: optimizer.py replay of all 11 files on a copy: 6.4 s. Output: PROMOTE skip_live+min_spread 0.012, val gain +25.4, CI [+2.7,+50.6] over 100 units (analyst to review; not applied).
### Requests (for ANALYST) - unchanged: items 1-5 from entries #1/#2 (event start/category/resolution time in meta; book depth w/ sizes; trade side; other weekdays/hours incl. Thu-Sun; event id / per-market trade-share cap).

## 2026-12-17 entry #6 (12:55 UTC)
- Integrity: 14 rec files (2.2MB); 13 readable end to end, none <=200B, no trades-without-book; max in-file gap 138s. New: 1797460280 (book 10575/trade 15198, top-3 71%), 1797480401 (6274/18599, 93%), 1797504921 (416/15). Last file is TRUNCATED (EOF, no gzip trailer; 8.7KB, ~100% of lines parse) - likely live recorder still writing; kept.
- Gap: 74 min between files (12-17 09:41 -> 10:55 UTC) = recorder down/restarting; no data in that window.
- Coverage: Mon 12-14 13:23 -> Thu 12-17 11:05 UTC (~3 days; Thu now partially seen). Bursty again: 5 of 14 files have top-3 >=80% of trades. Still no Fri-Sun.
- Size: rec 2.2MB, results 3.8MB; OK, no pruning. Results: 13 json parse, per_market present, stop='time' in all (no crashes).
- Speed: optimizer.py replay of all 14 files on a copy: 5.2 s. Output: KEEP skip_live+min_spread 0.012+max_bid 0.7; val gain -5.9, CI [-14.7,+0.2] over 28 units (previous entry's PROMOTE (+25.4, 100 units) no longer reproduced - signal unstable).
### Requests (for ANALYST) - unchanged: items 1-5 from entries #1/#2 (event start/category/resolution time in meta; book depth w/ sizes; trade side; Fri-Sun/other hours; event id / per-market trade-share cap). New: 6) recorder should write gzip with periodic flush/close per file so the active file is never truncated, and log restarts (74-min outage 12-17).

## 2026-12-18 entry #7 (00:55 UTC)
- Integrity: 16 rec files (2.5MB); 15 readable end to end, none <=200B, no trades-without-book. New: 1797505676 (book 15476/trade 2405) and 1797525828 (4789/6555). 1797504921 stays TRUNCATED (EOF, 8.7KB, all lines parse; recorder died mid-write, not live) - kept.
- STALL: 1797505676 has a 2377s (~40 min) in-file gap (12-17 ~11:07-16:43 span) = recorder alive but silent; all other gaps <=139s.
- Coverage: Mon 12-14 13:23 -> Thu 12-17 22:18 UTC (~3.4 days; Mon-Thu only). Newest data ends 22:18 UTC: NO data for ~2.6h before this pass (recorder possibly down again). Top-3 trade share still bursty (93% in 1797480401, 19-31% in newest).
- Size: rec 2.5MB, results 4.5MB; OK, no pruning. Results: 15 json parse, per_market present, stop='time' in all (no crashes).
- Speed: optimizer.py replay of 16 files on a copy: 5.7 s. Output: KEEP skip_live+min_spread 0.012+max_bid 0.7; val gain -3.1, CI [-12.5,+4.1] over 43 units (no promote).
### Requests (for ANALYST) - unchanged: items 1-6 from entries #1-#6 (event start/category/resolution time in meta; book depth w/ sizes; trade side; Fri-Sun/other hours; event id / trade-share cap; gzip periodic flush + restart/stall logging). Item 6 now evidenced twice (truncated file + 40-min silent stall + ongoing outage).

## 2026-12-18 entry #8 (12:55 UTC)
- Integrity: 18 rec files (3.2MB); 17 readable end to end, none <=200B, no trades-without-book. New: 1797545960 (book 16221/trade 40112, top-3 70%, to 12-18 03:54) and 1797566096 (11242/16379, top-3 68%, to 09:29). 1797504921 still TRUNCATED (kept). Max in-file gap in new files 69s; the 2377s stall in 1797505676 stands.
- Coverage: Mon 12-14 13:23 -> Fri 12-18 09:29 UTC (~4 days; Fri early hours now seen). Recorder restarted after the 12-17 22:18 outage. Newest files are bursty again (top-3 68-70%). Still no Sat/Sun.
- Size: rec 3.2MB, results 5.3MB; OK, no pruning. Results: all json parse, per_market present, stop='time' in all.
- Speed: optimizer.py replay of 18 files on a copy: 11.4 s (was 5.7 s). Output: KEEP skip_live+min_spread 0.012+max_bid 0.7; val gain -3.2, CI [-12.5,+4.0] over 57 units (no promote).
### Requests (for ANALYST) - unchanged: items 1-6 (event start/category/resolution time in meta; book depth w/ sizes; trade side; Sat-Sun/other hours; event id / trade-share cap; gzip periodic flush + restart/stall logging).

## 2026-12-19 entry #9 (00:55 UTC)
- Integrity: 20 rec files (3.4MB); 19 readable end to end, none <=200B, no trades-without-book. New: 1797586228 (book 3827/trade 1663, top-3 35%, 12-18 09:30-15:05) and 1797606362 (6225/10628, top-3 80%, 15:06-20:40). 1797504921 still TRUNCATED (kept). Max in-file gap 73s; no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Fri 12-18 20:40 UTC (~4.3 days). NO data after 20:40 UTC: ~4h before this pass (recorder likely down again; no file for 12-18 20:40 -> 12-19 00:55). Still no Sat/Sun. 165-308 traded mkts per new file; bursty again (80% top-3).
- Size: rec 3.4MB, results 5.8MB; OK, no pruning. Results: 19 json parse, per_market present, stop='time' in all.
- Speed: optimizer.py replay of 20 files on a copy: 7.8 s. Output: KEEP skip_live+min_spread 0.012+max_bid 0.7; val gain +2.5, CI [-1.8,+7.1] over 58 units (no promote).
### Requests (for ANALYST) - unchanged: items 1-6 (event start/category/resolution time in meta; book depth w/ sizes; trade side; Sat-Sun/other hours; event id / trade-share cap; gzip periodic flush + restart/stall logging). Note: meta now includes per-market end times; trade side still absent.

## 2026-12-19 entry #10 (12:55 UTC)
- Integrity: 22 rec files (4.1MB); 21 readable end to end, none <=200B, no trades-without-book. New: 1797626488 (book 7742/trade 23095, top-3 85%, 12-18 20:41->12-19 02:16) and 1797646615 (13903/32272, top-3 74%, to 12-19 07:52). 1797504921 still TRUNCATED (kept). Max in-file gap 63s; no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Sat 12-19 07:52 UTC (~4.8 days); Saturday early hours now seen, no Sun. Recorder restarted after 12-18 20:40 outage (no gap now). NO data after 07:52 UTC: ~5h before this pass (recorder likely down again). 180-208 traded mkts per new file; bursty (74-85% top-3).
- Size: rec 4.1MB, results 6.7MB; OK, no pruning. Results: 21 json parse; per_market present in every arm; stop='time' in all (no crashes).
- Speed: optimizer.py replay of 22 files on a copy: 8.7 s. Output: KEEP skip_live+min_spread 0.02+max_bid 0.7; val gain +7.5, CI [+1.5,+14.8] over 54 units (needs >=100 units; no promote).
### Requests (for ANALYST) - unchanged: items 1-6 (event start/category/resolution time in meta; book depth w/ sizes; trade side; Sat-Sun/other hours; event id / trade-share cap; gzip periodic flush + restart/stall logging). Recurring recorder outages (~5h gaps, 3rd time) - please add a watchdog/auto-restart.

## 2026-12-20 entry #11 (00:55 UTC)
- Integrity: 25 rec files (5.1MB); 24 readable end to end, none <=200B, no trades-without-book. New: 1797666747 (book 1856/trade 1662, top-3 53%, 12-19 07:52-13:27), 1797686874 (4715/23886, 87%, to 19:02), 1797707016 (19028/77318, 73%, to 12-20 00:38). 1797504921 still TRUNCATED (EOF, kept). Max in-file gap 93s; no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Sun 12-20 00:38 UTC (~5.5 days). NO outage this time: continuous since 12-18 20:41; Sat now fully covered, Sunday only first 38 min. 130-217 traded mkts per new file; still bursty (53-87% top-3). 1797666747 is thin (1662 trades in 5.5h, Sat morning).
- Size: rec 5.1MB, results 7.5MB; OK, no pruning. Results: 24 json parse, per_market present, stop='time' in all (no crashes).
- Speed: optimizer.py replay of 25 files on a copy: 10.4 s. Output: KEEP skip_live+min_spread 0.02+max_bid 0.7; val gain +2.3, CI [-0.5,+6.1] over 61 units (need >=100; no promote).
### Requests (for ANALYST) - unchanged: items 1-6 (event start/category/resolution time in meta; book depth w/ sizes; trade side; Sun/other hours; event id / trade-share cap; gzip periodic flush + restart/stall logging). Watchdog request: outage-free for ~28h now - keep it.

## 2026-12-20 entry #12 (12:55 UTC)
- Integrity: 27 rec files (6.6MB); 26 readable end to end, none <=200B. New: 1797727143 (book 47384/trade 134725, 12-20 00:39-06:14, 218 traded mkts, max gap 37s) and 1797747273 (4640/1392, 06:14-11:49, 131 mkts, max gap 81s; thin). 1797504921 still TRUNCATED (kept). No stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Sun 12-20 11:49 UTC (~5.9 days). Continuous (no outage) since 12-18 20:41, ~39h. Sunday 00:39-11:49 now seen. NO data after 11:49 (~1h before pass; likely just current file in progress/flush). Trade side still absent.
- Size: rec 6.6MB, results 8.0MB; OK, no pruning. Results: 26 json parse, per_market present, stop='time' in all.
- Speed: optimizer.py replay of 27 files on a copy (needs bot.py from main): 16 s. Output: KEEP skip_live+min_spread 0.02+max_bid 0.7; val gain +0.4, CI [-3.9,+4.8] over 64 units (no promote).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog request.

## 2026-12-21 entry #13 (00:55 UTC)
- Integrity: 29 rec files (7.5MB); 28 readable end to end, none <=200B. New: 1797767403 (book 5733/trade 5197, 57% top-3, 12-20 11:50-17:25, 183 mkts, max gap 63s) and 1797787531 (42573/53607, 57%, to 23:00, 239 mkts, max gap 20s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Sun 12-20 23:00 UTC (~6.4 days), continuous since 12-18 20:41 (~50h). Sunday now fully covered. Daytime/morning-US files remain thin vs evening bursts. Trade side still absent.
- Size: rec 7.5MB, results 8.5MB; OK, no pruning. Results: 63 json parse, per_market present, stop='time' in all.
- Speed: optimizer.py replay of 29 files on a copy: 16.4 s. Output: KEEP skip_live+min_spread 0.02+max_bid 0.7; val gain +0.8, CI [-3.6,+5.0] over 70 units (need >=100; no promote).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog.

## 2026-12-21 entry #14 (12:55 UTC)
- Integrity: 31 rec files (8.6MB); 30 readable end to end, none <=200B. New: 1797807672 (book 31231/trade 97978, 12-20 23:01-12-21 04:36, 236 traded mkts, max gap 26s) and 1797827801 (7209/7527, 04:36-~10:11, 229 mkts, max gap 41s, thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Mon 12-21 ~10:11 UTC (~6.9 days), continuous since 12-18 20:41 (~61h). Mon-morning hours now seen. No data after ~10:11 (~2.7h before pass; likely current file unflushed - watch next pass). Still bursty; trade side absent.
- Size: rec 8.6MB, results 9.1MB; OK, no pruning. Results: 30 json parse, arms[*].per_market present (top-level has none, by design), stop='time' in all.
- Speed: optimizer.py replay of 31 files on a copy: 25.7 s (growing ~linearly). Output: PROMOTE candidate min_spread 0.02: train +29.1, val +97.1 CI [+17.8,+183.5] over 180 units - CI>0 but units <100? (180>=100, so criteria met per optimizer) -> ANALYST/Manager please review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog.

## 2026-12-22 entry #15 (00:55 UTC)
- Integrity: 33 rec files (8.8MB); 32 readable end to end, none <=200B. New: 1797847931 (book 6693/trade 1218, 12-21 10:12-15:47, 157 traded mkts, max gap 66s; thin) and 1797868066 (6312/2200, to 21:22, 202 mkts, max gap 49s; thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Mon 12-21 21:22 UTC (~7.3 days), continuous since 12-18 20:41. Mon daytime/afternoon files very thin (1.2-2.2k trades vs 54-98k in Sat/Sun evening files). NO data after 21:22 (~3.5h before pass; likely current file unflushed - 2nd pass in a row, check next pass; if still absent, recorder is down).
- Size: rec 8.8MB, results 9.7MB; OK, no pruning. Results: 32 json parse, stop='time' in all.
- Speed: optimizer.py replay of 33 files on a copy: 19.9 s (linear growth; fine, <20 min). Output: PROMOTE candidate min_spread 0.02: val +99.8 CI [+16.2,+180.9] over 197 units (optimizer criteria met) -> ANALYST/Manager review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-22 entry #16 (12:55 UTC)
- Integrity: 35 rec files (9.5MB); 34 readable end to end, none <=200B. New: 1797888203 (book 7607/trade 6586, 12-21 21:23-12-22 02:58, 212 traded mkts, max gap 53s) and 1797908339 (20799/56140, to 08:33, 227 mkts, max gap 42s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Tue 12-22 08:33 UTC (~7.8 days). NO data after 08:33 (~4.4h before pass; 3rd pass in a row with a trailing gap - likely just unflushed gzip of current file, but recorder-down not ruled out; check next pass). Mon daytime files thin (1.2-2.2k trades) vs Sat/Sun evening bursts (50-135k). Trade side still absent.
- Size: rec 9.5MB, results 11MB; OK, no pruning. Results: 34 json parse, stop='time' in all.
- Speed: optimizer.py replay of 35 files on a copy: 22 s (linear). Output: PROMOTE candidate min_spread 0.02: val +228.3 CI [+18.7,+545.4] over 212 units (criteria met) -> ANALYST/Manager review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-23 entry #17 (00:55 UTC)
- Integrity: 37 rec files (9.7MB); 36 readable end to end, none <=200B. New: 1797928466 (book 7003/trade 1002, 12-22 08:34-14:10, 162 traded mkts, max gap 42s; thin) and 1797948602 (5460/1547, to 19:45, 189 mkts, max gap 58s; thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Tue 12-22 19:45 UTC (~8.3 days). NO data after 19:45 (~5.2h before pass; 4th pass in a row with trailing gap - likely unflushed gzip of current file; recorder-down not ruled out). Tue daytime files thin (1-1.5k trades) vs weekend bursts (50-135k). Trade side still absent.
- Size: rec 9.7MB, results 11MB; OK, no pruning. Results: 36 json parse, stop='time' in all.
- Speed: optimizer.py replay of 37 files on a copy: 25.6 s (linear). Output: PROMOTE candidate min_spread 0.02: val +221.7 CI [+11.7,+524.6] over 214 units (criteria met) -> ANALYST/Manager review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-23 entry #18 (12:55 UTC)
- Integrity: 40 rec files (11MB); 39 readable end to end, none <=200B. New: 1797968736 (book 6448/trade 10866, 12-22 19:45-12-23 01:20, max gap 52s), 1797988867 (7802/18100, to 06:56, gap 37s), 1798009001 (3422/598, to 12:31, gap 68s; thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Wed 12-23 12:31 UTC (~9 days). Trailing gap RESOLVED (data current to 12:31; earlier gaps were unflushed gzip of in-progress file, recorder not down). Weekday daytime files thin (0.6-1.5k trades) vs evening/night bursts (10-135k). Trade side still absent.
- Size: rec 11MB, results ~11MB; OK, no pruning. Results: 39 json parse, stop='time' in all; per_market is nested under arms (no top-level key), not a defect.
- Speed: optimizer.py replay of 40 files on a copy: 26 s (linear). Output: KEEP (best min_spread 0.02: val +203.7 CI [-10.2,+495.8], 234 units; criteria NOT met this pass, PROMOTE flipped to KEEP).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-24 entry #19 (00:55 UTC)
- Integrity: 42 rec files (11MB); 41 readable end to end, none <=200B. New: 1798029130 (book 6581/trade 1282, 12-23 12:32-18:06, 189 traded mkts, max gap 56s; thin) and 1798049263 (9079/10728, to 23:42, 181 mkts, gap 33s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Wed 12-23 23:42 UTC (~9.4 days); data current (trailing ~1h = unflushed gzip). Weekday daytime files thin (0.6-1.3k trades) vs evening/night bursts (10-135k). Trade side still absent.
- Size: rec 11MB, results 13MB; OK, no pruning. Results: all json parse, stop='time' in all.
- Speed: optimizer.py replay of 42 files on a copy: 25.7 s (linear). Output: KEEP (min_spread 0.02: val +177.3 CI [-30.5,+473.9], 235 units; criteria not met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-24 entry #20 (12:55 UTC)
- Integrity: 44 rec files (11MB); 43 readable end to end, none <=200B. New: 1798069407 (book 11776/trade 37857, 12-23 23:43-12-24 05:18, max gap 34s) and 1798089538 (5438/13540, to 10:53, gap 44s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Thu 12-24 10:53 UTC (~10 days); data current (trailing ~2h = unflushed gzip). Trade side still absent.
- Size: rec 11MB, results 14MB; OK, no pruning. Results: 43 json parse, stop='time' in all.
- Speed: optimizer.py replay of 44 files on a copy: 23.6 s (linear). Output: KEEP (min_spread 0.02: val +104.3 CI [-83.7,+412.8], 225 units; criteria not met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-25 entry #21 (00:55 UTC)
- Integrity: 46 rec files (12MB); 45 readable end to end, none <=200B. New: 1798109673 (book 6341/trade 2949, 12-24 10:54-16:29, 182 mkts, max gap 47s; thin) and 1798129811 (3593/7184, to 22:05, 205 mkts, gap 33s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Thu 12-24 22:05 UTC (~10.4 days); data current (trailing ~3h = unflushed gzip). Weekday daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 12MB, results 14MB; OK, no pruning. Results: 45 json parse, stop='time' in all.
- Speed: optimizer.py replay of 46 files on a copy: 30.2 s (linear). Output: KEEP (min_spread 0.02: val +103.5 CI [-82.1,+420.7], 237 units; criteria not met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-25 entry #22 (12:55 UTC)
- Integrity: 48 rec files (12MB); 47 readable end to end, none <=200B. New: 1798149946 (book 10095/trade 41276, 12-24 22:05-12-25 03:41, max gap 31s) and 1798170086 (14562/31700, to 09:16, gap 37s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Fri 12-25 09:16 UTC (~10.8 days); data current (trailing ~3.6h = unflushed gzip). Weekday daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 12MB, results 15MB; OK, no pruning. Results: 47 json parse, stop='time' in all.
- Speed: optimizer.py replay of 48 files on a copy: 31.9 s (linear). Output: KEEP (min_spread 0.02: val +188.7 CI [-37.5,+507.7], 254 units; criteria not met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-26 entry #23 (00:55 UTC)
- Integrity: 50 rec files (13MB); 49 readable end to end, none <=200B. New: 1798190222 (book 7142/trade 1148, 120 mkts, max gap 45s; thin) and 1798210504 (25123/29285, to 12-26 ~00:50 pre-flush, 202 mkts, gap 71s). 1797504921 still TRUNCATED (kept). No trades-without-book. Only stall >5 min: 1797505676 (one gap 2377s, ~40 min, 12-15; historic, first logged here).
- Coverage: Mon 12-14 13:23 -> Sat 12-26 ~00:50 UTC (~11.5 days); data current. Weekday daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 13MB, results 16MB; OK, no pruning. Results: 49 json parse, per_market inside arms, stop='time' in all.
- Speed: optimizer.py replay of 50 files on a copy: 53 s (was ~32 s; machine variance, still linear/far <20 min). Output: KEEP (min_spread 0.02: val +224.2 CI [-6.3,+524.1], 218 units; criteria not met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-26 entry #24 (12:55 UTC)
- Integrity: 52 rec files (15MB); 51 readable end to end, none <=200B. New: 1798230639 (book 35709/trade 104231, 12-25 20:30-12-26 02:05, 328 mkts, max gap 31s) and 1798250784 (40102/77105, to 07:41, gap 55s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Sat 12-26 ~07:41 UTC (~11.8 days); data current (trailing ~5h = unflushed gzip). Daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 15MB, results 17MB, repo 2.7MB; OK, no pruning. Results: 51 json parse, stop='time' in all.
- Speed: optimizer.py replay of 52 files on a copy: 47.8 s (linear, far <20 min). Output: PROMOTE {'min_spread': 0.02}, train +126.2, val +286.1 CI [+41.3,+608.2], 240 units (criteria met; first time) - Manager/Analyst to review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-27 entry #25 (00:55 UTC)
- Integrity: 55 rec files (16MB); 54 readable end to end, none <=200B. New: 1798270920 (book 3334/trade 5276, 12-26 07:42-13:16, 312 mkts, max gap 122s; thin), 1798291070 (3035/3577, to 18:52, gap 62s; thin), 1798311205 (34670/51372, to 12-27 00:28, 321 mkts, gap 21s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Sun 12-27 ~00:28 UTC (~12.5 days); data current. Daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 16MB, results 18MB, repo 2.9MB; OK, no pruning. Results: 54 json parse, per_market present, stop='time' in all.
- Speed: optimizer.py replay of 55 files on a copy: 50.3 s (linear, far <20 min). Output: PROMOTE {'min_spread': 0.02}, train +124.6, val +265.1 CI [+22.5,+559.8], 242 units (criteria met; 2nd consecutive) - Manager/Analyst to review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-27 entry #26 (12:55 UTC)
- Integrity: 57 rec files (16MB); 56 readable end to end, none <=200B. New: 1798331337 (book 39933/trade 17447, 12-27 00:29-~06:04, 731 mkts, max gap 40s) and 1798351485 (66855/1622, to ~11:39, 154 mkts, gap 21s; trade-thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Sun 12-27 ~11:39 UTC (~13 days); data current. Daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 16MB, results 19MB, repo 3.1MB; OK, no pruning. Results: 56 json parse, stop='time' in all.
- Speed: optimizer.py replay of 57 files on a copy: 106 s (was ~50 s; machine variance, far <20 min). Output: PROMOTE {'min_spread': 0.02}, train +122.9, val +268.2 CI [+22.7,+588.4], 259 units (criteria met; 3rd consecutive) - Manager/Analyst to review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-28 entry #27 (00:55 UTC)
- Integrity: 59 rec files (18MB); 58 readable end to end, none <=200B. New: 1798371621 (book 26508/trade 6010, 12-27 11:40-17:15, 319 mkts, max gap 32s) and 1798391758 (37413/90832, to 22:51, 327 mkts, gap 31s; trade-heavy). 1797504921 still TRUNCATED (kept). No trades-without-book; only historic stall 1797505676 (2377s, 12-15).
- Coverage: Mon 12-14 13:23 -> Sun 12-27 ~22:51 UTC (~13.4 days); data current (trailing ~2h = unflushed gzip). Daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 18MB, results ~20MB, repo 22MB worktree; OK, no pruning. Results: 58 json parse, stop='time' in all.
- Speed: optimizer.py replay of 59 files on a copy: 52.8 s (linear, far <20 min). Output: PROMOTE {'min_spread': 0.02}, train +268.8, val +137.1 CI [+11.8,+278.3], 269 units (criteria met; 4th consecutive) - Manager/Analyst to review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-28 entry #28 (12:55 UTC)
- Integrity: 61 rec files (19MB); 60 readable end to end, none <=200B. New: 1798411889 (book 38664/trade 86158, 12-27 22:52-12-28 04:26, 330 mkts, max gap 31s) and 1798432027 (15127/10919, to ~10:02, 315 mkts, gap 147s; thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Mon 12-28 ~10:02 UTC (~13.9 days); data current (trailing ~3h = unflushed gzip). Daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 19MB, results 20MB, repo 3.3MB; OK, no pruning. Results: 60 json parse, stop='time' in all; per_market lives inside arms entries (top-level key absent by design).
- Speed: optimizer.py replay of 61 files on a copy: 68 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +268.3, val +109.5 CI [-20.5,+269.0], 308 units (criteria NOT met; streak of 4 PROMOTEs broken) - Manager/Analyst to review.
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-29 entry #29 (00:55 UTC)
- Integrity: 63 rec files (19MB); 62 readable end to end, none <=200B. New: 1798452169 (book 7178/trade 1003, 12-28 ~10:02-~15:37, max gap 154s) and 1798472306 (4516/2091, to ~21:13, gap 61s; thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Mon 12-28 ~21:13 UTC (~14.3 days); data current. Daytime files thin vs evening/night bursts. Trade side still absent.
- Size: rec 19MB, results 20MB; OK, no pruning. Results: 62 json parse, stop='time' in all.
- Speed: optimizer.py replay of 63 files on a copy: 58 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +269.0, val +109.6 CI [-21.0,+266.0], 322 units (criteria NOT met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-29 entry #30 (12:55 UTC)
- Integrity: 65 rec files (20MB); 64 readable end to end, none <=200B. New: 1798492442 (book 4228/trade 3103, 12-28 21:14-12-29 02:49, 322 mkts, max gap 83s; thin) and 1798512574 (15847/37826, to ~08:24, 327 mkts, gap 73s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Tue 12-29 ~08:24 UTC (~14.8 days); data current (trailing ~4h = unflushed gzip). Daytime/overnight files thin vs evening bursts. Trade side still absent.
- Size: rec 20MB, results 21MB, repo 3.4MB; OK, no pruning. Results: 64 json parse, stop='time' in all.
- Speed: optimizer.py replay of 65 files on a copy: 56 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +263.3, val +122.4 CI [-10.1,+274.9], 325 units (criteria NOT met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-30 entry #31 (00:55 UTC)
- Integrity: 67 rec files (20MB); 66 readable end to end, none <=200B. New: 1798532713 (book 1480/trade 891, 12-29 ~08:25-~14:01, 305 mkts, gap 169s; thin) and 1798552867 (3181/2226, to ~19:36, 310 mkts, gap 76s; thin). 1797504921 still TRUNCATED (kept). No trades-without-book. Note: old file 1797525799-era (1797505676) has a 2377s trade/book gap (~40 min stall, historic, not new).
- Coverage: Mon 12-14 13:23 -> Tue 12-29 ~19:36 UTC (~15.3 days); newest files thin (daytime). Trade side still absent.
- Size: rec 20MB, results 21MB, repo 3.4MB; OK, no pruning. Results: 66 json parse, stop='time' in all.
- Speed: optimizer.py replay of 67 files on a copy: 56 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +263.6, val +121.9 CI [-13.7,+278.7], 342 units (criteria NOT met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-30 entry #32 (12:55 UTC)
- Integrity: 70 rec files (21MB); 69 readable end to end, none <=200B. New: 1798573018 (book 7726/trade 34629, 12-29 19:36-12-30 01:12, 320 mkts, max gap 31s), 1798593155 (26707/54349, to ~06:47, 321 mkts, gap 27s), 1798613301 (3654/1148, to ~12:23, 311 mkts, gap 72s; thin). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Wed 12-30 ~12:23 UTC (~16 days); data current. Daytime files thin vs night bursts. Trade side still absent.
- Size: rec 21MB, results 22MB, repo 3.4MB; OK, no pruning. Results: 69 json parse, stop='time' in all.
- Speed: optimizer.py replay of 70 files on a copy: 60 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +263.9, val +111.8 CI [-21.3,+272.4], 350 units (criteria NOT met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-31 entry #33 (00:55 UTC)
- Integrity: 72 rec files (21MB); 71 readable end to end, none <=200B. New: 1798633451 (book 3938/trade 3757, 57s gap; thin), 1798653588 (7223/32058, to ~00:54, 324 mkts, gap 35s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Thu 12-31 ~00:54 UTC (~16.5 days); data current. Daytime files thin vs night bursts. Trade side still absent.
- Size: rec 21MB, results 23MB, repo ~3.4MB; OK, no pruning. Results: 71 json parse, stop='time' in all.
- Speed: optimizer.py replay of 72 files on a copy: 50 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +261.0, val +103.9 CI [-29.9,+259.7], 364 units (criteria NOT met).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2026-12-31 entry #34 (12:55 UTC)
- Integrity: 74 rec files (22MB); 73 readable end to end, none <=200B. New: 1798673721 (book 5913/trade 48188, gap 71s), 1798693853 (7429/12760, gap 157s). 1797504921 still TRUNCATED (kept). No trades-without-book; only stall >5 min is historic 1797505676 (2377s). 
- Coverage: Mon 12-14 13:23 -> Thu 12-31 ~12:xx UTC (~17 days); data current. Daytime files thin vs night bursts. Trade side still absent.
- Size: rec 22MB, results 24MB, repo ~28MB checkout; OK, no pruning. Results: all 73 json parse, stop='time' in all (per_market lives inside arms, not top level).
- Speed: optimizer.py replay on a copy: 60 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +265.3, val +167.8 CI [-9.4,+379.1], 378 units (criteria NOT met, CI includes 0).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2027-01-01 entry #35 (00:55 UTC)
- Integrity: 76 rec files (22MB); 75 readable end to end, none <=200B. New: 1798714005 (book 3841/trade 1402, gap 189s; thin), 1798734145 (8635/24626, to ~12-31 22:17 UTC, gap 44s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Thu 12-31 ~22:17 UTC (~17.4 days); data current. Daytime files thin vs night bursts. Trade side still absent.
- Size: rec 22MB, results 24MB, repo ~28MB checkout; OK, no pruning. Results: 75 json parse, stop='time' in all.
- Speed: optimizer.py replay on a copy: 61 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +264.6, val +154.3 CI [-20.0,+353.7], 383 units (criteria NOT met, CI includes 0).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2027-01-01 entry #36 (12:55 UTC)
- Integrity: 78 rec files (23MB); 77 readable end to end, none <=200B. New: 1798754275 (book 18913/trade 41600, 312 mkts, to ~03:33 UTC, gap 35s), 1798774407 (16761/51644, 300 mkts, to ~09:08 UTC, gap 52s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min.
- Coverage: Mon 12-14 13:23 -> Fri 01-01 ~09:08 UTC (~18 days); data current. Daytime files thin vs night bursts. Trade side still absent.
- Size: rec 23MB, results ~24MB, repo ~29MB checkout; OK, no pruning. Results: 77 json parse, stop='time' in all.
- Speed: optimizer.py replay on a copy: 56 s (far <20 min). Output: PROMOTE {'min_spread': 0.02}, train +264.7, val +732.6 CI [+29.8,+1870.7], 401 units (criteria MET this pass; first time CI>0 - Analyst/Manager to review, not applied by me).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2027-01-02 entry #37 (00:55 UTC)
- Integrity: 80 rec files (24MB); 79 readable end to end, none <=200B. New: 1798794535 (b 1824/t 2637, gap 70s; thin), 1798814677 (b 7788/t 58644, gap 35s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min in new files.
- Coverage: Mon 12-14 13:23 -> Fri 01-01 ~ evening UTC (~18.5 days); data current. Daytime files thin vs night bursts. Trade side still absent.
- Size: rec 24MB, results 25MB, repo ~3.7MB (worktree); OK, no pruning. Results: 79 json parse, stop='time' in all.
- Speed: optimizer.py replay on a copy: 88 s (far <20 min). Output: KEEP {'min_spread': 0.02}, train +350.0, val +655.1 CI [-18.3,+1789.7], 394 units (criteria NOT met; CI includes 0, reverses #36 PROMOTE).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.

## 2027-01-02 entry #38 (12:55 UTC)
- Integrity: 81 rec files (24MB); 80 readable end to end, none <=200B. New: 1798834835 (b 15314/t 44411, gap 30s), 1798854972 (b 14526/t 26104, gap 31s). 1797504921 still TRUNCATED (kept). No trades-without-book, no stalls >5 min in new files.
- Coverage: Mon 12-14 13:23 -> Sat 01-02 ~ 10:xx UTC (~19 days); data current. Trade side still absent.
- Size: rec 24MB, results 26MB; OK, no pruning. Results: 81 json parse, stop='time' in all.
- Speed: optimizer.py replay on a copy: 67 s (far <20 min). Output: PROMOTE {'min_spread': 0.02}, train +346.6, val +699.8 CI [+21.6,+1797.6], 411 units (criteria MET; second time, flip-flops with #37 KEEP - Analyst/Manager to review, not applied by me).
### Requests (for ANALYST) - unchanged: items 1-6 (see #11); keep watchdog; add periodic gzip flush so in-progress files are readable.
