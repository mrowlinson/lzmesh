# pe9chunk — e09 mirror in primed chunked legs (perf parity P1-A9 completion)

- Base: `07baca87c` (pe09 whole mirror + pdisc AUTO merged), branch
  `lanes/pe9chunk`, lane WT `wt/r`.
- Verdict: **DONE under knob** — census2 (564 cells) is
  `viols=0 dualfail=0 fullfail=0` with `LZMESH_MT_MIRROR9_CHUNK=1`,
  with all knobs =1, with `LZMESH_MT_MIRROR9=1` only (pe09
  regression), and unset. Knob unset is byte-identical to base
  (0 differing census cells; probe matrix identical). Chunk-only
  mode changes **0 non-e09 census cells** and no e05 probe/stream
  FNVs (knob independence, §Gates).
- Change: `port/src/lzmesh_enc.c` only (+53/-17 with comments).
  New knob `LZMESH_MT_MIRROR9_CHUNK` (any nonzero via
  `lzmesh_mt_env_u64`; unset/0/unparseable = off = stock behavior
  byte-identical), independent of `LZMESH_MT_MIRROR9` and
  `LZMESH_MT_MIRROR_CHUNK`.

## Design

Routing in `lzmesh_u37_build`: the pe09 `mirror9_on` predicate gains
a primed arm sharing the same is9 parse + tail gates:

```
mirror9_on = level==9 && !suppress && size>=LZMESH_MIRROR_MIN(262144)
  && ((prime==0 && !nonfirst && LZMESH_MT_MIRROR9!=0)       [pe09 whole]
   || ((prime!=0 || nonfirst) && LZMESH_MT_MIRROR9_CHUNK!=0)) [PE9CHUNK]
```

Primed legs run the existing `lzmesh_mirror_parse_L5(..., mt_prime, 1)`
on the virtual `[src-prime, size+prime)` buffer exactly like pmchunk
e05 primed legs: `pos` starts at `prime+1`, tokens chunk-relative,
recents init, sparse prime seeding (dense last
`LZMESH_MIRROR_CHUNK_TAIL` 256KiB + `LZMESH_MIRROR_CHUNK_STRIDE` 16
earlier + chunk-byte0 insert; pure function of virtual bytes + prime
length, worker-invariant). is9 tuning defaults are the pe09 table
(rep bias 12, span 3, dual bits 18, dual dist-max 16384, skip-on with
dense inserts, lazy-1 ON gain 1/maxlen 32/litrun 8192) with one
primed-only exception measured below: **8B heads on primed legs**
(whole route keeps pe09 6B). `mirror_on` includes the new arm, so
the stock tail rules (no big/small alloc, p27 off, single parse,
forced framing primary, tiled-rollback and cut-fixpoint reparses
gated off, stale tiled cuts cleared, b64end scan skipped) apply
verbatim. Chunk-0 legs stay on the whole route (`LZMESH_MT_MIRROR9`
knob); stitch chunk parses (`lzmesh_r10_parse_chunk`) keep stock.

Keep-best suppression extends to chunk candidates: the pe09
`lzmesh_mt_mirror9_suppress` (TLS + `lzmesh_mt_job.mirror9_suppress`
for pool workers) now gates both mirror9 arms. The FXLARGE
wide@e09 candidate during bare-5 encodes (job flag =1) therefore
stays stock on primed legs too; the streaming segment-encoder
cross-level candidates (primed `lzmesh_u37_build_xq` legs at other
levels) gain the same suppress wrap — the stock segment leg is
direct and unsuppressed. Direct e09 encodes/chunked legs are
unaffected.

### Primed head-8 tuning record (html8m gate)

