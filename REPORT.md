# RAMWAESC — wa103_score esc buffers sized by need

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramWaEsc/wt/r`, branch
  `lanes/ramWaEsc` off `c39d67129` (ramIncSnap merge). Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramWaEsc/tmp-api-tmp/`
  (`work/`: tracker/bench2/batch harnesses, regen census2+inc-bed inputs,
  base/new builds, `results/` raw logs).
- Scope: `port/src/lzmesh_enc.c` wa103 scoring esc allocations only
  (+62/−39). No API changes; `lzmesh_encode_scratch_size_ex` bound
  unchanged (peaks only decreased).

## Result (numbers first)

Tracker peak = steady live malloc bytes (peak incl. realloc transient),
NULL scratch, one process per cell, ST (`LZMESH_MT_DISABLE=1`), ramHWM
method. Base peaks reproduce ramIncSnap's shipped values exactly
(inc16M e05 57,854,083; e01 45,081,588; e09 55,549,603), validating the
tracker. Base → new:

| cell | base peak | new peak | delta |
|---|---|---|---|
| inc16M e05 | 57,854,083 | 41,980,614 | **−27.4%** |
| inc16M e01 | 45,081,588 | 45,081,588 | 0.0% (wa103 not engaged) |
| inc16M e09 | 55,549,603 | 55,549,603 | 0.0% (wa103 not engaged) |
| inc8M e05 | 29,697,962 | 21,751,104 | −26.8% |
| inc4M e05 | 15,644,567 | 11,636,357 | −25.6% |
| inc1M e05 | 5,104,594 | 4,050,115 | −20.7% |
| mixed16M e05 | 100,406,453 | 93,831,494 | −6.5% |
| words/dense4/dense2/runs/pool/per7/sparse16M e05, mixed16M e09 | — | — | 0.0% (peak+fnv+gross identical) |

Gross on inc16M e05 drops 129,391,924 → 62,139,776 (−52.0%), allocs
870 → 328: the wa103 candidates there decline at measure, so each
score now allocates no esc at all and its loop-1 lane saves are
skipped (measure calls save nothing, R9). On mixed16M e05 (successful
scores) gross drops 507,892,089 → 462,061,417; esc is allocated at
exact emit need instead of size+70000.

MT-default spots (workers=0): inc16M e05 peak 70,494,092 → 68,921,372
(−2.2%), gross −17.0MB; mixed16M e05 / inc16M e09 single-run peaks
+9.3% / +0.3% with gross+nalloc identical to the byte = w8 scheduling
jitter (ramHWM ±1–9% MT peak jitter), outputs `cmp`-identical.
ST is the stable basis above.

Time (load avg 38–59 during lane; in-process min-of-15 × 3 rounds,
tight interleave): inc16M e05 median-of-mins base 69.4ms vs new
71.1ms (+2.4%); controls words16M e05 +1.2%, inc16M e09 −3.6% —
within control drift, unresolved at this load. Parent perf re-check
on a quiet bench advised (same caveat as ramIncSnap lane).

## Audit (wa103 esc allocations, pre-change)

Three sites, all `esc = malloc(size + 70000)` (16,847,216 B @16MiB),
all serving as the `lzmesh_h3_multi` emit dst (`dst`/`dst_capacity`):

| site (base lines) | function | lifetime | readers |
|---|---|---|---|
| `:31463` | `lzmesh_wa103_score` | per score call | none (returned count `s` only) |
| `:31483` | `lzmesh_wa103_score_snap` | per score call | none (`s` only) |
| `:31524` | `lzmesh_wa103_pick_best` | one re-emit | decode+memcmp validation |

- This `esc` is framed emit output (bytes), NOT the `h3_split`
  esc1/cost array: ramEscFuse already fused that to one
  `uint32_t`/token (esc in bits 24..27, values {0,1,2,5,6,10}). Width
  narrowing does not apply to emit bytes; exact-need sizing does.
- During scoring, `h3_split`'s fused array is `n_real`×4 B —
  already need-sized by token count (inc16M: ntok=282), untouched.
- Bound: `h3_multi` loop-1 `outpos` ceiling makes any nonzero
  measure ≤ size+65537 < old size+70000 cap, so exact-size never
  exceeds the old allocation.

## Change (`lzmesh_enc.c:31373` work fn; wrappers `:31443+`)

Measure-first inside `lzmesh_wa103_emit_score_work` (the R10
pattern): after term+split, `h3_multi(dst=NULL)` returns the
dst-independent need (`outpos+1`, or 0 on the same
tier2/outpos/REPBAD declines the emit would hit). Decline (0 or
rep_bad) → allocate nothing, score 0 (unkeepable, as before).
Success → `malloc(meas)` exact, emit into it; emit 0 despite
meas>0 (or malloc failure) → free, score 0. The emit recomputes
identical loop-1 verdicts on the private copy `w` (only mutation
between calls is idempotent FIX6 REP->NEW flips, already reflected
in the measure's post-rewrite accounting), so cap==meas passes the
capacity guard exactly as size+70000 did, and emitted bytes are
unchanged by construction. Allocation moved from the three callers
into the work fn: scoring callers pass `esc_out=NULL` (bytes freed
inside); `lzmesh_wa103_pick_best` passes `&esc` and frees at its
existing `out:` (its `dec` buffer unchanged). Signatures are
file-local statics; no other callers.

## Gates

- Census2 (batch_driver `dual --full` vs live Apple, regen inputs,
  `run_census2.py` gen/seeds): **564 cells, viols=0, dualfail=0,
  fullfail=0** (560 unique keys; 4 duplicate inc rows in the
  manifest). Plen diffs base-driver vs new-driver = **0**.
  Inc-bed (6 seeds × {256K,1M,4M,16M} × e01/e05/e09): **72 cells,
  viols=0** both arms, plen diffs 0.
- Byte-identity: tracker fnv identical base-vs-new on all 15 HWM
  grid cells; `cmp` clean on inc16M e05 + mixed16M e05 output files
  (MT-default).
- `make test`: **ROOT-TEST-GREEN, rc=0** (full unit suite + CLI
  smoke; the `test_ramapi` strict-exhaustion flake noted by
  ramIncSnap did not fire this run).
- ASan: 7 spot cells (inc16M e05/e09, mixed16M e05, words16M e05,
  inc4M e05, mixed4M e05, inc4M e01) rc=0, 0 reports, fnv match
  plain builds.

## Residuals / notes for parent

- After this change the inc16M e05 ST peak (42.0MB) is bounded by
  toks presize (~38.6MB) — out of this brief's scope, next target
  if pursued.
- `lzmesh_wa103_pick_best` still mallocs `dec = malloc(size)` for
  validation (16.8MB @16MiB, only on cells with a kept winner);
  not an esc allocation, left alone.
- Time verdict is noise-bound at load 38–59 (controls drifted
  ±1–4%); re-run gated bench at merge.
- Scratch-size bound intentionally unchanged (still an upper
  bound; recalibration separate).

## Files changed

- `port/src/lzmesh_enc.c` (+62/−39): measure-first exact-size esc
  in `lzmesh_wa103_emit_score_work`; `esc_out` threading through
  emit-score wrappers; three `malloc(size+70000)` sites removed.
- `REPORT.md`: this file.
- Scratch (not committed): harnesses, regen inputs, base/new
  builds + raw results under `.../ramWaEsc/tmp-api-tmp/work/`.

RAMWAESCDONE wa103_peak_d=-27.4% identical=yes shipped=exact-size
