# fixcls9ord — periodic-before-pool ordering in below-threshold e09 MT geometry

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixcls9ord/wt/r`,
  branch `lanes/fixcls9ord` off `f79fe76d2`. Scratch/TMPDIR only under
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixcls9ord/tmp-api-tmp/`.
- Fix commit: `509c9ea07` (code only, 8 insertions in
  `port/src/lzmesh_enc.c`). This REPORT is the follow-up commit.
  No merge, no push.

## Verdict numbers first

| Gate | Result |
| --- | --- |
| 1 census2 adapted | PASS: 564 cells, viols=0, dualfail=0, fullfail=0 both sides; plen diffs vs tip = 0 cells; byte-hash diffs (e09, MT) = 0 cells |
| 2 pool-frag family sweep | NO REGRESSION: 36/36 cells plen-identical before/after, cls-identical 36/36, hash-identical 36/36. Literal "0 cells > Apple" NOT met: 4 cells > Apple on BOTH sides (pre-existing tip viols on this grid, enumerated below; ordering-only scope cannot fix them) |
| 3 per251 4M e09 MT ABBA x5 | IMPROVED, target missed: median ratio vs Apple 61.1x before -> 13.97x / 12.97x after (two corroborating 5-round runs). Target <2x NOT met; cls=1 stitch parse itself is ~5-6x Apple (ST whole control 5.5x, 16M cls=1 control 6.3x) |
| 4 make test + ASan | PASS: `make test BUILDDIR=<scratch>/build-after` -> ROOT-TEST-GREEN (ramapi 502/0, poolfragxl 10/0, ambistate 7/0). ASan spot clean (family 36 + census in-range 19 + per251 1, all rc=0, no sanitizer lines, rows identical to non-ASan after) |

Sub-questions, answered with evidence below:

1. Does reordering change any census cell bytes? **No.** 0/564 plen diffs
   (all levels), 0/140 e09-MT FNV hash diffs. Only 4 in-range census cells
   change route cls (0->1: zero/per7 at 4MiB and 8MiB-1) and their bytes
   are identical. per251 itself (not a census2 kind) also byte-identical:
   plen 284 = Apple both sides, same FNV.
2. Does any true pool-frag input near the boundary lose cls=9?
   **No.** Family cls lines before/after are identical on all 36 cells
   (35x cls=9, 1x cls=0 at F128K-P32-2M), plen and bytes identical on all
   36. Periodic detection is false on random-fragment pools (first-8KiB
   KMP candidate fails the 256KiB verification), so pool routing is
   untouched there.

## 1) Code evidence: ordering before/after

File: `port/src/lzmesh_enc.c`, `lzmesh_mt_geometry2`.

Threshold: `lzmesh_mt_threshold_for(9)` = `LZMESH_MT_THRESHOLD_E09` =
8MiB (`port/src/lzmesh_enc.c:525,2978`), so the branch in question is
2MiB <= n < 8MiB at bare level 9.

Before (f79fe76d2, lines 4034-4044): pool first, periodic never reached
in this branch:

```c
if (level_bare == 9 && n >= (size_t)(2u << 20)
    && n < lzmesh_mt_threshold_for(level_bare)) {
    int pool_strong = 0, pool_weak = 0;
    (void)lzmesh_mt_pool_sig(src, n, &pool_strong, &pool_weak);
    if (pool_strong || pool_weak) {
        if (cls_out != NULL)
            *cls_out = 9;
        return (size_t)(1u << 20);
    }
    return 0u;
}
```

At/above threshold (unchanged, lines 4064-4102 after the edit; 4056/4091
before): periodic first (`lzmesh_mt_periodic` -> cls=1, `return n`),
then long-period (cls=2), then `lzmesh_mt_pool_sig` (e09 -> cls=9,
`return 2MiB`). The >=8MiB ordering is periodic-before-pool. Verified
in code, as the brief required.

After (`509c9ea07`, lines 4034-4052): the same periodic short-circuit
mirrored into the below-threshold branch, ahead of pool_sig. Nothing
else in the function changes; pool arm and `return 0u` arm are verbatim:

