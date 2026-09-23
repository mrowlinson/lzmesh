# SANITIZER-R2 — leaks + long soak + grammar spot over M36 port

Wall: sibling ONLY. Reads: tmp/portrepo (pins, Makefile, harnesses) +
tmp/sanitizer/SANITIZER-R1.md + M36-freeze record (DECISIONS.md MERGE-M36) +
own-lane r1work M36 byte-copies. FORBIDDEN lanes untouched (no LZMESH,
no evidence, no other lanes/rounds). No commits. Scratch: r2work/
(instrumented copies; portrepo pristine). Style: terse fragments.

M36 pins (MERGE-M36): dec 1879 lines / 68842 B; enc u32-final 5735 lines /
206343 B; `make unit` 933/0 (34 bins); `make smoke` PASS (e05, oracle live).
Compiler: Apple clang 21.0.0, arm64-darwin27.

SCOPE NOTE: portrepo HEAD drifted past M36 (dec now 70901 B, mtime 15:02;
enc/cli/tests/header byte-identical to M36). No VCS to recover M36 from
port tree. R2 therefore builds from own-lane r1work M36 byte-copies
(dec md5 132138711ffdd76eeb80a4861fd0f407, 68842 B; enc 4a99a054...,
206343 B; cli 631efd72..., 5652 B; header + 34 test_*.c + vectors all
diff-clean vs portrepo). All findings below are M36 findings.

Flags: -fsanitize=address,undefined -O1 -g -fno-omit-frame-pointer
-std=c11 -Wall -Wextra -Iinclude. UBSan print_stacktrace=1,
halt_on_error=1. ASan abort_on_error=1. Leaks: ASan detect_leaks=1
attempted + macOS `leaks -atExit` (LSan unsupported on Darwin).

Alloc surface (grep): enc 0 malloc/free (leak-free by construction);
dec 1 malloc site (lz_u6h_alloc, per-Huffman-substream) + lz_u6h_free_ss
(mode==2, 4 slots); port_cli malloc/realloc/free balanced on all
inspected paths. Leak hunt = dec error-path frees + harness/CLI exits.

## Stage 0 — BUILD (status: DONE)

r2work/ mirrors portrepo layout, M36 bytes. liblzmesh_asan.a 640864 B
(= R1 byte-size), port_cli_asan 309200 B (= R1), fuzzdec-r2 329816 B,
34/34 unit binaries linked, 0 warnings, 0 errors. Full log:
r2work/build.log. Fuzz driver = R1 driver + banner rename only.

## Stage 1 — LEAKS (status: DONE)

ASan detect_leaks=1: PLATFORM-ABORT. Leaky probe + unit bin both die
`AddressSanitizer: detect_leaks is not supported on this platform`
(exit 134). LSan absent on Darwin; Apple-`leaks --atExit` substituted
(R2 primary). Plain -O1 -g tree built for leaks runs (ASan allocator
untracked by leaks); 34/34 bins, 0 warnings.

Unit leg (`leaks --fullStacks --atExit`, run from r2work for fixtures;
./port_cli symlink like R1):
- 33/34 bins: `0 leaks for 0 total leaked bytes`, exit 0.
- test_roundtrip: exit 0 direct (127/0/4 green); under leaks exit 1 =
  wrapper's leaks-found code. 20 leaks / 60128 B in 20 distinct stacks
  (uniq -c over main+offset), ALL frames harness `main` (test_roundtrip.c
  exit-without-free allocs); 0/20 contain any lzmesh/lz_u*/lib frame
  (grep over STACK sections = 0). Dedupe: 20 groups, 0 lib.
- Logs: r2work/leak-logs/test_*.log. run_leaks.py halves saved (note:
  its inline grouper over-normalized offsets -> rerun counts above from
  raw logs with uniq; script kept for repro, counts in this doc rule).

