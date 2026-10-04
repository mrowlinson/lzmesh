# LANE-R20-TL9 (hunter, flagship tL9e; DRAFT — Air + verdict pending)

- base: lanes/lane-4 @b1998617f (R19 land, 0 ships, H9 tip enc 3fec8aa3).
  lane branch lanes/r20-tL9, worktree wt-r20-tL9. style: caveman.
- vehicle: T2-ALLOCCACHE (enc e4940491; was 26f8cf67 inline): __thread 64-slot
  best-fit free-list (malloc/free renamed mid-file; calloc/realloc real;
  t2 fns NOINLINE — inline bloat +6241 lines poisoned PGO on L9e, see Air).
  66-line pure insert + 2 attributes.
  mechanism: skip malloc-freelist + residual mmap/munmap churn (22/28 calls).
  sys-time bed (text-256k L9, n=200 x3): stime -14.7us/rep (-0.4% enc, all 3
  paired runs negative); utime wash. best-fit 95% hits (first-fit 41% killed).
- kills (with cause): T1-GENBIT (1-bit alias theory; warmth kills ALL skip
  variants: SLC-cold ~200-400us > 140us wall; P10-accepted restored) |
  T1-ASYNC (same warmth) | first-fit cache (41% hits) | cold-outline
  (call-clobber + 928B frame, unbuilt) | flood re-hunt (R17 FORMAL covers
  input-classifier: (n,distinct) no-separator) | SIMD/peek/emit/lo-skip/
  bestcall per memo FORMAL (all CLOSED/confirmed).
- bytes (FINAL noinline e4940491): units x2 IDENTICAL-base (1076/6/0 default
  + TRUE-scalar, PASS+XFAIL diffs empty; base total 1082, brief 1083 stale) |
  smoke 1232/0 PASS
  (oracle) | FULL2 12784/0 + HOLD2 3008/0 + FRESH2 3008/0 PASS (base-vs-tree)
  | bench corpus 12/12 md5 MATCH (3 corpus x e00/e01/e05/e09). d77 57904/0
  PASS on inline 26f8cf67 only (attribute-only delta; R18-D24 moot precedent;
  re-gate on merge). supersedes: inline-vehicle chain (units x2, smoke x2,
  FULL/HOLD/FRESH, all PASS). evidence port/results/r20tL9-{full,hold,fresh,
  smoke}-ni.json (+ inline set, d77).
- -S (FINAL noinline): file 76994 tip / 83235 inline -> 77452; parse fn
  19230 tip / 22361 inline -> 19238; ld/st/br IDENTICAL 2745/1186/1020;
  bl 332 -> 335 = free(x27) -> t2_free(x30) swap (per-call teardown, loop
  untouched); frame 928 = tip. PASS (layout-pure vs tip).
- Air: prescreen-1 (inline T2+PGO 26f8cf67, n=6): PGO-IDENT 12/12,
  base/new warn0, pgo warn2 (known out-of-date artifact, byte-identical R19),
  0 SEP-slower, BUT tL9e +0.3% OV (expected +4.4; tL1e +11.0/tL5e +3.7 SEP =>
  PGO active, T2 drags L9e under PGO). fix tried: noinline (83235->77452
  lines). prescreen-2 (noinline e4940491, n=6): PGO-IDENT 12/12, 4 SEP all
  opt-faster (tL1e +11.1/tL5e +4.0/tL5d +5.0/tL9d +5.3), 20 OV, 0 slower, tL9e
  +0.8% OV (87.50->88.25). noinline FAILED to recover (0.3->0.8, need ~4).
  root cause: TU-local codegen perturbation vs PGO inline budget (unproven
  variant: separate-TU; NOT pursued: fixed ceiling +4.4 < 5 anyway).
- stack math (KILLED): T2 +0.4 (sys-time 3/3) + PGO +4.0 SEP (R20-matrix n=70)
  = +4.4 predicted < 5 bar; measured +0.8 OV (PGO interaction). no gate n=35
  (prescreen decisive). layout gate: NOT run (no ship claim).
- verdict: HOLD (bank T2 e4940491; tree == base + T2 + evidence). bank value:
  +0.4% stime micro, 0-risk, PGO-stackable IF interaction solved (separate-TU
  lead for R21). PGO-ship policy still needs land/owner ruling (moot R20:
  stack below bar regardless). L5-neutrality HELD (tL5e +4.0 SEP in both
  prescreens; T2 touches no L5 hot path; 0 slower anywhere).
- pp conventions (prescreen-2 flagship tL9e, n=6 OV): rel-uplift +0.9pts
  (87.50->88.25) + gap-share +0.1pp (gap -61.2% -> -61.1% vs apple ~226.7).
  below-bar evidence, not a ship claim.
- R21 carries: separate-TU T2 (layout-pure PGO test) | backup micros g1/radix
  (<=0.3% each, parked) | E3 stays banked (no regime change) | P10-accepted
  stands (warmth) | flood/SIMD/peek/emit/lo-skip/bestcall all CLOSED (memo).
- evidence: NVME waves/r20-tL9/ (census, genbit, allocache, spill, unitbase,
  bytes-t2, bytes-tree, pass/xf diffs, unit logs) + port/bench/air/r20tL9-stack/
  (enc-base/new, r20ab-stack.sh, ab1/ + ab2/ text) + port/results/r20tL9-*.json
  + this record. remote prescreen cleaned (binaries rm'd).
- consumes: all R20 drops/answers/dispatch/msgs this run (see heartbeats).
