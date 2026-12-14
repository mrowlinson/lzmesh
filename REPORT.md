# pchunkflip — primed chunk mirror AUTO default (e05 primed legs, per-chunk discriminator)

- Base: `07baca87c` (pdisc merged: whole-route `LZMESH_MT_MIRROR`
  AUTO default-on; pmchunk primed chunk mirror knob-off), branch
  `lanes/pchunkflip`, lane WT `wt/r`.
- Verdict: **DONE per brief gates** — census2 (564 cells) `viols=0
  dualfail=0 fullfail=0` in chunk-knob AUTO (default), `=0`, and
  `=1` modes (whole knob default AUTO throughout); `make test`
  GREEN clean-env under default with zero re-pins; bench default:
  tm16 e05 olen 579399→222500, words16 e05 olen 2607506→2405879
  vs base, both ≤Apple; html8m-shape MT 1584848 ≤ Apple 1589026;
  worker-invariant (ST/MT/W8 byte-identical everywhere measured).
- Change: `port/src/lzmesh_enc.c` only (+48/−19 incl. comments):
  generalized the PDISC mode parser to
  `lzmesh_mt_env_mirror_mode(name)` with
  `lzmesh_mt_mirror_chunk_mode()` for `LZMESH_MT_MIRROR_CHUNK`,
  and the primed-leg gate in `lzmesh_u37_build` now selects
  stock/force/AUTO exactly like the whole route. Whole-route AUTO
  (pdisc) untouched. No test re-pins.

## Semantics

`LZMESH_MT_MIRROR_CHUNK` selection (same parse rules as pdisc:
strtoull base 10, whole string, ERANGE = unparseable):

| `LZMESH_MT_MIRROR_CHUNK` | mode | tm16 e05 MT | html8m e05 MT |
|---|---|---|---|
| unset | AUTO | olen=222500, fnv `7b634fa15b5328d5` | olen=1584848, fnv `1af8aa6faaf16375` |
| `""` (empty) | AUTO | 222500, same fnv | 1584848, same fnv |
| `abc`, `1x`, `999…9` (unparseable/ERANGE) | AUTO | 222500, same fnv | 1584848, same fnv |
| `1`, `2` (nonzero) | force mirror | 222500, same fnv | 1613665, fnv `a0dde41d9f29cee0` (>Apple; force knob) |
| `0` | force stock primed | 579399, fnv `a6045db041218797` (= base default bytes) | 1584848, same fnv |

Applies only under the proven primed conditions (`level==5 &&
(prime>0 || MT non-first) && chunk_size>=LZMESH_MT_MIRROR_MIN
(262144)`); the discriminator runs only when AUTO and those
conditions hold (short-circuit), per primed chunk build.

## Discriminator input: virtual buffer (chosen) vs chunk bytes

In AUTO the gate evaluates `lzmesh_mirror_auto_want(mt_psrc,
mt_psize)` — the virtual `[src-prime, size+prime)` buffer the
mirror parse would consume, prime donors included — not the
chunk bytes alone. It is a pure function of virtual bytes +
length + prime (all worker-invariant), so output bytes cannot
vary with worker count.

Justification by measurement: both evaluations (built as
scratch variants A=virtual, B=chunk-bytes) give **identical
decisions and identical output bytes on every measured shape** —
html8m, tm16, words16, rand16, fib16 (bench fills) and census
kinds mixed-16M, per1m-8M, per1000003-8M, per64k-16M,
sparse-16M, dense4-16M, longrep-12M, pool-16M, each at
ST/MT/W8 (A/B fnv equal everywhere; verbatim in scratch
`discA-*.err`, `discB-*.err`, `ab-A-default.txt`,
`ab-B-default.txt`). Signals differ only in counts (e.g. tm16
primed builds: chunk-only ge64=34 vs virtual ge64=0; clause 1
fires either way). Virtual was kept because it measures the
actual parse input and donor pool (prime-seeded positions are
part of what the parse sees), and it captures long-lag content
whose chunk bytes alone look donor-poor but whose prime holds
the donors; no measured cell separates the two, and census
corroboration (§Gates) shows AUTO never needs the other mode.

Per-build PDISC stats (variant A, default, reps=1): html8m
primed virtual builds (size=4194304) hit8≈0.77, distinct=51 →
want=0 on every build; tm16 hit8=1.000, distinct=2 → want=1;
words16 hit8≈0.993, distinct=23 → want=1; rand16 hit8=0 →
want=0. Same thresholds/envs as pdisc (no new tuning knobs).

## Measure-first (forced chunk mirror, base code, reps=5 medians)

