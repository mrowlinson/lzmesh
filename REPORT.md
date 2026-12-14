# detectors — R5-3 positive controls, R5-5 cls8 verify fallback, R5-6 poison release-config

Base tip `0b8511dd7` (lanes/detectors). Scratch/TMPDIR (only):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/detectors/tmp-api-tmp/`
(harnesses `work/src/`, binaries `work/bin/` + `work/bin-tsan/`,
evidence `work/ev/`). All trap/fault instrumentation lives in
scratch copies (`work/src/make_trap.py`, `work/src/make_cls8.py`;
diffs in `work/ev/trap/trap_src.diff`, `work/ev/cls8/cls8_src.diff`)
— nothing instrumented ships. WT diff vs tip: `REPORT.md` +
`port/tests/unit/test_tuple_ban.c` (+56, Item 3a fix) +
`port/RELEASE-CHECKLIST.md` (one R5-6 bullet); `port/src` +
`port/include` diff = 0 lines.

Verdicts: **3a scanner ALIVE, committed shapes were vacuous →
harness FIXED. 3b trap ALIVE (rc=99, ≤0.105s). 3c TSan ALIVE
(fires on race; sandbox exit-code caveat below); parent rc=0
inference VALID. Item 5 fallback EXISTS (two tiers, byte-identical
output on the bed). Item 6 poison DEBUG-ONLY, land artifact clean.**

## Item 3a — FOOTER-SCAN: FIRED (ban-off), 0 hits ban-on; test fix committed

Correction to brief wording: the parity2 opt-out is the
**compile-time** macro `-DLZMESH_BAN_OURS_ONLY_TUPLES=0`
(`lzmesh_enc.c:1285`), not a runtime env read — grep shows no
`getenv` for it, and `LZMESH_BAN_OURS_ONLY_TUPLES=0` in the
environment of the ban-on test binary still exits 0 (inert, verified).

Sweep (`work/src/sweep_ban.c`, 372 cells = 93 shapes × 4 levels,
footer walk copied from `test_tuple_ban.c` `scan_tuples`):

| build | cells | banned hits |
|---|---|---|
| ban-off (`-DLZMESH_BAN_OURS_ONLY_TUPLES=0`) | 372 | **4 cells, all tuple 0100** |
| ban-on (default) | 372 | **0** |

Ban-off hits (saved inputs+streams in `work/ev/hits-off/`):

| shape | level | tuple | bad | w | sha256(enc) |
|---|---|---|---|---|---|
| mixed-1048576-s0 | E05 | 0100 | 1 | 615186 | `b9bcc601…0c56` |
| pool65536-4m-s1 | E01 | 0100 | 1 | 999951 | `698d9f88…82` |
| pool65536-4m-s1 | E05 | 0100 | 1 | 999951 | `698d9f88…82` |
| pool65536-4m-s1 | E09 | 0100 | 1 | 999499 | `d5295496…b7` |

(input sha256: mixed `5abec3ff…cd3`, pool `8da41cc9…82`. An
independent Python re-walk of the saved `.enc` files also counts
1/1/1/1.)

Committed-harness check: the pre-existing `test_tuple_ban`
(6 shapes × 4 levels) passed **24/24 against BOTH libs** — its
shapes never emit a banned tuple even ban-off, so it could not
catch a suppression regression (vacuous pin). **Fix committed**
(`9df700a23`): added the standalone mixed-segments shape
(seed 21, found by `work/src/minisearch.c`; emits 0100 at
E01/E05/E09 ban-off, w=402986/402982/402982). Fixed test:
ban-on `pass=28 fail=0` rc=0; ban-off `pass=25 fail=3` rc=1
(`mixedseg1m-s21 … banned-tuples=1` ×3). Scanner logic itself
was never dead; the fixed harness now demonstrably fires.

Zero-hit suites re-run gated: ban-on sweep 0/372; census-subset
footer scan 0/68 (Gates). (Scratch note: sweep's hex1m generator
undersized its buffer → 2 spurious RTFAIL lines in the ban-on
log; correctly-sized recheck `hexcheck.c` roundtrips OK at all
4 levels — driver bug, not codec.)

## Item 3b — TRAPS: FIRED rc=99 within 0.105s on known-covered outcomes

One poison2-style trap (id 9001, `raise(SIGTRAP)`, handler saves
input and `_exit(99)`) placed in a scratch dec copy
(`-DLZMESH_DEBUG_TRAPS`, ASan+UBSan) on the **END-return with
`written>0`** outcome in `lzmesh_decode_impl` — covered by the
archcov pins (`test_archcov_dec.c` PINS: s0159→12001,
c0003→11992, a0324→16385, a0226→480). Replay driver:
`work/src/dec_replay_trap.c` (fuzzdec sequence from
`lzmesh_dec_replay.c`).

| run | result | elapsed |
|---|---|---|
| s0159-c0000-hand-base (single) | TRAP rc=99 | 0.105s |
| c0003-hand-capleg (single) | TRAP rc=99 | 0.014s |
| a0324-scatter-sa64 (single) | TRAP rc=99 | 0.014s |
| a0226-trail (single) | TRAP rc=99 | 0.012s |
| full corpus, 411 files, one invocation | TRAP rc=99 on a0226 | 0.020s |
| 64 seeded mutants of s0159, one invocation | TRAP rc=99 on mut000 | 0.012s |
| control (trap macro off), full corpus | rc=0, 411/411 REPLAY_DONE, 0 traps | 0.245s |

Saved trap inputs are byte-identical to the corpus files
(sha256 match ×4). `REPLAY_DONE` stdout is lost on the trap
runs (handler `_exit` skips flush; stderr TRAP line carries
the file). WT `lzmesh_dec.c` untouched. **Trap detector ALIVE;
no fix (scratch-only by design).**

## Item 3c — TSAN: instrumented (`__tsan_init` present), fires on race; rc=0 inference VALID with sandbox caveat

`bin-tsan/tsan_mt` rebuilt in-scratch from WT sources
(`cc -O1 -g -fsanitize=thread test_tsan_mt.c + lzmesh_enc/dec.c`,
`work/src/make_tsan_mt.py`, build log `work/ev/tsan/build.log`):

```
$ nm work/bin-tsan/tsan_mt | grep __tsan_init
                 U ___tsan_init
