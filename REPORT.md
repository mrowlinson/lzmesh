# pmirror — greedy sparse-insert mirror parser (perf parity P1-A1)

- Base: `4fc7ac0a3` ("Merge lanes/r7b…"), branch `lanes/pcore`, lane WT `wt/r`.
- Verdict: **DONE under knob** — census2 (564 cells) with `LZMESH_MT_MIRROR=1`
  is `viols=0 dualfail=0 fullfail=0`; knob unset is byte-behavior-identical
  to base (plen/ok identical on every cell, §Gates).
- Change: `port/src/lzmesh_enc.c` only (+479/-5) plus this report.
  Knob `LZMESH_MT_MIRROR` (any nonzero via `lzmesh_mt_env_u64`; unset/0/
  unparseable = off = stock behavior byte-identical).

## Design

New parser `lzmesh_mirror_parse_L5` (in [lzmesh_enc.c](port/src/lzmesh_enc.c),
just before `lzmesh_u37_build`) produces stock 16-byte tokens
(`litrun/mlen/dist/is_new/slot`, first-hit provenance `pv` like stock
toks) in the existing token grammar — no raw LZ4 sequences. The output
stays in the COMP 8-lane Huffman token format both decoders read.

- Tables: direct-mapped `{u32 pos, u32 head}` entries, inline tag.
  Probe rejects on tag mismatch without dereferencing the candidate;
  tag-equal candidates forward-extend via the existing
  `lzmesh_u37_extend` (NEON on aarch64) and backward-extend over
  pending literals (uncapped, bounded by litrun and candidate pos).
- Greedy loop, no lazy/K2/chain: rep probes slots 0..2 (2-byte head
  verify + extend; slot≤2 is a hard split/probe invariant — slot 3
  declined every tm block), then hash probes. Rep wins when
  `rep_len + REPBIAS >= new_len` (default bias 4).
- Inserts: every probed miss position (dense by default; env
  `LZMESH_MIRROR_SKIP=1` thins visits stock-style `1+(litrun>>8)`).
  On a take: long matches insert match start + last two match
  positions only (sparse, no span inserts); short matches
  (`mlen<=16`, SPAN=2) insert their full span (see Deviations D2).
- Routing in `lzmesh_u37_build`: `mirror_on = level==5 && prime==0 &&
  !nonfirst && size>=LZMESH_MIRROR_MIN(262144) && env!=0`. When on:
  p27 online bypassed, G6 big/small tables not allocated, single
  mirror parse into the stock tail, fixpoint/keep-best reparse block
  and the r10-fire stock reparse gated off (they would reparse stock
  into mirror toks / deref NULL tables), spend-cut forced framing
  primary with stock `h3_split` as backup (§Deviations D6).
- Token coverage contract mirrors `parse_L5` (pos starts at 1,
  terminator token like stock), so `h3_term`/split/emit see the same
  shapes. `have/pv` carried first-hit style (rep-hit repriced by the
  hash candidate), which split arms price from.

## Defaults (all env-overridable tuning hooks, unset = these)

| Knob | Default | Meaning |
|---|---|---|
| `LZMESH_MIRROR_BITS` | 18 | primary buckets 2^18 |
| `LZMESH_MIRROR_SLOTS` | 2 | newest + previous same-head |
| `LZMESH_MIRROR_HEAD` | adaptive | 8B ≥256KiB else 4B (3/6/7/8/12/16 selectable) |
| `LZMESH_MIRROR_MINNEW` | =headlen | min new-dist accept |
| `LZMESH_MIRROR_REPBIAS` | 4 | rep-vs-new bias |
| `LZMESH_MIRROR_SKIP` | 0 | 1 = visit thinning |
| `LZMESH_MIRROR_SPAN`/`SPANLEN` | 2 / 16 | short-span inserts |
| `LZMESH_MIRROR_DUAL` | 1 | secondary head4 table on |
| `LZMESH_MIRROR_DUALBITS/DUALSLOTS/DUALHEAD/DUALMARGIN/DUALMINNEW` | 16 / 2 / 4 / 0 / 4 | secondary config |
| `LZMESH_MIRROR_DISTMIN/DISTBASE/DISTPER` | off / 28 / 2 | cost-aware accept (off) |
| `LZMESH_MIRROR_MIN` | 262144 | size floor |
| `LZMESH_MIRROR_FRAME` | 0 | 1 = split framing primary |
| `LZMESH_MIRROR_STATS` | off | per-parse stderr line |

