# POOLFRAGXL — large-fragment pool whole-stream size violations

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/poolfragXL/wt/r`,
  branch `lanes/poolfragXL` off `27a19f9ec`. Scratch only under
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/poolfragXL/tmp-api-tmp/`
  (builds, bed inputs/outputs, probes; TMPDIR there).
- Changed: `port/src/lzmesh_enc.c` (pool signature tiers, routing
  cls=7/9, encode_whole pool keep-best, strict leg sequentialization),
  `port/tests/unit/test_poolfragxl.c` (new, 10 checks),
  `port/tests/unit/test_ambistate.c` (1 pin updated, shrink, below).

## Numbers first

- Bed A (216 cells, §1): **viols 70 -> 3**, dual-decode fail 0/216.
  Residual 3 = one parse micro-gap family (§5 nogo, +201/+206/+208B).
- Bed B text-fragment spot (54 cells @8MiB): viols 0 pre and post.
- Route matrix pre-fix (216 cells): default **70 viols**, whole-stream
  **26 viols**, stitch (4/8MiB tier) 22/108 viols.
- vs tip on bed A: shrank 172 cells, grew 1 (+2,923B, still -54,724B
  vs Apple), byte-identical 43, same-size-different-bytes 0.
- `make test` (root): **ROOT-TEST-GREEN** (ramapi 502/0, ambistate
  7/0 with re-pin, poolfragxl 10/0). Battery smoke PASS 128/0.
  Battery full seed0: 752 cells, 17 ENC_DIFF pre-existing (identical
  tip/new findings files), 0 size viols either build.
- Perf ABBA (gated pool class): 1.34x-2.71x slower (§6); non-pool
  control 1.02x. Size gate is hard; perf trade documented, not hidden.

## 1) Bed (documented equivalent gens)

ramAPI's scratch generators are gone (lane scratch deleted); per brief
fallback, equivalent documented gens in the ramAPI test family
(`port/tests/unit/test_ramapi.c` kind=3 pool): fragment id k byte
stream = xorshift32 seeded `0x9E3779B9 ^ (k+1)*2654435761 ^ 0x504F4F4C`,
emit `xs>>24`; pick stream seeded `0xC0FFEE ^ F ^ P*1000003`, id=`xs%P`,
fill whole fragments (prefix-consistent in n). Reference gen.c + driver
in scratch (`pf-bed/`), deterministic.

- Family A (primary): random-byte fragments.
  F {4K,16K,64K,256K,512K,1M} x P {16,64,256} x n {4M,8M,16M,32M}
  x {e01,e05,e09} = **216 cells**.
- Family B (content spot): textlike-word fragments, same grid @8MiB
  = 54 cells.
- Per cell: Apple encode (oracle_probe), port encode default env
  (`LZMESH_R11_TIME=1` captures routing cls), port-decodes-Apple and
  Apple-decodes-port exact checks. Route matrix pre-fix additionally:
  whole (`LZMESH_MT_DISABLE=1`) 216 cells, stitch (`LZMESH_MT_STITCH=1`)
  108 cells (4/8MiB tier), forced chunk/prime sweep on viol cells.

Pre-fix viol map (default route, family A, 70/216), by level:
e01 13, e05 30, e09 27. By fragment size: F4K 4, F16K 10, F64K 12,
F256K 17, F512K 15, F1M 12 (32MiB rows dominate F1M). Worst cells:
512K/16@8M e05 +1,401,958 (cls4 chunked); 64K/64@8M e05 +1,774,689
(cls4; whole-stock = single RAW 8,388,614 vs Apple 5,818,797);
512K/16@32M e05 +7,150,188. Family B @8M: 0 viols — defect is
random-fragment specific (incompressible fragments + far repeats).

My F64K/P64@8M equivalent reproduces the ramAPI disclosure shape:
Apple e05 5,818,797 (ramAPI gen 5,424,471), tip whole e05 RAW-decline,
tip default e05 7,593,486.

