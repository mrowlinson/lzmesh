# pdisc — mirror parser default-on WITH discriminator (e05 whole route, AUTO)

- Base: `59e148c31` (pcore+pmchunk merged, mirror knob-off default),
  branch `lanes/pdisc`, lane WT `wt/r`.
- Verdict: **DONE per brief gates** — census2 (564 cells) `viols=0
  dualfail=0 fullfail=0` in AUTO (default), `=0`, and `=1` modes;
  `make test` GREEN clean-env under AUTO with two smaller-only
  re-pins; bench AUTO: fib16 e05 ST 4.337ms olen 225, rand16 e05 ST
  39.823ms (base 38.059ms same session, x1.05), html8m e05
  1584848B ≤ Apple 1589026 (stocks); worker-invariant.
- Change: `port/src/lzmesh_enc.c` (PDISC discriminator + mode
  parsing at the whole-route mirror gate, +163/-16 with comments)
  plus 2 test re-pins (§Gates). Primed chunk legs keep pmchunk
  `LZMESH_MT_MIRROR_CHUNK` semantics byte-untouched (diff touches
  only the whole-route arm of the gate). pflip's unconditional
  flip is NOT taken.

## Semantics

`LZMESH_MT_MIRROR` selection in `lzmesh_u37_build` via new
`lzmesh_mt_mirror_mode()` (getenv presence check; parse rules
mirror `lzmesh_mt_env_u64` exactly: strtoull base 10, whole string,
ERANGE = unparseable):

| `LZMESH_MT_MIRROR` | mode | Evidence (fib16 e05 ST, WT) |
|---|---|---|
| unset | AUTO | olen=225, fnv `55e2793d21134835` (discriminator mirrors) |
| `""` (empty) | AUTO | olen=225, same fnv |
| `abc`, `1x`, `999…9` (unparseable/ERANGE) | AUTO | olen=225, same fnv |
| `1`, `2` (nonzero) | force mirror | olen=225, same fnv |
| `0` | force stock | olen=33680, fnv `6ef08628f67a3f0c` = base build |

Applies only under the proven conditions (`level==5 && prime==0 &&
!nonfirst && size>=LZMESH_MIRROR_MIN(262144)`); the discriminator
runs only when AUTO and those conditions hold (short-circuit), on
the build's own `(src,size)` — for MT chunk0 legs that is the chunk
bytes, still a pure function of bytes+length (worker-invariant,
§Gates). Note AUTO differs from pflip here by brief: unparseable
values select AUTO, not stock.

## Discriminator design (PDISC)

`lzmesh_mirror_auto_want(src,size)` in `lzmesh_enc.c` (just before
`lzmesh_u37_build`): 32 strided 4KiB windows across the whole build
input (deterministic `(src,size)`-only placement), dense positions
probed/inserted in a persistent single-slot head8 table (2^18
buckets, mirror tag/index shape via `lzmesh_mirror_tag`); first
window warms the table (stats skipped). Per position: match length
vs stored donor capped at 64B (word compares,
`lzmesh_mirror_disc_extend64`). Signals over warmed probes
(126759 at every size ≥256KiB): `hit8` = len≥8 rate, `ge64` =
len≥64 rate, `distinct` = distinct bytes over window bytes.

Rule (permille/count thresholds; env `LZMESH_MIRROR_DISC_HIT/DIST/
GE64/HIT2`, defaults 500/40/400/150):

```
mirror iff (hit8 >= DISC_HIT && distinct <= DISC_DIST)
        || (ge64 >= DISC_GE64 && hit8 >= DISC_HIT2)
```

Clause 1 = small-alphabet repeat-rich content (mirror's greedy
donor quality wins: fib/tm/words/longrep/pool). Clause 2 =
long-match content at any alphabet (sparse/runs/per64k). Html-like
text (short matches, wide alphabet: distinct 51 > 40, ge64 0)
stocks; incompressible (hit8 0) stocks. No parse-quality change to
mirror was needed: with html stocked, no measured cell ships
>Apple in any mode (census `=1` was already clean; html8m-class is
the only known mirror loss and AUTO never selects it).

## Calibration (signals; decision; e05 ST stock→mirror outcome)