## Deviations from the brief's first-guess shape (census-driven)

- **D1 Dual table.** Brief: one 16K-entry table. Census proved one
  table cannot pass: dense2/dense4 fragment streams need a head4
  secondary donor set while words needs head8 donors. Final: primary
  adaptive-head + secondary head4 (`DUAL=1`); winner = longer
  candidate (secondary min-accept 4). Single-table configs measured:
  best single (head8/bits18/skip0) = 8 viols (dense2+dense4);
  head6/bits18/skip0 = 16 viols.
- **D2 Short-span inserts.** Brief: no span inserts. Sparse-only
  (start+last2) left dense4 +294K over stock (4124599 litc stock vs
  mirror donor lag inflated by missing interior donors). Full-span
  broke fib (136700 > Apple 33680). Compromise SPAN=2 (full span
  only for mlen≤16, sparse beyond): dense4-16M 4137240→3879999
  (pre-repbias), fib stays 225. Long matches — the perf target —
  remain sparse-only.
- **D3 Size floor 256KiB.** Below it mirror greedy loses 1–465B/cell
  on small census cells (words/mixed/dense4/sparse at 4K–16K, 4 vec
  cells) vs stock's Apple-tuned small-input parse. Floor keeps stock
  there (parse cost is irrelevant at that size). `LZMESH_MIRROR_MIN=0`
  restores literal forcing (measured: 29 viols at floor 0 pre-tuning).
- **D4 Primary 2^18 buckets, not 2^14.** 16K buckets evict
  period-tile donors wholesale: `gen-per1000003-8388608` mirror build
  was RAW-decline (8388614) at bits14/16; bits18+dense finds the
  1000003-period donor (build 1000126 ≤ Apple 1000158).
- **D5 6/8/12/16B heads are u32 fold tags**, not literal head bytes
  (field stays `{u32 pos, u32 head}`); probe extends from byte 0 so
  fold collisions stay exact. 3/4B heads store the literal bytes.
- **D6 Forced framing primary.** Stock `h3_split` arms decline
  match-dense mirror toks (words16 split hn=0 at the tail arm;
  dense4 split declines too). Spend-cut forced framing (the proven
  spendfix path) frames all shapes; split remains backup when
  `LZMESH_MIRROR_FRAME=1` or forced declines. Framing-neutral check:
  stock toks under forced framing = 3843203 = stock split build on
  dense4-16M, so the mirror delta there was parse, not framing.

## Tuning evidence (direct whole-build sizes, bytes; Apple `alen` for scale)

White-box builds (`lzmesh_u37_build` direct, 16MiB shapes):

| Config | fib16 | tm16 | words16 |
|---|---|---|---|
| head4 single-slot bits14 (first cut) | 291 | 842901 via fallback* | 3211287 |
| +2-slot | 215 | 252824 | 3122183 |
| head8 2-slot | 201 | 359 | 2586343 |
| **final defaults** | **225** | **266** | **2404929** |
| Apple `alen` | 33680 | 706257 | 2639329 |

\* first cut declined in split/multi (slot-3 reps + split tail); size
shown is the fallback emit, not mirror-framed. Final mirror token
counts (direct parse): fib ntok=40, tm ntok=71, words ntok=1263376.
Token counts are not commensurate across parsers on fib/tm (mirror
takes giant matches stock misses); use ms/MiB in the bench table.

Dense/period cells (census inputs, direct build):

| Cell | Apple | Key measurements |
|---|---|---|
| dense4-16M | 3874517 | dual sparse 4137240 → span2 3879999 → final (+rep bias 4) 3864545 |
| dense4-8M-1 | 1928342 | above at 8M-1: final 1926935 (margin +1407) |
| dense2-4M | 2304509 | dual-minnew5 breaks it (2712237); final minnew4: 1970180 |
| per1000003-8M | 1000158 | bits14/16: RAW 8388614 (donor evicted); bits18 dense: 1000126 |

No token-dump tool exists in `port/tests` (searched: `test_pm_diff.c`
is a Huffman-pack differential, `encdump` dumps bytes), so per the
brief's fallback, census size parity is the binding token gate.
Dual-decode is proven by census (`dualfail=0`: port stream decodes
under both decoders, 564/564 cells, both modes).

