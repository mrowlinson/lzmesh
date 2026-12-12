# RAMTESTFIX — t_strict_exhaustion witness fix (test bug, lib correct)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/wt/r`,
  branch `lanes/ramtestfix` off `5e7f673be`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/tmp-api-tmp`.
- Verdict: **test bug**. Library behaviour is correct per the strict
  contract; the witness wrongly implied ex-mode escapes force a
  strict refusal. No `port/src` or `port/include` change (0 lines).

## Repro on tip (pre-fix)

- `test_ramapi`: **500 pass / 2 fail**, exit 1.
  `FAIL t_strict_exhaustion :: exh strict refuses w=2694900 esc=48`,
  `FAIL t_strict_exhaustion :: exh strict counted`.
- Same `w=2694900` as ramEscFuse report; esc count race-variant
  (measured 43–76 across probes/runs).

## Mechanism (probe evidence, scratch probes 1–3)

Shape: pool 4 MiB, level `0xE09`, exact query `q = 40,505,191`,
reference `rn = 2,694,900`. This shape takes the cls9
double-keep-best route (whole-stock + chunked `prime_all` leg).

| leg (same src, same q, same block) | result | fb escapes | strict refusals |
|---|---|---|---|
| ex, cold (first call in process) | ident | 55 (43–76) | 0 |
| strict, cold (first call in process) | ident | 0 | 0 |
| ex after warm ref encode | ident | 48–63 | 0 |
| strict after warm ref / after ex | ident | 0 | 0 |

- Instrumented lib copy (scratch only): cold ex leg logs 55 carve
  failures (sizes 34 KiB–8.4 MiB, incl. two 2.66 MiB and one 8.39 MiB);
  cold strict leg logs **zero** carve failures. So the ramEscFuse
  "warm TLS memo" hypothesis is **disproven**: cold strict-first in a
  fresh process also succeeds. Fork/cold-process witness derivations
  cannot recover the old expectation.
- Root cause in lib: under a strict workspace the cls9 chunked leg
  is sequentialized — `workers9 = 1`
  ([lzmesh_enc.c](/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/wt/r/port/src/lzmesh_enc.c:4561),
  set at line 4568) — so per-worker `prime_all` spans reuse the freed
  carve instead of demanding `workers x prime-span` concurrently.
  Ex mode runs the leg concurrently in the one workspace, exceeds
  `q`, and escapes to malloc. The sequentialization landed in
  poolfragXL (`4f835529b`), after the ramAPI witness (`fcd86e6c1`)
  was written; the witness and the API.md sentence were never updated.
- Shape scan: 52/52 configs (pool/dense4/random/text ×
  4/8/16 MiB × e00/e01/e05/e09, + max_workers variants) succeed
  under strict at exact `q`; the only ex escapes are this cls9
  4 MiB e09 shape. No natural mid-call-refusal shape found in scan.

## Contract adjudication

Header ([lzmesh.h](/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/wt/r/port/include/lzmesh.h:181)):
strict returns 0 iff `scap < lzmesh_encode_scratch_size_ex(...)`
(pre-check, dst untouched) or a mid-call carve failure occurs under
strict execution (counted; wrapper converts result to 0,
[lzmesh_enc.c](/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/wt/r/port/src/lzmesh_enc.c:4952)
lines 4964, 4973–4974). Success must be byte-identical with zero
library mallocs. All hold here: `scap == q`, zero carve failures,
zero mallocs, ident bytes. Refusing would require inventing a
refusal condition the contract does not state (ex-mode concurrent
demand is a property of ex execution, documented at
[lzmesh.h](/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/wt/r/port/include/lzmesh.h:151):
the query bound may be exceeded by denser inputs, with ex falling
back). **Lib is correct; test expectation wrong.** Mid-call refusal
branch coverage: pre-check refusal remains covered by
`t_strict_undersized`; no natural shape in the 52-config scan
exercises the counted mid-call conversion, so that branch now has
no direct witness (noted, not hidden).

## Fix (2 files, +37/-20)

- [test_ramapi.c](/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/wt/r/port/tests/unit/test_ramapi.c:168)
  `t_strict_exhaustion`: dropped the esc>0 ⇒ refuse/count checks.
  Now asserts at exact `q`: ex ident (esc diagnostic only), strict
  zero malloc escapes, strict byte-identical success, strict count
  unchanged (no refusal counted) — lines 194–201. Grown ×1.5 retry
  and block-reuse checks unchanged. Header/function comments
  rewritten to the sequentialization mechanism.
- [API.md](/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramtestfix/wt/r/port/docs/API.md:114):
  stale "strict returns 0" witness sentence replaced with the
  adjudicated behaviour (concurrent ex escapes vs sequentialized
  strict fit; refusal only on actual counted mid-call failure).

## Gates

- `test_ramapi`: **502 pass / 0 fail**, 3/3 runs exit 0 (was 500/2).
- Full `make test`: **exit 0, `ROOT-TEST-GREEN`** (port unit suite +
  CLI smoke). `new_failures=0`; no pre-existing failures remain.
- Census2 spot: 12 inputs (pool/words/inc/dense4/mixed/per64k/
  dense2 @4/16 MiB) × e00/e01/e05/e09 = **48 cells, viols=0,
  dualfail=0, fullfail=0** (`batch_driver dual --full`, tip-built
  driver; lib sources identical). Spot `plen`/`alen` identical to
  tip final-census results in 48/48 cells.
- Encode bytes unchanged: `git diff` touches only the test and
  docs — `port/src`/`port/include` diff empty by construction.