## 2) Diagnosis (which path, why Apple wins)

Three distinct mechanisms, all measured (block dumps via scratch
`parse_blocks.py`, route matrix, chunk/prime sweeps):

1. **cls4 chunked+prime loses (30 cells).** POOLSTITCH routes strong
   pools (20% gate, e05/e09) to chunked n/2+prime16M. Non-first finder
   reach saturates: prime 16M->64M gives identical bytes (READJ7 note
   confirmed), so far fragment repeats stay missed while whole-stream
   takes them. Whole beats cls4-chunked on every e01/e05 viol cell.
2. **Stock chunked misses diluted pools (detector gap).** The 20%
   strong gate cannot see large-fragment pools: replica of
   `lzmesh_mt_pool_frag` (bit-exact vs captured cls per cell) measures
   F256K/P64@8M 6.25% hits, F256K/P256@16M 3.12% (one 256KiB hit run),
   F1M/P256@32M 6.25%. Stock chunked loses +209K..+505K there; whole
   passes (<=0). e01 was also excluded from the pool detector entirely.
3. **Whole-stream parse gaps (26 cells remain under whole route).**
   Block dumps (64K/64@8M): Apple e05 = 66 RAW grid blocks + 29 COMP;
   port whole e05 = **1 RAW block** (u37 tail est-decline -> RAW last
   resort: e05 parse tokens are literal-heavy, est_total >= raw_total);
   port e01/e09 whole compress normally (25/22 COMP). e09 whole gaps:
   256K/16@8M whole = RAW-decline (+4,700,231) while cls4 chunked
   passes near (+4,462); 64K/256@8M e09 whole +40,564, chunk1M+prime16M
   -42,243. Apple wins via whole-stream block schedule + far matches
   in one parse; no single chunk geometry reproduces it (sweep:
   chunk1M+prime16M fails small-frag F4K/F16K e09 +59..+2871 and
   32MiB strong cells +0.6M..+3.1M where whole/cls4 pass).

## 3) Fix (detector + routing + parse candidate, gated)

- **Detector** (`lzmesh_mt_pool_sig`, replaces `lzmesh_mt_pool_frag`
  body): same scan, two tiers. Strong = old 20% gate, preserved
  bit-for-bit via snapshot at the old truncated-reject point (census
  pool routing verdicts unchanged). Weak = 5% hit rate OR >=64KiB
  consecutive-hit run (text control 0.73%/4KiB run, random 0% — run
  leg separates exact-fragment repeats from coincidental hits).
- **Routing** (geometry2/dispatch): strong-or-weak pool at e01/e05 ->
  whole route (cls=7). At e09 -> **cls=9 dispatch double-keep-best**
  {whole-stock, chunked(2MiB, prime_all=16MiB)} (1MiB chunk below the
  8MiB MT threshold, new pre-threshold e09 pool leg), strictly-smaller
  wins. e00 untouched. Cls4/POOLSTITCH chunked-n/2 route retired.
- **Parse candidate** (`lzmesh_encode_whole`, E05SCHED pattern):
  pool-signature (weak+) >=2MiB, non-periodic, levels e01/e05/e09 ->
  try the other two levels' stock whole encodes, keep strictly
  smallest. Fixes e05 RAW-decline (candidate e09 parse: 3,654,716 vs
  Apple 5,818,797 @64K/64-8M) and COMP-but-viol whole cells
  (min-of-levels passes 18/26 pre-fix whole-viols).
- **Strict mode:** cls9 chunked leg sequentializes to workers=1 under
  strict workspace (prime-span builds reuse freed carve; bytes are
  worker-independent). Probe @256K/16-8M e09: strict at queried
  q=196,523,067 succeeds byte-identical, fallback delta 0.

## 4) Gates

- Bed A post-fix: **216 cells, viols 3, dualfail 0** (pre 70).
  Bed B post: 54 cells, viols 0, dualfail 0.
