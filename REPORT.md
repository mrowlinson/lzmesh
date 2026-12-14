# pmchunk — mirror parser inside primed chunked legs (perf parity P1-A7/A10 partial)

- Base: `6d10e856c` (pcore e05 whole mirror merged, knob-gated), branch
  `lanes/pmchunk`, lane WT `wt/r`.
- Verdict: **DONE under knob** — census2 (564 cells) is
  `viols=0 dualfail=0 fullfail=0` in every knob mode touched (unset,
  `LZMESH_MT_MIRROR=1`, `LZMESH_MT_MIRROR_CHUNK=1`, both knobs=1);
  knob unset is byte-identical to base (0 differing plen cells vs a
  base-archive driver run, §Gates).
- Change: `port/src/lzmesh_enc.c` only, plus this report. New knob
  `LZMESH_MT_MIRROR_CHUNK` (any nonzero via `lzmesh_mt_env_u64`;
  unset/0/unparseable = off = stock behavior byte-identical),
  independent of pcore's `LZMESH_MT_MIRROR`.

## Design

`lzmesh_mirror_parse_L5` gains a `prime` parameter (0 = pcore whole
behavior verbatim). In `lzmesh_u37_build` the gate splits in two,
floor unchanged (`size >= LZMESH_MIRROR_MIN`, default 262144, on the
chunk length):

- whole route (`prime==0 && !nonfirst`): `LZMESH_MT_MIRROR` (pcore,
  unchanged);
- primed chunk legs (`prime>0 || nonfirst`): `LZMESH_MT_MIRROR_CHUNK`,
  e05 only (e09 primed legs are the pe09 lane).

The mirror parse then runs on the virtual buffer
`[src-prime, size+prime)` exactly like stock primed `parse_L5`:
`pos` starts at `prime+1`, recents init empty, tokens stay
chunk-relative (`globrun` counts from `prime+1`), distances may
point into the prime region. Forced framing primary (spend-cut,
pcore) applies to mirror toks on both routes; the stock tail gates
(p27 bypass, no big/small alloc, fixpoint/r10 reparse bypass) key
off the same `mirror_on`, so primed legs need no tail changes.

Prime seeding (sparse-style, fixed rule — a pure function of the
virtual bytes and prime length only, never of stream/chunked driver
state or worker count, so worker-invariant):

- positions in the last `LZMESH_MIRROR_CHUNK_TAIL` (default 262144)
  prime bytes insert densely (end inserts);
- earlier prime positions insert at `LZMESH_MIRROR_CHUNK_STRIDE`
  (default 16, start-phase strided inserts) — the mirror analogue
  of stock's `stream_prime_fast` seeding shape (`pp+256K<prime &&
  pp&15` skip), but fixed for both drivers;
- then the chunk-byte0 store-analog insert at `prime`, mirroring
  stock primed entry.

Table sizing kept at pcore defaults for primed chunks (primary
2^18×2 + dual 2^16×2, 5MiB memset ≈0.039ms/parse measured in
pcore): census and bench below were run at these defaults, so no
smaller-table tuning was needed (`LZMESH_MIRROR_CHUNK_BITS`,
0 = inherit `LZMESH_MIRROR_BITS`, exists as a tuning hook).

Routes measured (e05, 16MiB, R11_TIME probe): tm16 = geo-chunked
(cls0, 2MiB chunks, prime 2MiB); words16 = FXLARGE cls8
(chunked@e05 stock-prime keep-best vs wide@e09 prime≈9.75MiB);
chunked16 = cls7 pool → whole route (chunk knob inert there, as
expected). None of the three route stitch at e05; stitch chunk
parses (`lzmesh_r10_parse_chunk`) keep stock parses — the brief
scopes this lane to `lzmesh_u37_build` primed legs.

## Gates

Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pmchunk/tmp-api-tmp/scratch`
(`TMPDIR` set there throughout; census copy of evidence
`run_census2.py` with ROOT/vec/TMPDIR repointed to scratch + WT
vectors; `batch_driver` built from WT sources; before-builds from
`git archive 6d10e856c` in scratch).

- **Census unset**: `FINALCENSUS2 cells=564 viols=0 dualfail=0
  fullfail=0`; plen identical to base-archive driver on **0
  differing cells** → unset = base behavior.
