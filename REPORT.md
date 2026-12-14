# p9flip — e09 mirror default-on gated (perf P1-A9 flip, AUTO)

- Base: `07baca87c` (pe09 + pdisc merged), branch `lanes/p9flip`,
  lane WT `wt/r`.
- Verdict: **DONE per brief gates** — census2 (564 cells)
  `viols=0 dualfail=0 fullfail=0` in default (AUTO), `=0`, and `=1`
  modes; `make test` GREEN clean-env under AUTO with one
  smaller-only re-pin; bench AUTO: fib16 e09 ST 2.351ms olen 234,
  tm16 e09 317748 ≤ stock 362411, rand16 e09 ST 115.841ms (stock
  bytes; ≤ stock ×1.15), html8m/html16m e09 ≤ Apple; worker-invariant.
- Decision: **AUTO, not unconditional-on** — e09 mirror loses size
  on html shapes over Apple (§First measures), so the brief's
  unconditional fallback does not trigger. The PDISC discriminator
  (`lzmesh_mirror_auto_want`, thresholds unchanged) now gates e09
  exactly as e05.
- Change: `port/src/lzmesh_enc.c` (generalized mode parse
  `lzmesh_mt_mirror_mode_env` shared per knob; `mirror9_on` gate
  takes AUTO/force/stock from `LZMESH_MT_MIRROR9`; decision-identical
  discriminator speedup, §Gates) plus 1 test re-pin (§Gates).

## Semantics

`LZMESH_MT_MIRROR9` selection in `lzmesh_u37_build` via the shared
`lzmesh_mt_mirror_mode_env(name)` (presence via getenv; parse rules
mirror `lzmesh_mt_env_u64` exactly: strtoull base 10, whole string,
ERANGE = unparseable; `lzmesh_mt_mirror_mode()` is now a wrapper for
`LZMESH_MT_MIRROR`, so e05 semantics are byte-untouched):

| `LZMESH_MT_MIRROR9` | mode | Evidence (fib16 e09 ST, WT) |
|---|---|---|
| unset | AUTO | olen=234, fnv `3c09dfaa4854347b` (discriminator mirrors) |
| `""` (empty) | AUTO | olen=234, same fnv |
| `abc`, `1x`, `999…9` (unparseable/ERANGE) | AUTO | olen=234, same fnv |
| `1`, `2` (nonzero) | force mirror | olen=234, same fnv |
| `0` | force stock | olen=33680, fnv `6ef08628f67a3f0c` = base build |

Applies only under the proven conditions (`level==9 && prime==0 &&
!nonfirst && !suppress && size>=LZMESH_MIRROR_MIN(262144)`); the
discriminator runs only when AUTO and those conditions hold
(short-circuit, mirroring the e05 arm), on the build's own
`(src,size)` — pure function of bytes+length (worker-invariant,
§Gates). Keep-best suppression (`lzmesh_mt_mirror9_suppress`, PE09)
is unchanged: cross-level candidate legs never mirror9 in any mode,
so non-e09 outputs never change under `LZMESH_MT_MIRROR9` alone
(e05 fib fnv `55e2793d21134835` under unset/`=0`/`=1`, §Gates).

## First measures (base binary; deciding AUTO vs unconditional)

Sizes via `batch_driver --full` (live Apple), stock = base unset vs
mirror = base `LZMESH_MT_MIRROR9=1`, e09. Shapes replicate perfr8
bench fills (fib/tm/words/chunked/rand/zeros), `test_wa104_xqual`
html (8MiB seed `0x87E04`, 16MiB same seed), and census2 `gen()`
kinds; replication verified exact vs pe09/pdisc olens (fib
33680→234, tm 362411→317748, html8m e05 1584848, html16m e05
3155511). ST times from perfr8 bench (median of 9) / file probe.

