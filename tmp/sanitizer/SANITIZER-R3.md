# SANITIZER-R3 — M38-round sanitizer sweep (HEAD's own round)

Wall: sibling ONLY. Reads: tmp/portrepo (M38 bytes, Makefile, harnesses) +
tmp/sanitizer/SANITIZER-R2.md (method) + tmp/merge/M38-LOG.md (baselines) +
own-lane r2work (driver reuse, renamed r2->r3). FORBIDDEN untouched (no
LZMESH, no evidence, no other lanes/rounds). No commits. Scratch: r3work/
(instrumented copies; portrepo pristine). Style: terse fragments.

M38 pins (M38-LOG): dec 1928 lines / 70901 B, sha256
549d27ab...e2dec2cc3; `make unit` 933/0 (34 bins); `make smoke` PASS
(1232 cells, e05, oracle live). Compiler: Apple clang 21.0.0,
arm64-darwin27. R2 gap closed here: HEAD (M38) gets own round.

Flags: -fsanitize=address,undefined -O1 -g -fno-omit-frame-pointer
-std=c11 -Wall -Wextra -Iinclude. UBSan print_stacktrace=1,
halt_on_error=1. ASan abort_on_error=1, detect_leaks=0 (LSan absent on
Darwin; leaks via `leaks --atExit` on plain -O1 -g tree, R2 method).

## Stage 0 — BUILD (status: DONE)

r3work/ mirrors portrepo layout, M38 bytes copied + verified: dec
70901 B sha 549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3
(cmp IDENTICAL), enc/cli/header + 34 test_*.c + vectors/ all cmp-clean.
liblzmesh_asan.a 650264 B (R2 M36: 640864; +H4 49 lines explains delta),
port_cli_asan 309200 B (= R2), 34/34 ASan unit bins, 34/34 plain bins,
plain lib + plain/port_cli, ./port_cli symlink. 0 warnings, 0 errors
across all 4 build logs. Logs: r3work/build-asan.log,
build-unit-asan.log, plain-build.log, build-unit-plain.log.

## Stage 1 — UNIT (status: DONE)

ASan+UBSan bins via run_unit_r3.py (R2 runner, paths only): 933/0/21/6,
34/34 exit 0, 0 sanitizer hits — EXACT vs M38 baseline (933/0,
xfail=21 xpass=6) + per-bin counts identical to R2 M36 table shape.
Logs: r3work/unit-logs/test_*.log.

## Stage 2 — LEAKS (status: DONE)

R2 method: `leaks --atExit` over plain -O1 -g tree (LSan still absent;
ASan detect_leaks=1 not re-probed — platform fact carried from R2).

Unit leg (run_leaks_r3.py, 2 halves): 33/34 bins `0 leaks for 0 total
leaked bytes`; test_roundtrip 20 leaks / 60128 B in 20 distinct
harness-`main` stacks (uniq over main+offset), 0 lib frames
(grep lzmesh|lz_u* = 0) — byte-count IDENTICAL to R2 M36.
Logs: r3work/leak-logs/test_*.log.

Smoke-input leg (leakcli-r3, freed-scratch form from R2): 1232 files /
4928 encs / 10318 decs / 4928 rt; leaks `0 leaks for 0 total leaked
bytes`, exit 0; ASan+UBSan twin exit 0, identical counts, 0 sanitizer
hits. Logs: leakcli-leak.log, leakcli-asan.log.

