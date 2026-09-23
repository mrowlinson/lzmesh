# IOS-R3 STATUS (live)

- T1 rebuild: DONE 12:32 (exit 0, zero warnings all slices + host; DUT shas+mtimes frozen post-build; dec 0 u6x lines).
- Build sizes: device lib 88,664 / cli 125,184; sim-arm64 lib 93,616 / cli 126,216; sim-x86_64 lib 97,832 / cli 96,456.
- Staged: sim_cli 125,632 B sha 0f9a6ed9 (re-signed); host_cli 109,720 B sha 060b8470.
- Staging: DONE (gen11.py verbatim sha f4661ae0 == R2; run13.sh/run13h.sh differ from run12 pair ONLY lines 6-8).
- T2 host dry-run: DONE 558/558 PASS exit 0 — ZERO drift (u32/c19 fire nowhere in suite).
- T2 sim run: DONE 558/558 PASS exit 0 — ZERO drift; host-vs-sim PASS lines byte-identical.
- T3 floor: DONE PASS (sim-arm64 558/558 executed FOR REAL on 7AF381E4).
- T4 size/warnings: DONE PASS (0 warnings; growth = code + page-cross only).
- T5 IOS-R3.md: DONE. Verdict GO all floors, 0 regressions. run.log 22,698 B == R2 byte size.
- T3 floor check: STATIC DONE (verify exit 0; 7.0 / 14.0-ld / 7.0; nm-u sets IDENTICAL to R2, 19/19/18; forbidden empty; libSystem-only; 138 globals +3 u32). Awaiting sim-execution leg.
- T4 size/warnings: PARTIAL (0 warnings both logs; __text +7.4K/+6.8K code; CLI deltas = page-cross events +16,384/+16,384/+8,192).
- T5 IOS-R3.md: QUEUED

## DUT pins (pre-build, black-box metadata only, 12:31:50)
- enc: sha256 c605ad41… / md5 4a99a054 / 5735 lines / 206343 B / mtime 12:10:36 = M35 u32 pin verbatim (5735/206343)
- dec: sha256 e181dbf0… / md5 9d14f2c0 / 1767 lines / 63544 B / mtime 12:10:52 = M35 c19 pin (1767)
- cli: sha256 c1d663cb… (== M21–M34)
- header: sha256 c5f46459… (== M21–M34)
- DECISIONS: sha256 941e2c30… / md5 d6487f65 / ends M35 entry 12:17:07
- ref lines (grep -c): enc u32 = 37 lines, u30 = 20 lines, u31 = 0; dec c19-lower = 3 lines
- DUT merge-state: M35 CLOSED — enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept. NOT in tree: u31 (0 refs, planning-only), u6x (dec mtime 12:10:52).
- Toolchain: Xcode 27.0 / SDK 27.0 (same as R2/R11). Sims booted: 7AF381E4 + BE1547E8 (prior UDIDs, iOS 26.5).

## Baseline (R2 = M34, 558/558 GO all floors)
- device lib 81,216 / cli 108,640; sim-arm64 lib 85,328 / cli 109,544; sim-x86_64 lib 90,408 / cli 88,096
- Floors: device 7.0 / sim-x86_64 7.0 / sim-arm64 14.0-ld. nm-u 19/19/18. 135 globals.
