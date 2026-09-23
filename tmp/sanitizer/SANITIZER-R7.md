# SANITIZER-R7 — merged-tree sanitizer re-round (EXEC; closes M39 gap B6)

Wall: sibling ONLY. Reads: tmp/sanitizer/SANITIZER-R6.md (R6
basis + gaps) + tmp/merge/M39-LOG.md (merged tree) +
MAILBOX.md tail (#97 L4458-4504, file ends L4504).
FORBIDDEN untouched (no LZMESH contact). No commits.
Style: terse fragments.

Status: EXEC-COMPLETE. Leg-set B (R6 §4b) on post-M39 merged
tree. R4-CLEAN (lane-enc pack9-state, sha1-29b69ff9) STANDS
as lane-state; merged-tree sanitizer now DIRECT (this file),
no longer cited via lane-state. M39-B6 CLOSED.

## 0. DUT re-pin (own, inherits nothing blind)

- tmp/portrepo/src/lzmesh_enc.c: 262577B / 7413L,
  sha1 29b69ff97549229a9c15e2bd66d95515cfe1e0eb,
  sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59,
  cmp-IDENTICAL vs r4work/enc_r4.c (frozen pack9-state).
  M39 B0 pins reproduced EXACT on merged bytes.
- tmp/portrepo/src/lzmesh_dec.c: 70901B / 1928L,
  sha256 549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3
  = M38 freeze EXACT (DEC intact at R7 start).
- Staged DUT: r7build/tree/src/lzmesh_enc.c cmp-IDENTICAL vs
  frozen (STAGE-CMP-IDENTICAL) + sha256 re-pinned post-copy.
- G7-N/A per R6 §4b (merged DUT is its own pin); bonus fact:
  merged bytes == frozen pack9 bytes exactly, so leg-set A/B
  DUTs coincide byte-wise this round (parity automatic, still
  measured not assumed).
- Compiler: Apple clang 21.0.0 (clang-2100.3.34.2),
  arm64-apple-darwin27.0.0.

## 1. L0 build (ASan+UBSan, warnings?)

- Flags: -O1 -g -fno-omit-frame-pointer -std=c11 -Wall
  -Wextra -Iinclude -fsanitize=address,undefined
  -fno-sanitize-recover=all. Runtime: ASAN_OPTIONS=
  abort_on_error=1:detect_leaks=0, UBSAN_OPTIONS=
  print_stacktrace=1:halt_on_error=1 (R3/R4 method carried).
- Built in r7build/tree/ (full portrepo copy; portrepo src
  NEVER written — newest portrepo src artifact still M39
  17:09, all R7 writes 17:11+ under r7build/r7logs):
  liblzmesh.a + port_cli + 34 unit binaries. Exit 0.
- Warnings: ZERO (build-asan.log 718B, grep warnings = 0).
- Fuzz harness rebuilt on merged enc: r7build/fuzz_r7 from
  fuzzenc_r7.c (copy, cmp-clean vs r4work/fuzzenc_r4.c) +
  staged merged enc + PORT public header (merged-tree
  canonical; R4 used pack7 shim header — same enc bytes,
  header differs by design per M39 C3). Exit 0, 0 warnings
  (build-fuzz.log empty). First attempt with -Ishim alone
  failed (lzmesh.h not found for this TU shape) — recorded,
  corrected to port header, never ground through.
- Enc-0-warning bar: MET on merged tree under sanitizers.

## 2. Suites under sanitizers (counts? findings?)

- Unit: make unit exit-0, 34 bins,
  pass=934 fail=0 xfail=20 xpass=6, 0 FAIL lines,
  0 sanitizer reports (unit-asan.log). EXACT vs M39
  post-merge 934/0/20/6 (no flip in either direction).
- Selftest: OK (loopback 1232 + sabotage FAIL-as-expected;
  codec-free, run for completeness).
- Smoke: make smoke exit-0, verdict PASS, 1232 cells,
  0 fail_cells, buckets {}, findings 0 lines, 236.1s
  (3m56 wall under ASan vs 108.8s native M39).
  0 sanitizer hits in console log. Matches M39 post
  1232/0 exactly.
- B-contam (R6 §4b): 0 DEC rows in smoke findings
  (decode-0 confirmatory GREEN — no contamination flag).
  Dec TU additionally linked into all 34 unit binaries +
  port_cli + smoke — all green under ASan+UBSan.
- B-diff (R6 §4b): VACUOUS-green. Merged bytes ==
  R4 DUT bytes exactly (zero delta, §0), so no
  merge-touched emission regions exist to scope;
  full-parity fuzz (§3) covers the DUT instead.
  Never claimed as diff-scoped.

## 3. Fuzz allocation (execs? crashes?)

- Harness: PRESENT (r4work/fuzzenc_r4.c + 7 seed hex).
  Seeds line all legs: 510,510,22,512,512,512,512
  (same shape as R4 legs).
- Harness property FOUND (recorded, remediated): seed
  low bit IGNORED — pairs (2k,2k+1) produce byte-identical
  FUZZDONE lines (probe: 12 seeds x 5K = 60K execs, 0 anom).
  First legs 2/4 (seeds 5/7) duplicated legs 1/3 streams;
  REDONE with distinct even seeds. No silent double-count:
  dup runs kept in total, excluded from distinct-stream.
- Final 4 legs x 400K mixed (seeds 4/8/6/10), all exit-0:
  - leg1 seed4: acc=97689 refused=101925 raw=67807
    comp=29721 solve=20190/200386 anom=0 (~55s)
  - leg2 seed8: acc=97965 refused=101995 raw=67989
    comp=29791 solve=20352/200040 anom=0
  - leg3 seed6: acc=97358 refused=102170 raw=67748
    comp=29419 solve=20380/200472 anom=0
  - leg4 seed10: acc=97713 refused=102674 raw=67958
    comp=29592 solve=20419/199613 anom=0
- Totals: 1.6M distinct-stream execs + 800K dup-stream
  (superseded seeds 5/7, ran clean) + 60K probes = 2.46M
  execs. Crashes 0, anom 0, sanitizer reports 0.
- Parity vs R4 legs: same shape (400K, anom=0, exit-0);
  counts differ leg-to-leg (distinct seeds by construction
  + unknown R4 seed picks — parity is bar-level, never
  count-identical; no leg greens here that reds on R4).

## 4. Findings

- Sanitizer-hit set: EMPTY (0 ASan + 0 UBSan across unit
  34 bins + smoke 1232 cells + 2.46M fuzz execs +
  0-warning builds). Map-then-record: expectation
  re-checked against logs, never assumed.
- NO-NEW-EVIDENCE: set stayed empty (this round only;
  carries no verdict beyond merged-tree sanitizer bar).
- Non-findings recorded (not hits): seed-pair collapse
  (§3, harness property + remediated); -Ishim first-attempt
  failure (§1, corrected same turn); dup-stream 800K
  (counted honestly, not as distinct coverage).

## 5. Gaps update (R6 §2, merged-tree lens)

- G1 goldens-substituted: OPEN/CARRIED (wall not lifted
  per reads; no golden leg run here, nothing invented).
- G2 u34-generalization: OPEN, OUT-OF-SCOPE (unchanged).
- G3 time+scratch: time EXTENDED-here (unit+smoke+2.46M
  under sanitizers, all wall-clock logged); scratch leg
  STILL OWED (outside brief scope, rides next exec).
- G4 LSan-Darwin: OPEN/CARRIED (no Linux host; leaks via
  `leaks --atExit` twins NOT run — outside brief scope).
- G5 hash split: CLOSED-records (stands; this round
  re-pins BOTH algorithms explicitly, §0).
- G6 lane-untouched: HOLDS (portrepo mtime-proof §1;
  all artifacts r7build/r7logs).
- G7 lane-moved: N/A leg-set B (merged DUT own pin);
  byte-coincidence with frozen pack9 noted §0.
- M39-B6 merged-tree sanitizer re-round: CLOSED by this
  file (build + unit + selftest + smoke + 1.6M fuzz,
  0 hits, merged DUT pinned).
- R6 L2/L4/L5 (scratch/API-gates/leaks): NOT RUN (brief
  scoped 4 tasks: build + suites + fuzz + file). Owed
  legs ride R8/next-sanitizer, never claimed here.

## 6. Verdict

- Merged-tree sanitizer bar: GREEN (0 hits, 0 warnings,
  suite counts EXACT vs M39 post, 1.6M distinct fuzz
  execs anom-0, B-contam clean, B-diff vacuous-green).
- R4-CLEAN lane-state: STANDS (untouched, still cited
  ONLY with sha1-29b69ff9 per R6 cite rule).
- Merged-tree sanitizer: DIRECT from this file (never
  again via lane-state citation alone).
- Next: R6-owed legs (scratch/API-gates/leaks) + goldens
  if wall lifts ride next sanitizer exec; folds ride
  next verdict (G19 UP-pressure evidence, verdict owns
  grade).

READS: 3/3 hit (SANITIZER-R6, M39-LOG, MAILBOX tail #97).
Build-discovery via bash only (Makefile layout, harness
usage/seeds, log shapes — no record reads beyond allow).
Writes: this file + r7build/ (tree copy, fuzz_r7, seeds,
shim copy) + r7logs/ (build/unit/selftest/smoke/fuzz
logs). No LZMESH/ contact. No commits. No source edits.
