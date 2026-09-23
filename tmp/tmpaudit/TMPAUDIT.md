# TMPAUDIT — tmp/ inventory + track-end deletion plan

Snapshot during 2026-09-17 run. Track ACTIVE (dirs drifted +2, sizes grew mid-audit). Re-verify at delete time.
Scope: `/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/` only. Audit only — coordinator deletes at track end. No deletes done here.

## Verdict: TMP-AUDIT COMPLETE (table + plan below)

- 318 top entries (317 dirs + `.DS_Store`), 0 symlinks at any depth, no `tmp/re/`.
- Evidence (KEEP): ~4.4 GB — MDs, logs, harnesses sources, probe vectors/fixtures.
- DELETE whole dirs: 6 non-empty (~12.0 GB) + 12 empty + `.DS_Store`.
- STRIP-BIN in place: 206 dirs (~390 MB binaries + 232 MB ramdisk image + 1.8 MB pyc).
- KEEP pure: 93 dirs.
- Post-cleanup estimate: ~17 GB -> ~4.4 GB retained. Freed ~12.6 GB.

## Totals

- `du -sh tmp/`: 17G. Files 62707 -> 62718 across scans (drift). Dirs 2931. Top entries 315 -> 317 (drift: +wallaudit +1, see unresolved).
- Symlinks: 0 (`find tmp -type l`, all depths). `tmp/re`: absent (no R3.51 `re/` deletion needed in cleanroom tmp).
- tmpaudit/ excluded from all counts.

### Bytes by class (one-pass census, magic-verified Mach-O)

| class | files | bytes | share |
|---|---:|---:|---|
| ev_src (md/txt/log/csv/json/c/h/py/sh/…) | 8251 | 146828243 (~140 MB) | evidence KEEP |
| ev_data (bin/dat/out/enc/dec/lzmesh/…) | 38644 | 3760113960 (~3.50 GB) | probe vectors KEEP |
| other-evidence (.lz 261MB, .in/.e05/.e09, corpus fixtures, logs) | 14045 | ~747 MB | evidence KEEP |
| pyc/__pycache__ (regenerable junk) | 153 | ~1.8 MB | DELETE (global sweep) |
| binary (Mach-O 690, dylib/dmg/ipsw/.o/.a, dSYM 261 dirs) | 1219 | 13225769623 (~12.32 GB) | DELETE/strip |
| decomp-zone (pseudo-C, Ghidra DBs, co-located dir files) | 406 | 68837430 (~66 MB) | DELETE (whole dirs) |
| archive | 0 | 0 | — |

- Mach-O total 690 = 429 outside dSYM (41 Apple/own `.dylib` copies + ~384 harness binaries + .o) + 261 dSYM DWARF files. dSYM: 261 dirs, 783 files, ~3 MB.
- Apple redist copies: 1 IPSW (11.46 GB, arm64e), 3 DMG (232 MB each: arm64e x2 incl ramdisk-raw, gapfollowup x1), 1 ramdisk `.rdsk.bin` 232 MB (gapfollowup, `.bin` ext — explicit carve-out), 41 dylibs (~157 MB: 8 host-extract 6396K, 15 sim270 6228K, 2 a64e 1009K, 13 sim265 938K, 1 device 892K, 2 own smoke 32K).
- Files >10 MB: 96. Top: IPSW 11744 MB; 232 MB x4 (3 dmg + 1 rdsk.bin); symwidth/in_c_d2p26.bin 68 MB; freshfrac4B 64/64/32/32 MB + 16 MB x6; rest 16 MB probe vectors (hashmiss, idxhist2, grammar, gapf3, copyedge, suffixlane, xbld3/4).

### Verdict rollup

| verdict | entries | bytes affected |
|---|---:|---|
| DELETE whole (6 dirs + 12 empty + .DS_Store) | 19 | 12583848 KB (~12.0 GB) |
| STRIP-BIN in place (binaries/dSYMs only, evidence stays) | 206 | 399806 KB (~390 MB) + rdsk.bin 232 MB |
| KEEP pure evidence (+global pyc sweep) | 93 | — |

## Deletion plan (coordinator executes, IN ORDER)

Preconditions: track ended; findings transcribed (dylib sha256 + provenance per R3.10, table hex per R3.20); re-run symlink check; this audit dir tmpaudit/ handled last (keep or delete per coordinator).

Step 1 — whole-dir DELETE (big redist + decomp-zone). Guard every entry with `test -L` first (KICKOFF sibling-symlink warning; 0 found, re-check at exec):

```
T=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp
for d in arm64e decompcov decompcov2 decompcov3 ghidradec ghidraprep; do
  test -L "$T/$d" && { echo "SYMLINK REFUSING $d"; continue; }
  rm -rf -- "$T/$d"
done
```

Step 2 — empty placeholders (rmdir, refuses if non-empty):

```
for d in ceilingsrc7 ceilingsrc9 changedgeA compraw12 consistency consistencyB1 freshfrac4 gapf4l9 lazypen specinv suffixlane2 term; do
  test -L "$T/$d" && { echo "SYMLINK REFUSING $d"; continue; }
  rmdir -- "$T/$d"
done
rm -f -- "$T/.DS_Store"
```

Step 3 — strip Apple redist copies in kept dirs (exact paths inventoried; 41 dylibs + 1 dmg + 1 rdsk.bin):

```
find "$T" -type f \( -name '*.dylib' -o -name '*.dmg' -o -name '*.rdsk.bin' \) -print -delete
```

Step 4 — strip built binaries + debug symbols (all rebuildable from kept sources per R3.34):

```
find "$T" -type d -name '*.dSYM' -print -exec rm -rf {} +
find "$T" -type f \( -name '*.o' -o -name '*.a' \) -delete
rm -rf -- "$T/stage6build/build"
python3 -c "magic-scan delete of non-dSYM Mach-O (see note)"
```

Mach-O note: 429 non-dSYM Mach-O files (~384 harness binaries like `probe`, `harness`, `*_enc`, `mesh_*`, plus dylibs already covered in step 3 and .o in step 4). Delete by magic bytes (cf fa ed fe / ce fa ed fe / fe ed fa c* / ca fe ba b*), NOT by name — names collide with sources. Re-run the audit magic scan at exec time and delete exactly its hits outside `*.dSYM` (dSYM dirs already gone).