With pe09 head-6 primed defaults the html8m-shape probe (generator
replicated from `test_wa104_xqual`, §Gates) viols at e09 in
chunk-only mode: 1644102 > Apple 1593584 (stock 1587855). Prime
seeding density is not the lever (stride 1 dense: 1645847; stride 4
+ 1MiB tail: 1645479). Head 7: census chunk9 clean but html8m e09
1599565 still > Apple (+5981). Head 8: html8m e09 **1568724 ≤
stock**, words16 e09 primed legs 2608256→2405356, tm16 e09
46802→46041, census chunk9 at head8 `viols=0` — shipped as the
primed-only default (env `LZMESH_MIRROR_HEAD` still wins on both
routes; minnew follows headlen as before). Whole-route head stays
6 (pe09 census tuning untouched).

Pre-existing html8m losses at base, unchanged by this lane
(identical FNVs on the base build): `LZMESH_MT_MIRROR9=1` only —
html8m e09 1608729 > Apple 1593584 (chunk0 whole-mirror leg, pe09
latent; census has no html kind); force-mirror `LZMESH_MT_MIRROR=1`
+ `LZMESH_MT_MIRROR_CHUNK=1` — html8m e05 1625036 > Apple 1589026
(pcore force behavior; default AUTO stocks html at 1584848). In
this lane's touched modes the shipped build is ≤Apple on the
probe: chunk-only html8m e09 1568724, all-knobs html8m e09
1589598 (primed head-8 wins outweigh the chunk0 whole-mirror leg).

