# PERFST2 — single-thread encode speed toward Apple parity

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfST2/wt/r`, branch
  `lanes/perfST2` off `7afc21cf3`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfST2/tmp-api-tmp/`
  (harness in `harness/`: bench.c ABBA port-vs-Apple/port-vs-port, corpus
  generated with census2 generators).
- Machine: Apple M5 Max (Darwin 27.2, 18 cpu), load 6-8 during measurement
  (other lanes active) — ABBA interleaving used throughout; absolute
  cross-run comparisons are indicative, interleaved ABBA is authoritative.
- Scope honored: no decoder changes, no API changes, no MT/stitch redesign,
  no detector threshold changes. ST = `LZMESH_MT_DISABLE=1` whole-stream
  path (`lzmesh_encode_whole`). Every change is byte-identical-output on
  the measured corpus (272 portenc files vs tip build, `diff -rq` clean)
  and on census2 (below).

## Baseline (tip, ST vs Apple, ABBA medians, 34 shapes-sizes x 4 levels)

Median port/Apple ns ratio per level over 34 cells (256K-16M):
e00 1.04x, e01 4.84x, e05 7.98x, e09 5.88x.
Worst cells (1M): runs e01 37.7x / e05 21.5x, inc e01 12.5x / e05 9.4x,
per7 e01 13.4x, mixed16M e05 30x (770ms vs 26ms — F1 fixpoint reparses).

## Profile (instrumented copy: per-want/per-emit timers + SIGPROF PC/line)

- General shapes (words/mixed/dense/sparse): `lzmesh_u37_parse` /
  `lzmesh_u37_parse_L5` dominates (52-73% of encode). Match extension is
  already NEON; cost is per-position hash/table/store work (inherent).
- runs: p11 want chain ~4.9ms/1M (u19 1.46ms, u18/u33/u35m6 0.74ms ea,
  u21/u23/u27/runs14 0.25ms ea) + build entry owned/reclaim chain repeats
  the same want chain (~4.9ms of build_pre 7ms).
- inc e01: `lzmesh_h6_has_visible_fresh6` 10.8ms/1M (72% of encode):
  query+insert = two probe walks + two key hashes per position.