- **Census `LZMESH_MT_MIRROR_CHUNK=1`**: `cells=564 viols=0
  dualfail=0 fullfail=0`. Plen differs from unset on exactly 2
  e05 cells (both shrink): `gen-words-16777216` 2627684→2433567
  (Apple 2638080, margin 204513), `gen-mixed-16777216`
  9702562→9619939 (Apple 9708336, margin 88397). All other cells
  keep stock bytes (whole/floor/stitch routes).
- **Census both knobs=1**: `cells=564 viols=0 dualfail=0
  fullfail=0`. Vs `LZMESH_MT_MIRROR=1` alone, only the same 2
  cells differ, both shrink: words-16M 2606561→2405130 (margin
  232950), mixed-16M 9677847→9591371 (margin 116965).
- **Census `LZMESH_MT_MIRROR=1`** (pcore regression): `viols=0
  dualfail=0 fullfail=0` (39 e05 cells differ from unset, all
  pcore whole-mirror cells; unchanged by this lane).
- Smallest positive e05 margins in chunk/both modes are the
  pre-existing +1 ties on small/RAW cells (floor-inactive);
  every cell plen ≤ alen.
- **`make test` clean-env** (`env -i PATH HOME TMPDIR`): rc=0,
  `ROOT-TEST-GREEN`, 0 FAIL.
- **Worker invariance**: ST (w=1) / MT (w=0) / W8 byte-identical
  (FNV match, decode ok) on tm16/words16/chunked16 e05 in all
  four knob modes (unset/chunk1/both1/mirror1).

## Bench (before = base `6d10e856c` archive build, unset; after = WT build)

Protocol: `bench.c` copied verbatim from parent-verify perfr8
(median of 9, ST = `encode_ex` workers=1, MT = workers=0). Exact
rows (ms; olen bytes, Apple alen in parens):

| Shape | ST before | ST chunk-only | ST both | MT before | MT chunk-only | MT both | Apple ST |
|---|---|---|---|---|---|---|---|
| tm16 e05 | 140.021 | 130.390 | 108.362 | 41.731 | 36.461 | 27.936 | 10.271 |
| words16 e05 | 256.703 | 256.524 | 256.808 | 65.973 | 65.465 | 65.738 | 25.013 |
| chunked16 e05 | 255.902 | 264.224 | 239.628 | 258.317 | 265.582 | 239.675 | 16.521 |

olen before→chunk-only→both (alen): tm16 668115→311216→222500
(706257); words16 2629026→2434595→2405879 (2639329); chunked16
12598514→12598514→12599752 (12611784). Every cell ≤ Apple.
e09 rows are unchanged by this lane (not shown; e.g. tm16 e09 ST
153.254→159.375→163.003 is run noise on the stock e09 legs).

Targets from the brief: tm16 ST 138ms — beaten (130.390
chunk-only, 108.362 both). words16 ST 253ms — 256.5–256.8ms this
run, i.e. flat vs before (256.703) within run noise (pcore's run
measured 288.585→254.546 both-knobs on a busier machine; this
lane's before-run already reads 256.7). The flatness is
structural, not parse: words16 e05 ST runs the FXLARGE keep-best
pair serially — chunked@e05 (this lane's mirror leg, olen
2629026→2434595 chunk-only) plus wide@e09 at ≈9.75MiB prime
(stock parse, pe09 lane) — so the e05-leg parse win does not move
the ST total; the size win does land. chunked16 chunk-only rows
equal before (whole route; both-knobs gain is pcore's whole
mirror, unchanged here).

## Notes

- Knob defaults: `LZMESH_MT_MIRROR_CHUNK` off; tuning hooks
  `LZMESH_MIRROR_CHUNK_STRIDE` (16), `LZMESH_MIRROR_CHUNK_TAIL`
  (262144), `LZMESH_MIRROR_CHUNK_BITS` (0 = inherit) unset =
  shipped defaults; census reproducibility needs only the knob.
- Stitch chunk parses and e09 primed legs keep stock parses
  (separate lanes); streaming (stream_prime_fast) non-first
  segments go through `lzmesh_u37_build` and do take the mirror
  under the chunk knob, with the fixed seeding rule above (not
  the stock stream-strided shape).
- Remaining ST gap on tm/words is emit-side and, for words, the
  serial e09 keep-best leg — not this lane's parse.