- `make test` root (BUILDDIR=scratch): **ROOT-TEST-GREEN**, incl.
  ramapi 502/0, ambistate 7/0, poolfragxl 10/0 (new: e05 RAW-decline
  witness size+roundtrip+determinism, e09 cls9 witness).
  Ambistate re-pin: T1 pool-like e09 1,009,043 -> 988,276B
  (fnv dc742433959f4577 -> 3bb1d1f923c6523a), still -26,272B vs
  Apple 1,015,548 — the census-pool class shrinks under cls9.
- Battery: smoke PASS (128 cells, 0 fail buckets). Full tier seed0
  (752 cells): 17 ENC_DIFF, files identical tip-vs-new, every cell
  port_len <= apple_len both builds (pre-existing diffs, §README).
- Determinism: repeat-encode identical + workers 1/8 identical on
  5 cells spanning cls7/cls9/stock (fnv compare). PASS.
- Controls audit (text/rand/inc/dense4/per64k/runs/zeros @8MiB x
  e01/e05/e09 vs Apple+tip): all <= Apple; byte-identical to tip
  except per64k e01/e05 (keep-best shrink -44,045/-4,205B via e09
  candidate, still <= Apple). Bench corpus snapshots unchanged.
- Census2/census3 harness is not in this WT (lane evidence, ramAPI
  precedent): substituted by bed A/B + battery + controls + ambistate
  T1 (census-pool replica). Parent census2 rerun at merge is the
  confirming gate; expected changed cells are pool-class only
  (cls7/cls9 routes + keep-best), each <= tip size except the one
  enumerated grew cell (64K/64@8M e09 +2,923B, margin -54,724B).

## 5) Residual nogo — (64K, pool16, e09) parse micro-gap

Post-fix viols: (65536,16,8M,e09) +201, (…,16M) +206, (…,32M) +208.
Evidence no bounded route fixes it: measured routes @8M — whole-stock
+201, whole+keepbest +201 (candidates worse), cls4-chunked +254,
stitch +190, chunk{1M,1.5M,2M,3M,4M,6M}xprime{16M,64M} +146..+519.
Block schedules port-vs-Apple match (same ds sequence; @4M analog
19 blocks, COMP ds near-identical, fo diffs sum to +201) — token/
Huffman micro-divergence in the e09 parse, same open class as
census3 alpha5-e09 (+14B, reported not guess-fixed there). Needs an
e09 parse-exactness lane; not routed around here. Size: +0.002%.

## 6) Perf ABBA (tip vs new, CLI wall min of 5 interleaved rounds)

| cell | tip ms | new ms | ratio |
|---|---|---|---|
| census-like words-pool 16M e05 (cls7) | 110.9 | 300.1 | 2.71x |
| census-like words-pool 16M e09 (cls9) | 128.9 | 196.4 | 1.52x |
| 64K/64@8M e05 (cls7+keep-best) | 80.0 | 178.3 | 2.23x |
| 64K/64@8M e09 (cls9) | 140.9 | 189.3 | 1.34x |
| 256K/16@8M e09 (cls9) | 70.0 | 162.9 | 2.33x |
| 512K/16@8M e05 (cls7) | 63.2 | 134.3 | 2.12x |
| 64K/16@8M e09 (cls9) | 94.9 | 204.1 | 2.15x |
| control non-pool 8M e05 | 55.1 | 56.0 | 1.02x |

Cost shape: whole-ST route replaces MT chunked on cls7, plus up to
2 candidate whole encodes (keep-best) or 1 whole + 1 chunked encode
(cls9). Non-gated inputs pay only the signature scan (~1-2%).

## Verdict

fix=detector+route+parse-keepbest (bed 70->3, residual e09 parse
micro-gap nogo with evidence). Existing non-pool bytes unchanged
(controls + battery findings identical; pool class changed by design,
enumerated above).

POOLFRAGXLDONE bed_cells=216 viols=70->3 fix=detector/route/parse-keepbest(+e09-64K16-microgap-nogo)
