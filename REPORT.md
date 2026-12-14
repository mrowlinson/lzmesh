# pe09 — e09 mirror parser with lazy-1 (perf parity P1-A9)

- Base: `6d10e856c` ("Merge pcore … e05 mirror …"), branch `lanes/pe09`,
  lane WT `wt/r`.
- Verdict: **DONE under knob** — census2 (564 cells) is
  `viols=0 dualfail=0 fullfail=0` with `LZMESH_MT_MIRROR9=1`, with both
  knobs, with `LZMESH_MT_MIRROR=1` only, and unset (unset byte-identical
  to base, §Gates). Lazy-1 ships **ON** (default): greedy e09 mirror
  (`LZMESH_MT_MIRROR9_LAZY=0`) has 23 census viols — lazy is
  load-bearing, so the brief's greedy fallback does not trigger.
- Change: `port/src/lzmesh_enc.c` only. Knob `LZMESH_MT_MIRROR9`
  (any nonzero via `lzmesh_mt_env_u64`; unset/0/unparseable = off =
  stock behavior byte-identical), independent of `LZMESH_MT_MIRROR`.

## Design

Routing in `lzmesh_u37_build` (mirrors the pcore e05 predicate):
`mirror9_on = level==9 && prime==0 && !nonfirst && !suppress &&
size>=LZMESH_MIRROR_MIN(262144) && env!=0`. `mirror_on =
mirror5_on||mirror9_on` feeds every existing mirror gate (no
big/small alloc, p27 off, single parse, spend-cut forced framing
primary with stock `h3_split` backup). `mirror_toks` feed the stock
tail exactly like e05. Two L9-specific tail fixes were required:

- **Tiled rollback gated off** (`!mirror_on` on the WRAW18 block):
  stock L9 runs `lzmesh_wa_tiled_on` with a stock reparse that would
  deref the unallocated big/small tables on mirror toks.
- **Stale tiled cuts cleared** (`wa_tiled_ncut=0` when mirror9_on)
  and the b64end scan skipped (mirror parse records/consumes no
  tiled cuts; a stale list from a prior tiled parse on the same
  thread could otherwise fire the forced-split arm).

Lazy-1 (e09 route only, inside `lzmesh_mirror_parse_L5` via the new
`is9` parameter; e05 loop untouched): at each accepted match, probe
`ip+1` once with `lzmesh_mirror_probe_pos` (rep slots 0..2 + hash +
dual winner, same MINNEW/distmin/dualdistmax gates and repbias
choice as the main probe, read-only). Defer one literal (insert ip,
advance 1; the loop recomputes at ip+1) iff
`len(ip+1) >= len(ip) + LAZY_GAIN`. Skipped when the current match
forward length `>= LAZY_MAXLEN` or pending litrun
`>= LAZY_LITRUN`. Knobs: `LZMESH_MT_MIRROR9_LAZY` (alias
`LZMESH_MIRROR9_LAZY`) 0/1 default 1; `LZMESH_MIRROR9_LAZY_GAIN`
(1), `LZMESH_MIRROR9_LAZY_MAXLEN` (32), `LZMESH_MIRROR9_LAZY_LITRUN`
(8192). GAIN=0 measured catastrophic (dense4 +103KB) and is rejected
by the default; deferral chains need strictly longer matches, so
they terminate and `pos` strictly advances.

Keep-best suppression (knob independence): stock keep-best wrappers
(E05SCHED, PARSEGAP, kbzip, POOLFRAGXL in `lzmesh_encode_whole`;
cls8/cls10 whole legs and the FXLARGE wide@e09 chunked candidate in
dispatch) encode cross-level e09 candidates during non-e09 encodes
and adopt them when smaller. Without suppression, `MIRROR9=1` alone
changes e05 bytes (words16 e05 ST became byte-identical to e09
mirror output, fnv `2553766b9c26433f`, via the POOLFRAGXL candidate
on the 2MiB chunk0 leg). `lzmesh_mt_mirror9_suppress` (TLS, plus
`lzmesh_mt_job.mirror9_suppress` for the chunked candidate whose
legs run on pool threads) disables mirror9 inside every cross-level
candidate leg. Direct e09 encodes are unaffected; every non-e09
output stays byte-identical under `LZMESH_MT_MIRROR9=1` alone
(proven §Gates).