`LZMESH_MT_MIRROR_CHUNK=1` vs stock primed (`=0` both knobs),
MIRROR default AUTO except the primed-only row:

| Shape | stock olen | chunk-force olen | AUTO outcome needed |
|---|---|---|---|
| html8m (MT chunked) | 1584848 (≤Apple 1589026) | 1613665 (**>Apple by 24639**) | stock primed (distinct 51) |
| tm16 e05 | 668115 pure stock; 579399 whole-AUTO only | 222500 (−356899 vs base default) | mirror primed |
| words16 e05 | 2629026 pure stock; 2607506 whole-AUTO only | 2405879 (−201627) | mirror primed |
| rand16 e05 | 16777222 RAW, ST 38.2ms / MT 16.2ms | 16777222 RAW, ST 153.6ms / MT 61.9ms (**~4x time**) | stock primed (hit8 0) |

Primed-only isolation (`MIRROR=0 CHUNK=1`): tm16 311216,
words16 2434595, html8m 1613665 — the primed legs alone carry
the tm/words gains and the html loss, as the discriminator
requires. AUTO (final build) reproduces the forced outcomes:
tm16/words16 = `=1` bytes, html8m/rand16 = stock bytes (§Bench).

## Gates

Scratch (all harness copies/builds/outputs):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pchunkflip/tmp-api-tmp/scratch`
(`TMPDIR` set there throughout; `run_census2.py` copied from
evidence `run_census2.py` with ROOT/vec/TMPDIR repointed to
scratch + this WT's vectors — generation verified identical to
the evidence copy modulo those paths; census inputs reused
read-only from the pflip census scratch; `batch_driver.c` from
the same evidence built from WT `lzmesh_enc.c`/`lzmesh_dec.c`;
bench `bench.c` copied verbatim from parent-verify `perfr8`;
base builds from `git archive 07baca87c`; html shapes replicated
from `test_wa104_xqual`'s generator — `gen_html` seed `0x87E04`
copied verbatim into the probe, stock out 1584848 confirms exact
replication vs the pdisc report).

- **Census chunk-AUTO** (knob unset): `FINALCENSUS2 cells=564
  viols=0 dualfail=0 fullfail=0`.
- **Census `LZMESH_MT_MIRROR_CHUNK=0`**: same line, `viols=0
  dualfail=0 fullfail=0`.
- **Census `LZMESH_MT_MIRROR_CHUNK=1`**: same line, `viols=0
  dualfail=0 fullfail=0`.
- Census corroboration (560 unique keys/mode): chunk `=0` vs
  `=1` differ on only 2 cells (mixed-16M e05, words-16M e05);
  AUTO matches `=1` on all 560 and `=0` on 558; AUTO matches
  neither mode on 0 cells. The 2 AUTO-vs-`=0` cells (AUTO
  mirrors primed legs): mixed-16M e05 9677847→9591371
  (−86476), words-16M e05 2606561→2405130 (−201431). Every
  AUTO cell is therefore a proven-clean byte stream from a
  clean mode, and every cell in every mode is ≤Apple.
- **`make test` clean-env default** (`env -i PATH HOME
  TMPDIR`, `BUILDDIR` in scratch): rc=0, `ROOT-TEST-GREEN`,
  0 FAIL, **zero re-pins** (no pin moved; `test_wa104_xqual`
  nf-html8m-e05 unchanged — AUTO stocks html primed legs, so
  the pdisc-era bytes stand).
- **Worker invariance**: ST (w=1) / MT (w=0) / W8 byte-identical
  (same olen+FNV) on html262k/1m/4m/8m/16m, tm16, words16,
  fib16, rand16 and all 8 census-kind probes under default
  AUTO; the full unit suite under default AUTO (incl.
  invariance suites at w=1/8/16) is green above.
- **Size ≤ Apple**: every census cell in every mode, every
  bench row, and html-shape probes at 262144 (50243 ≤ 50369),
  1MiB (199461 ≤ 200087), 4MiB (797796 ≤ 799873), 8MiB
  (1584848 ≤ 1589026), 16MiB (3155511 ≤ 3162630) — ST and MT
  (scratch `html-probes.txt`). Forced `=1` html8m (1613665 >
  Apple) is the force knob's documented semantics, identical
  in kind to pdisc's whole-route `=1`; AUTO never selects it.

## Bench (base = `07baca87c` archive; WT = this branch; median of 9)

Protocol: `bench.c` from parent-verify perfr8 (ST=`encode_ex`
workers=1, MT=workers=0), 16MiB shapes, all runs same session.
Cells are `STms/MTms`.

| Shape | lvl | base ST/MT | WT AUTO ST/MT | WT CHUNK=0 ST/MT | olen base→AUTO | alen |
|---|---|---|---|---|---|---|
| fib16 | e05 | 4.450/4.474 | 4.459/4.488 | 4.509/4.565 | 225→225 | 33680 |
| fib16 | e09 | 38.573/38.773 | 38.064/38.038 | 39.273/39.308 | 33680→33680 | 33680 |
| tm16 | e05 | 120.698/33.563 | 127.041/31.909 | 114.025/33.433 | 579399→222500 | 706257 |
| tm16 | e09 | 158.670/47.383 | 160.073/46.550 | 167.414/46.523 | 362411→362411 | 706257 |
| periodic251 | e05 | 0.546/0.537 | 0.563/0.580 | 0.551/0.561 | 284→284 | 284 |
| periodic251 | e09 | 0.524/0.529 | 0.619/0.620 | 0.531/0.528 | 284→284 | 284 |
| words16 | e05 | 258.623/66.685 | 276.798/69.016 | 263.721/71.446 | 2607506→2405879 | 2639329 |
| words16 | e09 | 153.165/42.072 | 159.053/42.011 | 163.107/44.274 | 2629026→2629026 | 2638610 |
| chunked16 | e05 | 264.952/260.981 | 259.456/260.267 | 252.972/253.596 | 12598514→12598514 | 12611784 |
| chunked16 | e09 | 276.437/154.225 | 298.927/163.666 | 303.115/163.756 | 12599504→12599504 | 12611784 |
| zeros16 | e05 | 0.299/0.303 | 0.295/0.300 | 0.300/0.306 | 27→27 | 27 |
| zeros16 | e09 | 0.299/0.305 | 0.293/0.300 | 0.305/0.313 | 27→27 | 27 |
| rand16 | e05 | 40.057/16.930 | 41.305/16.913 | 39.974/16.883 | 16777222→16777222 | 16777222 |
| rand16 | e09 | 134.217/54.632 | 133.961/55.022 | 131.571/54.041 | 16777222→16777222 | 16777222 |

Brief gate rows: tm16 e05 AUTO olen 222500 ≤ base 579399 and
≤ Apple 706257 ✓ (MT 31.909ms vs base 33.563; ST 127.041 vs
base 120.698 — ST mirror primed legs run ~5–11% slower in this
session while shrinking output by 356899B; cf. untouched e09/
chunked control drift ±10% this session); words16 e05 AUTO
olen 2405879 ≤ base 2607506 ≤ Apple 2639329 ✓ (ST 276.798 vs
base 258.623, MT 69.016 vs 66.685; vs same-binary CHUNK=0:
ST +5.0%, MT −3.4%); rand16 e05 AUTO ST 41.305 vs base 40.057
(×1.03, discriminator-on-primed-legs cost; MT neutral
16.913 vs 16.930) ✓ stocks correctly — forced CHUNK=1 rand16
ST/MT 214.669/73.034 shows what AUTO avoids. CHUNK=0 olen
equals base olen on all 14 rows (forced-stock primed
byte-identity with the base default); AUTO olen equals
CHUNK=1 olen on tm16/words16 e05 (`bench-wt-chunk1.txt`) and
base olen everywhere else. Verbatim outputs in scratch
`bench-base.txt`, `bench-wt-auto.txt`, `bench-wt-chunk0.txt`,
`bench-wt-chunk1.txt`.

## Notes

- Scope unchanged beyond the gate: whole-route AUTO (pdisc),
  e09 primed legs (still stock; PE09 gated whole-route only),
  inputs/chunks <256KiB keep stock parses, `LZMESH_MT_MIRROR9`
  untouched. e01/e09 census cells do not move (verified:
  AUTO differs from CHUNK=0 on exactly 2 e05 cells).
- Discriminator cost on primed legs: paid per AUTO primed
  chunk build (128KiB probed each; rand16 MT neutral because
  it runs on worker threads, ST +3.3% worst measured) —
  ≪ the 4x forced-mirror loss it avoids on rand and the
  ~0.2–0.36MB size wins it admits on tm/words/mixed.
- Alloc failure in the discriminator stocks (safe direction,
  unchanged pdisc behavior).
- No missed primed wins on census: CHUNK `=0` vs `=1` differ
  on only 2 of 560 keys, and AUTO takes the mirror side on
  both. Known whole-route missed wins from pdisc (dense2
  head8-blind, mixed whole builds) are unaffected in kind;
  mixed-16M primed legs now mirror via this lane (−86476B).