## Gates

Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pe9chunk/tmp-api-tmp/scratch`
(`TMPDIR` set there throughout; `run_census2.py` copied from
evidence `run_census2.py` with ROOT=scratch, vectors=this WT,
TMPDIR=scratch, BIN/OUT via env; `batch_driver.c` from evidence
`perfharness1-src` built from WT sources; bench `bench.c` copied
from parent-verify `perfr8`; before-builds from
`git archive 07baca87c` in scratch; html8m shape replicated from
`test_wa104_xqual`'s `gen_html`/seed `0x87E04` — e05 AUTO out
1584848 == pdisc report, confirming exact replication).

- **Census unset (AUTO default)**: `FINALCENSUS2 cells=564 viols=0
  dualfail=0 fullfail=0`; plen identical to base-archive driver —
  **0 differing cells** (560 unique keys).
- **Census `LZMESH_MT_MIRROR9_CHUNK=1`**: `cells=564 viols=0
  dualfail=0 fullfail=0`. Vs unset exactly 3 cells differ, all e09
  primed-chunk-route cells, all shrink, 0 grow: `gen-words-16777216`
  2627684→2404291 (Apple 2637762), `gen-mixed-16777216`
  9702562→9606752 (Apple 9708061), `gen-pool-16777216`
  1813996→1164650 (Apple 1884603). **0 non-e09 cells differ.**
  Minimum margin 0 = pre-existing RAW ties (`plen==alen`).
- **Census all-knobs=1** (`MIRROR`+`MIRROR_CHUNK`+`MIRROR9`+
  `MIRROR9_CHUNK`): `cells=564 viols=0 dualfail=0 fullfail=0`.
- **Census `LZMESH_MT_MIRROR9=1` only** (pe09 regression):
  `cells=564 viols=0 dualfail=0 fullfail=0`.
- **`make test` clean-env** (`env -i PATH HOME TMPDIR`): rc=0,
  `ROOT-TEST-GREEN` (grep FAIL hits are XFAIL/0-FAIL summaries
  only).
- **Worker invariance**: probe matrix (fib16/tm16/words16/
  chunked16/rand16/zeros16/html8m × e05/e09 × workers {1,0,8} ×
  modes {unset, chunk9, m9, all}) — **14/14 groups byte-identical
  per mode** (olen+FNV), every row decode-verified (`ok=1`, 0
  failures in all four probe files).
- **Knob independence (FNV)**: chunk9-only vs unset — all e05
  probe rows identical (olen+FNV), STREAM e05 rows identical
  (tm16 `278404a3e38a7c01`, words16 `b938c52478ca892b`), census
  non-e09 cells 0 differ (above). Suppressed paths proven by
  construction + measurement: FXLARGE wide@e09 candidate (job
  flag), streaming candidates (new wrap), whole-route keep-best
  candidates (pe09 wraps, primed gate double-covered).
- **Size ≤ Apple**: every census cell in every mode above; every
  bench row in chunk9/all modes (§Bench); html8m probes — unset
  e05 1584848 ≤ 1589026, chunk9 e09 1568724 ≤ 1593584, all-knobs
  e09 1589598 ≤ 1593584 (pre-existing force/whole-only html
  losses recorded in §Design). Streaming e09 under chunk9:
  tm16 366040→89666, words16 2628622→2436978, both ≤Apple
  (706257 / 2638610), decode-ok.

## Bench (before = base `07baca87c` archive, knob unset; after = WT;
`bench.c` parent-verify perfr8, median of 9, ST=`encode_ex`
workers=1, MT=workers=0; verbatim in scratch `bench-base.txt`,
`bench-wt-chunk9.txt`, `bench-wt-all.txt`)

| Shape | lvl | base ST/MT (ms) | chunk9 ST/MT | all-knobs ST/MT | olen base→chunk9→all (alen) |
|---|---|---|---|---|---|
| tm16 | e09 | 151.730/44.596 | **38.720/24.319** | **20.492/10.000** | 362411→46041→1378 (706257) |
| words16 | e09 | 151.180/41.480 | 150.344/41.860 | 154.431/43.138 | 2629026→2405356→2402247 (2638610) |
| chunked16 | e09 | 272.705/153.915 | 243.998/139.409 | 241.775/133.745 | 12599504→12600472→12598682 (12611784) |
| fib16 | e09 | 37.962/37.794 | 37.506/37.887 | 2.273/2.276 | 33680→33680→234 (33680) |
| rand16 | e09 | 122.858/50.576 | 84.968/41.247 | 90.118/44.611 | RAW→RAW→RAW (16777222) |

encSTx vs Apple (e09): tm16 14.68→**3.79** (chunk9) →**1.98**
(all); words16 5.89→5.84→5.95 (ST time flat — FXLARGE wide-leg
mirror parse costs what stock prime parse costs; the -223670B
size win lands); chunked16 13.54→12.01→11.17. Brief targets:
tm16 e09 ST 15x-class → 3.79x under the chunk knob alone (chunk0
stock in that mode; all-knobs 1.98x with pe09 whole chunk0);
words16 e09 wide leg shrinks 2629026→2405356 chunk-only;
chunked16 e09 faster both modes. e05 control rows in chunk9 mode:
olens identical to base on all 7 shapes (225/579399/284/2607506/
12598514/27/RAW), times within run drift.

## Notes

- Knob-only reproducibility: `LZMESH_MT_MIRROR9_CHUNK=1` (primed
  head-8 default, lazy-1 on, pmchunk seeding defaults, pe09 is9
  tuning otherwise). Census/probe/bench copies + results in
  scratch (`results-wt-*.tsv`, `probe-wt-*.txt`, `bench-*.txt`).
- chunked16 e09 in chunk-only mode grows +968B vs stock
  (12600472, margin 11312 to Apple) while running faster; census
  chunk9 cells all shrink or hold. fib16 e09 is whole-routed
  (chunk knob inert; pe09 whole knob governs, all-knobs 234B).
- Known pre-existing html8m losses outside this lane's touched
  modes (§Design): pe09 whole-only e09 chunk0 leg and pcore
  force-mirror e05 — both byte-identical at base, both recorded
  rather than retuned here (whole-route tuning is pe09/pdisc
  scope; AUTO default already stocks html e05).
- Stitch chunk parses and e00/e01 primed legs keep stock parses;
  streaming non-first segments at e09 take the mirror under the
  chunk knob (pmchunk precedent), cross-level segment candidates
  suppressed.

