# LANE-P4-N3 — run-split scans: scalar fail-fast (NO NEON)

STYLE: caveman. base dd4517a1. branch lanes/p4-n3. worktree tmp/wt-p4-n3.
JOB: memo N3 (lzmesh_u37_owned ~enc:12870, 15.1% e05).

## 0. verdict

- PASS all gates. Scalar fail-fast, zero NEON (distribution-killed,
  sec3). Byte-exact: FULL 12784 0 NEW, hold 3008 0 NEW, fresh EXACT-5
  (rows+vectors byte-identical); unit green both modes, 0 warnings.
- Bench n=35 medians (interleaved, loaded box; abs depressed, rel
  valid): enc text L1 +35.4 / L5 +16.7 / L9 +10.5, mixed L1 +42.9 /
  L5 +19.2 / L9 +23.3 (ALL 6 scan cells lift); controls ~0: e00
  -7.1/-0.5 (overlap), zeros-enc floor noise, dec +-noise (dec.c
  UNTOUCHED, bands span 3-10x). Bands overlap under load; direction
  6/6 + mechanism (5.6MB->2.0MB scans) + ~0 controls = real.
- e05 enc median (brief's uplift cell): text +16.7%, mixed +19.2%.

## 1. fun:line at base (verified, dd4517a1)

- lzmesh_u37_owned port/src/lzmesh_enc.c:13064 (memo said 12870: stale).
- lzmesh_u19_runs :3061. lzmesh_u19_want :3158. lzmesh_u27_layout :4310.
- Ownership kept: edits ONLY in u19_gate(NEW, adjacent to u19_runs),
  u19_layout, u19_want, u19_emit, u37_owned. u19_runs source UNTOUCHED
  (sibling-owned u29/u30/u32 call sites safe). u27 UNTOUCHED (sec3).

## 2. distributions FIRST (bench corpus, TEMP probes, committed)

Method: TEMP N3LOG probes (stats.patch, reverted before final diff),
port_cli_stats enc x 3 corpora x 4 levels. Raw: tmp/p4-n3/stats/
sweep-*.log + caller-*.log; summary: dist.txt; tool: analyze.py.

- 128/128 calls in 64K-256K bin (full-input scans; DS_MAX=2G).
- e00 + zeros-64k (all levels): ZERO scan calls (early u9 path).
- text/mixed e01: U19x12 OWNEDx6 U27x2. e05/e09: U19x14 OWNEDx6 U27x2.
- U19: ALL same (ptr,size) per encode (maxrepeat 12-14, distinct 1);
  k=258460/73657, mn=1, fb=1, fs=1 on EVERY call. Predicate
  (k>=2 && mn>=3) decidable at byte 2; full 131-262KB rescans x12-14.
- OWNED: ALL exit=scan, pred=0 via fresh=0 at fr=9 (text) / fr=31
  (mixed); r3=2; maxr=2/1675. Loop runs 131-262K iters, decided <32B.
- U27: ALL exit=trail after full run-split; it=258460/73657,
  nl=0/97, maxr=2/1675. runs~=bytes (mean run 1.01-1.78).
- Attribution/encode: U19 = 6x owned + 2x u19_want + 2x u29 + 2x u30
  + 2x u32 (e01: no u30); OWNED = 3x u37_build + 2x u37_want +
  1x u37_emit; U27 = 2x u27_want.
- Gate-pass rate on bench: 0% (all mn=1). 100% of in-scope scan
  bytes fail-fast-able.

## 3. why NO NEON (N2 lesson applied)

- owned/u19-gate fail-fast kills ~100% on bench: nothing left to
  vectorize (NEON cannot beat a 2-byte exit).
- Remaining exact scans (u29/u30/u32, out of scope) + u27 are
  textlike boundaries~=bytes: per-run scalar work dominates, NEON
  16B boundary-find ~= scalar speed (same structural kill as N2's
  98% n<16). Measured, not assumed.
- u27: runs~=bytes (sec2) -> NEON gain ~0; no early exit exists
  (trail/feat need full scan). LEFT UNCHANGED, documented.

## 4. shipped (scalar restructure, owned paths only)

- NEW lzmesh_u19_gate(src,size,&k,&mn): predicate (k>=2&&mn>=RMIN),
  fail-fast at first short-run close; fills EXACT (k,mn) on pass
  (u19_runs' identical counter statements). NULL outs allowed.
- u19_layout: gate-first (was runs+predicate).
- u19_want: gate-first; blocked-check reuses gate-filled exact
  (kills 2nd full runs scan; re-walk loop VERBATIM).
- u19_emit: gate-first in blocked-check (kills full runs scan on
  fail; re-walk VERBATIM on pass).
- u37_owned: gate call (was runs+predicate); scan loop: i=0 unrolled
  + return-0 at first repeat head (fresh=0 decides pred=0).
- Scan bytes/encode text-e05: 5.6MB -> ~2.0MB (-64%; remainder =
  out-of-scope u29/u30/u32 gates + u27, flagged for sibling lanes).

## 5. equivalence (MED byte-risk: predicates feed byteexact branches)

- Gate: mn<RMIN iff some run closes short (fail path exact); else
  counters identical to u19_runs (pass fill exact). Predicate ==
  `runs>=2 && mn>=RMIN` on ALL inputs, by construction.
- owned fresh-exit: pred = runs>=3 && fresh && maxr<64; fresh=0
  implies pred false; locals unused after. i=0 unroll: same
  (runs,cur,seen) state as original first iteration. Tail arrival
  implies fresh.
- Blocked reuse: gate-pass implies (kk,mm) equal the removed
  runs-call values; re-walk textually unchanged.
- Differential: port/tests/unit/test_p4n3_gate.c — gate vs runs on
  edges (NULL/0/1/2/RMIN/k/block/tail) + 1000 pinned-PRNG cases
  (run/byte/wide fuzz); fail-path out-clobber + NULL-outs forms.
  9/9 PASS both modes.
- Full battery + holdout + fresh gate below.

## 6. gates (rerun first-hand on lane tree)

- unit default: exit 0, 0 warnings, 0 FAIL (XFAIL-only), gate 9/9.
- unit LZMESH_SCALAR=1: exit 0, 0 warnings, 0 FAIL, gate 9/9.
- build (lib+cli+bench, both unit builds): 0 warnings.
- full 17/0: 12784 cells 0 fail PASS (760s). findings 0B = base.
- hold 4/17: 3008 cells 0 fail PASS (436s). findings 0B = base.
- fresh 4/21: 3008 cells 5 ENC_DIFF (244s). rows byte-identical
  (cmp) + vectors/ diff -r -q IDENTICAL vs verify-p3 base.
- bench out-bytes: base-vs-new key sets 24/24, 0 diffs.
- diff scope: port/src/lzmesh_enc.c ONLY (+1 unit test). dec.c,
  Makefile untouched.

## 7. evidence on branch (force-added, tmp/ ignored)

- tmp/p4-n3/stats/{stats.patch,sweep-*.log,caller-*.log,dist.txt,
  analyze.py} (method+distributions; binaries/objs NOT committed)
- tmp/p4-n3/{full,hold,fresh}/{summary,findings}
- tmp/p4-n3/bench/{bbase,bnew}/run{1..5}.tsv + bench_cmp.txt +
  cmp.py + run_bench.sh
- tmp/p4-n3/unit-{default,scalar}.log + build-default.log
- this file: tmp/byteexact/LANE-P4-N3.md
- NOT committed: basebuild/ (regen: git archive dd4517a1 port),
  stats binaries.

## 8. provenance

- date: 2026-09-28. cleanroom: black-box timing + own probes only.
- follow-ups for sibling lanes (NOT this lane): convert u29/u30/u32
  u19_runs gates (6 full scans/encode) to u19_gate; u27 needs a
  cheaper pre-gate or call-site reorder (runs~=bytes kills SIMD).