```c
if (level_bare == 9 && n >= (size_t)(2u << 20)
    && n < lzmesh_mt_threshold_for(level_bare)) {
    /* Periodic before pool, mirroring the >=threshold order
     * below (cls=1 ahead of pool_sig): a small-period stream's
     * sampled windows repeat at >=1MiB and tripped pool_sig. */
    if (lzmesh_mt_periodic(src, n)) {
        if (cls_out != NULL)
            *cls_out = 1;
        return n;
    }
    int pool_strong = 0, pool_weak = 0;
    (void)lzmesh_mt_pool_sig(src, n, &pool_strong, &pool_weak);
    if (pool_strong || pool_weak) {
        if (cls_out != NULL)
            *cls_out = 9;
        return (size_t)(1u << 20);
    }
    return 0u;
}
```

Caller consequence (unchanged code, `lzmesh_encode` dispatch): cls=1
with chunk>=n sets `stitch_want=1` and chunk becomes
`lzm_geo_shape(n)` (2MiB floor). At n=2MiB geo chunk == n, so the
encode stays whole; above 2MiB it takes the same cls=1 stitch path a
>=8MiB periodic input already takes. At exactly 2MiB per251 measured
cls 0->1 with plen/time unchanged (whole either way).

Scope guard honored: only this ordering insertion in this branch
(+ reuse of the existing `lzmesh_mt_periodic` helper, `const`-correct,
already declared at line 2742 for the earlier keep-best guard). No
other routing change. `git diff f79fe76d2..HEAD -- port/src/lzmesh_enc.c`
is exactly the 8-line insertion above.

## 2) Census2 gate (adapted ROOT -> scratch, before/after binaries)

Harness: `run_census2.py` from evidence, adapted only for paths
(ROOT=`<scratch>/census-{before,after}`, vectors from this WT
`port/tests/unit/vectors`, TMPDIR=scratch, BIN=before/after
`batch_driver` built from f79fe76d2 / 509c9ea07 sources with the
evidence `perfharness1-src/batch_driver.c`). `--full`, levels
e00,e01,e05,e09, live Apple sizes, dual cross-decode.

Results: before `cells=564 viols=0 dualfail=0 fullfail=0`;
after `cells=564 viols=0 dualfail=0 fullfail=0`. Plen diff vs tip
baseline enumerated per cell by scripted join on (tag,level):
**0 differing cells out of 564** (4 duplicate-tag rows collapse to
560 unique keys; both runs carry the same 564 driver cells).
Every diff trivially stays <= Apple because there are none.

Byte identity (sub-question 1): a probe driver encoded every census
input once at e09 MT (default env) with before/after binaries and
compared plen + FNV-1a64 of the encoded bytes: **0 diffs on 140
unique tags** (141 manifest rows). The only rows whose route can
change are e09 with 2MiB <= n < 8MiB (19 rows below); 4 change cls,
0 change bytes.

In-range e09 census cells (the complete set that can route-change;
plen before = plen after = plen shown, hash identical on all 19):

| tag | n | plen (=after) | Apple | delta vs Apple | cls before -> after |
| --- | --- | --- | --- | --- | --- |
| gen-zero-4194304 | 4194304 | 27 | 27 | 0 | 0 -> 1 |
| gen-zero-8388607 | 8388607 | 27 | 27 | 0 | 0 -> 1 |
| gen-per7-4194304 | 4194304 | 35 | 35 | 0 | 0 -> 1 |
| gen-per7-8388607 | 8388607 | 35 | 35 | 0 | 0 -> 1 |
| gen-per64k-4194304 | 4194304 | 65587 | 65587 | 0 | 9 -> 9 |
| gen-per64k-8388607 | 8388607 | 65587 | 65587 | 0 | 9 -> 9 |
| gen-dense4-4194304 | 4194304 | 949220 | 957431 | -8211 | 0 -> 0 |
| gen-dense4-8388607 | 8388607 | 1892576 | 1907821 | -15245 | 0 -> 0 |
| gen-words-4194304 | 4194304 | 657173 | 660148 | -2975 | 0 -> 0 |
| gen-words-8388607 | 8388607 | 1313682 | 1319063 | -5381 | 0 -> 0 |
| gen-inc-4194304 | 4194304 | 4194310 | 4194310 | 0 | 0 -> 0 |
| gen-inc-8388607 | 8388607 | 8388613 | 8388613 | 0 | 0 -> 0 |
| gen-runs-4194304 | 4194304 | 555 | 556 | -1 | 0 -> 0 |
| gen-runs-8388607 | 8388607 | 1114 | 1116 | -2 | 0 -> 0 |
| gen-sparse-4194304 | 4194304 | 27441 | 27476 | -35 | 0 -> 0 |
| gen-sparse-8388607 | 8388607 | 55381 | 55475 | -94 | 0 -> 0 |
| gen-mixed-4194304 | 4194304 | 2426827 | 2428089 | -1262 | 0 -> 0 |
| gen-mixed-8388607 | 8388607 | 4852371 | 4855006 | -2635 | 0 -> 0 |
| gen-dense2-4194304 | 4194304 | 1961227 | 1996955 | -35728 | 0 -> 0 |