$ nm work/bin-tsan/tsan_mt | grep -c __tsan_        # 30
$ nm work/bin-tsan/tsan_mt_plain | grep -c __tsan_  # 0
```

Racy micro-test (`work/src/tsan_race_micro.c`, two threads,
plain shared int, 200k increments each), TSAN_OPTIONS unset
(defaults) — **race detected and reported** (`WARNING:
ThreadSanitizer: data race`, `SUMMARY … in worker`, `reported
1 warnings`), but in this sandbox the process then aborts
(SIGABRT, rc=134) instead of exiting 66: the TSan-spawned
external symbolizer cannot start under the sandbox (`atos`
itself works standalone). Explicit `exitcode=99`,
`symbolize=0`, and `halt_on_error=0` variants also rc=134
here; an unsandboxed rerun was denied (approvals off).
Controls: same racy code plain-built rc=0 (`counter=400000`,
silent — the rc=0-without-instrumentation signature);
race-free atomic control under TSan rc=0.

`tsan_mt` itself under TSan defaults: capfail + churn legs
PASS with zero race warnings; the fork leg dies on TSan's own
rule (`starting new threads after multi-threaded fork is not
supported`) → overall rc=1. With the parent's recorded
`die_after_fork=0`: **pass=4 fail=0, rc=0, 168.688s**.

Conclusion: the parent capfail rc=0 inference was **valid** —
the binary pattern carries `__tsan_init`, the detector
demonstrably fires (report + nonzero) on a real race under
identical flags, and clean legs emit no warnings. Exact
exit-66 was **not** reproduced in-sandbox (134 abort instead,
both default and explicit-99; parent-side legs recorded
exitcode=99 honored + default 66, poison2 B10). Recorded as
a sandbox artifact, not a detector failure. **TSan ALIVE;
no harness fix.**

## Item 5 — cls8 verify fallback: EXISTS (restart → cls8; persistent → cls10), byte-identical on bed

The cls8 "verify" is the R2-9 span verify in
`lzmesh_mt_far_repeat` (parallel merge) and
`lzmesh_mt_far_repeat_seq`: at a run of 3 same-lag sampled
hits, a contiguous `memcmp` span check gates the cls8 whole
route; failure records an unverified candidate → cls10
keep-best (whole-vs-chunked, wide-prime at ≥16MiB E05/E09).

Fault injection (scratch copy, `work/src/make_cls8.py` →
`work/cls8_src/lzmesh_enc.c`): both span-verify sites routed
through `lzm_cls8_span_mismatch()`, env `LZM_CLS8_INJECT`:
`first` = first span verify in-process forced to mismatch;
`all` = every span verify forced to mismatch. Driver
`work/src/cls8_cell.c` (one cell/process; route cls captured
via `LZMESH_R11_TIME`, ours+Apple (`libcompression` dlopen)
roundtrip, in-process determinism, sentinel cap=plen−1 and
guard-page cap=plen checks). Runner `work/src/run_cls8.py`:
20 cells (14×8MiB + 3×16MiB + 3 dlen variants 8/16/64KiB;
levels cycle E01/E05/E09; lag 4MiB+37+i·128KiB donor 32KiB
unless noted) × {off ×1, first ×2, all ×2} = 100 runs
(evidence `work/ev/cls8/cls8_summary.tsv`, `run_log.txt`).

| inject | runs | route cls | sha == off-baseline | plen Δ vs off |
|---|---|---|---|---|
| off (control) | 20 | cls8 ×20 | — | — |
| first | 40 | cls8 ×40 (run restarts, refires) | **20/20** | 0 (all) |
| all | 40 | cls10 ×40 (keep-best fallback) | **20/20** | 0 (all) |

Every run (100/100): rc=0, ours roundtrip OK, **Apple decode
OK**, in-process determinism OK, cross-process identical
pairs 20/20 per inject mode, sentinel bytes past cap intact,
guard-page encode at cap=plen returns plen with identical
bytes (no fault). Cap=plen−1: 95/100 return 0 **with dst
untouched** (B5 semantics confirmed on this bed), 5/100
return a smaller valid form (8364785 ≤ cap); rc>cap
violations 0. Inject counters fired in 40/40 first-mode and
40/40 all-mode runs (24–210 forced verifies per process in
`all` mode).

Conclusion: fallback exists at two tiers and is
byte-transparent on these 20 cells — no hard-fail path, so
the brief's B5-only branch does not trigger and no header
change is made (the cls8/cls10 semantics are documented at
the detector in `lzmesh_enc.c`; `lzmesh.h` already documents
the 0-return/dst-untouched failure side). **Item 5 CLEAN,
no fix.**

## Item 6 — poison release config: DEBUG-ONLY, land artifact poison-off

Build-system defaults: root `Makefile:21` and `port/Makefile:22`
both `CFLAGS ?= -O2 -std=c11 -Wall -Wextra [-Iinclude]` — no
`-DLZMESH_DEBUG_POISON`, no sanitizer flag anywhere in either
Makefile (grep empty). Land-equivalent build (`git archive HEAD`
→ scratch `work/land`, `env -u CFLAGS make clean && make` at
root and in `port/`, both rc=0, compile lines in
`work/ev/poison/land_*_build.log`) uses exactly those defaults.

Preprocessor assertion (`cc -E -dM src/lzmesh_enc.c`, evidence
`work/ev/poison/preproc_*.txt`):

| config | `LZMESH_DEBUG_POISON` | `LZM_PSN` |
|---|---|---|
| release (land defaults) | undef | **0** |
| `-DLZMESH_DEBUG_POISON` only | 1 | **0** (gate also requires ASan) |
| `-DLZMESH_DEBUG_POISON -fsanitize=address` | 1 | 1 |

Effective helper body in release preprocessed output is the
no-op branch (`(void)p; (void)n;`); poison+ASan expands to
`__asan_poison_memory_region(...)`. `LZM_PSN_GUTTER` is
`(LZM_PSN ? 64u : 0u)` → 0 in release, so carve sizes/layout
carry **no gutter bytes** in the land build (the brief's
release-gutter footprint/timing branch does not trigger).

Artifact assertion on the land `liblzmesh.a(s)`:
`nm | grep -E asan_poison|asan_unpoison|lzm_psn` → empty;
`nm | grep -c __asan` → 0; `strings | grep -i poison` → empty.
Contrast object (poison+ASan build) shows
`U ___asan_poison_memory_region` /
`U ___asan_unpoison_memory_region`, proving the check can see
poison when present. **Intended config = debug-only.**

Re-land checklist: the poison-off assert is recorded above and
added as a gate-2 bullet in `port/RELEASE-CHECKLIST.md`
(`nm liblzmesh.a | grep __asan_poison` empty + `LZM_PSN` reads
0 on the default build).

## Gates

Run on tree `9df700a23` (codec-identical to tip; final commit
adds only this REPORT + the checklist bullet):

- **Census-subset plen vs tip `0b8511dd7`**: 17-file census
  subset (`scaling/gen_subset.py`, scratch-adapted path) × 4
  levels = 68 cells; tip-lib vs WT-lib `plen` TSV (plen +
  sha256) **diff empty, 68/68 identical**
  (`work/ev/gates/plen_{tip,wt}.tsv`).
- **Footer-scan census (zero-hit suite for 3a)**: independent
  Python walk over ban-on land `port_cli` encodes of the same
  68 cells: **banned=0, errs=0**.
- **`make test`** (scratch tree copy of HEAD): **GREEN**,
  rc=0, `ROOT-TEST-GREEN`, 0 FAIL lines.
- **ASan spots** (ASan+UBSan lib): `test_tuple_ban` 28/28,
  `test_capfail_guard` 12/12, `test_archcov_dec` 65/65, all
  rc=0, no sanitizer errors.
- **Trap zero-hit baseline (3b)**: untrapped replay over all
  411 corpus files rc=0 (above). **TSan zero-hit legs (3c)**:
  tsan_mt TSan capfail+churn clean; full pass=4 with
  `die_after_fork=0` (above).

## Commits

- `b15bb24d4` detectors: skeleton REPORT.
- `9df700a23` detectors 3a: tuple_ban positive-control shape.
- This REPORT (final) + RELEASE-CHECKLIST R5-6 bullet.
  No merge/push.