Smoke-input leg (in-process, exact battery-smoke bytes: export_smoke.py
imports portrepo battery.corpus_for_seed, 77 seeds -> 1232 inputs):
- leakcli-r2: 1232 files / 4928 encs (4 levels, scratch NULL/real) /
  10318 decs (+truncate + garbage shapes) / 4928 rt. First leaks run: 2
  leaks / 1474560 B, both driver-owned scratch (main leakcli-r2.c:23,
  es 1392640 + ds 81920, 0 lib frames). After free(es)+free(ds): `0
  leaks for 0 total leaked bytes`, leaks-exit 0. ASan+UBSan twin run:
  exit 0, 0 sanitizer hits, identical counts.

CLI exit-path leg (plain port_cli under leaks): 6 runs -q (enc/dec x
good/trunc/empty, all exit 0, empty report) + 4 runs with DECODE_SIZE
(`0 leaks for 0 total leaked bytes` each, NONE ROOT LEAK). Note: leaks
report goes to target stdout (mixed into pipe bytes) — verdicts read
from stdout-captured footers, not stderr.

ASan unit re-confirm (r2work ASan bins, run_unit_r2.py): 933/0/21/6,
34/34 exit 0, 0 sanitizer hits — EXACT vs M36 freeze + R1.

First-3-full-traces rule: no LIBRARY leak exists to quote (all 22 raw
leaks driver/harness-owned, locations above). No finding filed.

Oracle-smoke leg (closes R1 gap #1): FULL smoke tier (77 seeds / 1232
cells, e05, vendored oracle_probe live) with PORT=port_cli_asan under
ASan+UBSan, 3 chunks (26/26/25, offsets 0/26/52): verdicts PASS/PASS/PASS
(82s/66s/70s), findings.jsonl 0 lines total, zero sanitizer strings in
any finding detail. R1's "oracle-linked smoke NOT run" gap now closed
for M36 at smoke tier (full tier remains open — see gaps).

Stage-1 totals: 22 raw leaks, 0 library (20 harness-main in
test_roundtrip + 2 freed driver scratch); 33/34 unit bins + smoke
driver + 10 CLI paths at absolute zero. ASan unit 933/0/21/6 EXACT.
No finding filed.

## Stage 2 — SOAK ≤10 min (status: DONE)

fuzzdec-r2 (R1 driver + banner rename) under ASan+UBSan, 5 fresh seeds
x 120 s = 600 s wall. Env: ASan abort_on_error=1 detect_leaks=0 (LSan
unsupported, stage-1 note); UBSan print_stacktrace=1 halt_on_error=1.

| leg | seed | iters | acc/ref | RT-ok | maxds | exit/anom |
|---|---|---|---|---|---|---|
| 1 | 0xC0FFEE11 | 17,862,656 | 6.18M/11.68M | 279,104 | 2952806656 | 0/0 |
| 2 | 0xF00DBABE | 18,843,648 | 6.52M/12.32M | 294,432 | 2701164544 | 0/0 |
| 3 | 0x9E3779B9 | 18,846,720 | 6.52M/12.33M | 294,480 | 2885713920 | 0/0 |
| 4 | 0x243F6A88 | 11,159,552 | 3.86M/7.30M | 174,368 | 2835382272 | 0/0 |
| 5 | 0xB16B00B5 | 9,748,480 | 3.37M/6.38M | 152,320 | 2298511360 | 0/0 |

Totals: 76,461,056 decode iters + 1,194,704 roundtrips; 0 crashes,
0 hangs, 0 sanitizer hits, 0 RT-mismatches (grep RT-MISMATCH|Sanitizer|
runtime error|ERROR = 0 per leg). Throughput dip legs 4-5 = host load,
not input-driven (same driver/mix). Logs: r2work/soak-{1..5}.log.
R1+R2 combined: 116.6M decode iters, 1.82M roundtrips, all clean.

## Stage 3 — GRAMMAR-SPOT (status: DONE)

Driver: r2work/gramspot-r2.c (fresh throwaway, NOT a port change).
Grammar derived PORT-SIDE ONLY: test_framing.c pins (tags 00/01/FF;
RAW=00+u32ds+bytes+FF; COMP=01+u32ds+u16bo+u16fo+...+5xu16 footer,
len fo+10, gates fo<ds bo<=fo bo>=9 ds!=0; sizer exact-END, decoder
stops-at-END) + lzmesh.h contract. No other-lane grammar contact.
Build: 1 -Wunused-variable in throwaway (unused `enc` buf), 0 errors.