Notes: zero/per7 previously returned 0 (whole, cls_out untouched 0)
because pool_sig is ineligible/false there (windows have <8 distinct
bytes; per7 tile has at most 7); they now return cls=1 like >=8MiB
periodics, and the cls=1 stitch emit is byte-identical to the whole
emit on these cells (hash-proven). per64k stays cls=9: its 64KiB
period exceeds the 8KiB KMP window of `lzmesh_mt_periodic`, so the
new check is false and pool routing is reached exactly as before.

## 3) Pool-frag family sweep (frag 32K/64K/128K x pool 8/16/32 x 2/4/8/16MiB, e09 MT)

Generation: the documented bed-A recipe (`test_poolfragxl.c`
`frag_bytes`/`gen_pool`: fragment id k = xorshift32 stream seeded
`0x9E3779B9 ^ (k+1)*2654435761 ^ 0x504F4F4C`, byte `xs>>24`; picks
seeded `0xC0FFEE ^ F ^ P*1000003`, id=`xs%P`, prefix-consistent in n).
Recipe validated byte-exact against the bed witness before use:
F64K/P64@8M e05 Apple 5,818,797 and port 3,654,716 match the
POOLFRAGXL report exactly. Sizes 2/4/8/16MiB (the brief's 2M..16M
range) x frag {32K,64K,128K} x pool {8,16,32} = 36 cells, e09 MT,
`--full` dual decode, run with before and after binaries on the
same input files. Breaks=0 both runs.

Outcome: plen delta after-before = 0 on all 36 cells; FNV hash
delta = 0 on all 36; R11CLS lines identical on all 36 (35x cls=9,
1x cls=0 at F128K-P32-2M; the F32K-P8@8M/16M cls=9 cells are the
>=8MiB arm, untouched by construction). No true pool-frag input
loses its cls=9 route; no size regression vs Apple is introduced.

Four cells are > Apple on BOTH sides (plen shown is before=after):

| tag | plen (before=after) | Apple | plen-Apple | note |
| --- | --- | --- | --- | --- |
| pool-F32K-P8-2M | 297200 | 297198 | +2 | pre-existing tip viol |
| pool-F64K-P32-2M | 1380122 | 1364201 | +15921 | pre-existing tip viol |
| pool-F128K-P16-8M | 2142416 | 2141933 | +483 | pre-existing tip viol |
| pool-F128K-P16-16M | 2142650 | 2142166 | +484 | pre-existing tip viol |

Gate 2 literal ("0 cells > Apple") therefore fails on the tip
baseline itself for this grid; the change-introduced count is 0.
Fixing those four cells would need routing changes outside the
brief's scope guard, so they are reported, not hidden and not fixed
here. Full 36-cell table (plen before = after on every row):