| Shape (e09) | stock | mirror9 | Δ | Apple | mirror ≤Apple | ST stock→mirror |
|---|---|---|---|---|---|---|
| fib16 | 33680 | 234 | −33446 | 33680 | yes | 38.626→2.327ms WIN |
| tm16 | 362411 | 317748 | −44663 | 706257 | yes | 160.998→143.338ms WIN |
| words16 | 2629026 | 2625917 | −3109 | 2638610 | yes | 150.086→156.498ms (+4%) |
| chunked16 | 12599504 | 12598682 | −822 | 12611784 | yes | 242.058→235.020ms ~ |
| rand16 | RAW 16777222 | RAW | 0 | 16777222 | yes (=) | med 132.6→142.8ms (+8%, ranges overlap) |
| **html8m** | 1587855 | **1608729** | **+20874** | **1593584** | **NO (+15145)** | 87.252→89.062ms |
| **html16m** | 3165099 | **3321701** | **+156602** | **3172506** | **NO (+149195)** | 219.278→194.965ms |
| dense2-4M | 1961227 | 1987695 | +26468 | 1996955 | yes (loses vs stock) | — |
| dense4-16M | 3794962 | 3771710 | −23252 | 3829943 | yes | 166.985→175.829ms (+5%) |
| sparse16 | 110770 | 95179 | −15591 | 110891 | yes | WIN (e05-calibrated) |
| pool16 | 1813996 | 1809170 | −4826 | 1884603 | yes | — |
| mixed16 | 9702562 | 9699721 | −2841 | 9708061 | yes | — |
| per64k-16M | 65588 | 65584 | −4 | 65590 | yes (margin 6B) | — |
| longrep12M | 1007447 | 1007447 | 0 | 1279317 | yes (=, route preempts) | — |
| inc16 / per1m / per1000003 | RAW-class | = | 0 | = | yes (=) | AUTO stocks (time-safe) |
| zeros16 / per7 / runs16 | 27 / 35 / 1991 | = | 0 | = | yes (=) | equal |

Html e09 mirror **loses over Apple at both 8MiB and 16MiB** — the
brief's unconditional-on condition ("never loses on size/time")
fails, so AUTO ships. (This is the e09 analogue of pdisc's e05
html loss; pe09's force-on census was clean because census2 has no
html-shape kind.)

### Discriminator validation at e09 (thresholds unchanged)

Signals are a pure `(src,size)` probe, so pdisc's e05 calibration
transfers verbatim; validation = AUTO decision vs the measured
e09 stock→mirror outcome above. `ST` build shown (whole build, or
2MiB chunk0 where the route chunks).

| Shape | hit8‰ | ge64‰ | distinct | AUTO | e09 outcome check |
|---|---|---|---|---|---|
| fib16 | 1000 | 0 | 2 | MIRROR (c1) | −33446B, 16× faster ✓ |
| tm16 | 1000 | 0 | 2 | MIRROR (c1) | −44663B, faster ✓ |
| words16 | 992 | 0 | 23 | MIRROR (c1) | −3109B, +4% ST (accepted trade, as e05) |
| sparse16 | 993 | 936 | 113 | MIRROR (c2) | −15591B ✓ |
| pool16 | 991 | 3 | 23 | MIRROR (c1) | −4826B ✓ |
| per64k-16M | 480 | 480 | 256 | MIRROR (c2) | −4B; margin to Apple 6B (stock 2B) ✓ |
| mixed16 chunk0 | 992 | 0 | 23 | MIRROR (c1, chunk0) | −2841B via chunk0 ✓ |
| longrep12M | 992 | 0 | 23 | MIRROR (c1) | identical bytes (route) ✓ |
| html8m (chunk0) | 773 | 0 | 51 | STOCK | avoids +15145B over Apple ✓ |
| html16m | 768 | 0 | 51 | STOCK | avoids +149195B over Apple ✓ |
| dense2-4M | 1 | 0 | 108 | STOCK | avoids +26468B vs stock ✓ |
| dense4-16M | 261 | 0 | 162 | STOCK | misses −23252B (stock ≤Apple; mirror was +5% time) |
| chunked16 | 230 | 225 | 256 | STOCK | misses −822B (safe) |
| rand16 / inc16 | 0 | 0 | 256 | STOCK | time-safe ✓ |
| per1m / per1000003 | 0 | 0 | 256 | STOCK | size = ✓ |

