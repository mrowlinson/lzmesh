# AMBISTATE — cross-call ambient-state dependence in encoder

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ambistate/wt/r`, branch
  `lanes/ambistate` off `4d23fc954`. Scratch (all artifacts):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ambistate/tmp-api-tmp/`
  (harness, `census2/` regenerated inputs, `old5259/` @525938edf build,
  `precc/` @cc21fa564 build, `dbg/` instrumented tip build, `tip/` clean
  tip build for ABBA, `asanfix/`).
- Gates: census2 iso-vs-seq hash invariance (564 cells), census2 viols=0
  (lens vs parent-verified tip seq), `make test` green incl. new test,
  ASan spot clean, perf ABBA tip-vs-fixed reported.

## Result (numbers first)

- Pool cell at tip (`gen-pool-16777216`, parent-verify census2 inputs):
  isolated e05 = 1880795 `de8e8a92710eee49`, e09 = 1875888
  `b5df75ece2e55521` — identical in every pattern tried (NULL scratch,
  reused compat scratch, `encode_ex` exact scratch, workers 1/8/default,
  dstcap big/`n+n/8+4096`/`n+4096`, fresh src per cell / reused src buffer,
  interleaved decodes, 8-thread concurrent, level-major order).
- Full census2 sweep (141 files x e00/e01/e05/e09 = 564 cells): at tip,
  in-sequence == isolated byte-for-byte (len+FNV64) under **all** patterns
  above, including single-predecessor bisect (113 preceding files x
  4 levels x pool e05/e09, smode0 + smode1: 0 diffs) and the same sweeps
  rebuilt at `525938edf` (0 diffs). The e05sched-flagged batch drift
  (1880533/1875661 in-sequence) does **not** reproduce at HEAD or at
  525938edf in any pattern constructible from the public API; those
  numbers match the pre-ccfix2 memo-provenance behaviour (fixed in
  `0e73d2c1f`, ancestor of 525938edf) and the stale parent prebuilt
  `batch_driver_final` results it was compared against. Parent's own
  census2 rerun at `4d23fc954` already carries the isolated values.
- One latent hole **does** fire at tip, found by audit + instrumentation:
  58 stale `lzmesh_h3_b64ends` memo hits in the stitch-workers=1
  reused-src census sweep (all returning benign `n=0` there; 0 byte
  diffs on that sweep). See Root cause.
- Fix: 2 hunks in `port/src/lzmesh_enc.c` (gen bump moved into the
  shared build-entry reset). Post-fix: all sweeps byte-identical to tip
  isolated values (564/564 + stitch-w1-reuse 564/564).
- `make test BUILDDIR=<scratch>/build_root`: **ROOT-TEST-GREEN** (1488
  PASS lines; new `test_ambistate` 7/7). White-box site check fails on
  pre-fix code, passes post-fix.
- Census2 viols: parent-verify dir was pruned mid-lane; inputs
  regenerated deterministically into scratch (verified: pool outputs
  FNV-identical to pre-prune values). Fixed-lib sequence on regenerated
  census2 == parent-verified tip lens (564/564, diffs=0) with 0 decode
  failures => viols=0 preserved (lens unchanged from the viols=0 census).
- ASan: 256-cell ≥1MiB subset sequence + stitch-w1 trigger manifest +
  new unit test, 0 sanitizer errors.
- Perf ABBA (interleaved, 7 rounds, medians; tip vs fixed, outputs
  identical): inc-16MiB e05 +2.49%, e09 −3.35%; pool-16MiB e05 −7.73%,
  e09 −2.16%; words-16MiB e05 −1.77%; mixed-16MiB e09 +1.90%;
  inc-8MiB e05 −0.27%; **total −2.03%** (369.8ms → 362.3ms). No material
  regression; memo reuse within a build unchanged (only cross-build
  invalidation tightened).

## Root cause

**Live latent hole (fixed here): `lzmesh_b64cache_gen` scope.**
The PERFST1 b64ends memo (`port/src/lzmesh_enc.c:24674`) is scoped to
one build by a generation counter bumped at `lzmesh_u37_build` entry.
But drivers other than `u37_build` reach `lzmesh_h3_b64ends` without a
build: the stitch chunk-0 online parse
(`lzmesh_r10_parse_chunk0_L5` → `lzmesh_r10_chunk0_online` →
`p23_parse_L5_online` → `p23_jwin_add`/sea arms), which enters through
`lzmesh_r10_memo_reset()` — the reset that bumps the *h3_split* memo
gen but, at tip, not the b64 gen. With workers=1 the submitter thread
runs these parses inline, so the previous encode's b64 entries keep a
matching gen on that thread; with a reused src buffer (the normal
batch pattern) an entry keyed `(src,lo,hi,cap)` from an earlier,
different input hits and returns ends computed for other bytes.
Instrumented tip build (buildseq-tagged entries, scratch only) counted
58 such cross-encode hits in the census stitch-w1-reuse sweep. All 58
returned `n=0` that happened to be correct for the new content, hence
0 byte diffs there; a span collision where the new content has a
≥4096 b64 run ending inside the span (stale `n=0`) or vice versa would
flip block cuts (valid tiling either way — the observed symptom class:
valid bytes, size drift, still ≤ Apple).

Fix: bump `lzmesh_b64cache_gen++` inside `lzmesh_r10_memo_reset()`
(the single build-entry reset used by `u37_build`, the stitch chunk-0
driver, and the stitch emit driver) and drop the now-redundant bump at
`u37_build` entry. Within-build reuse (the perf purpose) is untouched:
gen is constant during a build/stitch phase, entries still hit on
reparse spans.