| tag | plen | Apple | plen-Apple | |
| --- | --- | --- | --- | --- |
| pool-F32K-P8-2M | 297200 | 297198 | +2 | VIOL |
| pool-F32K-P8-4M | 297379 | 297379 | +0 | |
| pool-F32K-P8-8M | 268392 | 297798 | -29406 | |
| pool-F32K-P8-16M | 269451 | 298529 | -29078 | |
| pool-F32K-P16-2M | 471556 | 471596 | -40 | |
| pool-F32K-P16-4M | 537456 | 537467 | -11 | |
| pool-F32K-P16-8M | 537889 | 537902 | -13 | |
| pool-F32K-P16-16M | 538720 | 538742 | -22 | |
| pool-F32K-P32-2M | 975991 | 985496 | -9505 | |
| pool-F32K-P32-4M | 1074873 | 1090197 | -15324 | |
| pool-F32K-P32-8M | 1081608 | 1090695 | -9087 | |
| pool-F32K-P32-16M | 1082853 | 1091668 | -8815 | |
| pool-F64K-P8-2M | 553982 | 553982 | +0 | |
| pool-F64K-P8-4M | 554093 | 554095 | -2 | |
| pool-F64K-P8-8M | 554266 | 554288 | -22 | |
| pool-F64K-P8-16M | 554630 | 554664 | -34 | |
| pool-F64K-P16-2M | 863757 | 863929 | -172 | |
| pool-F64K-P16-4M | 1060740 | 1060833 | -93 | |
| pool-F64K-P16-8M | 1061056 | 1061056 | +0 | |
| pool-F64K-P16-16M | 1061464 | 1061467 | -3 | |
| pool-F64K-P32-2M | 1380122 | 1364201 | +15921 | VIOL |
| pool-F64K-P32-4M | 1908388 | 1933447 | -25059 | |
| pool-F64K-P32-8M | 2008569 | 2065024 | -56455 | |
| pool-F64K-P32-16M | 2140578 | 2196799 | -56221 | |
| pool-F128K-P8-2M | 930051 | 930051 | +0 | |
| pool-F128K-P8-4M | 1061329 | 1061329 | +0 | |
| pool-F128K-P8-8M | 1061440 | 1061440 | +0 | |
| pool-F128K-P8-16M | 1061629 | 1061636 | -7 | |
| pool-F128K-P16-2M | 1323533 | 1354229 | -30696 | |
| pool-F128K-P16-4M | 1585922 | 1616920 | -30998 | |
| pool-F128K-P16-8M | 2142416 | 2141933 | +483 | VIOL |
| pool-F128K-P16-16M | 2142650 | 2142166 | +484 | VIOL |
| pool-F128K-P32-2M | 1704470 | 1704470 | +0 | |
| pool-F128K-P32-4M | 2783874 | 2797400 | -13526 | |
| pool-F128K-P32-8M | 3541169 | 3599390 | -58221 | |
| pool-F128K-P32-16M | 4198491 | 4261644 | -63153 | |

## 4) ABBA: per251 4M e09 MT (5 rounds, before/after vs Apple)

Harness (`th.c` in scratch): period-251 tile from xorshift32
(seed 0x9E3779B9, byte `xs>>24`) repeated to 4MiB, in-process
ours (`lzmesh_encode`, MT default env) vs Apple
(`compression_encode_buffer` via dlopen, cap n+64). One untimed
warmup encode per side (spawns the MT pool), then 5 rounds
alternating OA/AO (round orders OA,AO,OA,AO,OA within each run).
Before/after runs corroborated twice each; Apple medians are
stable across all four runs (163-178us), so the before/after
comparison is not load-driven. The timing lane's own harness
measured 89.97x before on its tile/machine; this harness's tile
bytes differ in detail but plen, cls and magnitudes match
(before median ours ~10.2ms vs timing lane 16.2ms; Apple
0.167ms vs 0.18ms).

Run 1 (ours ns / Apple ns / ratio per round):

| side | r0 OA | r1 AO | r2 OA | r3 AO | r4 OA | median ours | median Apple | median ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| before | 10577000/168000=62.96 | 10265000/172000=59.68 | 10460000/172000=60.81 | 10214000/162000=63.05 | 10271000/168000=61.14 | 10271000 | 168000 | 61.137 |
| after | 2677000/183000=14.63 | 2478000/176000=14.08 | 2201000/167000=13.18 | 2259000/173000=13.06 | 2416000/166000=14.55 | 2416000 | 173000 | 13.965 |

