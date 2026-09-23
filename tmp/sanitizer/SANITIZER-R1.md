# SANITIZER-R1 — ASan+UBSan over M36 port (sanitizer runner R1)

Wall: sibling ONLY. Reads: tmp/portrepo (M36 sources, Makefile, unit/smoke
harnesses) + M36-freeze record (DECISIONS.md MERGE-M36) + F1/F2 triage
records (tmp/gapf1/GAPF1.md, tmp/gapf2/GAPF2.md). No other lanes/rounds/pins.
No commits. Scratch: tmp/sanitizer/r1work/ (instrumented copies; portrepo
pristine). Style: terse fragments.

M36 freeze pins: dec 1879 lines / 68842 B; enc u32-final 5735 lines /
206343 B; `make unit` 933 PASS / 0 FAIL (34 binaries); `make smoke` PASS
(e05, oracle live). Verified pre-run: portrepo src/lzmesh_dec.c = 68842 B,
34 test_*.c files. Compiler: Apple clang 21.0.0, arm64-darwin27.

Flags: -fsanitize=address,undefined -O1 -g -fno-omit-frame-pointer
-std=c11 -Wall -Wextra -Iinclude. UBSan default (no halt_on_error;
print_stacktrace=1). ASan abort_on_error=1, detect_leaks=0 (CLI-style
binaries exit without free; leaks not in scope).

## Stage 1 — BUILD (status: DONE)

Scratch r1work/ mirrors portrepo layout (src/, include/, tests/unit/ +
vectors/). All sources byte-copies of M36 (dec 68842 B, enc 206343 B).

| target | cmd | warnings | errors | result |
|---|---|---|---|---|
| lib objects (dec/enc/cli) | cc $SAN -c | 0 | 0 | OK |
| liblzmesh_asan.a | ar rcs | 0 | 0 | OK (640864 B) |
| port_cli_asan (smoke vehicle) | cc $SAN -o | 0 | 0 | OK (309200 B, arm64) |
| 34 unit binaries | cc $SAN -o $t $LIB | 0 | 0 | OK, 34/34 executable, 0 link fails |

$SAN = -fsanitize=address,undefined -O1 -g -fno-omit-frame-pointer
-std=c11 -Wall -Wextra -Iinclude. Full log: r1work/build.log.
Note: no fuzzdec harness wired in portrepo (TESTING.md planned-only);
stage-3 driver authored fresh in r1work (not a port change).

## Stage 2 — UNIT under sanitizers (status: DONE)

Runner: r1work/run_unit.py, 120 s/binary cap, run from r1work/ (fixtures
resolve via tests/unit/vectors/). Env: ASAN abort_on_error=1,
detect_leaks=0; UBSAN print_stacktrace=1, halt_on_error=1.

| binary | pass/fail/xfail/xpass | exit | sanitizer hits | notes |
|---|---|---|---|---|
| 33 binaries (see unit-summary.txt) | part of total | 0 | 0 | clean first run |
| test_m19_cli_cap | 16/0/0/0 | 0 | 0 | rerun: Part B needs ./port_cli; symlinked port_cli->port_cli_asan (first run SKIP-green 7/0) |
| TOTAL (34 bins) | 933/0/21/6 | 0 | 0 | EXACT match to M36 freeze 933/0 |

Cross-check: pristine portrepo binaries re-run in place: 933/0/21/6,
34/34 exit 0 — instrumented behavior identical, no skips lost.
Traces: none (zero sanitizer hits; REDUCED-trace rule not triggered).
Per-binary logs: r1work/unit-logs/*.log. Pristine counts:
r1work/pristine-counts.txt.

## Stage 3 — FUZZ-SPOT decode (status: RUNNING, leg A done)

Harness: r1work/fuzzdec-r1.c (fresh throwaway, NOT a port change;
portrepo has no fuzzdec — TESTING.md planned-only). Deterministic
xorshift; seeds = 10 vendored oracle frames + 16 self-encodings
(4 shapes x 4 levels) + 3 framing edges = 29. Mutations: byte-set,
bit-flip, truncate, cross-seed splice, extend, swap + pure garbage.
Decode leg alternates scratch NULL/real + full/half cap; roundtrip
leg every 64 iters (enc random 1..8192B, level cycle, memcmp).
Self-note: first smoke caught 2 harness-side seed-index bugs (len
and bytes from different seeds) — fixed in driver, zero port
contact; the fixed driver is what all runs below use.

| run | iters | crashes/hangs | sanitizer hits | RT-mismatch |
|---|---|---|---|---|
| A seed=0x52314E 100s | 21,807,104 | 0/0 | 0 | 0 (340,736 RT OK) |
| B seed=0xDECAFBAD 100s | 18,286,592 | 0/0 | 0 | 0 (285,728 RT OK) |
| CLI clifuzz.py 313 cases | 313 | 0/0 | 0 | n/a; exits {0:118, 10:195} only |

Stage-3 totals: 40,093,696 lib decode iters + 626,464 roundtrips +
313 CLI cases; 0 crashes, 0 hangs, 0 sanitizer hits, 0 RT mismatches.
Logs: r1work/fuzz-A.log, fuzz-B.log. (status: DONE)

Non-finding observation: corrupt inputs drive lzmesh_decoded_size up
to ~3.9G (run B maxds=3976232960); decode itself never allocates off
it (fixed 4MB dst + cap min), CLI caps via DECODE_SIZE/walk logic —
by-design per D4-D6, no defect filed.

## Stage 4 — F1-RETRIAGE (status: DONE)

Finding set from stages 2-3: EMPTY (zero sanitizer hits, zero crashes,
zero hangs, zero RT mismatches). Mapping therefore vacuous:
- F1 (GAPF1 encoder lazy-const boundaries): no finding maps; owed
  re-triage resolves as NO-NEW-EVIDENCE — record stands as read.
- F2 (GAPF2 context ladder): rides unchanged, no contact.
No same/new distinction arises; nothing filed to either record.

## Verdict: CLEAN

M36 port (dec 68842 B / enc 206343 B) shows zero ASan+UBSan findings
across: full 933-unit battery (34/34 exit 0, counts EXACT vs freeze),
40.1M mutated/garbage decode iters, 626K roundtrips, 313 CLI cases.

Gaps (owed, not covered this round):
- Oracle-linked `make smoke`/`full` under sanitizers NOT run: oracle
  builds only in battery lane (D13); smoke vehicle port_cli_asan built
  clean + CLI-fuzzed as substitute.
- Leak-check off (detect_leaks=0): exit-without-free style; leaks not
  in scope, not asserted clean.
- Fuzz time-bounded (~200 s lib + CLI leg); structured-frame grammar
  fuzzing + longer soak still open.
- No UBSan halt_on_error survivors to report: halt_on_error=1 was set,
  zero trips.
- portrepo untouched: all instrumented artifacts live in
  tmp/sanitizer/r1work/; zero files kept in port tree; no commits.