## e09-route defaults (all env-overridable; e05 defaults unchanged)

Census-driven (initial e05-default config: 10 viols — dense4×5,
dense2, runs×3, per1000003 RAW). Each row's fix was measured on a
28-cell mini census (viol cells + controls) then the full census.

| Knob | e05 default | e09 default | Why (measured) |
|---|---|---|---|
| `LZMESH_MIRROR_HEAD` | adaptive 8/4 | 6 | dense4 viols 24KB→0 with combo; HEAD8/12/4 all worse |
| `LZMESH_MIRROR_REPBIAS` | 4 | 12 | dense4 −40% (24→12; 24 saturated) |
| `LZMESH_MIRROR_SPAN` | 2 (short≤16) | 3 (+dist=1 full) | runs viols gone; SPAN=1 breaks fib (136696 > Apple 33680, 57ms) via donor thrash |
| `LZMESH_MIRROR_DUALBITS` | 16 | 18 | dense2 fixed, dense4 −60% |
| `LZMESH_MIRROR_DUALDISTMAX` | off | 16384 | dual len<6 wins gated by dist: kills per64k junk len-4s (+1B viol at off); 4096 starves dense2 (+235711B), 16384 clean both |
| `LZMESH_MIRROR_SKIP` | 0 | 1 (dense inserts) | thinned probes for chunked/rand seas; inserts stay dense over the skipped span — probe-only thinning starves the per1000003 donor (RAW decline 8388614) |
| lazy-1 | n/a | ON, gain 1, maxlen 32, litrun 8192 | greedy = 23 viols (below) |

Span modes 4 (`len<=dist/8` full) and 5 (dual-only full-span) were
implemented as tuning options and measured (mode 4 never triggers on
dense2 — table donors are recent so dist is small; mode 5 does not
fix dense2 and costs fib time) — neither is the shipped default.
Mode 3 in the shipped config passes the full census.