Step 5 — regenerable junk:

```
find "$T" -type d -name '__pycache__' -exec rm -rf {} +
find "$T" -type f -name '*.pyc' -delete
```

Post-checks: `find tmp -type l | wc -l` (=0); remaining Mach-O count =0; remaining `*.dylib|*.dmg|*.dSYM` =0; evidence MD count unchanged; `du -sh` ~4.4 GB.

Safety: no `rm -rf` without `test -L` guard; never touch evidence exts (md/txt/log/csv/json/c/h/py/sh + probe data bin/lz/in/e0*/out/dec/…); record IPSW/dylib sha256 BEFORE step 1 (arm64e/ 12.2 GB gone = re-download); decomp-zone delete only after clauses transcribed (R3.51); wallaudit/ + any agent-active dir — confirm idle first.

## Special notes

- No `tmp/re/` exists in cleanroom tmp. R3.45/R3.51 `re/` cleanup: nothing to do here.
- Scattered disasm TEXT logs kept as tmp evidence (never commit): huffsrc/decomp_*.txt, ceil9srcB/pal-enc-disasm.txt, ceilingsrc7A/full-dis.txt, t1src/full-text.dis, otool/objdump/lldb dumps (ceilingsrc7B/8, huffcall, simdcensus, tblhunt, tabverify). Task rule keeps logs; flagged so no commit.
- gapfollowup keeps evidence; its 232 MB `.rdsk.bin` + 232 MB `.dmg` + 2 dylibs deleted in steps 3-4.
- Own-built binaries also stripped (rebuildable): stage6build/build/* (lzmesh_oracle/cli/replay), capstone/libprobe.dylib, ghidraprep/libhello-smoke.dylib (whole dir deleted anyway), ~384 harness binaries, 261 dSYMs.
- Drift observed: u11closer 1428 -> 1592 KB between scans; +2 top entries (wallaudit + 1). Snapshot values are floor, not ceiling.

## Unresolved

- U1: wallaudit/ purpose/owner — sibling auditor scratch, appeared mid-audit. Table row verdict provisional. Coordinator: confirm idle, then KEEP-audit or fold into plan.
- U2: DONE — second new entry = writer-E6fba (spec-writer scratch, KEEP). No action.
- U3: sizes drifting (active track). Re-snapshot `du` + magic scan immediately before executing steps 1-5.
- U4: huffsrc/decomp_*.txt + scattered disasm logs kept as evidence per KEEP-logs rule. Confirm coordinator agrees (alternative: treat as decomp-output, delete with zone).
- U5: 4.4 GB evidence retained in full (incl 16-68 MB probe vectors). No regenerability carve-out requested. Flag if disk pressure demands tiering.
- U6: tmpaudit/ (this audit) at track end — keep as record or delete. Coordinator call.

## Full per-dir table (318 rows, sorted by KB desc)

| dir | KB | files | ev | bin | dec | macho | dsym | pyc | src md/c/py/sh | purpose | verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| arm64e | 12502220 | 6 | 2 | 4 | 0 | 1 | 0 | 0 | 0/0/0/0 | Apple IPSW + ramdisk + arm64e dylib cache (redist) | DELETE |
| gapfollowup | 477620 | 15 | 12 | 3 | 0 | 2 | 0 | 0 | 2/0/1/0 | gap-followup evidence + IPSW ramdisk copy | STRIP-BIN |
| xbld3 | 453560 | 1124 | 1112 | 12 | 0 | 6 | 9 | 0 | 7/1/3/1 | cross-build work + bulk vectors | STRIP-BIN |
| xbld4 | 442752 | 1629 | 1601 | 28 | 0 | 14 | 21 | 0 | 2/4/6/2 | cross-build work + bulk vectors | STRIP-BIN |
| hashmiss | 374744 | 314 | 310 | 1 | 0 | 1 | 0 | 3 | 1/1/4/0 | hash-table probes | STRIP-BIN |
| freshfrac4B | 372380 | 82 | 74 | 4 | 0 | 2 | 3 | 4 | 5/1/5/0 | fresh-fraction probes | STRIP-BIN |
| encperf | 231452 | 1353 | 1352 | 1 | 0 | 1 | 0 | 0 | 1/1/8/0 | encode probes | STRIP-BIN |
| gapf3 | 183776 | 602 | 597 | 4 | 0 | 2 | 3 | 1 | 47/1/40/0 | gap-fill evidence | STRIP-BIN |
| gap10 | 165920 | 3432 | 3427 | 4 | 0 | 2 | 3 | 1 | 5/1/1/1 | gap-fill evidence | STRIP-BIN |
| gapf4 | 155004 | 263 | 256 | 4 | 0 | 2 | 3 | 3 | 6/1/5/0 | gap-fill evidence | STRIP-BIN |
| s34exact | 108324 | 2594 | 2586 | 8 | 0 | 4 | 6 | 0 | 1/2/7/0 | S3.4 bit-reader probes | STRIP-BIN |
| suffixlane | 101616 | 166 | 158 | 4 | 0 | 2 | 3 | 4 | 1/1/10/0 | distance-suffix probes | STRIP-BIN |
| gaph34 | 101608 | 239 | 234 | 4 | 0 | 2 | 3 | 1 | 2/1/4/0 | gap-fill evidence | STRIP-BIN |
| grammar | 100276 | 113 | 101 | 12 | 0 | 6 | 9 | 0 | 1/3/27/0 | grammar probes | STRIP-BIN |
| idxhist2 | 94968 | 493 | 489 | 4 | 0 | 2 | 3 | 0 | 1/1/5/3 | lane-index histogram probes | STRIP-BIN |
| stage6battery | 94180 | 3516 | 3514 | 1 | 0 | 1 | 0 | 1 | 1/1/3/0 | tag-reject probes | STRIP-BIN |
| symwidth | 89412 | 60 | 54 | 4 | 0 | 2 | 3 | 2 | 2/1/4/0 | symbol-width probes | STRIP-BIN |
| budget | 77852 | 250 | 247 | 3 | 0 | 3 | 0 | 0 | 1/3/6/0 | block-budget probes | STRIP-BIN |
| ceilingsrc5 | 76548 | 768 | 763 | 4 | 0 | 2 | 3 | 1 | 1/1/4/0 | length-ceiling source probes | STRIP-BIN |
| s54d | 71596 | 356 | 348 | 8 | 0 | 4 | 6 | 0 | 1/2/6/0 | S5.4 block-budget probes | STRIP-BIN |
| streamcensus | 65652 | 2284 | 2276 | 8 | 0 | 4 | 6 | 0 | 1/2/3/0 | stream census/sweeps | STRIP-BIN |
| gap07b2 | 52968 | 298 | 295 | 1 | 0 | 1 | 0 | 2 | 3/1/5/0 | gap-fill evidence | STRIP-BIN |
| gap05bridge | 50312 | 287 | 272 | 12 | 0 | 6 | 9 | 3 | 6/3/12/0 | gap-fill evidence | STRIP-BIN |
| hashsize | 49364 | 897 | 894 | 1 | 0 | 1 | 0 | 2 | 1/1/9/0 | hash-table probes | STRIP-BIN |
| e01bounds | 44436 | 2220 | 2216 | 4 | 0 | 2 | 3 | 0 | 5/1/7/0 | selector-0xE01 probes | STRIP-BIN |
| encperf2 | 41856 | 692 | 686 | 4 | 0 | 4 | 0 | 2 | 9/4/9/0 | encode probes | STRIP-BIN |
| lazypen2 | 41116 | 2457 | 2449 | 1 | 0 | 1 | 0 | 7 | 1/1/7/0 | lazy-penalty probes | STRIP-BIN |
| idxhist3 | 39584 | 589 | 584 | 4 | 0 | 2 | 3 | 1 | 2/1/9/0 | lane-index histogram probes | STRIP-BIN |
| decompcov3 | 33996 | 58 | 0 | 1 | 57 | 1 | 0 | 0 | 1/0/6/0 | decompiler-coverage runs + pseudo-C exports + Ghidra proj | DELETE |
| xbuild2 | 31048 | 145 | 142 | 2 | 0 | 2 | 0 | 1 | 2/1/3/0 | cross-build + dylib copies | STRIP-BIN |
| e00budget | 30200 | 87 | 79 | 8 | 0 | 4 | 6 | 0 | 1/2/2/0 | block-budget probes | STRIP-BIN |
| copyedge | 27356 | 168 | 167 | 1 | 0 | 1 | 0 | 0 | 1/1/8/1 | copy-loop probes | STRIP-BIN |
| lanes | 26008 | 287 | 282 | 4 | 0 | 2 | 3 | 1 | 1/1/11/0 | bit-lane probes | STRIP-BIN |
| hwaccel2 | 24440 | 101 | 95 | 6 | 0 | 6 | 0 | 0 | 1/3/6/0 | hw-accel checks | STRIP-BIN |
| q1finder3 | 23152 | 2708 | 2706 | 1 | 0 | 1 | 0 | 1 | 1/1/12/0 | Q1-finder sweeps | STRIP-BIN |
| boundsrc | 21164 | 52 | 46 | 6 | 0 | 4 | 3 | 0 | 5/3/5/0 | bounds probes | STRIP-BIN |
| fallback | 20232 | 105 | 93 | 12 | 0 | 6 | 9 | 0 | 1/3/6/0 | fallback-path probes | STRIP-BIN |
| l9diff | 20120 | 1678 | 1674 | 4 | 0 | 2 | 3 | 0 | 1/3/16/1 | L9 probes | STRIP-BIN |
| q1finder | 19772 | 2541 | 2533 | 1 | 0 | 1 | 0 | 7 | 1/1/11/0 | Q1-finder sweeps | STRIP-BIN |
| copystepsA | 19632 | 771 | 769 | 1 | 0 | 1 | 0 | 1 | 1/1/3/0 | copy-loop probes | STRIP-BIN |
| minlensrc | 19624 | 48 | 41 | 7 | 0 | 5 | 3 | 0 | 5/1/2/0 | min-length source probes | STRIP-BIN |
| repeatdist | 19492 | 188 | 182 | 4 | 0 | 2 | 3 | 2 | 2/1/13/0 | repeat-distance table probes | STRIP-BIN |
| e00store | 19312 | 127 | 126 | 1 | 0 | 1 | 0 | 0 | 1/1/4/0 | selector-0xE00 probes | STRIP-BIN |
| overshoot | 17460 | 194 | 190 | 4 | 0 | 2 | 3 | 0 | 3/1/2/2 | overshoot probes | STRIP-BIN |
| chainedgeB | 17096 | 89 | 83 | 4 | 0 | 2 | 3 | 2 | 1/1/7/0 | chain probes | STRIP-BIN |
| e00huff | 16988 | 188 | 186 | 1 | 0 | 1 | 0 | 1 | 5/1/5/0 | Huffman coder probes | STRIP-BIN |
| decompcov2 | 16972 | 111 | 0 | 7 | 104 | 5 | 3 | 0 | 1/27/8/1 | decompiler-coverage runs + pseudo-C exports + Ghidra proj | DELETE |
| chainlen | 16616 | 21 | 16 | 4 | 0 | 2 | 3 | 1 | 1/1/4/0 | chain probes | STRIP-BIN |
| boundsrcA | 16512 | 31 | 25 | 6 | 0 | 4 | 3 | 0 | 7/1/4/0 | bounds probes | STRIP-BIN |
| hwaccel | 16504 | 38 | 31 | 7 | 0 | 5 | 3 | 0 | 1/1/3/1 | hw-accel checks | STRIP-BIN |
| adjudicate1 | 15680 | 126 | 73 | 53 | 0 | 27 | 39 | 0 | 1/13/2/0 | adjudication evidence | STRIP-BIN |
| gap07b6 | 15464 | 947 | 946 | 1 | 0 | 1 | 0 | 0 | 3/1/2/0 | gap-fill evidence | STRIP-BIN |
| decompcov | 15200 | 108 | 0 | 5 | 103 | 3 | 3 | 0 | 1/1/9/0 | decompiler-coverage runs + pseudo-C exports + Ghidra proj | DELETE |
| ceilingsrc4 | 14824 | 164 | 156 | 8 | 0 | 4 | 6 | 0 | 1/2/5/2 | length-ceiling source probes | STRIP-BIN |
| encnull | 14684 | 492 | 484 | 8 | 0 | 4 | 6 | 0 | 1/2/2/0 | encode probes | STRIP-BIN |
| q1finder4 | 14572 | 269 | 268 | 1 | 0 | 1 | 0 | 0 | 1/1/1/0 | Q1-finder sweeps | STRIP-BIN |
| q1finder5 | 14164 | 566 | 563 | 2 | 0 | 2 | 0 | 1 | 2/1/13/0 | Q1-finder sweeps | STRIP-BIN |
| ghidradec | 14036 | 100 | 0 | 0 | 100 | 0 | 0 | 0 | 1/5/0/1 | Ghidra decompiler exports + scripts | DELETE |
| levels | 14004 | 257 | 246 | 11 | 0 | 11 | 0 | 0 | 1/11/0/0 | selector-level probes | STRIP-BIN |
| stage0 | 13664 | 12 | 9 | 3 | 0 | 3 | 0 | 0 | 1/0/0/0 | tag-reject probes | STRIP-BIN |
| distcost | 13344 | 869 | 860 | 4 | 0 | 2 | 3 | 5 | 1/1/6/0 | distance-coding probes | STRIP-BIN |
| compraw2 | 12560 | 1696 | 1693 | 2 | 0 | 2 | 0 | 1 | 1/2/13/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| tables | 12512 | 10 | 8 | 2 | 0 | 2 | 0 | 0 | 1/0/3/0 | table inventory + sim dylibs | STRIP-BIN |
| t2src | 12488 | 46 | 36 | 10 | 0 | 6 | 6 | 0 | 3/1/0/0 | T2 trigger/source probes | STRIP-BIN |
| repmtfB | 11932 | 199 | 195 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | rep-MTF probes | STRIP-BIN |
| container | 11596 | 113 | 97 | 16 | 0 | 8 | 12 | 0 | 1/4/17/0 | container-grammar probes | STRIP-BIN |
| ceilingsrc | 11504 | 21 | 16 | 5 | 0 | 3 | 3 | 0 | 1/1/3/0 | length-ceiling source probes | STRIP-BIN |
| l1src | 11296 | 43 | 38 | 5 | 0 | 3 | 3 | 0 | 1/1/0/0 | L1-source probes + dylib | STRIP-BIN |
| u11closer | 10584 | 595 | 590 | 4 | 0 | 4 | 0 | 1 | 4/1/2/0 | U11-closer evidence | STRIP-BIN |
| suffixlane2B | 10172 | 49 | 48 | 1 | 0 | 1 | 0 | 0 | 1/1/2/0 | distance-suffix probes | STRIP-BIN |
| entropy | 9836 | 12 | 11 | 1 | 0 | 1 | 0 | 0 | 1/0/3/0 | entropy-coder evidence | STRIP-BIN |
| boundtblE | 9040 | 54 | 53 | 1 | 0 | 1 | 0 | 0 | 1/1/1/0 | bounds probes | STRIP-BIN |
| replay | 8748 | 62 | 56 | 4 | 0 | 2 | 3 | 2 | 1/1/2/0 | replay probes | STRIP-BIN |
| rep3src | 8604 | 107 | 101 | 6 | 0 | 4 | 3 | 0 | 5/1/1/0 | rep-slot-3 probes | STRIP-BIN |
| tablespace | 8540 | 276 | 265 | 8 | 0 | 4 | 6 | 3 | 1/2/4/1 | table-space probes | STRIP-BIN |
| compraw5 | 8420 | 1018 | 1017 | 1 | 0 | 1 | 0 | 0 | 1/1/11/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| corpus | 8380 | 125 | 125 | 0 | 0 | 0 | 0 | 0 | 1/0/1/0 | corpora | KEEP |
| simdcensus | 7992 | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 1/0/1/0 | simulator-parity evidence | KEEP |
| scratchmap | 7776 | 239 | 231 | 8 | 0 | 4 | 6 | 0 | 2/2/3/0 | scratch-buffer probes | STRIP-BIN |
| xbuild | 7596 | 89 | 86 | 3 | 0 | 3 | 0 | 0 | 2/1/2/0 | cross-build + dylib copies | STRIP-BIN |
| c26part | 7328 | 382 | 378 | 4 | 0 | 2 | 3 | 0 | 6/1/3/0 | C26 probes | STRIP-BIN |
| idxhist | 6980 | 46 | 27 | 19 | 0 | 11 | 12 | 0 | 1/4/2/0 | lane-index histogram probes | STRIP-BIN |
| t2gate | 6420 | 96 | 88 | 8 | 0 | 4 | 6 | 0 | 6/2/2/0 | gate probes | STRIP-BIN |
| palparity | 6064 | 26 | 10 | 16 | 0 | 8 | 12 | 0 | 1/2/1/0 | Pal/Msh rename-parity evidence | STRIP-BIN |
| enc029 | 5804 | 228 | 220 | 8 | 0 | 4 | 6 | 0 | 1/2/4/0 | encode probes | STRIP-BIN |
| compraw3 | 5544 | 655 | 653 | 1 | 0 | 1 | 0 | 1 | 1/1/23/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| ceilingsrc7A | 5248 | 25 | 18 | 4 | 3 | 2 | 3 | 0 | 2/1/3/0 | length-ceiling source probes | STRIP-BIN |
| freshfrac4A | 5132 | 36 | 31 | 4 | 0 | 2 | 3 | 1 | 2/1/3/0 | fresh-fraction probes | STRIP-BIN |
| ceil9srcB | 4944 | 46 | 41 | 4 | 1 | 2 | 3 | 0 | 4/1/3/1 | length-ceiling L9-source probes | STRIP-BIN |
| padding | 4940 | 108 | 106 | 2 | 0 | 2 | 0 | 0 | 1/2/9/0 | padding/bit-writing probes | STRIP-BIN |
| compraw | 4760 | 661 | 657 | 4 | 0 | 2 | 3 | 0 | 1/1/5/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| amortcost | 4660 | 118 | 113 | 4 | 0 | 2 | 3 | 1 | 6/1/6/0 | amortized-cost probes | STRIP-BIN |
| encperf3 | 4612 | 414 | 411 | 1 | 0 | 1 | 0 | 2 | 3/1/4/0 | encode probes | STRIP-BIN |
| freshfrac3B2 | 4600 | 45 | 41 | 4 | 0 | 2 | 3 | 0 | 7/1/2/0 | fresh-fraction probes | STRIP-BIN |
| rep3dead | 4556 | 225 | 221 | 4 | 0 | 2 | 3 | 0 | 2/1/7/0 | rep-slot-3 probes | STRIP-BIN |
| q1finder2 | 4480 | 518 | 517 | 1 | 0 | 1 | 0 | 0 | 1/1/10/0 | Q1-finder sweeps | STRIP-BIN |
| ceilingsrc8 | 4404 | 122 | 113 | 8 | 0 | 4 | 6 | 1 | 1/2/9/0 | length-ceiling source probes | STRIP-BIN |
| gapf5 | 4324 | 1055 | 1051 | 1 | 0 | 1 | 0 | 3 | 3/1/3/0 | gap-fill evidence | STRIP-BIN |
| tblhunt | 4248 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | table hunt (objdump) | KEEP |
| lvldiv | 4108 | 955 | 947 | 5 | 0 | 3 | 3 | 3 | 3/2/8/0 | selector-level probes | STRIP-BIN |
| ceilingsrc7B | 3976 | 42 | 38 | 4 | 0 | 2 | 3 | 0 | 1/1/4/0 | length-ceiling source probes | STRIP-BIN |
| e01src | 3868 | 75 | 67 | 8 | 0 | 4 | 6 | 0 | 2/2/3/0 | selector-0xE01 probes | STRIP-BIN |
| t1src | 3856 | 89 | 84 | 4 | 1 | 2 | 3 | 0 | 7/1/11/0 | T1 trigger/source probes | STRIP-BIN |
| idxhist4 | 3824 | 343 | 339 | 4 | 0 | 2 | 3 | 0 | 6/1/11/4 | lane-index histogram probes | STRIP-BIN |
| gapf1 | 3684 | 787 | 774 | 8 | 0 | 4 | 6 | 5 | 5/2/11/0 | gap-fill evidence | STRIP-BIN |
| huffcall | 3632 | 31 | 31 | 0 | 0 | 0 | 0 | 0 | 1/0/1/0 | Huffman coder probes | KEEP |
| entropyverify | 3572 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 1/0/3/0 | entropy-coder evidence | KEEP |
| entropycurves | 3504 | 67 | 66 | 1 | 0 | 1 | 0 | 0 | 1/1/1/0 | entropy-coder evidence | STRIP-BIN |
| compraw7 | 3500 | 382 | 377 | 4 | 0 | 2 | 3 | 1 | 1/1/11/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| lvlparity | 3420 | 1520 | 1519 | 1 | 0 | 1 | 0 | 0 | 4/1/4/0 | selector-level probes | STRIP-BIN |
| apisweep | 3032 | 81 | 66 | 15 | 0 | 11 | 6 | 0 | 7/9/0/0 | API-surface sweeps | STRIP-BIN |
| ceilingsrc6 | 2908 | 79 | 70 | 8 | 0 | 4 | 6 | 1 | 2/2/5/0 | length-ceiling source probes | STRIP-BIN |
| compraw11 | 2812 | 343 | 341 | 1 | 0 | 1 | 0 | 1 | 1/1/4/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| ucloser | 2684 | 196 | 192 | 4 | 0 | 2 | 3 | 0 | 1/1/21/0 | U-closer evidence | STRIP-BIN |
| huffmax | 2576 | 78 | 75 | 1 | 0 | 1 | 0 | 2 | 1/1/8/0 | Huffman coder probes | STRIP-BIN |
| gap07b9 | 2456 | 171 | 168 | 1 | 0 | 1 | 0 | 2 | 3/1/5/0 | gap-fill evidence | STRIP-BIN |
| metaedge | 2324 | 94 | 93 | 1 | 0 | 1 | 0 | 0 | 1/1/10/0 | meta-table probes | STRIP-BIN |
| freshfrac2 | 2304 | 134 | 121 | 4 | 0 | 2 | 3 | 9 | 4/1/21/0 | fresh-fraction probes | STRIP-BIN |
| stage6battery2 | 2300 | 83 | 78 | 4 | 0 | 2 | 3 | 1 | 2/1/1/0 | tag-reject probes | STRIP-BIN |
| xbuild3 | 2064 | 126 | 117 | 9 | 0 | 5 | 6 | 0 | 3/1/1/0 | cross-build + dylib copies | STRIP-BIN |
| compraw8 | 1912 | 226 | 225 | 1 | 0 | 1 | 0 | 0 | 2/1/5/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| dropend | 1800 | 19 | 18 | 1 | 0 | 1 | 0 | 0 | 1/2/2/0 | drop-ending probes | STRIP-BIN |
| litrun4 | 1740 | 44 | 40 | 4 | 0 | 2 | 3 | 0 | 12/1/1/0 | literal-run probes | STRIP-BIN |
| tabverify | 1724 | 13 | 13 | 0 | 0 | 0 | 0 | 0 | 1/0/4/0 | table verification | KEEP |
| huffsrc | 1692 | 45 | 36 | 5 | 4 | 3 | 3 | 0 | 2/1/0/0 | Huffman coder probes | STRIP-BIN |
| compraw13 | 1664 | 192 | 191 | 1 | 0 | 1 | 0 | 0 | 1/1/2/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| gap12 | 1596 | 115 | 111 | 4 | 0 | 2 | 3 | 0 | 4/1/0/1 | gap-fill evidence | STRIP-BIN |
| dynamic | 1460 | 124 | 120 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | dynamic-analysis evidence | STRIP-BIN |
| simparity | 1444 | 117 | 93 | 24 | 0 | 12 | 18 | 0 | 1/3/0/0 | simulator-parity evidence | STRIP-BIN |
| ghidraprep | 1412 | 34 | 0 | 1 | 33 | 1 | 0 | 0 | 1/1/2/1 | Ghidra smoke/setup + hello proj | DELETE |
| gap06 | 1352 | 201 | 197 | 4 | 0 | 2 | 3 | 0 | 7/1/6/0 | gap-fill evidence | STRIP-BIN |
| gap05stale | 1336 | 108 | 107 | 0 | 0 | 0 | 0 | 1 | 2/0/15/0 | gap-fill evidence | KEEP |
| rep3use | 1304 | 228 | 223 | 1 | 0 | 1 | 0 | 4 | 1/1/11/0 | rep-slot-3 probes | STRIP-BIN |
| l1fastB | 1288 | 305 | 300 | 4 | 0 | 2 | 3 | 1 | 1/1/2/0 | L1 probes | STRIP-BIN |
| hostcache | 1268 | 44 | 44 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | host-cache recon | KEEP |
| litrun5 | 1184 | 30 | 29 | 1 | 0 | 1 | 0 | 0 | 7/1/2/1 | literal-run probes | STRIP-BIN |
| litrun3 | 1172 | 51 | 47 | 4 | 0 | 2 | 3 | 0 | 11/1/1/0 | literal-run probes | STRIP-BIN |
| adjudicate2 | 1128 | 201 | 196 | 4 | 0 | 2 | 3 | 1 | 1/1/10/0 | adjudication evidence | STRIP-BIN |
| lzfse | 1088 | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 11/0/0/0 | LZFSE x-ref notes | KEEP |
| huffsecond | 1072 | 48 | 42 | 4 | 0 | 2 | 3 | 2 | 1/1/10/0 | Huffman coder probes | STRIP-BIN |
| compraw9 | 1036 | 117 | 113 | 4 | 0 | 2 | 3 | 0 | 2/1/3/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| huffedge | 1004 | 102 | 97 | 4 | 0 | 2 | 3 | 1 | 1/1/17/0 | Huffman coder probes | STRIP-BIN |
| am3contested | 972 | 49 | 48 | 1 | 0 | 1 | 0 | 0 | 1/1/12/0 | AM3-contested probes | STRIP-BIN |
| compraw6 | 972 | 112 | 110 | 1 | 0 | 1 | 0 | 1 | 2/1/4/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| docverify | 964 | 123 | 123 | 0 | 0 | 0 | 0 | 0 | 1/0/0/4 | doc-verification notes | KEEP |
| l1fastA | 936 | 68 | 64 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | L1 probes | STRIP-BIN |
| ceilingsrc9A | 888 | 21 | 17 | 4 | 0 | 2 | 3 | 0 | 1/1/2/0 | length-ceiling source probes | STRIP-BIN |
| modesel | 888 | 121 | 104 | 17 | 0 | 8 | 12 | 0 | 1/4/3/0 | mode-selection probes | STRIP-BIN |
| levelparse | 876 | 73 | 61 | 4 | 0 | 2 | 3 | 8 | 1/1/21/0 | selector-level probes | STRIP-BIN |
| t2trig | 864 | 166 | 162 | 4 | 0 | 2 | 3 | 0 | 7/1/0/0 | T2 trigger/source probes | STRIP-BIN |
| idxhist6 | 816 | 178 | 174 | 4 | 0 | 2 | 3 | 0 | 5/1/5/0 | lane-index histogram probes | STRIP-BIN |
| recentx | 756 | 84 | 72 | 12 | 0 | 6 | 9 | 0 | 1/3/8/0 | recent-distance probes | STRIP-BIN |
| stage6build | 752 | 78 | 68 | 10 | 0 | 8 | 0 | 0 | 1/2/0/0 | stage-6 CMake build tree (own tools) + logs | STRIP-BIN |
| repslots2B | 748 | 125 | 122 | 1 | 0 | 1 | 0 | 2 | 1/1/5/0 | rep-slot probes | STRIP-BIN |
| equivdiff | 740 | 87 | 55 | 32 | 0 | 16 | 24 | 0 | 1/8/20/0 | equivalence diffs | STRIP-BIN |
| e01gate | 736 | 77 | 73 | 4 | 0 | 2 | 3 | 0 | 7/1/1/0 | gate probes | STRIP-BIN |
| gaph1 | 720 | 106 | 101 | 4 | 0 | 2 | 3 | 1 | 3/1/1/0 | gap-fill evidence | STRIP-BIN |
| poison2 | 712 | 27 | 23 | 4 | 0 | 2 | 3 | 0 | 1/1/3/0 | poison probes | STRIP-BIN |
| econgate | 696 | 124 | 120 | 4 | 0 | 2 | 3 | 0 | 3/1/5/0 | gate probes | STRIP-BIN |
| byteregion | 676 | 51 | 11 | 40 | 0 | 20 | 30 | 0 | 1/10/0/0 | byte-region probes | STRIP-BIN |
| scratchlen | 660 | 29 | 25 | 4 | 0 | 2 | 3 | 0 | 1/1/2/1 | scratch-buffer probes | STRIP-BIN |
| l1parity | 640 | 74 | 66 | 8 | 0 | 4 | 6 | 0 | 2/2/7/0 | L1 probes | STRIP-BIN |
| freshfrac | 636 | 20 | 16 | 4 | 0 | 2 | 3 | 0 | 1/1/5/0 | fresh-fraction probes | STRIP-BIN |
| idxhist5 | 600 | 119 | 115 | 4 | 0 | 2 | 3 | 0 | 4/1/5/0 | lane-index histogram probes | STRIP-BIN |
| compraw14 | 588 | 71 | 69 | 2 | 0 | 2 | 0 | 0 | 2/2/2/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| repslots | 588 | 128 | 124 | 4 | 0 | 2 | 3 | 0 | 1/1/11/0 | rep-slot probes | STRIP-BIN |
| simdev | 560 | 94 | 78 | 16 | 0 | 8 | 12 | 0 | 1/4/0/0 | simulator-parity evidence | STRIP-BIN |
| codediff | 556 | 35 | 32 | 0 | 0 | 0 | 0 | 3 | 1/0/5/0 | disasm diffs (tmp-only) | KEEP |
| buildhunt | 552 | 44 | 44 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | build-hunt evidence | KEEP |
| leftover | 552 | 53 | 25 | 28 | 0 | 14 | 21 | 0 | 1/7/0/0 | leftover-bytes probes | STRIP-BIN |
| xcodec | 544 | 35 | 25 | 10 | 0 | 10 | 0 | 0 | 1/10/0/0 | xcodec probes | STRIP-BIN |
| apiedge | 524 | 69 | 66 | 3 | 0 | 3 | 0 | 0 | 1/3/1/0 | API-surface sweeps | STRIP-BIN |
| lenbound | 520 | 88 | 72 | 16 | 0 | 8 | 12 | 0 | 1/4/3/0 | bounds probes | STRIP-BIN |
| huffmin | 512 | 97 | 88 | 8 | 0 | 4 | 6 | 1 | 1/2/6/0 | Huffman coder probes | STRIP-BIN |
| resbits | 496 | 44 | 28 | 16 | 0 | 8 | 12 | 0 | 2/4/0/0 | reserved-bits probes | STRIP-BIN |
| compraw4 | 484 | 65 | 61 | 4 | 0 | 2 | 3 | 0 | 2/1/2/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| maxsize | 480 | 38 | 10 | 28 | 0 | 14 | 21 | 0 | 1/7/0/1 | max-size probes | STRIP-BIN |
| repslots2A | 476 | 91 | 86 | 1 | 0 | 1 | 0 | 4 | 1/1/7/0 | rep-slot probes | STRIP-BIN |
| tiebreak | 468 | 97 | 93 | 4 | 0 | 2 | 3 | 0 | 1/1/16/0 | tiebreak probes | STRIP-BIN |
| dynbatch2 | 452 | 41 | 29 | 12 | 0 | 6 | 9 | 0 | 1/3/0/0 | dynamic-analysis evidence | STRIP-BIN |
| huffedge2 | 452 | 87 | 81 | 4 | 0 | 2 | 3 | 2 | 1/1/5/0 | Huffman coder probes | STRIP-BIN |
| lazy2 | 452 | 102 | 98 | 4 | 0 | 2 | 3 | 0 | 1/1/8/0 | lazy-parser probes | STRIP-BIN |
| chainedgeC | 448 | 102 | 97 | 4 | 0 | 2 | 3 | 1 | 1/1/1/0 | chain probes | STRIP-BIN |
| enc0 | 436 | 26 | 10 | 16 | 0 | 8 | 12 | 0 | 1/4/0/1 | encode probes | STRIP-BIN |
| term2 | 436 | 32 | 12 | 20 | 0 | 10 | 15 | 0 | 1/5/0/0 | terminator probes | STRIP-BIN |
| lookahead | 432 | 34 | 10 | 24 | 0 | 12 | 18 | 0 | 1/6/0/0 | lookahead probes | STRIP-BIN |
| laneedge | 424 | 32 | 16 | 16 | 0 | 8 | 12 | 0 | 1/5/0/0 | bit-lane probes | STRIP-BIN |
| compraw10 | 416 | 50 | 49 | 1 | 0 | 1 | 0 | 0 | 2/1/1/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| simdyn | 412 | 32 | 28 | 4 | 0 | 2 | 3 | 0 | 1/1/4/0 | simulator-parity evidence | STRIP-BIN |
| bothesc | 376 | 74 | 69 | 4 | 0 | 2 | 3 | 1 | 2/1/3/0 | escape probes | STRIP-BIN |
| a64everify | 372 | 63 | 63 | 0 | 0 | 0 | 0 | 0 | 1/0/1/0 | arm64e verification | KEEP |
| gap07b8 | 364 | 57 | 55 | 0 | 0 | 0 | 0 | 2 | 15/0/7/0 | gap-fill evidence | KEEP |
| symwidth2 | 364 | 65 | 57 | 8 | 0 | 4 | 6 | 0 | 1/2/2/0 | symbol-width probes | STRIP-BIN |
| lldbdesk | 340 | 17 | 13 | 4 | 0 | 2 | 3 | 0 | 1/1/4/0 | lldb desk evidence | STRIP-BIN |
| litrun2B | 336 | 95 | 91 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | literal-run probes | STRIP-BIN |
| dynbatch | 320 | 22 | 14 | 8 | 0 | 4 | 6 | 0 | 0/2/0/0 | dynamic-analysis evidence | STRIP-BIN |
| symwidth3Q | 288 | 52 | 51 | 1 | 0 | 1 | 0 | 0 | 2/1/2/0 | symbol-width probes | STRIP-BIN |
| distmax | 280 | 49 | 48 | 1 | 0 | 1 | 0 | 0 | 1/1/3/3 | distance-coding probes | STRIP-BIN |
| compraw12A | 272 | 32 | 31 | 1 | 0 | 1 | 0 | 0 | 1/1/1/0 | compressed-vs-raw threshold probes | STRIP-BIN |
| errcodes | 272 | 23 | 11 | 12 | 0 | 6 | 9 | 0 | 5/3/0/0 | error-code probes | STRIP-BIN |
| streamsweep | 272 | 31 | 27 | 4 | 0 | 4 | 0 | 0 | 7/4/0/0 | stream census/sweeps | STRIP-BIN |
| hwaccel3 | 256 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | hw-accel checks | KEEP |
| fuzz | 248 | 26 | 25 | 1 | 0 | 1 | 0 | 0 | 1/1/1/0 | fuzz corpus | STRIP-BIN |
| gap07b1 | 248 | 14 | 13 | 0 | 0 | 0 | 0 | 1 | 2/0/4/0 | gap-fill evidence | KEEP |
| dynverify | 244 | 15 | 11 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | dynamic-analysis evidence | STRIP-BIN |
| stage5diff | 244 | 42 | 42 | 0 | 0 | 0 | 0 | 0 | 1/0/8/0 | tag-reject probes | KEEP |
| gap07b7 | 232 | 16 | 15 | 0 | 0 | 0 | 0 | 1 | 2/0/3/0 | gap-fill evidence | KEEP |
| gapf2 | 232 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 6/0/4/0 | gap-fill evidence | KEEP |
| blackbox | 216 | 19 | 7 | 12 | 0 | 6 | 9 | 0 | 1/3/0/0 | black-box probes | STRIP-BIN |
| tagreject | 216 | 14 | 6 | 8 | 0 | 4 | 6 | 0 | 1/2/1/0 | tag-reject probes | STRIP-BIN |
| gap09 | 212 | 32 | 28 | 0 | 0 | 0 | 0 | 4 | 2/0/13/0 | gap-fill evidence | KEEP |
| gap07b5 | 208 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 2/0/2/0 | gap-fill evidence | KEEP |
| hashword | 204 | 36 | 32 | 4 | 0 | 2 | 3 | 0 | 1/1/0/0 | hash-table probes | STRIP-BIN |
| lanepad | 188 | 24 | 23 | 1 | 0 | 1 | 0 | 0 | 1/1/5/0 | bit-lane probes | STRIP-BIN |
| t1trig | 188 | 23 | 21 | 2 | 0 | 2 | 0 | 0 | 5/2/0/0 | T1 trigger/source probes | STRIP-BIN |
| minmatch | 184 | 29 | 23 | 4 | 0 | 2 | 3 | 2 | 1/1/3/0 | min-match probes | STRIP-BIN |
| s313 | 184 | 14 | 11 | 3 | 0 | 3 | 0 | 0 | 1/3/1/0 | S3.13 worked-example probes | STRIP-BIN |
| repmtfA2 | 176 | 29 | 25 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | rep-MTF probes | STRIP-BIN |
| ceilingsrc3 | 164 | 30 | 29 | 1 | 0 | 1 | 0 | 0 | 1/1/2/0 | length-ceiling source probes | STRIP-BIN |
| copystepsB | 160 | 20 | 15 | 4 | 0 | 2 | 3 | 1 | 1/1/2/0 | copy-loop probes | STRIP-BIN |
| capstone | 152 | 20 | 18 | 2 | 0 | 2 | 0 | 0 | 1/2/2/1 | capstone analysis | STRIP-BIN |
| chainedgeA2 | 148 | 24 | 23 | 1 | 0 | 1 | 0 | 0 | 1/1/1/0 | chain probes | STRIP-BIN |
| gap07b34 | 144 | 19 | 18 | 0 | 0 | 0 | 0 | 1 | 3/0/5/0 | gap-fill evidence | KEEP |
| suffixlane2A2 | 144 | 24 | 20 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | distance-suffix probes | STRIP-BIN |
| repmtf | 136 | 20 | 19 | 1 | 0 | 1 | 0 | 0 | 0/1/2/0 | rep-MTF probes | STRIP-BIN |
| litrun2A | 124 | 21 | 17 | 4 | 0 | 2 | 3 | 0 | 1/1/1/0 | literal-run probes | STRIP-BIN |
| opensweep | 112 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | open-questions sweep | KEEP |
| freshfrac3A | 96 | 15 | 14 | 1 | 0 | 1 | 0 | 0 | 2/1/2/0 | fresh-fraction probes | STRIP-BIN |
| repmtfA | 96 | 13 | 9 | 4 | 0 | 2 | 3 | 0 | 0/1/2/0 | rep-MTF probes | STRIP-BIN |
| maxsize2 | 88 | 10 | 9 | 1 | 0 | 1 | 0 | 0 | 1/1/0/1 | max-size probes | STRIP-BIN |
| ceilingsrc2A | 80 | 8 | 4 | 4 | 0 | 2 | 3 | 0 | 1/1/0/0 | length-ceiling source probes | STRIP-BIN |
| consistencyB | 76 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| gap08 | 76 | 12 | 11 | 0 | 0 | 0 | 0 | 1 | 3/0/5/0 | gap-fill evidence | KEEP |
| lazy | 76 | 9 | 5 | 4 | 0 | 2 | 3 | 0 | 0/1/2/0 | lazy-parser probes | STRIP-BIN |
| manyblocks | 76 | 4 | 3 | 1 | 0 | 1 | 0 | 0 | 1/1/0/0 | multi-block probes | STRIP-BIN |
| repslots2 | 68 | 5 | 4 | 1 | 0 | 1 | 0 | 0 | 0/1/1/0 | rep-slot probes | STRIP-BIN |
| specdraft | 64 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 4/0/0/0 | spec drafts/inventory | KEEP |
| boundsrcB2 | 48 | 3 | 2 | 1 | 0 | 1 | 0 | 0 | 1/1/0/0 | bounds probes | STRIP-BIN |
| writer-E6fb8 | 40 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 10/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| sigscripts | 36 | 4 | 3 | 0 | 0 | 0 | 0 | 1 | 1/0/2/0 | signature scripts | KEEP |
| writer-E6fa5 | 36 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 9/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| consistencyB2d | 32 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| specinv2 | 32 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec drafts/inventory | KEEP |
| stage6prep | 32 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | tag-reject probes | KEEP |
| writer-E6f9a | 32 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 7/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f9d | 32 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 8/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb6 | 32 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| consistencyB1b | 28 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| consistencyB2c | 28 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| symwidth3P | 28 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 2/0/1/0 | symbol-width probes | KEEP |
| writer-E6fa7 | 28 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 7/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| consistencyB2a | 24 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| writer-E6f8f | 24 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa2 | 24 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb3 | 24 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| consistencyA | 20 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| consistencyB1a | 20 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| consistencyB2b | 20 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | consistency-verdict MD | KEEP |
| boundsrcB3 | 16 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 2/0/1/0 | bounds probes | KEEP |
| toolchain | 16 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | chain probes | KEEP |
| writer-E6f91 | 16 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa0 | 16 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb5 | 16 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| .DS_Store | 12 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | macOS junk | DELETE |
| simcleanup | 12 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | simulator-parity evidence | KEEP |
| writer-E6f89 | 12 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 3/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f8c | 12 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f90 | 12 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f93 | 12 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 3/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f95 | 12 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f98 | 12 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 3/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| appledocs | 8 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | Apple-docs notes | KEEP |
| wallaudit | 8 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | sibling wall-audit scratch (WALLAUDIT.md) | KEEP |
| writer-E6f8a | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f94 | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f97 | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f9b | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f9c | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f9f | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa1 | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa3 | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa8 | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fac | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fad | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb9 | 8 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fba | 8 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f8b | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f8d | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f8e | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f92 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f96 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f99 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6f9e | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa4 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa6 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fa9 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6faa | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fab | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fae | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6faf | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6faf2 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb0 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb1 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb2 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb4 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| writer-E6fb7 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1/0/0/0 | spec-writer scratch (MD-only) | KEEP |
| ceilingsrc7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| ceilingsrc9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| chainedgeA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| compraw12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| consistency | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| consistencyB1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| freshfrac4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| gapf4l9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| lazypen | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| specinv | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| suffixlane2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
| term | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0/0/0 | empty (placeholder) | DELETE |