Signals measured in-situ (`LZMESH_MIRROR_DISC_STATS=1`, WT) on
bench/html shapes and with the identical scratch probe
(32×4KiB windows, warmup skip) on census-kind inputs. Sizes/times
ST e05, base build `=0` vs `=1`, same session (§Bench for bench
rows; census kinds via file probe).

| Shape | hit8 | ge64 | distinct | AUTO | stock→mirror olen (Δ) | time (mirror) |
|---|---|---|---|---|---|---|
| fib16 | 1.000 | 0.000 | 2 | MIRROR (c1) | 33680→225 (−33455) | 23.9→4.0ms WIN |
| tm16 | 1.000 | 0.001 | 2 | MIRROR (c1) | 668115→579399 (−88716) | 132→105ms WIN |
| words16 | 0.993 | 0.000 | 23 | MIRROR (c1) | 2629026→2607506 (−21520) | ~equal |
| chunked16 | 0.230 | 0.225 | 256 | STOCK | 12598514→12599752 (+1238) | ~equal (correct: no win) |
| rand16 | 0.000 | 0.000 | 256 | STOCK | RAW = RAW | 38→88ms LOSE (correct) |
| html8m | 0.773 | 0.000 | 51 | STOCK | 1584848→1596219 (+7193, >Apple 1589026) | ~equal (correct: size) |
| html16m | 0.768 | 0.000 | 51 | STOCK | 3155511→3263015 (+107504) | ~equal (correct) |
| zeros16 | 1.000 | 1.000 | 1 | mirror-want (c1) | 27→27 (route preempts) | equal |
| per251-16M | 1.000 | 1.000 | 112 | mirror-want (c2) | 284→284 (route preempts) | equal |
| dense2-4M | 0.001 | 0.000 | 107 | STOCK | 2299872→1970180 (−329692) | win missed (note a) |
| dense4-16M | 0.261 | 0.000 | 161 | STOCK | 3843203→3864545 (+21342) | 105→193ms LOSE (correct) |
| per7-16M | 1.000 | 1.000 | 7 | MIRROR (c1) | 35→35 (identical bytes) | equal |
| per64k-16M | 0.480 | 0.480 | 253 | MIRROR (c2) | 65584→65588 (+4; Apple 65590) | 11.2→9.4ms (note b) |
| per1m-8M | 0.000 | 0.000 | 253 | STOCK | 1048701→1048701 (=) | 14.1→17.5ms LOSE (correct) |
| per1000003-8M | 0.000 | 0.000 | 253 | STOCK | 1000126→1000131 (+5) | 8.5→13.7ms LOSE (correct) |
| inc16 | 0.000 | 0.000 | 251 | STOCK | RAW = RAW | 40→91ms LOSE (correct) |
| runs16 | 0.999 | 0.997 | 34 | MIRROR (c1+c2) | 1991→1991 (identical) | equal |
| sparse16 | 0.993 | 0.936 | 113 | MIRROR (c2) | 110749→95272 (−15477) | 18.2→8.9ms WIN |
| mixed16 (whole) | 0.479 | 0.000 | 251 | STOCK | 9702562→9677847 (−24715) | small win missed whole; MT chunk0 mirrors (note c) |
| longrep12M | 0.994 | 0.000 | 23 | MIRROR (c1) | 1273219→1007447 (−265772) | WIN |
| pool16 | 0.993 | 0.000 | 23 | MIRROR (c1) | 1747062→1269231 (−477831) | WIN |

Notes: (a) dense2's mirror win comes from the head4 dual table; the
head8 probe is blind to it (8B grams = 4 pool tokens never repeat)
— AUTO stocks, which is ≤Apple and census-clean; recorded as a
known missed win, not a gate risk. (b) per64k AUTO margin to Apple
is 2B (65588 vs 65590; stock margin 6B) — both clean in every
census mode. (c) Mixed inputs decide per build: whole builds stock
(words+inc in one span, distinct 251), MT chunk0 builds (words
half) mirror — census corroboration below shows mixed-16M e05
taking the mirror size via chunk0.

Html robustness: stocks at 262144 (mirror +1844B), 1MiB (+6273B),
4MiB (+22804B), 8MiB and 16MiB (in-situ PDISC lines: hit8 0.77,
distinct 51, want=0 at every size; MT chunk0 2MiB builds likewise).
Threshold sensitivity (env overrides, WT probe): `DISC_DIST=60`
mirrors html8m (1596219) and `DISC_DIST=20` stocks words16
(2629026), confirming the distinct threshold is the operative
html guard with margin 51 vs 40 (words side: 23 vs 40).

