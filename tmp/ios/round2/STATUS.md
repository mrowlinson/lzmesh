# IOS-R2 STATUS (live)

- T1 rebuild: DONE 11:41 on settled tree (exit 0, zero warnings). enc f3b2fbd1/5158/186981 (u30 in-tree, M34 pending) + dec f1997067/1751/62622. Sizes == 11:36 racer build (confirms post-cp bytes, now proven stable).
- Staging: DONE (gen11.py verbatim sha f4661ae0; run12.sh/run12h.sh differ from run11 pair only lines 6-8; sim_cli 8a52d57e signed; host_cli a0c2e6a3 zero-warning).
- T2 host dry-run: DONE 558/558 PASS exit 0 — ZERO drift (u29/u30/u6w fire nowhere in suite).
- T2 sim run: DONE 558/558 PASS exit 0 — ZERO drift. M34 closed ACCEPT mid-run; final tree == M34 pins (enc f3b2fbd1/md5 cb00fcb8, dec f1997067, DECISIONS bcc6241e/md5 60a149c2).
- T3 floor: DONE PASS (7.0 / 14.0-ld / 7.0, nm-u set-identical, forbidden empty, 5/5 API, 135 globals +6 u29/u30).
- T4 size/warnings: DONE PASS (zero warnings both logs; __text +12,300 code; device __TEXT page-cross +16,384 explains CLI +16,824).
- T5 IOS-R2.md: DONE. Verdict GO all floors, 0 regressions.
- T2 smoke battery (558): QUEUED
- T3 floor check: QUEUED
- T4 size/warnings: QUEUED
- T5 IOS-R2.md: QUEUED

## DUT pins (pre-build, black-box hashes)
- enc: sha256 d45ac4d5… / md5 1e676de0… / 4649 lines / 170371 B / mtime 11:05:37 = M32 u29 state
- dec: sha256 f1997067… / md5 87c95030… / 1751 lines / 62622 B / mtime 11:25:24 = M33 u6w merged
- cli: sha256 c1d663cb… (== M21–M30)
- header: sha256 c5f46459… (== M21–M30)
- DECISIONS: sha256 87be4be8… / md5 9e6d549d… / ends M33 CLOSED (ACCEPTED)
- DUT merge-state: M33-close (enc M32 u29 SHAPE-R-TRAIL + dec M33 u6w B1-narrow). NOT in tree: u30 SHAPE-R-TC1 (Final, held), c19 B2-accept (held).
- Toolchain: Xcode 27.0 / SDK 27.0 (same as R11). Sims booted: 7AF381E4 (prior UDID) + BE1547E8.

## Baseline (R11 = M30, 558/558)
- device lib 68,168 / cli 91,816; sim-arm64 lib 71,096 / cli 109,112; sim-x86_64 lib 76,752 / cli 75,368
- Floors: device 7.0 / sim-x86_64 7.0 / sim-arm64 14.0-ld. nm-u 19/19/18. 129 globals.

## Path note
- Brief READ-ALLOW `tmp/ios/` did not exist; baseline read from `tmp/iostarget/` (IOS-BUILD.md + IOS-RESMOKE11.md, same artifact class, reports only, zero source contact). Flagged in final report.
