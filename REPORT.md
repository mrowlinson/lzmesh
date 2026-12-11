# perfRAM5 report — toks presize divisor 8 -> 7 (byte-identical)

Branch `lanes/perfRAM5` stacked on `lanes/perfRAM4` tip `76cd241b0`.
Change in `port/src/lzmesh_enc.c` only (1 line + comments). Decoder,
growth factor (x2), token layout, parse logic, spendfix `nx` sizing
and API untouched.

## Why

Parent bisect (dense16 e05 ST): pre-RAM 0.218s, RAM4 (size/8 presize)
0.267s. Dense-class ntok/n is 0.126-0.132, above the old presize cap
`size/8 + 16384` (~0.125n), so the first parse fills the token buffer
and pays grow-x2 + full deterministic reparse on every dense e05
encode. At 16B/token (perfRAM4) the presize cost halved, so raising
the cap is now cheap where it does not fire. RAM3 kept size/8 at 32B
tokens (size/16 failed HWM-strict and dense-e09 ST); that tradeoff no
longer binds.

## Change

One allocation site feeds everything: `tokcap_cur` in
`lzmesh_u37_build` is the presize for all three u37 grow-retry parse
sites in that build (initial, ze01 reparse, wa reparse) and is passed
to the p27 online driver as `tokcap_io`:

```c
tokcap_cur = size / 7u + 16384u;   /* was size / 8u */
```

Cap check: `1/7 = 0.143n` covers the measured dense ntok/n band
0.126-0.132, so dense e05 no longer grows. Spendfix `nx`
(ntok-derived 1.5x) left as-is per brief. Growth remains x2
(`lzmesh_toks_ensure` doubling; p27 realloc `*2+64`).

## Method

Scratch harness in TMPDIR (`r5/`): enc-only driver (same corpus
generators as perfRAM4 perf driver, plus `words`), census driver
(RAM4 shape), tracked audit driver (RAM1 malloc tracker). Four
binaries built from pristine RAM4-tip source with only the divisor
line changed: d8 (baseline = RAM4 tip), d7, d6, d5.

Perf: single-thread (`LZMESH_MT_DISABLE=1`), rotating 4-way ABBA
(order rotated per round, reversed on odd rounds), 7 reps per visit
(median per visit after 1 warmup), 3 rounds primary + 6-round reruns
on the noisy cells. Box load during perf: 8.9-11.7 (it spiked to ~19
after perf finished; gates are load-independent). Time deltas are
vs d8 (= CURRENT RAM4 binary); negative = faster.

## ST perf results (medians)

Dense primary, 3 rounds x 7 reps:

| cell | d8 (size/8) | d7 | d6 | d5 |
|---|---|---|---|---|
| dense16 e05 | 0.247s | 0.123s (-50.3%) | 0.131s (-46.8%) | 0.158s (-36.1%) |
| dense64 e05 | 1.005s | 0.514s (-48.8%) | 0.544s (-45.8%) | 0.513s (-49.0%) |

Dense16 e05 6-round rerun (more reliable medians):

| cell | d8 | d7 | d6 | d5 |
|---|---|---|---|---|
| dense16 e05 | 0.205s | 0.130s (-36.5%) | 0.123s (-40.1%) | 0.124s (-39.5%) |

Other cells (3 rounds; text and dense-e09 rerun at 6 rounds):

| cell | d8 | d7 | d6 | d5 |
|---|---|---|---|---|
| dense16 e09 (6r) | 0.154s | 0.156s (+1.2%) | 0.151s (-2.2%) | 0.157s (+1.8%) |
| words16 e05 | 0.111s | 0.102s (-7.8%) | 0.100s (-9.4%) | 0.102s (-8.0%) |
| periodic16 e05 | 0.030s | 0.029s (-5.1%) | 0.030s (-1.0%) | 0.029s (-2.9%) |
| text16 e05 (6r) | 0.124s | 0.126s (+1.4%) | 0.130s (+5.2%) | 0.124s (+0.5%) |

text16 caveat: the first 3-round run showed d7 +10.1%, but d8's
median there rested on visits [156, 117, 117]ms overlapping every
other binary's visits; the 6-round rerun puts d7 at +1.4% with all
visit ranges overlapping. Pooled d7 texts are within noise of d8.
d6 text at +5.2% (6r) is likewise within overlapping noise but is
not needed: d7 is the choice below.