Decision cost (same-process alternating AUTO/=0/=1, median of 15,
ST e05; delta = discriminator cost per top-level encode — dispatch
probe builds may run it 1–3× per encode on chunked shapes):
fib16 +0.66ms vs force-mirror (saving vs stock 19.9ms, cost 3%);
rand16 +0.47ms vs stock (+1.2% of 39.5ms); words16 +1.0ms on
~251ms; html8m +1.0ms vs stock; tm16 +1.7ms vs force (2 runs);
chunked16 +1.1ms vs stock. Per run ≈0.2–0.9ms on 16MiB shapes
(128KiB probed regardless of input size) — ≪ parse savings
everywhere mirror fires.

## Gates

Scratch (all harness copies/builds/outputs):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pdisc/tmp-api-tmp/scratch`
(`TMPDIR` set there throughout; `run_census2.py` copied from
evidence `run_census2.py` with ROOT/vec/TMPDIR repointed to scratch
+ this WT's vectors, inputs reused read-only from the pflip census
scratch (identical deterministic generation); `batch_driver.c` from
the same evidence built from WT `lzmesh_enc.c`/`lzmesh_dec.c`;
bench `bench.c` copied from parent-verify `perfr8`; base builds
from `git archive 59e148c31`; html8m shape replicated from
`test_wa104_xqual`'s generator — stock out 1584848 confirms exact
replication vs the pflip report).

- **Census AUTO** (knob unset): `FINALCENSUS2 cells=564 viols=0
  dualfail=0 fullfail=0`.
- **Census `LZMESH_MT_MIRROR=0`**: same line, `viols=0 dualfail=0
  fullfail=0`.
- **Census `LZMESH_MT_MIRROR=1`**: same line, `viols=0 dualfail=0
  fullfail=0`.
- Census corroboration (560 unique keys/mode): `=0` vs `=1` differ
  on 39 cells (pflip's count); AUTO matches `=1` on 24 of them
  (mirror: words×7 sizes, sparse×7, longrep, pool, per64k, mixed-16M
  e05 via chunk0 — plus e01/e09 geometry-probe side effects on
  longrep/pool/per64k exactly as in pflip) and `=0` on 15 (stock:
  dense2, dense4×7, mixed×6 smaller sizes, per1000003); AUTO
  matches neither mode on 0 cells. Every AUTO cell is therefore a
  proven-clean byte stream from a clean mode.
- **`make test` clean-env AUTO** (`env -i PATH HOME TMPDIR`): rc=0,
  `ROOT-TEST-GREEN`, 0 FAIL. Exactly 2 initial failures, both
  re-pinned smaller-only (repo precedent; no bound raised, nothing
  over Apple): `test_ambistate` T1-e09 pin 988276/`3bb1…` →
  934405/`ddac9f6722d9f130` (pool-like T1 AUTO-mirrors its e05
  geometry legs; still < Apple 1015548; `=0` reproduces the old pin
  byte-exact — verified by direct T1 replication probe);
  `test_incsnap` words1m-e05 pin 164729/`d898…` → 150452/
  `60555415c4855162` (words AUTO-mirrors clause 1; dense4-1m and
  mixed2m cells stock under AUTO and are unchanged). `test_wa104_xqual`
  nf-html8m-e05 **unchanged**: out=1584848 ≤ pin 1584895 ≤ Apple
  1589026 (AUTO stocks html; no re-pin).
- **Worker invariance**: ST (w=1) / MT (w=0) / W8 byte-identical
  (same olen+FNV) on fib16/tm16/words16/html8m/rand16 under AUTO,
  and on fib16 under `=0` and `=1`. The full unit suite under AUTO
  (incl. invariance suites at w=1/8/16) is green above.
- **Size ≤ Apple**: every census cell in every mode and every bench
  row below (AUTO, incl. e09 controls).

## Bench (base = `59e148c31` archive; WT = this branch; median of 9)

Protocol: `bench.c` from parent-verify perfr8 (ST=`encode_ex`
workers=1, MT=workers=0), 16MiB shapes, all runs same session.
Cells are `STms/MTms`.

| Shape | lvl | base ST/MT | WT AUTO ST/MT | WT `=0` ST/MT | WT `=1` ST/MT | olen base→AUTO | alen |
|---|---|---|---|---|---|---|---|
| fib16 | e05 | 22.743/22.722 | 4.337/4.326 | 23.790/23.660 | 3.805/3.838 | 33680→225 | 33680 |
| fib16 | e09 | 36.962/36.784 | 36.728/36.997 | 36.288/36.354 | 38.907/38.896 | 33680→33680 | 33680 |
| tm16 | e05 | 132.004/40.203 | 109.538/32.459 | 134.998/40.720 | 105.043/32.233 | 668115→579399 | 706257 |
| tm16 | e09 | 155.156/46.394 | 156.590/46.138 | 156.424/47.066 | 147.102/44.557 | 362411→362411 | 706257 |
| periodic251 | e05 | 0.512/0.520 | 0.552/0.545 | 0.498/0.502 | 0.479/0.496 | 284→284 | 284 |
| periodic251 | e09 | 0.503/0.518 | 0.503/0.539 | 0.512/0.525 | 0.510/0.540 | 284→284 | 284 |
| words16 | e05 | 242.906/64.401 | 255.822/65.143 | 244.072/64.978 | 245.500/65.091 | 2629026→2607506 | 2639329 |
| words16 | e09 | 147.426/41.705 | 143.591/40.773 | 147.458/41.617 | 144.845/41.305 | 2629026→2629026 | 2638610 |
| chunked16 | e05 | 232.620/225.465 | 230.438/226.349 | 223.370/225.521 | 215.817/210.154 | 12598514→12598514 | 12611784 |
| chunked16 | e09 | 231.647/135.166 | 262.447/148.761 | 231.837/132.699 | 238.151/137.066 | 12599504→12599504 | 12611784 |
| zeros16 | e05 | 0.288/0.297 | 0.295/0.303 | 0.276/0.286 | 0.282/0.280 | 27→27 | 27 |
| zeros16 | e09 | 0.291/0.295 | 0.291/0.299 | 0.298/0.309 | 0.284/0.284 | 27→27 | 27 |
| rand16 | e05 | 38.059/16.134 | 39.823/16.977 | 37.320/16.044 | 80.541/59.940 | 16777222→16777222 | 16777222 |
| rand16 | e09 | 118.033/51.406 | 124.430/54.643 | 106.354/49.425 | 106.152/49.008 | 16777222→16777222 | 16777222 |

Brief gate rows: fib16 e05 AUTO ST 4.337ms ≤5ms, olen 225 ✓;
rand16 e05 AUTO ST 39.823 ≤ base 38.059×1.15=43.8 ✓ (×1.05);
html8m-shape e05 AUTO 1584848 ≤ Apple 1589026 ✓ (file probe,
ST and default-MT; §Gates); tm16/words16 AUTO sizes ≤ base ✓.
`=0` olen equals base olen on all 14 rows (forced stock
byte-identity); AUTO olen equals `=1` on fib/tm/words e05 and base
on chunked/rand/zeros/per251. Times drift ±15% between runs (cf.
e09 control rows); olen values and mode equalities are exact.
Verbatim outputs in scratch `bench-base.txt`, `bench-wt-auto.txt`,
`bench-wt-zero.txt`, `bench-wt-one.txt`.

## Notes

- Scope unchanged beyond the gate: primed MT legs, chunk>0 legs,
  stitch chunk0 (non-chunk0 builds), e00/e01/e09 parses, inputs
  <256KiB keep stock parses; `LZMESH_MT_MIRROR_CHUNK` (pmchunk)
  untouched. e01/e09 census cells move only via geometry-probe
  e05 legs (21 cells in pflip's count; all ≤Apple here too).
- Discriminator alloc failure (2MiB table malloc) stocks — the
  safe direction on every axis.
- Known missed mirror wins under AUTO (all ≤Apple via stock, no
  gate risk): dense2 (head8-blind), mixed whole builds, per1m/
  per1000003 long-lag periods (window donors absent; mirror was
  size-equal but slower there anyway). A head4-probe clause could
  recover dense2 later; not needed for this lane's gates.
- All `LZMESH_MIRROR_*` tuning envs unchanged; new
  `LZMESH_MIRROR_DISC_*` thresholds default to the calibrated
  values above (release build reads them exactly like the other
  mirror tuning hooks).