- inc e05/e09: `p14_u37_try` pays the full u37 build TWICE (fast build,
  then `lzmesh_u37_want`'s NULL-dst rebuild) because the first build
  declines at est keep-gates.
- mixed e05: post-parse F1 fixpoint up to 24 iterations (wa103), each a
  full reparse+split+probe+score (~30ms/iter at 16M). Iteration count is
  semantic (fixed point picked by keep-best) — not touched.
- per7: u12 period scan byte-loop 260us/1M in want + again in emit.

## Changes (all in port/src/lzmesh_enc.c, semantics-preserving)

1. **period_range via memcmp** — identical predicate, SIMD scan.
   per7 e01/e05/e09: +92% (507us -> 40us at 1M; now 0.56x Apple, i.e.
   faster than Apple). Also speeds every period probe in wants/owned.
2. **h6 fresh6 fused probe** — query+insert in one walk, one hash
   (word load for key6). inc e01 fresh6 scan 10.8ms -> 5.0ms/1M.
3. **p14 est-decline shortcut** — capture decl kind from the failed
   fast build (new TLS `lzmesh_u37_decline_kind`, set at dst-independent
   decline sites in build tail + h3_multi measure declines); when the
   NULL-dst rebuild is proven to decline identically, replicate want()'s
   exact tail (floor/flag/u36/u36m wants, level-5 u35 trio) without the
   second full build. inc e05 +39-43%, e09 +40-51%, e01 (4M) +45% ABBA.
4. **Window memo** (`lzm_win`, TLS, scoped to one encode_whole call,
   save/restored): pure (src,size,level) predicates memoized —
   u12/u18 period, u19 gate, e2 outlier, wants (u12/u15/u18/u19/u38/
   u21/i3/u23/u27/u33/u35m6/u35m/u35, g1_take/viable), owned, three
   u37 reclaims, u29/u30/u32 trio. The build-entry reclaim chain now
   reuses p11_arm's verdicts instead of rescanning. runs e01:
   12.0ms -> 2.8ms. Inactive outside encode_whole (MT chunk/stitch
   contexts call impls directly; chunk whole-encodes get their own
   per-chunk window — verified MT(w1) bytes identical to tip).
5. **Word-parallel run-end** (`lzmesh_run_end`, SWAR broadcast compare)
   applied to 41 run-scan loops in u21/u23/u27/u29/u30/u32 layouts+emits
   and runs14_scan, plus run-stepping rewrites of u19_gate, u19_layout,
   and owned's seen-scan. runs e01: 2.8ms -> 1.2ms; sparse e01 total
   +44% vs tip.
6. **tk_init asserts removed** — the 5 CCB-U03 range asserts ran per
   token (no NDEBUG in shipped builds); ranges proven at callers.
   words/dense/mixed +2-5% ABBA.

## Results (ABBA, tip vs new, interleaved medians)

Full 34x4 manifest, ABBA rounds=1 (12 samples/cell/binary):
e00 +3.7% mean (+3.7 median), e01 +30.7% (+19.7), e05 +30.2% (+18.4),
e09 +31.6% (+19.3). Per-shape means (e01): per7 +96%, runs +87%,
inc +40%, sparse +27%, dense4 +21%, pool +20%, per64k +3%,
words -8%, mixed -12% (rounds=1 under load 6-8; dedicated rounds=2
subset ABBA for words/mixed/dense gave words +2..+5%, mixed +4..+10%,
dense +5..+17% — treat full-run words/mixed cells as noise-dominated,
no mechanism in these changes slows them beyond wrapper checks).

Final vs Apple (same method/params as baseline, ST):
median port/Apple e00 1.02x (was 1.04), e01 3.54x (4.84), e05 4.49x
(7.98), e09 3.81x (5.88); means e01 4.00x (9.27), e05 5.53x (10.19),
e09 4.00x (7.55). Per-shape 1M now: per7 0.56x/0.56x/0.31x (e01/e05/e09),
runs 4.0x/4.5x/4.2x (was 38/22/21x), inc 8.9x/4.7x/3.6x (was 12.5/9.4/6.7x),
sparse 3.4x/4.9x/4.1x (was 5.1/7.6/5.7x), words ~3.7x/3.5x/2.9x (unchanged,
parse-bound), dense4 ~2.3x/3.1x/2.8x (unchanged), mixed ~5x (16M e05 still
31.5x — fixpoint-bound, see dead ends), per64k e01 15.5x (noise cell;
ABBA gain +3% mean).

## Gates

- census2 full (its own driver rebuilt from WT sources, --full vs live
  Apple): **564 cells, viols=0, dualfail=0, fullfail=0**.
- `make test`: ROOT-TEST-GREEN (full unit suite + CLI smoke).
- Byte-identity vs tip build: ST corpus 272/272 portenc identical;
  MT workers=1 corpus identical tip-vs-new; workers 1v8 and 1vdefault
  identical (whole corpus manifest).
- ASan: full-corpus dump (ST + MT-default builds, -fsanitize=address)
  clean, output identical to optimized build.

## Dead ends (measured, not landed)

- Parse core (L1/L5): extension already NEON; remaining cost is
  per-position hash multiply + 3 table stores + vis RMW for every
  visited/skipped literal — no identical-output shortcut found short
  of finder redesign (out of scope). tk_init stores/fields likewise.
- F1 fixpoint iteration count (mixed e05 16M = 31.5x Apple): cap is
  semantic (wa103 keep-best over 24 iterations); cutting it changes
  bytes on converging cells. Left alone per byte-identical mandate.
- p27 online parse declines on inc e05 then stock parse repeats the
  work (online ~40% of first-build time): skipping online when it
  would decline needs an exact predictor tied to its internal est
  gates; not landed (risk of byte drift where online succeeds).
- e00 lit-HUF emit (`r2_emit_write` 70% of e00 words time): sequential
  bitwriter loop; no safe vectorization found.
- h3_split/probe memoization across fixpoint iterations: probe results
  for unchanged blocks are identical, but block token ranges mutate
  between iterations (split mutates litruns in place); a sound key
  needs a full-range hash whose cost approaches the probe saving.

## Remaining gap (honest)

ST encode is still ~3.5-4.5x Apple median at e01/e05/e09 on parse-bound
shapes (words/dense/mixed), ~4x on runs/sparse/inc(e09). The wins above
remove detector/redundancy overhead (wants, reclaims, double builds,
byte scans); the residual is the general parse+Huffman core itself.