Run 2 (corroboration): before median 10198000/167000 = 61.066x
(rounds 61.65/62.40/58.27/62.42/56.79); after median
2192000/169000 = 12.970x (rounds 12.82/13.70/12.52/13.29/13.06).
Before/after median improvement: 61.1x -> 13.0-14.0x, ours
10.2ms -> 2.2-2.4ms (~4.5x faster). plen=284=Apple in every round.

Cls probe (`LZMESH_R11_TIME=1`): before `cls=9 mean=0 gcd=0
want=0`; after `cls=1 mean=0 gcd=0 want=1` (stitch). Probe-encoded
bytes identical before/after (FNV 6cec588137dd895d, plen 284).

Controls (same harness, 3 rounds each unless noted): 16M e09 MT
before median 6.085x (cls=1 arm already, untouched) and after
6.262x — unchanged within noise, as expected (>=8MiB arm). 4M e09
ST (`LZMESH_MT_DISABLE=1`) before 5.388x / after 5.494x — unchanged,
whole-stream parse cost itself. Honest read: the reorder removes
the cls=9 double-encode (~4.5x), but neither the cls=1 stitch path
nor plain whole-stream e09 on this input is anywhere near <2x
Apple; the residual ~5-14x is parse cost, out of this lane's scope.
Gate 3 target (<2x) is NOT met and is not claimed.

Boundary spot (cls probe): 2MiB per251 before cls=0 / after cls=1
(plen 284 both; geo chunk == n so whole either way, round ratio
6.09x before / 6.70x in a single after round). 7MiB after cls=1.

## 5) make test + ASan spot

`make test BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixcls9ord/tmp-api-tmp/build-after`
(TMPDIR=scratch): full unit suite + CLI smoke green,
`ROOT-TEST-GREEN`. Excerpts: `ambistate: pass=7 fail=0`,
`poolfragxl: 10 pass 0 fail`, `ramapi: 502 pass 0 fail`,
`ramstagediv: 38 pass 0 fail`, `roundtrip: pass=203 fail=0`.
(One pre-existing unused-function warning in
`test_wa104_xqual.c`, untouched by this change.)

ASan spot: `batch_driver` rebuilt with `-fsanitize=address -O1 -g`
from after sources, run `--full` on (a) family manifest (36 cells,
rc=0, rows byte-identical to the non-ASan after run), (b) census
in-range manifest at e09 (19 cells, rc=0, all dual/full ok,
plen/Apple as in section 2), (c) per251 4M manifest (1 cell rc=0,
plen=Apple=284). No AddressSanitizer error lines in any log
(`detect_leaks=0`).

## 6) Reproduction (scratch only)

```
S=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixcls9ord/tmp-api-tmp
export TMPDIR=$S
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $S/work/batch_driver_before $S/work/batch_driver.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread   # at f79fe76d2
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $S/work/batch_driver_after  $S/work/batch_driver.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread   # at 509c9ea07
CENSUS_ROOT=$S/census-after BATCH_BIN=$S/work/batch_driver_after python3 $S/work/run_census2_adapted.py
$S/work/batch_driver_after dual $S/family/manifest.tsv --full
$S/work/th_after 4 9 5
make test BUILDDIR=$S/build-after
```

All inputs, binaries, logs and intermediate TSVs live under the
scratch dir above; nothing was written outside the WT (the one
`port` unit-suite build inside `make test` writes only
gitignored artifacts, removed after the run).



---

# fixmtdet — MT detector/stitch overhead on trivial-periodic inputs (zero/per2/per3 MT 8-19x vs ST ~1x)

