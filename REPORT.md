# RAMWAESC — wa103_score esc buffers sized by need

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramWaEsc/wt/r`, branch
  `lanes/ramWaEsc` off `c39d67129` (ramIncSnap merge). Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramWaEsc/tmp-api-tmp/`
  (harnesses, inputs, base/new builds, raw results).
- Scope: `port/src/lzmesh_enc.c` wa103 scoring esc allocations only.

## Audit (wa103 esc allocations)

Three sites, all `esc = malloc(size + 70000)` (16,847,216 B @16MiB),
all serving as the `lzmesh_h3_multi` emit dst (`dst`/`dst_capacity`):

| site | function | lifetime | readers of bytes |
|---|---|---|---|
| `lzmesh_enc.c:31463` | `lzmesh_wa103_score` | per score call | none (only returned byte count `s` read) |
| `lzmesh_enc.c:31483` | `lzmesh_wa103_score_snap` | per score call | none (only `s`) |
| `lzmesh_enc.c:31524` | `lzmesh_wa103_pick_best` | one re-emit | `decoded_size` + `decode` + `memcmp` validation; known length `best_s_in` |

Notes:

- This `esc` is the framed emit output (bytes), NOT the `h3_split`
  esc1/cost array: ramEscFuse already fused that to one
  `uint32_t`/token (`esc` in bits 24..27, values {0,1,2,5,6,10}).
  Width narrowing does not apply here; exact-need sizing does.
- `h3_multi` measure mode (`dst==NULL`) returns the dst-independent
  need (`outpos+1`, else 0 on tier2/outpos/REPBAD declines) — the
  R10 pattern (`lzmesh_enc.c:38318`).
- `h3_split` fused array during scoring: `n_real` tokens x 4 B
  (inc16M: ntok=282, negligible; token-heavy cells bounded by ntok,
  not size) — already need-sized, untouched.

## Change (planned)

Measure-first inside `lzmesh_wa103_emit_score_work`: after
term+split, `h3_multi(NULL,0)` measure; decline (0 or rep_bad) ->
allocate nothing, score 0; else `malloc(meas)` exact, emit into it.
Score callers free inside work; `pick_best` receives the buffer
(`uint8_t **esc_out`) for validation. FIX6 REP->NEW flips during
measure are idempotent on the private copy `w` (R10 argument).

## Results (pending)

- HWM before/after: TODO
- Time ABBA spot: TODO
- Gates: TODO

RAMWAESCDONE wa103_peak_d=<tbd> identical=<tbd> shipped=<exact-size>