**Historical pool drift (1880533 vs 1880795): already fixed upstream.**
ccfix2 (`0e73d2c1f`) records per-buffer memo provenance + workspace
generation at publish and drops stale-generation carved buffers at
build entry — its commit message names exactly "whole-stream byte
drift" from the old pointer-only retention. At HEAD (and at 525938edf)
the h3 memo is gen-guarded at every build-scoped driver entry
(`u37_build`, stitch emit @31795, chunk-0 @30240; r11 split workers are
fresh threads with empty TLS), and no census pattern reproduces drift.
Pre-ccfix2 code (`cc21fa564`) segfaults under the batch pattern
(compat scratch + MT borrow) rather than drifting cleanly, so the
1880533 batch file was almost certainly produced by the parent's
prebuilt pre-ccfix2 `batch_driver_final` binary, as e05sched's own
rebuilt-driver rerun (batch == isolated) already suggested.

## Other static/TLS state audit (all sites, verdicts)

`port/src/lzmesh_enc.c` (line numbers at HEAD):
- `lzm_ws_cur`/`lzm_ws_depth` (83): workspace activate/deactivate per
  call; MT borrow set/clear per job. OK.
- `lzmesh_mt_nonfirst`/`lzmesh_mt_prime_len` (497): set before each
  non-first chunk build, cleared after (`lzmesh_mt_encode_one`). OK.
- `ftpos/ftlen/rtpos/rtlen` (14492): count-bounded write-before-read
  per `lzmesh_h6_reset_agree`. OK.
- `lzmesh_snap_reg/base/basecap` (15199): snaps created only inside
  `u37_build`; `snap_cleanup_all` at build `out:`; early returns precede
  snap creation. OK.
- `lzmesh_g6_vbits` (15466): `lzmesh_g6_vreset(hb)` memsets the hb
  prefix at every parse entry (4 sites); slots are `<2^hb`. OK.
- `p23_jrn_*` (15476): `p23_jrn_presize` zeroes count at parse entry;
  both online-parse callers free+clear journal state unconditionally
  after return. OK.
- `wa_tiled_cuts/fire/ncut/raw` (18839): ncut reset at tiled parse
  entry; `wa_tiled_raw` set only in the reparse window and cleared
  unconditionally after it; all reads gated on `wa_tiled_on`. OK.
- Sim buffers `acc`/`acc_e6snap`/`w_acc0s1` (22790), `try_` (23114),
  `acc`/`accF` (23330), `acc` (23571): re-zeroed over `laneb[k]` before
  every read, snapshot copies intra-call. OK.
- `lzmesh_b64cache` (24674): **hole above — fixed.**
- `lzmesh_h3_memo_*` (26029): gen bumped at every build-scoped entry
  via `lzmesh_r10_memo_reset`; ccfix2 per-buffer kind + workspace-gen
  provenance; hits require full pristine-toks memcmp. OK.
- `lzmesh_u37_est_margin_declined` (32071): reset at build entry;
  read only after `build_xq` in want/emit on the same thread. OK.
- `p27_tab` + `f_init/f_mode` (34144): env read once (process-stable);
  tab memset per probe. OK (env-mutation between calls is the caller's
  contract, not ambient state).
- Globals: `lzm_ws_gen_counter` (atomic ++ per activate; unique per
  workspace, no wrap concern), fallback/peak counters (atomic; peak is
  query-only, never a parse decision), MT pool instance (job_mu
  serializes jobs; workers borrow per-job ws), `lzmesh_mxadapt_cfg`,
  `lzmesh_u5_g1_margin`, `lzmesh_mxdeep_cap` cache, `LZ_GATE_*` env
  caches (all init-once from env), snapstat counters (statistics only,
  no decisions). OK.
- `port/src/lzmesh_dec.c`: no TLS; only compile-gated census counters
  (`T9D5_D_COUNT`/`TSPEC_CENSUS`, off in release) and an atomic-init
  NEON gate. OK.

Note (not changed): per-call env knobs (`LZMESH_MT_*` etc. read at each
dispatch) intentionally reconfigure routing if the application mutates
its environment between calls; with a fixed environment they are
call-order invariant, as swept here.

## Files changed

- `port/src/lzmesh_enc.c` (+9/−1): `lzmesh_b64cache_gen++` moved into
  `lzmesh_r10_memo_reset()` with AMBISTATE comment; redundant bump at
  `u37_build` entry removed.
- `port/tests/unit/test_ambistate.c` (new): (a) white-box pin driving
  the exact reset→query→overwrite→reset→query sequence (fails
  pre-fix); (b) API sequence invariance over reused src/scratch
  buffers (pool-like 8MiB+4KiB MT target, periodic 8MiB stitch target
  default + workers=1, 1MiB words target; battery of unrelated encodes
  + decodes between references and re-encodes) with embedded
  fresh-process len/FNV pins (pool-e09 1009043 `dc742433959f4577`,
  periodic-e05 35 `8a74d59de6048644`).
- `REPORT.md`: this file.
- Scratch harness/results under
  `.../ambistate/tmp-api-tmp/` (harness.c, conc.c, iso/seq sweeps,
  prebisect, dbg instrumented build, census2/ regenerated inputs).

AMBISTATEDONE affected=0cells-drift-58benign-stalehits rootcause=lzmesh_b64cache_gen-not-bumped-by-stitch-drivers fix=bump-in-lzmesh_r10_memo_reset invariance=pass perf_d=-2.03%