Gap recovery (brief proxy): with d8 = pre-RAM x 1.26, d7 dense16
time = d8 x 0.50-0.64 recovers 154-244% of the +26% gap (dense64:
237%); the >=80% requirement passes by a wide margin. Absolute d7
medians (0.123-0.130s) are below the parent pre-RAM 0.218s despite
load ~10 on this box.

## Requested-HWM (tracked builds, MiB simultaneous-live peak)

Fidelity anchor: d8 tracked values reproduce perfRAM4's report
exactly (periodic64 whole e05 201.3, dense64 515.5, text64 211.4,
incomp64 329.7).

| cell | d8 | d7 | d6 | d5 |
|---|---|---|---|---|
| periodic-64 e05 whole | 201.3 | 219.6 (+18.3) | 243.9 (+42.7) | 278.1 (+76.8) |
| dense-64 e05 whole | 515.5 | 405.5 (-110.0) | 429.9 (-85.6) | 464.0 (-51.5) |
| text-64 e05 whole | 211.4 | 229.7 (+18.3) | 254.1 (+42.7) | 288.2 (+76.8) |
| incomp-64 e05 whole | 329.7 | 348.0 (+18.3) | 372.3 (+42.7) | 406.5 (+76.8) |
| dense-16 e01 whole | 129.2 | 133.8 (+4.6) | 139.9 (+10.7) | 148.4 (+19.2) |
| dense-16 e05 whole | 130.0 | 102.3 (-27.7) | 108.4 (-21.6) | 117.0 (-13.1) |
| dense-16 e09 whole | 88.3 | 92.8 (+4.6) | 98.9 (+10.7) | 107.5 (+19.2) |
| dense-16 e01 mt | 221.3 | 225.8 (+4.6) | 231.9 (+10.7) | 240.5 (+19.2) |
| dense-16 e05 mt | 126.9 | 131.5 (+4.6) | 137.6 (+10.7) | 146.1 (+19.2) |
| dense-16 e09 mt | 165.3 | 169.9 (+4.6) | 176.0 (+10.7) | 184.5 (+19.2) |

Non-growing cells pay exactly `16B * size * (1/d - 1/8)` (+18.3MiB
at 64MiB for d7) — the documented periodic increase. Dense e05
whole cells DROP under d7/d6/d5 because the grown x2 buffer
(256MiB at 64MiB) is never allocated.

## Choice: divisor 7

All of d7/d6/d5 recover >>80% of the dense gap. d7 passes the
other-cell guardrail (time delta <= +2%: dense-e09 +1.2%, text
+1.4% at 6 rounds, words -7.8%, periodic -5.1%) and is the
smallest presize of the three (least HWM on every non-growing
cell: +18.3MiB vs +42.7/+76.8 at 64MiB). d6/d7/d5 dense-e05 times
are within noise of each other once the grow is avoided.

## Gates (final WT binary vs RAM4 tip `76cd241b0`)

(a) Byte-identity PASS: census small 2068 + big/real 307
+ dense-boundary 79 (dense/alpha16/alpha4/incomp/mixed/words x
128KiB..4MiB x e05/e09, plus dense FORCE=1 whole-ST x7 sizes
128KiB..16MiB — the grow-path-differential cells) + p27 part 48
(36 whole-ST + 12 `LZMESH_P27_FORCE=1` over dense/incomp/per8192/
text x 4/16/64MiB) = 2502 cells, 0 fails. Selectors e00/e01/e05/
e09 throughout; every cell asserted rc=0 and nonempty output on
both sides (no silent-rc10 false pass).

(b) MT workers PASS: 16MiB x {words,dense,mixed,incomp} x
{e01,e05,e09} x workers {1,2,4,8} = 48/48 identical to tip at
the same settings.

(c) `make test` PASS (ROOT-TEST-GREEN; build dir in TMPDIR
scratch). No ASan run this lane (no new memory paths; only the
presize formula changed).

(d) HWM report: table above. 64MiB whole-e05 periodic 219.6MiB
(+18.3 vs RAM4, expected, capped by choosing the smallest
passing presize).

Notes: parse is deterministic in (src, tokcap) — tokcap is only
consulted at parse fill returns and all parse state rebuilds at
entry — so a divisor change can only change how many grow rounds
fire, never the token stream; gates confirm. Growth, layout,
spendfix, API and decoder untouched. Scratch evidence (binaries,
ABBA logs, gate logs, HWM cells) in `$TMPDIR/r5/` (= perfram5
tmp-api-tmp). Parent merges RAM4+RAM5 together.

RAM5DONE divisor=7 dense16e05ST=0.130s-vs-RAM4-0.205s byteident=2502 hwm64periodic=219.6MiB