## Gates

Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pe09/tmp-api-tmp/scratch`
(census copy of `run_census2.py` with ROOT/vec/TMPDIR repointed to
scratch + WT vectors; driver built from WT sources; before-builds
from `git archive 6d10e856c` in scratch).

- **Census unset**: `cells=564 viols=0 dualfail=0 fullfail=0`;
  plen/ok identical to base-archive driver run — **0 differing
  cells** (560 unique keys).
- **Census `LZMESH_MT_MIRROR9=1`** (shipped defaults):
  `viols=0 dualfail=0 fullfail=0`. Minimum margin 0 — incompressible
  RAW ties (`plen==alen==n+6`, gen-inc family) and exact ties
  (per1m/per7); no negative margin anywhere.
- **Census both knobs=1**: `viols=0 dualfail=0 fullfail=0`.
- **Census `LZMESH_MT_MIRROR=1` only**: `viols=0 dualfail=0
  fullfail=0`; **0 differing cells** vs the pre-pe09 mirror-only run
  (pcore regression clean, incl. the span-refactor and miss-path
  reorder, which are e05-byte-identical by construction + measurement).
- **Census `LZMESH_MT_MIRROR9=1` + `LZMESH_MT_MIRROR9_LAZY=0`**
  (greedy, for the both-ways record): **23 viols** — dense4×6
  (+600…+10048), words×7 (+2095…+71783), mixed×7 (+723…+35531),
  runs×3 (+7…+239), all e09. Lazy ON vs OFF differs on 34 e09 cells:
  lazy smaller on 30 (max −127976, gen-longrep-12582912), larger on 4
  (max +5270, gen-dense2-4194304, still 9260B under Apple in lazy
  mode). Lazy ships ON per the brief's primary spec.
- **`make test` clean-env** (`env -i PATH HOME TMPDIR`): rc=0,
  `ROOT-TEST-GREEN`, 0 FAIL.
- **Worker invariance**: probe matrix fib16/tm16/words16/chunked16 ×
  e05/e09 × workers {1,0,8} × modes {unset, MIRROR9, both} —
  **24/24 groups byte-identical** (FNV). Cross-mode: e05 fnv under
  MIRROR9-only == unset e05 fnv on all 4 shapes; e09 fnv under both
  == MIRROR9-only; ASan build reproduces the same fnvs, no sanitizer
  reports (probe shapes + 28-cell mini census under ASan).
- **Size ≤ Apple**: every census cell in every mode above (except
  the deliberately-greedy LAZY=0 record) and every bench shape below.

## Bench (before = base `6d10e856c` archive, knob unset; after = WT,
`LZMESH_MT_MIRROR9=1`; harness = parent-verify `perfr8/bench.c`,
median of 9, ST=`encode_ex` workers=1, MT=workers=0)

| Shape (e09) | ST before | ST after | MT before | MT after | Apple ST | olen before→after (alen) |
|---|---|---|---|---|---|---|
| fib16 | 37.423 | **2.199 (17.0×)** | 37.602 | **2.215** | 1.262 | 33680→**234** (33680) |
| tm16 | 156.856 | 138.117 (1.14×) | 46.363 | 39.316 (1.18×) | 10.273 | 362411→317748 (706257) |
| words16 | 153.631 | 156.860 (0.98×) | 41.784 | 43.568 (0.96×) | 25.755 | 2629026→2625917 (2638610) |
| chunked16 | 269.653 | 239.412 (1.13×) | 151.360 | 131.266 (1.15×) | 18.784 | 12599504→12598682 (12611784) |
| periodic251 | 0.525 | 0.519 | 0.524 | 0.521 | 0.535 | 284→284 (284) |
| rand16 | 124.601 | 119.851 (1.04×) | 57.518 | 53.951 (1.07×) | 13.578 | RAW→RAW (16777222) |

encSTx vs Apple: fib16 e09 29.65→**1.77**, tm16 15.27→13.44,
words16 5.97→6.10, chunked16 14.36→12.72. Headline target met:
fib16 e09 ST 30.1× class → 1.8× (mirror parse is 40-token greedy;
remaining gap is emit + allocation, avenue-3 territory). tm16/words16
whole-route portions (chunk0 mirror legs; chunk>0 primed legs stay
stock per scope) are smaller and time-neutral-to-faster; words16 ST
is +2% time at −3109B size (repeat run 157.256ms, same olen).

Lazy OFF rows (same protocol): fib16 e09 2.501ms olen 223; tm16
159.072ms olen 375564; words16 159.565ms olen **2648589 > Apple
2638610**; chunked16 203.146ms olen 12598682 (identical). Greedy
wins only fib size/time locally; it fails census ×23 and words16
bench size — lazy ON is the shipped default.

**e05 unchanged check**: WT with both knobs vs base with
`LZMESH_MT_MIRROR=1` (same session): e05 olens identical on every
shape (fib 225, tm 579399, words 2607506, chunked 12599752,
periodic 284, zeros 27, rand RAW) and ST times within noise
(fib 3.969 vs 4.001ms, tm 109.401 vs 109.119, words 247.836 vs
253.932, chunked 235.561 vs 226.890). WT with `LZMESH_MT_MIRROR9=1`
only: e05 olens identical to base unset on every shape.

## Notes

- Mirror applies to the e09 whole route only: primed MT legs,
  chunk>0 legs, stitch chunk0 direct-parse legs, e00/e01/e05, and
  inputs <256KiB keep stock parses byte-identically (knob on or
  off), as do all cross-level keep-best candidate legs (suppressed).
- Known cost: dense-visit mirror parse on the whole-route candidate
  legs of chunked/rand-class inputs remains slower than stock L9
  skip walks in ST wall time when those legs win the route; final
  outputs stay ≤ Apple and chunked16/rand16 bench rows above are
  net faster under the knob with insert-dense skip thinning.
- Reproducibility needs only `LZMESH_MT_MIRROR9=1` (lazy ON, skip
  insert-dense); census driver + results copies live in scratch
  `census/results-final-*.tsv`.
