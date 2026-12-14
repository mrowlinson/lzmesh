# r7a — opus R7 worker-agreement fixes (F1-F6, F8) — DONE

Branch `lanes/r7a`, base `456f5f02d` (`lanes/exact47`). Verdict: DONE —
implemented and proven by the gates below. Local commit only, no push.

Sandbox note: the brief's `BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/r7a/build`
is outside this session's writable roots (workspace, /tmp, TMPDIR) and
unsandboxed escalation is disabled, so builds used the equivalent path
under the same r7a scratch: `TMPDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/r7a/tmp-api-tmp`,
`BUILDDIR=$TMPDIR/build`. All scratch stays under
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/r7a/`.

## Ground truth: where concurrent per-worker workspace actually runs

Established by reading the drivers before refactoring:

- **Pool (chunked legs).** `lzmesh_mt_pool_reinit` spawns
  `want = lzmesh_mt_perf_workers()` persistent threads once per process
  (`lzmesh_mt_pool_reinit`, `port/src/lzmesh_enc.c:3977`, spawn loop
  over `th[MT_MAX]`).
  `lzmesh_mt_encode_chunked` clamps its `workers` argument to the live
  pool size (`workers = pn` when `pn > 0`, else 1) before
  `lzmesh_mt_pool_submit`. Pool workers borrow the caller's workspace
  (`lzm_ws_set_borrowed`) and run builds concurrently, so real
  simultaneous per-worker builds = `min(workers, pool, nch)`. Explicit
  9..16 therefore never exceeds pool-size concurrency on this route;
  the query's explicit-branch sizing at the full requested count is an
  over-reserve (safe direction for strict scratch), retained as-is.
- **Stitch legs.** `lzmesh_mt_encode_stitch` does NOT use the pool:
  `lzmesh_r10_tile_launch` spawns its own `workers` pthreads
  (8MiB stacks) per call; the calling thread walks/merges serially.
  Stitch workers do not borrow the workspace (their parse allocations
  go to malloc); real simultaneous stitch parses = the stitch count
  passed by dispatch (`workers_stitch`), guard-clamped only.
- **FXLARGE (cls8/cls10 wide) and cls9/cls10 legs** are chunked-driver
  legs (pool), except the cls8-at-e05 and cls10 whole keep-best legs,
  which are single-threaded whole encodes. Under a strict workspace
  the wide/cls9/cls10 chunked legs sequentialize to 1 worker.
- **Streaming** (`lzm_stream_encode_segment`, now at
  `port/src/lzmesh_enc.c:6734`) never routes through dispatch: it calls
  `lzmesh_encode_whole` / segment-local `u37` builds directly,
  single-threaded. Verified by grep: no `dispatch` reference in the
  segment region.

## Caller audit (F2)

All `lzmesh_encode_dispatch` / `_inner` call sites in
`port/src/lzmesh_enc.c` (no other file in `port/` calls them):

| Site | Caller | Cap before | Cap after |
|---|---|---|---|
| `6068`, `6083` | `lzmesh_encode_dispatch` → `_inner` (×2, tight-cap retry) | forwards `workers_cap` verbatim | unchanged (forwards) |
| `6512` assign, `6516` call | `lzmesh_encode_ex` | `max_workers==0 ? DEFAULT_MAX(8) : clamp16` | `max_workers==0 ? -1 : clamp16` |
| `6555` assign, `6559` call | `lzmesh_encode_strict` | `max_workers==0 ? DEFAULT_MAX(8) : clamp16` | `max_workers==0 ? -1 : clamp16` |
| `7064` call | `lzmesh_encode` (legacy) | `(int)LZMESH_MT_WORKERS_DEFAULT_MAX` constant | `-1` |

Pre-fix there was **no** negative-cap or literal `-1` caller anywhere;
the `-1`-means-uncapped mode was latent only. Post-fix `-1` (and
defensively `0`) means the default policy via the shared derivation;
positive means an explicit cap. Streaming does not route through
`_inner` (above), so no streaming negative-cap path exists.

## Per-finding disposition

### F1 — one derivation for query and dispatch (major, fixed)

New shared helpers in `port/src/lzmesh_enc.c`: `lzm_workers_base`
(:3894; env parse, explicit-cap clamp, default-policy
`min(DEFAULT_MAX, perf-pool)` clamp, transient sizing guard) and
`lzm_workers_budgeted` (:3934; opt-in budget step).
`lzm_eff_workers` (:6299) is now `budgeted(base(...), leg_prime)` and
dispatch derives `workers`/`workers_stitch` from the same base
(:5726-5728). The default branch now applies the perf-pool clamp in
dispatch exactly as the query always did. Pre-fix, dispatch's default
path (wrapper cap 8, no pool clamp) could run 8 workers where the
query sized for the pool count (6 on this host post-F8, 8 pre-F8 via
perflevel1 — equal here by clamp, divergent on 2..7-core hosts).

### F2 — negative cap means default, never uncapped-16 (major, fixed)

`lzmesh_encode_dispatch_inner` maps `workers_cap <= 0` to
`max_workers=0` (default policy) at :5726; wrappers pass `-1` for
default (table above); the stale "uncapped" comment block was
rewritten (:5530 region). No caller passed a negative cap pre-fix;
the latent widening is closed.

### F3 — stitch term sized at the guard-only count (major, fixed)

Dispatch stitch legs keep `workers_stitch` (pre-budget base) at
:5728. Query: `lzm_chunked_bound` (:6304) takes `stitch_possible`
(geo chunk only — forced-chunk calls pass 0, see :6392) and sizes
`max(chunked-budget term, stitch term at lzm_workers_base)` (:6321);
stitch parses use the stock prime (`lzmesh_r10_parse_chunk`), so the
shared `per_worker` models a stitch build.

Pre-fix probe (base 456f5f02d, `LZMESH_MT_WORK_BUDGET=64`, strict at
exactly `lzmesh_encode_scratch_size_ex`): stitch-routed shapes
`periodic251` (cls1, want=1), `periodic7imp` (cls1 impure),
`runs` (cls5), `pool4096` (cls2 gcd leg) at e01/e05/e09, mw∈{0,8,16}
all **succeeded** pre-fix — the whole-stream term dominated the query
and stitch worker allocations bypass the workspace, so the
undersizing showed in the modeled transient/query mirror, not as a
strict refusal on these shapes. Post-fix strict succeeds on every
row (gate 3) and the query now sizes the stitch term explicitly:
at 16MiB/mw8/BUDGET=64 the e01 query equals the unset bound
(307,988,215) because the stitch term dominates; e05 295,989,046
(< unset 298,222,433 via the FXLARGE term), e09 188,585,578.

### F4 — budget computed at the leg prime (major, fixed)

`lzmesh_mt_budget_capw` → `lzmesh_mt_budget_capw_prime(level, chunk,
leg_prime)` (:3494; `leg_prime==0` = stock prime). Dispatch applies
it per leg: FXLARGE wide legs at `prime8` (:5774, e05 stock leg at
stock prime :5778), cls10 at stock (:5881), cls9 at `prime_all`
(:5938), plain tail at `prime_all`-or-stock (:6020). Query mirrors:
cls9 term passes `primep=min(n,16MiB)` (:6426), FXLARGE term passes
16MiB (:6461).

Arithmetic (e09, `lzm_build_bound` at enc.c build-bound section,
BUDGET=64MiB=67,108,864), chunk=2MiB:

| prime | est build_bound(2MiB,prime,9) | capw | capw×est ≤ budget |
|---|---|---|---|
| 2MiB (stock, pre-fix bcw) | 20,255,868 | 3 | 60,767,604 ✓ (but at wide prime: 3×32,733,928=98,201,784 ✗ 31,092,920 over) |
| 8MiB (prime8 floor) | 25,603,608 | 2 | 51,207,216 ✓ |
| 16MiB (prime8 cap / prime_all) | 32,733,928 | 2 | 65,467,856 ✓ |

At chunk=4MiB: est(16MiB prime)=41,835,568, capw=1, 41,835,568 ≤
budget ✓. Pre-fix e09 FXLARGE-routed shape at BUDGET=64 ran the
stock-prime bcw=3 against the 16MiB-prime bound — 98,201,784 modeled
transient against a 64MiB opt-in. Post-fix 2×32,733,928 ≤ budget.
Strict-at-queried-scratch on the FXLARGE shape (`fxlarge16`, cls8
route confirmed via `LZMESH_R11_TIME` trace) passes post-fix at
BUDGET=64 for e05/e09 (it also passed pre-fix because strict
sequentializes the wide leg to 1 worker; the F4 defect was the
ex/legacy transient, not strict refusal).

### F5 — [8] array audit (fixed remainders; rest classified legit)

Grep of `[8]`, `[8u]`, `& 7`, `< 8` across MT contexts. Remainder
worker-indexed sites converted/hardened:

- `lzmesh_r11_pmap` (:35075): spawn count now clamped to
  `LZMESH_MT_WORKERS_MAX` before indexing `targs/th/created[MT_MAX]`
  (was clamped only by `nlist`).
- `lzmesh_r10_tile_launch` (:35467): `workers` clamped to MT_MAX
  before the spawn loop over `lw->th/created[MT_MAX]`.
- `_Static_assert`s that worker-indexed tables stay sized by the
  cap: pool thread table + wargs (:3805, :3809), far-repeat segment
  table (:4751), stitch launch table (:35586).

Already-sound sites (verified, no change): pool `th`/`wargs`
spawn loops bounded by `want=perf_workers()` (≤8); chunked slot
arrays heap-sized by `nslots`; stitch validation `vth/vcreated`
already clamped to MT_MAX; fxfar spawn loop clamped at :4766.

Classified legit (not worker-indexed): all Huffman `bitc[8]` /
`laneb[8]` / `start[8]` lane arrays and `& 7` masks on 3-bit
token/mode fields (fixed 8-lane grammar); `nd < 8u` distinct-byte
detector thresholds (:4435/:4569/:4831 pre-edit numbering);
`leglen[8]` emit legs at :8556 region; `b[8][32]` pack lanes.

ASan (gate 4): `-fsanitize=address` build, w16 ex+strict on
chunked-16MiB, stitch (`periodic251`, `pool4096` gcd leg),
FXLARGE/cls8-sized (`fxlarge16`), plus streaming roundtrip per
level — clean, no findings; repeated clean under
`LZMESH_MT_WORK_BUDGET=64`.

### F6 — budget env leading-char check (minor, fixed)

`lzmesh_mt_env_u64` already rejects suffix/ERANGE. Added the
leading-char digit check in `lzmesh_mt_work_budget` only (:3470):
first char must be `0-9`, else 0 (unset) — so `-1`, `+5`, `" 5"`
read as unset per the header doc; other knobs keep strtoull
semantics (their bytes/geometry must not move).

Pre-fix query probe (16MiB, mw=8): `+5` and `" 5"` read as 5
(clamped: e01 159,262,706 vs unset 307,988,215); `-1` read as
ULLONG_MAX (≈unset by saturation). Post-fix equivalence class
unset == `""` == `0` == `garbage` == `-1` == `+5` == `" 5"` ==
`5M` == `0x40` == overflow at e01/e05/e09 — pinned in
`test_ramworkclamp` (gate 2) and probe-verified; digit-leading
`64`/`064`/`5` still clamp.

### F8 — perflevel0 chain (minor/doc, fixed)

`lzmesh_mt_perf_workers` (:3846) now tries
`hw.perflevel0.physicalcpu`, then `hw.perflevel1.physicalcpu`,
then `hw.ncpu`, clamped to `LZMESH_MT_WORKERS_DEFAULT_MAX`
(host: perflevel0=6, perflevel1=12, ncpu=18 → default 6, was 8).
Header doc (`port/include/lzmesh.h` encode_ex block) and enc.c
comments updated to describe the actual chain; the budget
paragraph now also states the per-leg-prime bound and the
stitch-term max rule (F3/F4 doc).

Pin adjustments: `test_api_contract` needed **none** (its
default-worker pins are inequalities — `q0<=q8`, `q0<q16`,
`qw16>=qw8` — all still hold; verified 247 pass). `test_ramworkclamp`
pins changed for F3 (not F8; its query pins use explicit mw=8,
unaffected by the default-count change): `env64==modelcap` →
`env64>=modelcap`, strict `env64<unset w8` → `env64<=unset w8`,
`env1==w1` → `env1==env64` (stitch guard term dominates both at
16MiB/mw8; the old equalities encoded the undersized-stitch
mirror). Justification in the test comment and F3 above.
Default-query values on this host move with F8, e.g. 16MiB e01
mw=0: 307,988,215 → 235,993,197 (8→6 workers); explicit-mw queries
unchanged.

## Gates (exact numbers)

Host: perflevel0.physicalcpu=6, perflevel1.physicalcpu=12,
hw.ncpu=18 (default workers 6 post-fix, 8 pre-fix).

1. `make test` (clean env, `env -i PATH TMPDIR HOME`,
   `BUILDDIR=$TMPDIR/build`): **GREEN** — `ROOT-TEST-GREEN`.
2. `test_ramworkclamp` + `test_api_contract` under
   `LZMESH_MT_WORK_BUDGET=64`: **ramworkclamp 54 pass 0 fail**,
   **api_contract 247 pass 0 fail** (ramworkclamp also 54/54 unset).
3. Strict-at-queried-scratch probes (F3/F4): all shapes × levels ×
   mw{0,8,16} × budget{unset,64} strict-succeed at exactly
   `lzmesh_encode_scratch_size_ex` post-fix, bytes identical to
   `encode_ex` NULL-scratch. Pre-fix captured above (stitch rows
   passed via whole-term dominance; FXLARGE strict passed via
   sequentialization; F4 shown arithmetically).
4. ASan w16 matrix (ex+strict, chunked/stitch/FXLARGE/streaming,
   budget unset and 64): **clean**, no sanitizer findings.
5. Bytes identical vs base `456f5f02d`: 144/144 rows
   (8 shapes × 3 levels × mw{0,8,16} × budget{unset,64}) FNV-equal
   to the pre-fix captures:

| shape | E01 | E05 | E09 |
|---|---|---|---|
| chunked | 50c951c2c314b1da | 50c951c2c314b1da | 2e1460a8adb395a6 |
| periodic251 | 0d91bfc4e0729c5d | 0d91bfc4e0729c5d | 0d91bfc4e0729c5d |
| periodic7imp | 1a2ff92dab53c606 | 56d5fe7dbfac2db4 | 56d5fe7dbfac2db4 |
| runs | 021ab49483336cb9 | 8223c3ee6bd4ca8d | 8223c3ee6bd4ca8d |
| pool4096 | c34bce86bde0dece | 29b849091d4d7da6 | c34bce86bde0dece |
| pool1m | 67e23d5cd7bf13a6 | 67e23d5cd7bf13a6 | 67e23d5cd7bf13a6 |
| fxlarge16 | 2db4ef6626451a60 | abd1172f47ad2797 | abd1172f47ad2797 |
| fxlarge32 | 77b1cceb5c1354d0 | 69ed34047d907113 | 69ed34047d907113 |

(FNV-1a 64 over full encoded bytes; every mw/budget row for a
shape×level carries the same hash pre- and post-fix.)

Not in scope / parent-run: census gates (parent-run per brief).
Unset-budget queries are unchanged except the F8 default-count
move (dispatch and query move together, so the mirror holds);
budget-opt-in queries grow where the stitch term dominates,
which is the safe direction for strict/census coverage.
