# ramclamp opt-in (Q-RAM-R3-WORKCLAMP revised) — DONE

Branch `lanes/ramclamp-optin`, tip `6a3d1b18a` (`lanes/exact47`).
Verdict: DONE — implemented and proven by the gates below.
Original `lanes/ramWorkClamp` untouched at `65c617da7`. Local commit only, no push.

## 1. Rebase result

`65c617da7` rebased onto `6a3d1b18a` → `41973159d`
(3 files: `port/include/lzmesh.h`, `port/src/lzmesh_enc.c`,
`port/tests/unit/test_ramworkclamp.c`; no REPORT.md diff in that commit).

Conflicts (2):

- `REPORT.md` — content conflict (branch report vs tip report).
  Resolved `--ours` (tip): the branch report is superseded by this file.
- `port/src/lzmesh_enc.c` — one insert/insert conflict after
  `lzmesh_mt_chunk_min_for` (tip added `lzmesh_mt_slots_divisor`
  RAMSTAGERING; branch added the RAMWORKCLAMP block at the same anchor).
  Resolved by keeping both blocks verbatim.

Auto-merged at rebase: header budget paragraph, encoder doc hunk,
dispatch clamp hunk (final-tail site), `lzm_eff_workers` hunk, new test file.

Step-2 adaptations on top of the auto-merge (clamp logic preserved:
same `lzm_build_bound` model, min semantics, stitch/whole untouched):

- Dispatch: tip `lzmesh_encode_dispatch_inner` grew FXLARGE/cls10/cls9
  chunked legs between the sizing guard and the old final-tail site, all
  deriving workers from `workers`. The clamp therefore moved to
  immediately after the tip sizing guard, with the pre-clamp count saved
  in `workers_stitch` for the two stitch calls — stitch keeps the exact
  tip guard-clamped count, every chunked leg inherits the clamp.
- `lzm_eff_workers`: the branch had replaced the tip 1GiB sizing guard
  with the budget cap. That replacement was undone — tip guard restored
  verbatim, budget cap applied as an additional min — because with the
  replacement, env-unset would diverge from tip at geometries where the
  guard binds (e.g. 4MiB chunk: guard caps at 6).

## 2. Final env semantics (opt-in only)

`LZMESH_MT_WORK_BUDGET` positive integer = MiB of modeled transient
budget → clamp applies. Unset, empty, `0`, or unparseable (including
ERANGE overflow) = NO clamp, behavior identical to tip in every path.
No env combination enables the clamp by default. The old branch
mechanism (unset = 64MiB default, `=0` disables, value in bytes) is
removed entirely (`LZMESH_MT_WORK_BUDGET_DEF` gone); parsing reuses the
sibling `lzmesh_mt_env_u64` helper (unset/empty/invalid/ERANGE all read 0).

When opted in: effective chunked workers =
min(requested/default/ex-cap/pool, tip sizing guard,
floor(budget / per-worker build bound)), floored at 1.
Per-worker bound = `lzm_build_bound(chunk, prime_cap, level)` at geo
chunk 2MiB / prime 2MiB (8–64MiB shapes): e01 34,603,008 B (33.0MiB, h6
slot term dominates), e05 33,161,216 B (31.6MiB), e09 20,255,868 B
(19.3MiB). Env=64 therefore caps workers at e01 1 / e05 2 / e09 3.
(Note: the original branch's "2/5/3" came from the pre-tip bound model;
numbers above are the tip model's.)

Gating sites:

| Site | Location |
|---|---|
| Env parse (MiB, 0 = no clamp) | `port/src/lzmesh_enc.c:3465` `lzmesh_mt_work_budget` |
| Budget → worker cap (0 ⇒ `WORKERS_MAX`) | `port/src/lzmesh_enc.c:3475` `lzmesh_mt_budget_capw` |
| Dispatch clamp + stitch save | `port/src/lzmesh_enc.c:5629` (`workers_stitch`), `:5631` clamp |
| Stitch legs keep tip count | `port/src/lzmesh_enc.c:5884`, `:5901` (`workers_stitch`) |
| Query mirror (tip guard `:6200`, then budget min) | `port/src/lzmesh_enc.c:6211` `lzm_eff_workers` |
| Hook list doc | `port/src/lzmesh_enc.c:3303` |
| Public semantics doc | `port/include/lzmesh.h:223` |

## 3. Test adaptation (`port/tests/unit/test_ramworkclamp.c`, 54 checks)

- Env-unset dispatch: legacy + encode_ex w0/w1/w2/w8 byte-identical to
  the env-unset w8 reference at e01/e05/e09 (16MiB chunked pattern);
  query pins unset == empty == `0` == garbage == overflow value.
- Env=64: legacy + ex w8 byte-identical, deterministic on repeat;
  query equals the env-unset query at the model cap (w1/w2/w3 per
  level) and is strictly below the env-unset w8 query. Env=1 query
  equals w1. (At 16MiB the e01/e05 bounds sit on whole-bound plateaus
  at/below their caps, so equality there pins cap ≤ model jointly with
  env=1/w1 and the strict w8 drop; e09's w3 value is distinct.)
- Roundtrip: decode == source in both modes (unset and env=64), all levels.
- e00 query unaffected; periodic stitch-route and small whole-route
  bytes identical clamp off vs on.

## 4. Gates (exact numbers)

Build note: the instructed `BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramclamp/build`
is sandbox-write-denied (EPERM; escalation unavailable with approval
prompts off), so builds used the same scratch tree's TMPDIR:
`BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramclamp/tmp-api-tmp/build`
(TMPDIR as instructed). Port unit suite builds in-tree per its Makefile.

- `make test` clean-env (`env -u LZMESH_MT_WORK_BUDGET`): rc 0,
  `ROOT-TEST-GREEN`, 2503 PASS lines, 0 FAIL lines;
  `ramworkclamp: 54 pass 0 fail` inside the suite.
  One pre-existing warning in untouched `test_wa104_xqual.c`.
- Clamp test alone under external `LZMESH_MT_WORK_BUDGET=64`: 54 pass 0 fail, rc 0.
- Independent tip comparison (tip `6a3d1b18a` sources built in scratch,
  same 16MiB pattern, encode_ex w8; probe `probe2`):

| Shape | len (both modes) | FNV-1a (both modes) | q8 tip = new-unset = new-env0 | q8 new env=64 |
|---|---|---|---|---|
| e00 | 16278348 | `07fda0ed778034c4` | 18092880 | 18092880 |
| e01 | 12610201 | `50c951c2c314b1da` | 307988215 | 159262706 (= unset w1) |
| e05 | 12610201 | `50c951c2c314b1da` | 298222433 | 194876810 (= unset w2 plateau) |
| e09 | 12611132 | `2e1460a8adb395a6` | 298222433 | 124585312 (= unset w3) |
| periodic e05 | 35 | `faa7e8dd1b7857dd` | 298222433 (shape query) | 194876810 (query is content-free; bytes identical) |

  `diff` tip vs new-unset output: identical. `diff` tip vs new env=0:
  identical. Env=64 bytes identical on every shape above, queries
  clamped exactly per model caps 1/2/3.

Not run in this lane (not an instructed gate): census2 / perf ABBA —
the original branch's numbers belonged to the default-on clamp on the
old base and are not claimed here.

## 5. Files

- `port/src/lzmesh_enc.c` — opt-in parser/cap, dispatch clamp +
  `workers_stitch`, query guard+budget min, docs.
- `port/include/lzmesh.h` — final env semantics paragraph.
- `port/tests/unit/test_ramworkclamp.c` — inverted contract above.
- `REPORT.md` — this file.
