# w16cap — MT worker hard cap 8 -> 16 (Q-PERFMT2-W16)

Lane: `w16cap`, branch `lanes/w16cap`, base `6a3d1b18a` (`lanes/exact47`).
Owner decision Q-PERFMT2-W16 (Recommended YES): raise the MT worker HARD
CAP from 8 to 16. Default policy UNCHANGED: `max_workers=0` still selects
`min(8, perf-core count)`. Encoded bytes unchanged for every
input/level/worker count (encoding is worker-invariant; gate below).

Verdict: DONE (implemented and proven). One process deviation, forced by
the sandbox and disclosed first:

- The brief build path `BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/w16cap/build`
  is not writable from this sandboxed session: `cc` failed with
  `Operation not permitted` creating the `.o` there, a direct `touch`
  probe and a symlink-through-`$TMPDIR` probe were both denied the same
  way, and an escalated retry was refused (approval prompts disabled).
  The gate was therefore run with
  `BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/w16cap/tmp-api-tmp/build`
  (still under the brief scratch root
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/w16cap/`, `TMPDIR` as
  briefed, clean env `-u LZMESH_MT_WORKERS -u LZMESH_MT_WORK_BUDGET`).
  `port/Makefile` in-tree artifacts are gitignored and were removed
  after the run (`git status` shows only the files below).

## Design: two caps that used to be one macro

`LZMESH_MT_WORKERS_MAX` carried both meanings at 8. Raising it alone would
have silently raised the default policy to 16, so the sites split:

- Hard cap: `LZMESH_MT_WORKERS_MAX` 8u -> 16u. Explicit `max_workers`,
  the `LZMESH_MT_WORKERS` env clamp, pool/job arrays, and every
  `min(value, MAX)` clamp follow the single macro.
- Default policy: new `LZMESH_MT_WORKERS_DEFAULT_MAX` = 8u, used exactly
  where `max_workers=0` (or the legacy entry) selects workers:
  `lzmesh_mt_perf_workers()` (pool thread count, fxfar scan width,
  query-mirror pool clamp), the `lzm_eff_workers` default branch, and
  the `workers_cap` the public wrappers pass to dispatch for
  `max_workers=0` (was `-1` = uncapped; now the default macro) and for
  legacy `lzmesh_encode` (was `-1`). Pre-change outcomes are preserved
  for every env value: e.g. legacy with env=16 was clamped to 8 by the
  old MAX and is now capped to 8 by DEFAULT_MAX; env unset was 8 and
  stays 8 (budget clamp still applies last in both derivations).
- `lzm_eff_workers` explicit branch no longer applies the perf-pool
  clamp: dispatch (`lzmesh_encode_dispatch_inner`) never pool-clamped,
  and the query comment requires an exact mirror. The transient-budget
  clamp (`LZMESH_MT_TRANSIENT_BUDGET` / est) is unchanged and still
  bounds simultaneous per-worker workspace for explicit caps. Keeping
  the pool clamp would have made `max_workers=16` unobservable on any
  machine with <=8 perf cores (this machine reports
  `hw.perflevel1.physicalcpu`=12, `hw.ncpu`=18, perflevel1count absent).

## Sites changed (post-edit line numbers)

`port/src/lzmesh_enc.c`:

- `:655` `LZMESH_MT_WORKERS_MAX 8u` -> `16u` (hard cap, single macro).
- `:656` new `LZMESH_MT_WORKERS_DEFAULT_MAX 8u` (default policy).
- `:3300` env doc: `LZMESH_MT_WORKERS=<n> (clamped 1..8)` -> `1..16`.
- `:3772-3773` `lzmesh_mt_perf_workers()` clamp -> `DEFAULT_MAX`
  (default-policy site; pool size and fxfar behaviour unchanged).
- `:4581-4583` fxfar `segs[8]/th[8]/spawned[8]` -> `[LZMESH_MT_WORKERS_MAX]`.
- `:4596-4597` fxfar `if (workers > 8) workers = 8;` -> MAX clamp
  (workers still come from `lzmesh_mt_perf_workers()`, so <=8 here).
- `:5356-5360` dispatch comment: `workers_cap<0` semantics + wrappers
  passing DEFAULT_MAX for `max_workers=0` / legacy.
- `:6117-6119` (`lzm_eff_workers` base: env-or-MAX; macro now 16),
  `:6125-6126` explicit cap vs MAX (16), `:6128-6132` explicit branch
  keeps budget clamp only, `:6135-6136` default branch clamps to
  DEFAULT_MAX then perf pool, `:6144` budget fallback stays MAX.
- `:6334` `lzmesh_encode_ex`: `max_workers==0` cap `-1` -> DEFAULT_MAX.
- `:6376` `lzmesh_encode_strict`: same.
- `:6885` legacy `lzmesh_encode`: dispatch cap `-1` -> DEFAULT_MAX.
- No-text-change followers of the macro: pool arrays `:3706`, `:3722`;
  dispatch env clamp `:5546-5548` and budget fallback `:5562`;
  r11 arrays/clamp `:34877-34879`, `:35268-35269`, `:35633-35637`.

`port/include/lzmesh.h`:

- `:207` default text kept verbatim:
  `effective workers = min(8, machine perf-core count)`.
- `:211` `values >8 are clamped to 8` replaced: explicit values above
  16 clamp to 16 (hard cap); explicit values up to 16 honoured as the
  scheduling cap, still subject to `LZMESH_MT_WORKERS` and the
  transient budget; query-variance sentence updated to match.

Sweep method: `grep -rn` over `port/src port/include port/tests` for
`MT_WORKERS_MAX`, `workers > 8`, `> 8`, `min(8`, `1..8`, `[8]`,
`workers_cap`, `nworkers`. Only the sites above are worker caps; all
other hits are shifts/Huffman lane arrays. `port_cli.c` and
`lzmesh_dec.c` have no worker-cap sites.

## Tests (`port/tests/unit/test_api_contract.c`)

- (clamp pin moved) `:208-212`: `qw16 >= qw8` per level and
  `scratch_size_ex(16MiB, lv, 100) == qw16` (was `== qw8`).
- (a) honoured `:228`: env-unset leg at 32MiB E01 (chunked >=16MiB
  shape; transient budget admits >8 workers there on any machine):
  `q16 > q8` — measured q16=469738920 > q8=325748882; plus
  `q100 == q16` (hard-cap clamp).
- (c) default `:230-231` (same leg): `q0 <= q8` and `q0 < q16`.
- (b) bytes identical `:333`: `t_encode_ex_workers` worker list
  `{0,1,2,8,100}` -> `{0,1,2,8,16,100}`; each compared byte-for-byte
  (`memcmp`, equal length) against the `lzmesh_encode` reference at
  n=9000001, levels E01/E05 — so bytes at 8 and at 16 are identical.

## Gate results (exact numbers)

Command (clean env, scratch TMPDIR; see deviation note for BUILDDIR):

```
TMPDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/w16cap/tmp-api-tmp \
env -u LZMESH_MT_WORKERS -u LZMESH_MT_WORK_BUDGET \
make test BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/w16cap/tmp-api-tmp/build
```

- Exit 0, `ROOT-TEST-GREEN`.
- Unit suite: 76 `test_*.c` binaries built and run under the
  Makefile `set -e` loop (any nonzero binary fails the gate).
  Case-insensitive summary sum over the log:
  13 summary lines, pass=1103 fail=0.
- `api_contract: 247 pass 0 fail` (includes the new w16 pins above).
- CLI smoke: 10/10 `PASS cli` lines (e00/e01/e05/e09, determinism,
  garbage x4, empty-enc).
- Warnings: 1, pre-existing in untouched
  `port/tests/unit/test_wa104_xqual.c:265` (unused function
  `test_pin_eq`). No warnings in the changed files.
- Log `FAIL` grep hits (5) are 4 expected `XFAIL` lines plus one
  `0 FAIL` summary; true failures 0.

Probe (throwaway `probe_w16.c` in scratch TMPDIR, linked to the built
lib; n in {9,16,32,64}MiB x lv {E01,E05,E09} x w {0,1,8,16,100},
default geometry and forced `LZMESH_MT_CHUNK=2097152`, 48 rows):

- Pre-change: w0 == w8 == w16 == w100 at every row (cap 8).
- Post-change: w0 and w8 values byte-identical to pre-change at every
  row (default policy and explicit-8 unchanged). w16 exceeds w8 where
  the budget admits >8 workers, e.g. 32MiB default geometry:
  E01 469738920 > 325748882, E05 455244494 > 397923067,
  E09 455244494 > 316334797; w100 == w16 at every row.

Commit: `w16cap hard cap 16 Q-PERFMT2-W16 default policy unchanged`
on `lanes/w16cap`, local only, not pushed.