Lane `lanes/fixmtdet` off `f79fe76d2`. Code commit `0d59f3a04`; this section is the follow-up REPORT commit. No merge/push. Scratch/TMPDIR used throughout: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixmtdet/tmp-api-tmp/` (harness `work/probe.c`, logs `work/gate2-*.log`, census `census2/` + `work/census-*.tsv`; probe/batch drivers built from tip sources for baseline and from fixed sources for after).

## Root cause (correction to the Item1 hypothesis)

Item1 (evidence/lane-reports/timing-REPORT.md §Item1) attributed the zero/per2/per3 MT excess to "detector + stitch-split work before the whole encode". Profiling on this lane (in-process probe, `LZMESH_R11_TIME=1` phase timers, 16MiB e05) shows the detector is a minor cost and there is no wasted whole encode: stitch succeeds (`fail=0`, `w=27`) and never falls back.

Cost breakdown, zero16 e05 MT (5.3-5.5ms total; ST whole 0.49ms; Apple 0.53ms):

| phase | ms | note |
|---|---|---|
| `lzmesh_mt_periodic` (geometry2 cls=1 leg) | <0.2 | 8KiB KMP + 256KiB full verify + ~64K spread samples; bounded by ST total 0.49ms which re-pays it in the `encode_whole` pool guard |
| `lzmesh_mt_long_period_info` | 0.00 | NOT paid on cls=1: geometry2 returns at the periodic check (R11CLS `mean=0 gcd=0`) |
| `lzmesh_r10_period_est` (dispatch, chunk0 adapt) | 0.07-0.11 | long-period twin scan paid only to size chunk0 (`per=4194303`) |
| stitch chunk parses (7 chunks, 8 workers) | 2.4-2.8 wall | `R11T parse=2.78`; non-first u37 parses have no template shortcut |
| stitch serial walk + extension | 0.42 | `ext=0.17/1call` (one 11.5MB extension), `valid=0.25` |
| stitch h3 split+measure | 2.50 (zero) / 12.05 (per2) / 10.06 (per3) | `R11T split+meas`; serial candidate measure rounds over a 1-token merged stream (`nm=1 h3n=1`) |

Excess ≈ stitch parse+split (whole template emits the same 1-token stream in ~0.5ms). Detector total <0.3ms of the 5-17ms excess at 16MiB.

## Fix (`0d59f3a04`, `port/src/lzmesh_enc.c` only)

- `lzmesh_mt_periodic_p` core returns the verified minimal period; bool `lzmesh_mt_periodic` wrapper unchanged for existing callers (encode_whole guard).
- `lzmesh_mt_geometry2` threads period out (`per_out`, sole caller updated; NULL-safe).
- Dispatch cls=1 leg: when `1<=per<=64` (run arm per=1, u12 template 2..8, u18 template 9..64 — the whole-stream template arms) AND the input is exactly periodic (`memcmp(src+per, src, n-per)==0`, the `lzmesh_period_range` predicate), `stitch_want` stays 0 → whole-stream encode (also skips `r10_period_est`). All other cls=1 inputs keep stitch and tip bytes exactly. e00 untouched (leg already level-gated); `LZMESH_MT_STITCH=1` force path untouched; below-threshold routing untouched (2-8MiB periodic e09 cells never reach this leg).

Exactness is load-bearing, proven by counterexample on tip: sampled-periodic but impure inputs take cls=1 stitch and their stitch bytes differ from whole bytes — splice per7@16M e05 MT 48B vs whole/Apple 49B; hidden-flip per7 MT 128B vs whole/Apple 103B; hidden-flip per251 MT 453B vs whole 423B vs Apple 384B. Post-fix these four cells are hash-identical to tip stitch (90606393…/48, 01e533f1…/128, 7197c0d6…/453, 7faf2dc4…/37). Exact-periodic identity sweep on tip (MT stitch vs ST whole, byte hash + length): p in {1,2,3,4,5,6,7,8,9,12,16,32,33,64,128,251,1024,4096} x seeds x {8,16,64}MiB x e01/e05/e09 — 60/60 cells in the multi-seed sweep, all remaining cells likewise identical, lengths == Apple throughout.

## Gate 2 — ABBA 5 rounds, zero/per2/per3/per251 @16M/64M e05/e09 (in-process probe, medians, ms)

Baseline absolutes on this run are below timing-REPORT's (quieter machine); before/after below are interleaved in one session each.

| cell | MT before | MT after | ST | Apple | after/ST | after/Apple | excess vs ST |
|---|---|---|---|---|---|---|---|
| zero 16 e05 | 5.20 | 0.90 | 0.44 | 0.53 | 2.07 | 1.72 | 0.47 |
| zero 16 e09 | 3.48 | 0.90 | 0.45 | 0.55 | 1.98 | 1.64 | 0.44 |
| zero 64 e05 | 18.07 | 3.10 | 1.56 | 2.18 | 1.99 | 1.42 | 1.54 |
| zero 64 e09 | 12.22 | 3.00 | 1.38 | 2.13 | 2.17 | 1.41 | 1.62 |
| per2 16 e05 | 17.73 | 0.95 | 0.49 | 0.52 | 1.95 | 1.83 | 0.46 |
| per2 16 e09 | 13.13 | 0.93 | 0.47 | 0.54 | 2.00 | 1.73 | 0.47 |
| per2 64 e05 | 59.70 | 3.19 | 1.60 | 2.05 | 2.00 | 1.56 | 1.59 |
| per2 64 e09 | 50.40 | 3.14 | 1.56 | 2.05 | 2.02 | 1.54 | 1.59 |
| per3 16 e05 | 14.43 | 0.96 | 0.49 | 0.47 | 1.97 | 1.84 | 0.47 |
| per3 16 e09 | 10.65 | 0.94 | 0.47 | 0.54 | 2.01 | 1.75 | 0.47 |
| per3 64 e05 | 49.86 | 3.23 | 1.58 | 2.05 | 2.04 | 1.58 | 1.64 |
| per3 64 e09 | 40.33 | 3.13 | 1.57 | 2.07 | 1.99 | 1.52 | 1.56 |
| per251 16 e05 | 5.78 | 5.31 | 4.48 | 0.52 | 1.18 | 10.15 | 0.83 |
| per251 16 e09 | 3.71 | 3.43 | 2.89 | 0.56 | 1.19 | 6.17 | 0.54 |
| per251 64 e05 | 19.80 | 19.73 | 17.83 | 2.28 | 1.11 | 8.66 | 1.90 |
| per251 64 e09 | 12.47 | 12.74 | 11.40 | 2.07 | 1.12 | 6.16 | 1.34 |

Target met for zero/per2/per3: @16M excess 0.44-0.47ms (<1ms) and ratio vs Apple 1.64-1.84 (<2x); @64M ratio vs Apple 1.41-1.58 (<2x), excess 1.5-1.6ms (exact memcmp + detector re-pay inside whole guard; linear in n). MT bytes baseline==fixed==ST and length==Apple on 16/16 cells. per251 unchanged by design (per>64 keeps stitch; its ~6-10x vs Apple is pre-existing whole-parse cost, MT≈ST, not detector/stitch excess).

## Gate 1 — census2 (adapted ROOT→scratch, batch_driver from evidence perfharness1-src, dual --full)

141 inputs (generated kinds + 25 unit vectors) x e00/e01/e05/e09 = 564 cells, run against tip-built and fixed-built drivers. Both: `viols=0 dualfail=0 fullfail=0 breaks=0`. Fixed vs tip plen diffs: **0** (raw TSV diff = SUMMARY wall-time line only). Includes the 2-8MiB periodic e09 watch-out cells (per7 @4MiB/8MiB-1/8MiB/8MiB+1, e09): plen identical. No byte-changing cells; no diffs to enumerate.

## Gate 3 — make test + ASan

`make test BUILDDIR=<scratch>/build-test` → `ROOT-TEST-GREEN` (port unit suite + CLI smoke all PASS; in-tree port test artifacts cleaned after, tracked `port/results/` restored — `make -C port clean` removes it, noted for future lanes). ASan spot (probe built `-fsanitize=address`): zero16 e05 MT (fixed path), per2-16M e09 MT, per64-8M e05 (threshold edge), splice-per7 impure (stitch kept), `LZMESH_MT_STITCH=1` zero16 e05 (force path) — all clean, hashes match optimized builds.

## Residuals / honest notes

- per251-class MT latency vs Apple (~6-10x) is whole-parse cost shared with ST; out of this lane's scope (brief families zero/per2/per3 fixed).
- Exact-tiny memcmp is O(n) SIMD scan (~0.45ms @16M of the remaining excess); impure tiny-per inputs pay memcmp-to-first-mismatch before stitch (splice pays to the splice point; measured splice per2 MT 8.7→8.9ms noise band).
- Query/scratch bound unchanged: fix only removes a stitch attempt on cells already modeled whole-branch-max; unit suite (incl. query tests) green.

