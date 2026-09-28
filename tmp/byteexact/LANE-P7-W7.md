# LANE-P7-W7 — u37_owned memoize + fuse (W7)

STYLE: caveman. base 4d107cc0. branch lanes/p7-w7. worktree tmp/wt-p7-w7.

## 0. verdict

- CORRECTNESS: full gate green (below). TIMING: no separable uplift
  on pinned corpus (3x n=35, bands overlap / signs inconsistent);
  mechanism proven on owned-heavy input (+90%, 7/7 pairs).
- Ship reading: exact-micro (P3-N2 precedent) — byte-identical +
  hook + pins, ~0 on corpus, large on run/periodic-heavy inputs.
  Parent decides ship vs bed-only.

## 1. distributions (probe, BEFORE; base 4d107cc0, corpus x e00-e09, 12 enc)

- owned 6/enc, u12 14-16/enc, u18 10-12/enc, u19_runs 4-6/enc (FULL
  scans, 6.3MB re-scanned/12enc), u19_gate 8/enc — same (src,size).
- bytes/call: u12 7 (fail@byte1), u18 58, u19r FULL ~196KB avg,
  gate 1, ownloop 20 (fail-fast). Corpus cost = multiplicity.
- probe: tmp/p7-w7/probe/ (scratch, uncommitted; last-enc hist off-by-1
  noted, ratios unaffected).

## 2. change (port/src/lzmesh_enc.c + test_p7w7_memo.c)

- 1-entry (epoch,ptr,size) cache; epoch bumps 1st stmt lzmesh_encode
  (sole public encode entry; bench/CLI/tests all route through it).
  64-bit epoch, single-threaded (existing-statics precedent).
- u12/u18 miss: memcmp period scan (same pairs, first-p order: exact).
- runs miss: raw u19_runs scan, fill (k,mn). gate: runs-hit derives
  predicate (edges 0/1/>MAX false both sides); miss runs raw
  fail-fast, pass harvests exact (k,mn). Outs untouched on 0.
- owned: verdict memo; miss = cached periods + fused tail (1 pass:
  gate-pred + runs/maxr/fresh interleaved, stock statements verbatim;
  early exit repeat&&shortrun -> 0; end fills runs memo if size<=MAX).
- stock bodies verbatim under LZMESH_P7W7_FAST=0 (P3-N1 hook
  precedent); raw u12/u18/runs/gate fns UNTOUCHED (tests link them).
- sites routed: u12 x11, u18 x9, runs x10, gate x3 (owned via
  dispatcher; reclaim harvests u18 memo).
- BUGFOUND+F fixed in-lane: routing script rewrote the 4 FAST=0
  fallbacks into self-recursion (tail-jump spin, no crash). Caught by
  ON/OFF smoke hanging (sample(1) leaf in p7w7_u12). Fix: raw calls
  restored; final raw-call inventory audited (4 defs + 4 fallbacks +
  2 miss-computes + 3 stock = 13, all intended). All evidence below
  re-run on fixed source.

## 3. equivalence proof

- construction: sec2 (decision order + gate precedence preserved).
- fuzz stock-vs-fast (pinned PRNG; edges/periods p2-64 exact+nearmiss/
  runchains/RMIN-maxr edges/noise): 61628 checks 0 fails (scratch).
- ON==OFF ident: 12/12 corpus cells, sizes match base (sec4).
- FAST=0 full unit: exit 0, 0 fails (stock path green independently).
- committed pins: test_p7w7_memo.c, 84 base-4d107cc0 fixtures, 84/84
  in default + scalar + pgo + stock modes.
- battery full/hold/fresh + PGO-full setdiffs (sec4).

## 4. correctness evidence (final source, bases never re-run)

- unit default: exit 0, fail 0, 6 XFAIL (unit-default.log).
- unit scalar (scratch-copy build, same source): exit 0, fail 0,
  6 XFAIL, 0 warnings (unit-scalar.log).
- unit pgo: exit 0, fail 0 incl p7w7 84/84 (unit-pgo.log).
- unit stock (FAST=0): exit 0, fail 0, 6 XFAIL (unit-stock.log).
- ON==OFF: 12/12 IDENT (mixed 87875/34181/32799/32708,
  text 138269/82232/79704/79169, zeros 79/27/27/27).
- battery full: 12784 cells, 0 rows, findings cmp-identical (0 NEW).
- battery hold: 3008 cells, 0 rows, cmp-identical (0 NEW).
- battery fresh: 3008 cells, EXACT same 5 ENC_DIFF rows + vectors
  diff-r IDENTICAL (0 NEW).
- PGO-binary full: 12784 cells, cmp-identical vs pgo-full base (0 NEW).
- build: 0 warnings default + scalar; pgo 1 known port_cli.c profile
  warning (documented P5 precedent; enc.c clean).

## 5. bench n=35 (interleaved, pinned corpus md5 = P4 pins)

- committed: bench_cmp.txt + bench/{bbase,bnew}/run1-5.tsv (final src).
- e05 enc medians: text-L5 +14.2% (4.76 vs 4.17), mixed-L5 +10.4%
  (11.92 vs 10.80) — bands fully overlap (text base 2.62-10.54 vs
  opt 2.57-10.61; box 3x-slow + 4x spreads, load 500+). NO CLAIM.
- runs 1+2 (pre-fix src, tighter bands, same taken path): e05
  text-L5 -1.2/-0.9, mixed-L5 -0.5 — ~0. Signs inconsistent run to
  run => corpus effect ~0, below box resolution.
- off-target: text-L0 -6.3/-5.7 (L0 never touches memo code: NCAP
  early-return; epoch bump only) = noise/alignment, noted.
- out-bytes: 24/24 keys identical.
- mechanism check (owned-heavy 262KB A-run + 1 flip, 7x interleave):
  base median 19ms vs new 10ms, 7/7 pairs new-faster (~+90%),
  outputs IDENT. W7 wins where owned work dominates; pinned corpus
  is fail-fast there (probe sec1).

## 6. repro (worktree)

```
git worktree add tmp/wt-p7-w7 -b lanes/p7-w7 4d107cc0
make -C port liblzmesh.a port_cli bench   # 0 warnings
./port/port_cli enc 0xE05 < in > fast; LZMESH_P7W7_FAST=0 ./port/port_cli enc 0xE05 < in > stock; cmp fast stock
make -C port unit && LZMESH_P7W7_FAST=0 make -C port unit
```

## 7. files

- port/src/lzmesh_enc.c: memo + fuse + hook (fix included).
- port/tests/unit/test_p7w7_memo.c: 84 pins.
- tmp/p7-w7/: bench TSVs+cmp, cmp.py, run_bench.sh, unit logs
  (default/scalar/pgo/stock), pgo-build.log,
  full/hold/fresh/pgofull summaries+findings (force-added).
- tmp/byteexact/LANE-P7-W7.md: this file.
- NOT committed: basebuild/, scalarbuild/, probe/, fresh vectors/
  (diff-r IDENTICAL), bench *.log, on/off.tmp.

## 8. APPLIED-HINTS

- none (own probe + source reads only).