No threshold change: html distinct 51 vs 40 and per64k ge64 480‰
vs 400‰ carry the same margins as e05; every e09 size-loser stocks,
every e09 size-winner except dense4/chunked mirrors. Known missed
wins (all ≤Apple via stock, no gate risk): dense4, chunked16,
mixed <16MiB whole builds.

## Gates

Scratch (all harness copies/builds/outputs):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/p9flip/tmp-api-tmp/scratch`
(`run_census2.py` copied from evidence with ROOT/vec/TMPDIR
repointed to scratch + this WT's vectors; `batch_driver.c` from
evidence `perfharness1-src` built from WT sources; bench `bench.c`
copied from parent-verify `perfr8`; before-builds from
`git archive 07baca87c` in `base-src/`; shapes from `gen_shapes.py`
replicating perfr8 fills + xqual html + census `gen()`).

- **Census default (AUTO)**: `FINALCENSUS2 cells=564 viols=0
  dualfail=0 fullfail=0`.
- **Census `LZMESH_MT_MIRROR9=0`**: same line.
- **Census `LZMESH_MT_MIRROR9=1`**: same line.
- Census corroboration (560 unique keys/mode): `=0` vs
  pdiscmerge-auto (base) **0 differing cells** (force-stock =
  base bytes, e05 AUTO decisions unchanged); `=1` vs
  pdiscmerge-auto9 **0 differing cells**; AUTO matches `=1` on 17
  cells (sparse×7, words×7, mixed-16M, per64k-16M, pool-16M — all
  e09, all smaller than stock) and `=0` on the other 14 of the 31
  `=0`-vs-`=1` differing cells (dense2, dense4×7, mixed×6);
  AUTO matches neither mode on **0 cells**; **0 cells** where AUTO
  is larger than base stock. Min margin 0 in every mode (ties
  only: `plen==alen` incompressible/exact-tie cells).
- **`make test` clean-env AUTO** (`env -i PATH HOME TMPDIR`): rc=0,
  `ROOT-TEST-GREEN`, 0 FAIL. Exactly 1 initial failure, re-pinned
  smaller-only (repo precedent; no bound raised, nothing over
  Apple): `test_incsnap` words2m-e09 pin 328502/`d4f4ebaf…` →
  325552/`9af63e11…` (words clause-1 AUTO-mirror at e09; Apple
  e09 329735; `MIRROR9=0` reproduces the old pin byte-exact — full
  incsnap PASS under `=0`; `=1` == AUTO at 325552).
  `test_wa104_xqual` unchanged (nf-html8m-e05 out=1584848; e09
  html AUTO-stocks: html8m e09 1587855 ≤ Apple 1593584, html16m
  e09 3165099 ≤ Apple 3172506).
- **Worker invariance**: ST (w=1) / MT (w=0) / W8 byte-identical
  (olen+FNV) on fib16/tm16/words16/html8m/rand16 × e05/e09 under
  AUTO (30/30 rows). ASan build of fib16/html16m/rand16/dense4/
  per64k e09 ST reproduces the same olens+FNVs, no reports.
- **Size ≤ Apple**: every census cell in every mode and every
  probe/bench cell above, incl. html8m-shape probes.
- **Discriminator speedup (decision-identical)**: first AUTO
  fib16 e09 ST was 2.921ms (discriminator ≈0.56ms/encode at one
  call) vs 2.6ms gate. `lzmesh_mirror_auto_want` now (a) computes
  distinct + warmed-probe total in a pre-pass over the same
  windows and stops pass B as soon as the rule outcome is forced
  for every completion of the remaining probes, and (b) replaces
  `extend64` with exact word compares (hit8 = first-8-bytes equal;
  ge64 checks words +56…+8, fail-fast). Full-scan
  `LZMESH_MIRROR_DISC_STATS` counts verified identical to the
  shipped probe on all probe shapes (fib hit8 126759 ge64 57,
  html16m hit8 97285 distinct 51, rand16 hit8 0); early exit is
  disabled under `DISC_STATS`. e05 decisions unchanged (census
  `=0`≡base incl. e05 cells, fib e05 fnv above). Result: AUTO fib
  ST 2.351ms ≈ force 2.370ms (within noise).

## Bench (before = base `07baca87c` archive bench; WT = this branch;
perfr8 `bench.c`, median of 9, ST=`encode_ex` workers=1, MT=workers=0)

| Shape | lvl | before ST/MT | WT AUTO ST/MT | WT `=0` ST/MT | WT `=1` ST/MT | olen before→AUTO | alen |
|---|---|---|---|---|---|---|---|
| fib16 | e09 | 38.626/38.485 | **2.351/2.357** | 37.991/37.991 | 2.370/2.348 | 33680→**234** | 33680 |
| fib16 | e05 | 4.417/4.403 | 4.097/4.112 | 4.045/4.047 | 4.238/4.287 | 225→225 | 33680 |
| tm16 | e09 | 160.998/47.022 | 140.047/40.776 | 151.963/45.859 | 141.611/40.593 | 362411→**317748** | 706257 |
| tm16 | e05 | 111.852/33.018 | 112.755/32.853 | 105.613/32.456 | 111.855/33.950 | 579399→579399 | 706257 |
| words16 | e09 | 150.086/41.690 | 159.012/43.537 | 151.373/41.876 | 158.625/43.825 | 2629026→2625917 | 2638610 |
| words16 | e05 | 258.953/67.266 | 264.331/65.607 | 255.602/65.503 | 257.963/66.068 | 2607506→2607506 | 2639329 |
| chunked16 | e09 | 242.058/138.412 | 284.137/179.527 | 264.961/150.148 | 259.499/131.835 | 12599504→12599504 | 12611784 |
| chunked16 | e05 | 229.209/226.964 | 259.683/255.592 | 247.570/247.647 | 254.450/252.400 | 12598514→12598514 | 12611784 |
| rand16 | e09 | 130.925/52.579 | 115.841/50.510 | 118.509/54.487 | 133.755/55.029 | RAW→RAW | 16777222 |
| rand16 | e05 | 40.113/17.011 | 40.179/16.773 | 39.913/16.916 | 39.861/16.615 | RAW→RAW | 16777222 |
| periodic251 | e09 | 0.542/0.545 | 0.514/0.521 | 0.500/0.492 | 0.532/0.531 | 284→284 | 284 |
| zeros16 | e09 | 0.295/0.306 | 0.390/0.398 | 0.298/0.301 | 0.300/0.306 | 27→27 | 27 |

Brief gate rows: fib16 e09 AUTO ST 2.351ms ≤2.6ms, olen 234 ✓;
tm16 e09 size 317748 ≤ stock 362411 ✓; rand16 e09 ST AUTO
115.841 ≤ stock (`=0` 118.509) ×1.15 ✓ (AUTO == stock bytes —
discriminator stocks rand; also ≤ base 130.925×1.15); html e09
AUTO ≤ Apple ✓ (sizes above; file probe, ST and MT identical
bytes per worker-invariance). `=0` olen equals before-olen on
every row (force-stock = base); AUTO olen equals `=1` on
fib/tm/words e09 and before on chunked/rand/zeros/per251. ST
times drift ±15% between runs (chunked16 rows; cf. rand16
alternating pairs in §First measures); olen values and mode
equalities are exact. Verbatim outputs in scratch
`bench-base-unset.txt`/`bench-base-m9.txt`, `bench-wt-auto.txt`,
`bench-wt-zero.txt`, `bench-wt-one.txt`.

## Notes

- Scope unchanged beyond the gate: primed MT legs, chunk>0 legs,
  stitch non-chunk0 builds, e00/e01 parses, inputs <256KiB, and
  all cross-level keep-best candidate legs keep stock parses in
  every mode. `LZMESH_MT_MIRROR` (e05 AUTO) and
  `LZMESH_MT_MIRROR_CHUNK` semantics byte-untouched (census
  corroboration above); the only e05-visible change is the
  discriminator's internal speedup, proven decision-identical
  (full-scan counts + census `=0`≡base).
- Discriminator alloc failure (2MiB table malloc) stocks — the
  safe direction on every axis.
- All `LZMESH_MIRROR_*` / `LZMESH_MIRROR9_LAZY*` tuning envs
  unchanged; `LZMESH_MIRROR_DISC_*` thresholds keep pdisc
  defaults (validated at e09 above, no recalibration needed).