CLI exit-path leg (plain port_cli, real inputs: 4096 B raw, 27 B enc):
6 paths (enc/dec x good/trunc/empty) + 4 DECODE_SIZE=65536 paths, all
`0 leaks for 0 total leaked bytes`, leaks-exit 0. Direct (unwrapped)
CLI exits sane: enc 0/0/0, dec good 0, dec trunc/empty 10 (clean
refusal); leaks exit does NOT propagate target code, so refusal-path
frees ARE covered in-process here (R2's inspection-only gap closed).
Logs: r3work/cli-logs/*.log.

Stage-2 totals: 20 raw leaks, 0 library; 33/34 unit bins + smoke
driver + 10 CLI paths at absolute zero. No finding filed.

## Stage 3 — SOAK + H4-FOCUS (status: DONE)

H4-FOCUS (h4focus-r3.c throwaway, NOT a port change; white-box #includes
M38 dec TU + black-box public API; ASan+plain twins, 0 warnings):
- W1 b8-sweep: 4096 gate calls (b8 0..255 x N 0..7 x t11 0/1, sig base
  L0[4..6]=02/00/01, 51-shape, dc=0, any_huf=1): 4080 OK / 16 FAIL.
  FAIL cells EXACTLY: keyed (N=1,t11=0,b8=00) + b8==02 fall-through on
  all (N,t11) EXCEPT (1,0) (downstream accepts only N=1/no-t11 there).
  spec_bad=0 (keyed cell FAILs as H4 comment specifies). Every (N,t11)
  cell flips verdict across b8 — full gate discrimination, no crash.
- W2 near-miss b8 pairs: 2048 random-head configs x b8 {00,01,02,04,06,
  FF} = 12288 calls; flips=2048 (b8=02 fall-through refuses ~all random
  configs while b8=00/06 SKIP), fail00_only=1 (single config where keyed
  refusal fires while b8=02 accepts — gate discriminates).
- W3 edges: L0 len 7/8 -> OK (early return), len 10 N=1 b8=00 -> FAIL;
  NULL/empty lane 1..7 -> OK (fail-open); guards NULL/nohuf/dc1 -> OK;
  4 non-sig triples -> OK (pre-H4 branch); keyed 09-run N=1 -> OK.
- W4 random gate fuzz: 200000 calls (51/59/75/other shapes, random
  bytes/heads, dc/any_huf dice), 0 FAIL (sig triple rare at random).
  W-TOTAL: 216402 gate calls, exit 0, 0 sanitizer hits.
- B black-box: 2 vendored COMP frames (27 B, tag 01); offset sweeps
  0..31 x 256 (16384 mutants) + 50000 low-offset (1-3 B @ 0..16)
  random mutants; 63824 mutants, 2913 acc / 60911 ref, exit 0,
  0 sanitizer hits.
- Plain twin under leaks: identical counts (216402 / 63824 / H4DONE),
  `0 leaks for 0 total leaked bytes`, exit 0.
- Logs: h4focus-asan2.log, h4focus-leak.log.
- GAP (wall): exact R7R1-29 vectors live in merge-lane m38work +
  impldec-lane u7_work (both out-of-wall); NOT fed byte-exact. H4
  white-box (direct gate, all b8 x N x t11) + black-box low-offset
  fuzz above is the in-wall substitute. No sanitizer signal anywhere.

SOAK (status: DONE — 5 fresh seeds x 120 s = 600 s wall, fuzzdec-r3
under ASan+UBSan, all legs exit 0):

| leg | seed | iters | acc/ref | RT-ok | maxds | anom |
|---|---|---|---|---|---|---|
| 1 | 0xA5A5A501 | 20,560,896 | 7.12M/13.45M | 321,264 | 3137404928 | 0 |
| 2 | 0x5EED1234 | 21,454,848 | 7.43M/14.03M | 335,232 | 3657465856 | 0 |
| 3 | 0xDEADBEEF | 14,384,128 | 4.98M/9.41M | 224,752 | 2617278464 | 0 |
| 4 | 0x12345678 | 15,855,616 | 5.49M/10.37M | 247,744 | 2449506304 | 0 |
| 5 | 0xABCDEF01 | 18,292,736 | 6.33M/11.96M | 285,824 | 3187703808 | 0 |

Totals: 90,548,224 decode iters + 1,414,816 roundtrips; 0 crashes,
0 hangs, 0 sanitizer hits, 0 RT-mismatches (grep RT-MISMATCH|Sanitizer|
runtime error|ERROR = 0 over all 5 logs). Throughput dip legs 3-4 =
host load (soak overlapped H4 build/run on same host), not
input-driven. Logs: r3work/soak-r3-{1..5}.log. R1+R2+R3 combined:
207.2M decode iters, 3.24M roundtrips, all clean.

## Stage 4 — F1-NOTE (status: DONE)

R3 finding set: EMPTY (0 library leaks, 0 soak anomalies over 90.5M
iters, 0 H4-focus anomalies over 216K gate calls + 64K mutants,
ASan unit EXACT 933/0). Mapping vacuous, same as R1/R2:
- F1 (encoder lazy-const boundaries, per R2 §4 summary): no finding
  maps; owed re-triage resolves NO-NEW-EVIDENCE — record stands.
  (gapf1 record itself NOT re-read this round: wall.)
- No same/new distinction arises; nothing filed anywhere.

## Verdict: CLEAN (M38)

M38 port (dec 70901 B sha 549d27ab... / enc 206343 B) shows zero
library findings across: leaks sweep (34 unit bins + 1232-input smoke
driver + 10 CLI paths incl. refusal exits + H4 twin — all 0 library
leaks); 90.5M-iter / 600 s soak + 1.41M roundtrips, 0 anomalies;
H4 white-box (216402 direct gate calls: full b8 x N x t11 sweep +
2048 near-miss pairs + edges + 200K random) + black-box (63824
low-offset mutants), 0 anomalies, gate verdict shape exactly as H4
comment specifies (keyed cell FAILs, spec_bad=0); ASan unit battery
EXACT 933/0/21/6. R1+R2+R3 combined: 207.2M decode iters, 3.24M
roundtrips, all clean. R2's "HEAD needs own round" gap now closed.

Gaps (owed, not covered):
- R7R1-29 byte-exact vectors NOT fed (live in merge-lane m38work +
  impldec-lane u7_work, both out-of-wall); substituted by H4 direct
  gate sweep (all b8/N/t11) + near-miss pairs + low-offset fuzz.
- Grammar spot NOT re-run at M38 (R2 method leg; brief scoped H4
  focus instead).
- Oracle-linked smoke under sanitizers NOT re-run at M38 (R2 closed
  it for M36; brief scoped it out).
- Full battery tier under sanitizers NOT run (carried from R2).
- Per-invocation CLI leaks under battery NOT run (carried; refusal
  exit-10 paths now covered in-process — partial close).
- LSan unavailable on Darwin (carried; leaks-tool reachability blind
  spot as in R2 — low risk: lib stateless, enc zero-malloc).
- Fuzz still time-bounded overall (R1 ~200 s + R2 600 s + R3 600 s).
- portrepo untouched (reads only; all R3 artifacts in
  tmp/sanitizer/r3work/); no commits.