## Allocation cost (fib16-class call)

Per mirror parse: primary 2^18×2×8B = 4MiB + secondary 2^16×2×8B =
1MiB transient tables (malloc + 0xFF memset, freed at parse end).
Warm-loop measurement (2000× malloc+memset+free, scratch allocprobe):
bits18/slots2 0.0314 ms/call, bits16/slots2 0.0078 ms/call →
**≈0.039 ms/parse**, well under the 0.5 ms arena threshold. No arena
built in this lane (per brief). Build's own token/lane buffers are
unchanged stock allocations.

## Gates

Scratch (all harness copies/builds/outputs):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pcore/tmp-api-tmp/scratch`
(`TMPDIR` set there throughout; census copy of `run_census2.py` with
ROOT/vec/TMPDIR repointed to scratch + WT vectors; driver built from
WT sources `batch_driver.c` + WT `lzmesh_enc.c/lzmesh_dec.c`;
before-builds from `git archive 4fc7ac0a3` in scratch).

- **Census knob unset**: `FINALCENSUS2 cells=564 viols=0 dualfail=0
  fullfail=0`. Plen/ok columns identical to a base-archive driver run
  on the same manifest: **0 differing cells** (560 unique keys; the
  564 rows include 4 duplicate gen-inc rows) → unset = base behavior.
- **Census knob=1** (`LZMESH_MT_MIRROR=1` only, defaults baked):
  `FINALCENSUS2 cells=564 viols=0 dualfail=0 fullfail=0`.
  Tightest e05 margins (alen−plen): dense4-262144 +563,
  dense4-8388607 +1407, dense4-1048576 +1448, dense4-8388608 +2041,
  dense4-4194304 +2522, dense4-8388609 +3593, dense4-16777216 +9972;
  overall min margin 0 (ties on floor-inactive small cells and
  incompressible RAW cells where plen==alen==n+6).
- **`make test` clean-env** (`env -i PATH HOME TMPDIR`): rc=0,
  `ROOT-TEST-GREEN`, 0 FAIL (XFAIL annotations only).
- **Worker invariance**: probe ST (w=1) / MT (w=0) / W8 byte-identical
  (`inv=OK`) on fib/tm/words/chunked16, knob on and off.
- **Size ≤ Apple**: every census cell (above) + every bench shape
  below, knob on.

## Bench (before = base archive build, knob unset; after = WT build, `LZMESH_MT_MIRROR=1`)

Protocol: `bench.c` copied from parent-verify perfr8 (median of 9,
ST=`encode_ex` workers=1, MT=workers=0). **After column is under
knob=1**; before column is the same harness on base sources.

| Shape | ST before | ST after | MT before | MT after | Apple ST | olen before→after (alen) |
|---|---|---|---|---|---|---|
| fib16 | 23.869 | 4.409 (5.41×) | 23.963 | 4.333 (5.53×) | 1.256 | 33680→225 (33680) |
| tm16 | 141.189 | 112.336 (1.26×) | 41.785 | 33.524 (1.25×) | 10.335 | 668115→579399 (706257) |
| words16 | 288.585 | 254.546 (1.13×) | 70.476 | 65.217 (1.08×) | 28.793 | 2629026→2607506 (2639329) |
| chunked16 | 353.797 | 329.595 (1.07×) | 362.331 | 324.722 (1.12×) | 17.438 | 12610201→12599752 (12611784) |

ms/MiB (ST): fib 1.49→0.28 (Apple 0.08), tm 8.82→7.02 (Apple 0.65),
words 18.0→15.9 (Apple 1.80), chunked 22.1→20.6 (Apple 1.09).
Encode-route finals differ from direct-build sizes on tm/words
(dispatch routes them chunked/stitch; chunk>0 primed legs stay stock
per scope) — all still ≤ Apple. Remaining gap to Apple is emit-side
and route-side (avenue 3 fused-emit is a separate lane), not parse:
fib parse itself is 40 tokens for 16MiB.

## Notes

- Mirror applies to e05 whole route only: primed MT legs, chunk>0
  legs, stitch chunk0 (r10 direct parse), e00/e01/e09, and inputs
  <256KiB keep stock parses byte-identically (knob on or off).
- Known tuning envs left in tree are inert when unset beyond the
  documented defaults; census reproducibility needs only
  `LZMESH_MT_MIRROR=1`.
