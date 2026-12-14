# p9chunkflip — e09 primed mirror AUTO default (perf P1-A9 flip completion)

- Base: `36ad83891` (p9flip + pe9chunk + pchunkflip merged), branch
  `lanes/p9chunkflip`, lane WT `wt/r`.
- Verdict: **DONE per brief gates** — census2 (564 cells)
  `viols=0 dualfail=0 fullfail=0` in default (AUTO ×4 knobs),
  `LZMESH_MT_MIRROR9_CHUNK=0`, and `=1`; `make test` GREEN
  clean-env under default with one smaller-only re-pin; bench
  default: tm16 e09 ST 20.900ms olen 1378, words16 e09 olen
  2402247, fib16 e09 unchanged (234B, ST 2.317ms); worker-invariant.
- Change: `port/src/lzmesh_enc.c` (new `lzmesh_mt_mirror9_chunk_mode`
  wrapper over the shared `lzmesh_mt_env_mirror_mode`; the e09
  primed arm of `mirror9_on` takes AUTO/force/stock from
  `LZMESH_MT_MIRROR9_CHUNK`, AUTO evaluating
  `lzmesh_mirror_auto_want` on the virtual primed buffer exactly
  like pchunkflip's e05 primed arm; doc comments updated) plus
  1 test re-pin (§Gates). Whole-route AUTO (`LZMESH_MT_MIRROR9`,
  p9flip) and primed-e05 AUTO (`LZMESH_MT_MIRROR_CHUNK`,
  pchunkflip) are untouched; no discriminator threshold changes.

## Semantics

`LZMESH_MT_MIRROR9_CHUNK` selection in `lzmesh_u37_build` via the
shared `lzmesh_mt_env_mirror_mode(name)` (same parse rules as the
other three mirror knobs: strtoull base 10, whole string,
ERANGE = unparseable). Evidence: tm16 e09 ST probe, WT build
(scratch `semantics.txt`):

| `LZMESH_MT_MIRROR9_CHUNK` | mode | olen | fnv |
|---|---|---|---|
| unset | AUTO | 1378 | `7a1e35b86eda11a9` |
| `""` (empty) | AUTO | 1378 | same |
| `abc`, `1x`, `999…9` (unparseable/ERANGE) | AUTO | 1378 | same |
| `1`, `2` (nonzero) | force mirror | 1378 | same |
| `0` | force stock | 317748 | `edde716def49f20a` (= base unset) |

Applies only on e09 primed legs (`level==9 && (prime!=0 ||
nonfirst) && !suppress && size>=LZMESH_MIRROR_MIN(262144)`); the
discriminator runs only when AUTO and those conditions hold, on
the virtual `[src-prime, size+prime)` buffer `(mt_psrc, mt_psize)`
— a pure function of virtual bytes + length + prime, hence
worker-invariant (§Gates). Chunk-0 legs stay on the whole-route
`LZMESH_MT_MIRROR9` knob; stitch chunk parses keep stock. The
pe09 keep-best suppression (`lzmesh_mt_mirror9_suppress`, incl.
the FXLARGE job flag and streaming segment candidates) gates this
arm in every mode, so `MIRROR9_CHUNK` alone cannot change any
non-e09 output (§Gates).

## First measures (base binary; then AUTO outcomes)

Base `36ad83891` archive build, ST (`workers=1`), e09; stock =
base unset (= base `=0`, byte-identical), chunk-force = base
`LZMESH_MT_MIRROR9_CHUNK=1` with the other knobs unset (AUTO).
Apple sizes live via `batch_driver --full` (scratch
`measure-first-base.txt`, `measure-first-apple.tsv`, `disc-stats.txt`).

| Shape (e09) | stock | chunk-force | Apple | AUTO outcome (WT default) |
|---|---|---|---|---|
| html8m | 1587855 | 1568724 | 1593584 | **stocks** → 1587855 (== stock/`=0`, fnv `363a853b6a936b86`) |
| html16m | 3165099 | 3165099 | 3172506 | 3165099 (whole-routed; primed arm inert) |
| tm16 | 317748 | 1378 | 706257 | **mirrors** → 1378 (== `=1`, fnv `7a1e35b86eda11a9`) |
| words16 | 2625917 | 2402247 | 2638610 | **mirrors** → 2402247 (== `=1`, fnv `374e1a69461804b3`) |
| fib16 | 234 | 234 | 33680 | 234 (whole-routed; unchanged) |

Html8m AUTO decision, per primed virtual build
(`LZMESH_MIRROR_DISC_STATS=1`, WT default): every build stocks —
chunk0 `size=2097152 hit8=98046 distinct=51 ge64=0 want=0`, primed
builds `size=4194304 hit8=98033/97674/97756 distinct=51 ge64=0
want=0` (probes=126759 each). Distinct 51 > 40 fails clause 1 and
ge64 0 fails clause 2, exactly as on the e05 primed arm
(pchunkflip) and the e09 whole route (p9flip). Result 1587855 is
the brief's stock branch and ≤ Apple 1593584 (margin 5729B); the
forced head-8 primed win (1568724, pe9chunk) is not taken by AUTO
because the shared discriminator stocks html content. Tm primed
builds all mirror (`hit8=126759/126759 distinct=2 want=1`, 7
primed builds + chunk0) and words primed builds all mirror
(`hit8≈1257xx distinct=23 want=1`, 7 primed builds + chunk0), so
the tm/words primed gains land in the default with no threshold
changes.

## Gates

Scratch (all harness copies/builds/outputs):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/p9chunkflip/tmp-api-tmp/scratch`
(`run_census2.py` copied from evidence with ROOT=scratch/census,
vectors=this WT, TMPDIR=scratch, BIN/OUT via env; `batch_driver.c`
from evidence `perfharness1-src` built from WT/base sources;
bench `bench.c` copied from parent-verify `perfr8`; before-builds
from `git archive 36ad83891` in `base-src/`; shapes from p9flip's
`gen_shapes.py` replicating perfr8 fills + xqual html — base
values reproduce pe9chunk/p9flip records exactly: html8m e09
stock 1587855 / chunk-force 1568724, tm16 e09 stock 317748 /
force 1378, words16 e09 force 2402247, fib16 e09 234).

- **Census default (AUTO ×4)**: `FINALCENSUS2 cells=564 viols=0
  dualfail=0 fullfail=0`.
- **Census `LZMESH_MT_MIRROR9_CHUNK=0`**: same line.
- **Census `LZMESH_MT_MIRROR9_CHUNK=1`**: same line.
- Census corroboration (560 unique keys/mode; base runs same
  harness): WT `=0` vs base unset **0 differing cells** (force
  stock = base bytes); WT `=1` vs base `=1` **0 differing cells**;
  AUTO == `=1` on all 560 keys (0 differing vs `=1`); AUTO vs `=0`
  differs on exactly 3 cells, all e09 primed-chunk-route cells,
  all smaller under AUTO: `gen-words-16777216` e09
  2624897→2401504 (Apple 2637762), `gen-mixed-16777216` e09
  9699721→9603911 (Apple 9708061), `gen-pool-16777216` e09
  1809170→1164650 (Apple 1884603). AUTO matches neither mode on
  **0 cells**; AUTO is larger than base stock on **0 cells**;
  **0 non-e09 cells** differ in any compare. Min margin 0 in
  every mode (ties only: `plen==alen` incompressible cells).
- **`make test` clean-env default** (`env -i PATH HOME TMPDIR`):
  rc=0, `ROOT-TEST-GREEN`, 0 FAIL lines. Exactly 1 initial
  failure, re-pinned smaller-only (repo precedent; no bound
  raised, nothing over Apple): `test_ambistate` pin-t1-e09
  934405/`ddac9f6722d9f130` → 621058/`0310b88929a2c661`
  (pool-like 8MiB+4KiB shape; Apple e09 1015548; scratch
  `t1probe` replication: WT `=0` reproduces the old pin
  byte-exact 934405/`ddac9f6722d9f130`, WT `=1` == AUTO at
  621058/`0310b88929a2c661`; `ambistate: pass=7 fail=0`).
  `test_wa104_xqual` unchanged (html8m e09 AUTO stocks primed
  legs: 1587855 ≤ Apple 1593584).
- **Worker invariance**: ST (w=1) / MT (w=0) / W8 byte-identical
  (olen+FNV) on fib16/tm16/words16/html8m/rand16 × e05/e09 under
  default AUTO (10/10 groups, 30/30 rows).
- **Knob independence**: e05 controls under WT default equal
  base bytes exactly (tm16 e05 222500/`7b634fa15b5328d5`,
  words16 e05 2405879/`8a83b145e1d0a57f`, fib16 e05
  225/`55e2793d21134835`, html8m e05 1584848/`1af8aa6faaf16375`);
  census non-e09 cells 0 differ in every compare (above).
- **Size ≤ Apple**: every census cell in every mode and every
  probe/bench cell, incl. html8m probes (e09 AUTO 1587855 ≤
  1593584; e05 1584848 ≤ 1589026) and html16m e09 (3165099 ≤
  3172506).

## Bench (before = base `36ad83891` archive bench, knob unset;
after = WT; perfr8 `bench.c`, median of 9, ST=`encode_ex`
workers=1, MT=workers=0; all four runs back-to-back same session;
verbatim in scratch `bench-base-unset.txt`, `bench-wt-auto.txt`,
`bench-wt-zero.txt`, `bench-wt-one.txt`)

| Shape | lvl | before ST/MT (ms) | WT AUTO ST/MT | WT `=0` ST/MT | WT `=1` ST/MT | olen before→AUTO (alen) |
|---|---|---|---|---|---|---|
| tm16 | e09 | 142.004/40.191 | **20.900/9.875** | 138.502/39.628 | 20.705/9.952 | 317748→**1378** (706257) |
| tm16 | e05 | 125.249/31.652 | 121.924/30.496 | 126.544/31.348 | 127.150/31.506 | 222500→222500 |
| words16 | e09 | 156.074/43.428 | 154.915/43.323 | 160.941/43.764 | 154.391/43.134 | 2625917→**2402247** (2638610) |
| words16 | e05 | 265.454/68.351 | 263.189/68.271 | 271.539/69.449 | 272.607/69.609 | 2405879→2405879 |
| fib16 | e09 | 2.425/2.410 | **2.317/2.324** | 2.401/2.413 | 2.376/2.377 | 234→234 (33680) |
| fib16 | e05 | 4.165/4.175 | 4.072/4.087 | 4.173/4.188 | 4.206/4.189 | 225→225 |
| chunked16 | e09 | 253.112/143.629 | 253.544/144.545 | 302.987/165.938 | 231.716/138.482 | 12599504→12599504 (`=1` 12600472; alen 12611784) |
| chunked16 | e05 | 248.440/243.079 | 242.845/249.791 | 336.865/333.041 | 260.678/256.969 | 12598514→12598514 |
| rand16 | e09 | 116.326/50.824 | 124.873/53.161 | 125.732/56.685 | 98.391/40.417 | RAW→RAW (16777222) |
| rand16 | e05 | 39.570/16.410 | 40.383/16.611 | 40.656/16.761 | 40.528/16.771 | RAW→RAW |

Brief gate rows: tm16 e09 AUTO ST 20.900ms ≤25ms ✓ (pe9chunk
all-knobs reference 20.492ms; AUTO within noise of forced
20.705ms); words16 e09 olen 2402247 ≤2405356 ✓; fib16 e09
unchanged (olen 234, AUTO ST 2.317ms vs base 2.425ms) ✓.
`=0` olen equals before-olen on every row (force-stock = base).
AUTO olen equals `=1` on tm/words/fib e09 and before/`=0` on
chunked/rand (the discriminator stocks chunked16 primed legs in
AUTO, avoiding the forced-mode +968B growth 12600472; census
AUTO == `=1` has no chunked bench shape). periodic251/zeros16
rows: olens identical in all modes (284/27). ST times drift
under load (the `=0` chunked rows show inflated Apple times too,
23.267/20.636ms vs ~15–18ms in neighboring runs); olen values
and mode equalities are exact.

## Notes

- Knob-only reproducibility: unset = AUTO (default); `=0`
  reproduces base bytes exactly (census 0 differing cells vs
  base unset, bench olens, probe FNVs); `=1` reproduces base
  forced bytes exactly (census 0 differing cells vs base `=1`).
- AUTO == force on every census cell in this harness (the three
  primed-route cells all take clause-1/2 mirror decisions on
  their virtual buffers); the stock branch is exercised by the
  html8m/chunked16 probes above and by every non-primed-route
  cell. Known missed primed win, all ≤Apple via stock: none in
  census; html8m primed head-8 force would save a further
  19131B (1587855→1568724) but the shared discriminator stocks
  html content by design (pchunkflip/pdisc precedent).
- Stitch chunk parses and e00/e01 primed legs keep stock parses;
  streaming non-first segments at e09 take the AUTO primed route
  under the same predicate (pmchunk/pe9chunk precedent),
  cross-level segment candidates suppressed.