Phase A (deterministic boundary sweeps, both seeds): RAW ds(18 vals
0..U32_MAX) x payload(4) x END(3) x trailing(4); tag sweep all 256 x
2 bodies; COMP bo(16) x fo(16) x ds(8) x 4 bases x landing(2);
footer 5xu16 field sweeps + 64 combos x 4 bases; bit flips over COMP
header+footer; multi-block chains (2-3 blocks, garbage 2nd, bare/dbl
END, empty). Phase B: 50K structured-random frames/seed (RAW-ish /
COMP-ish-from-base / noise blocks, field noise, END/trailing dice).

| run | nvec | decodes (acc/ref) | dsnz | maxds | exit/anom |
|---|---|---|---|---|---|
| seed 0x6AA9 | 63,120 | 252,480 (64,262/188,218) | 4,979 | 2064956757 | 0/0 |
| seed 0xDEC0DE | 63,120 | 252,480 (65,019/187,461) | 5,052 | 2117264192 | 0/0 |
| leaks over seed-1 twin | 63,120 | 252,480 | 4,979 | same | 0 leaks/0 B |

Totals: 126,240 vectors, 504,960 decodes (4 cap/scratch shapes each),
0 crashes, 0 sanitizer hits, 0 leaks. Logs: gram-asan{,2}.log,
gram-leak.log. Method note: leaks reports unreachable-at-exit only;
driver-global scratch is reachable (correctly unreported) while
main-local exit-without-free (stage-1 cases) is reported — lib holds
no global allocs (stateless per M9), so no lib blind spot.

## Stage 4 — F1-NOTE (status: DONE)

R2 finding set: EMPTY (0 library leaks, 0 soak anomalies over 76.5M
iters, 0 grammar anomalies over 126K vectors, oracle-smoke PASS with
0 findings, ASan unit EXACT 933/0). Mapping vacuous, same as R1:
- F1 (encoder lazy-const boundaries, per R1 §4 summary): no finding
  maps; owed re-triage resolves NO-NEW-EVIDENCE — record stands.
  (gapf1 record itself NOT re-read this round: wall.)
- No same/new distinction arises; nothing filed anywhere.

## Verdict: CLEAN (M36)

M36 port (dec 68842 B / enc 206343 B) shows zero library findings
across: leaks sweep (34 unit bins + 1232-input smoke driver + 10 CLI
paths + 126K-vector grammar twin — all 0 library leaks); 76.5M-iter
/ 600 s soak + 1.19M roundtrips, 0 anomalies; 126,240 grammar vectors
/ 505K decodes, 0 anomalies; full oracle-linked smoke (1232 cells)
under ASan+UBSan, PASS, 0 findings; ASan unit battery EXACT 933/0.
R1+R2 combined: 116.6M decode iters, 1.82M roundtrips, all clean.

Gaps (owed, not covered):
- Full battery tier under sanitizers NOT run (smoke tier now covered;
  full = ~9k inputs x selectors, open).
- Per-invocation CLI leaks under battery NOT run (6000+ procs too
  slow under leaks-wrap, and wrap exit code breaks verdicts);
  substituted by in-process smoke driver + 10 direct CLI paths + main()
  free-path inspection. Refusal-path (exit 10) CLI frees covered by
  inspection only.
- Grammar spot bounded (sweeps + 2x50K structured-random); deeper
  nesting, longer chains, adversarial footer grammars open.
- LSan unavailable on Darwin (ASan detect_leaks=1 platform-aborts);
  leaks-tool reachability blind spot noted above (low risk: lib
  stateless, enc zero-malloc).
- Fuzz still time-bounded overall (R1 ~200 s + R2 600 s + spots).
- Scope is M36 bytes via r1work; portrepo HEAD drifted (dec 70901 B)
  and needs its own sanitizer round.
- portrepo untouched: all R2 artifacts in tmp/sanitizer/r2work/;
  battery --out pointed at r2work; oracle_probe executed read-only;
  zero files kept in port tree; no commits.
