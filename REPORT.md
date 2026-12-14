# poison2 — B6 poison positive-control + alignment, B7 odd-W sweep, B9 class-A traps

Base tip `ccf08c78d` (lanes/poison2). Scratch/TMPDIR (only):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/poison2/tmp-api-tmp/`
(harnesses `work/src/`, binaries `work/bin/`, evidence `work/ev/`).
STATUS: IN PROGRESS — skeleton committed early; sections filled as legs land.

B10 already closed by evidence (recorded TSAN_OPTIONS exitcode=99 lane legs;
parent leg default exitcode=66 rc=0) — not rerun, cited here per brief.

## B6 positive control — DONE (23/23 fired)

Mutation copy in scratch (`work/src/make_mut.py` → `work/mut_src/`,
`-DLZMESH_DEBUG_POISON -DLZMESH_DEBUG_MUTATE`, ASan): pure write/read of
`payload[req]` (first poisoned gutter byte) per carver, session-gated by
`LZM_MUT_SESS`. Negative control (mutation off): all drivers SURVIVED.
Fire table: `work/ev/mut/mut_summary.tsv` (23/23 ASan use-after-poison).
WT change so far: gutter width overridable (`LZMESH_DEBUG_POISON_GUTTER`,
default 64B stock, default-off; overlay poss offset derived from gutter).

## B6 alignment / B7 odd-W / B9 traps / Gates — fill in below.
