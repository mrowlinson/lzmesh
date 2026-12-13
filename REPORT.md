# fixlarge — large-bucket real-file encode time (holdout2 R3-8)

Base tip `fc509f21e` (lanes/fixlarge). Scratch/TMPDIR:
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixlarge/tmp-api-tmp/`
(drivers, manifests, TSVs under `work/`). Machine: Apple M5 Max,
`hw.ncpu`=18, clang `-O2 -std=c11`, default workers 8.

**Verdict: all size/test gates green; time target (<1.30x vs
base `1e1860c19`) NOT met — residual 1.37x med-of-medians /
1.39x paired median, down from 1.91x (tip, same session) /
2.00x (holdout2 lane).** The remaining excess is load-bearing
work the size gates require (BetterDisplay e01 whole leg,
rules-shot1 candidate legs) plus a diffuse tip-vs-base
chunked-leg residual outside this lane's (a)/(b) scope.
Per-subfix NO-GOs with numbers below. No merge/push.

Commits: `2085e5e9c` parallel far-repeat scan, `9911253ff`
(a) wide-prime legs, `ad55bbdf7` (b) w>=n predictors,
`a0ac66382` (a2) adaptive prime + (b2) kbzip margin rule.

## Diagnosis (measured before any fix)

Reproduction first: tip vs base plen on the 26-file >2MiB
freshhold bucket is byte-identical to holdout2 Item 2
(total -794,233B, 14 shrank / 90 same / 0 grew; BetterDisplay
-770,954B). Route census (R11CLS): only BetterDisplay routes
cls8 in the bucket; no cls10 anywhere on any bed >=2MiB;
knowledgeC e09 is the lone cls9. The 2x is three taxes, proven
by ablation builds (detectors off / keep-bests off):

| tax | evidence |
|---|---|
| far-repeat O(n) rolling scan on every cls0-fallthrough encode | claude-logs e05: tip 92ms, no-far 35ms, no-geometry 34ms, base 16ms (57ms = scan) |
| encode_whole keep-best candidate legs (whole route + chunk0) | opus e01 52->15ms nokb, e05 96->38ms; df2-004 e05 chunk0 kbzip 23->7ms for -135B; claude-logs chunk0 33->14ms |
| cls8 whole legs single-threaded (e05 pays TWO) | BetterDisplay e05: whole pair 2027ms (e05 parse 1061 + e09 cand ~960) vs chunked 78ms; e09 whole 772ms vs chunked 178ms |

With detectors+keep-bests ablated, tip == base speed on every
probed file. Instrumented all beds (766 files x 4 levels,
per-block win/loss vs stock plen, nokb counterfactual runs):
kbzip 86 candidates / 38 wins / 6 load-bearing cells;
e01near 69 / 51 / 9 LB; pool 68 / 17 wins / 0 LB but wins up
to -635K; sched 5 / 0 wins; cls8e05 dispatch 10 / 10 wins.
Load-bearing = nokb plen > Apple >= tip plen (25 cells:
kbzip 6, e01near 9, smallkb 11 minus overlaps).

## Fix 0 — parallel far-repeat scan (`2085e5e9c`)

Verdict-identical parallelization: <=8 workers roll the same
polynomial hash over segments of the sampled-position range;
the merge replays the sequential table/run state machine in
position order. Segment-count independent by construction;
sequential fallback on any failure or n<8MiB; max verified
lag reported for Fix A2. Gates: plen diffs vs tip 0/104
large, 0/1256 fresh, 0/564 census (holdout2 4 = live-DB
drift); R11CLS route sequences identical on all beds.
claude-logs e05 scan 57ms -> ~10ms.

## Fix A — cls8/cls10 wide-prime legs at n>=16MiB (`9911253ff`, `a0ac66382`)

Geometry2 cls8 at n>=16MiB bare 5/9 returns the geo chunk
(cls10 mirrors). Dispatch legs (geo chunk, span_loose as the
cls9 leg, strict sequentialized like cls9):

- bare 9: wide-prime chunked alone (decline -> whole at
  cap>=n+6). Bare 5: chunked@e05 (stock prime) keep-best vs
  wide@e09 candidate, replacing the whole@e05+whole@e09 pair.
- bare 1 keeps whole — **NO-GO for wide@e01**: wide@e01 is
  chunked-blind (BetterDisplay +229,109 vs whole; torchDF_onnx
  e01 wide 18,828,666 = +1,955,253 over Apple; stitch same).
  n<16MiB keeps whole (words/mixed-8MiB, sqlite-server-011).
- Adaptive prime (A2): prime = clamp(snap256k(detector
  maxlag)+2*chunk, 8MiB, 16MiB); far_lag==0 keeps 16MiB.
  Detector maxima: BetterDisplay 8,414,722 (8MiB plen ==
  16MiB plen; 7MiB fails +268,209), words-16M 5,948,890,
  mixed-16M 3,923,572 (8MiB-identical), torchDF_onnx
  12,929,854 (+1 chunk headroom undershoots finder lags:
  plen +767,124, only -64,069 under Apple; +2 chunks caps
  at 16MiB, plen restored). A fixed 8MiB prime is **NO-GO**
  (torchDF e09 +6.24M over Apple). Scratch query: existing
  16MiB-prime term over-covers (unchanged bound).

BetterDisplay (29MiB): e05 2027ms/28,908,123 ->
~490ms/28,899,827 (now -6,159 under Apple e05; was +2,137
viol — the cell keeps <=Apple and retains the full -771KB
class win, in fact -16,592B more than tip across e05+e09).
e09 810ms -> ~390ms, same plen. e01 unchanged whole
28,950,055 (<=Apple by -37).

## Fix B — keep-best predictors (`ad55bbdf7`, `a0ac66382`)

- kbzip + e01-near-raw (B): skip candidate when stock
  w>=n (RAW/expanding emit). Instrumented: kbzip wins from
  w>=n stock = 0/26 events (every win has w<n, incl.
  load-bearing chunk0 DeepFilterNet2 at margin n-w=3B and
  rules-shot1 whole-route); e01near w>=n wins are only
  DeepFilterNet3 e01 +78/+29B from a stock==Apple tie
  (never load-bearing; all 9 LB wins have w<n). w==0
  tight-cap admission (R2-5) unchanged.
- kbzip margin rule (B2, whole-route only): also skip when
  stock margin n-w <= n/1024. All 34 whole-route wins exceed
  2*(n/1024) (LB minimum 2308B = 2.9x threshold); skipped
  events are ties/losses (df3 margin 72B, curl 243B).
  Chunk0 legs exempt (df2 margin-3B load-bearing win).
- **NO-GO pool-block predictor**: 0 load-bearing on beds but
  wins are size retention up to -635K (knowledgeC, client,
  longrep, pool-16M); win/tie split does not separate on
  strong/weak tier (weak-only wins are the big ones) or
  stock ratio (per1m ties at 12.5% vs pool wins at 11.2%).
  Bucket pool cost is knowledgeC wins only (productive).
- **NO-GO sched predictor**: 5 events, all ties on beds,
  but census3 rd20-class evidence (outside beds) needs it;
  zero bucket cost. Left unchanged.
- **NO-GO smallkb / cls9 / gcdleg changes**: smallkb is
  load-bearing x11 (all <256KiB, outside bucket); cls9
  double leg wins 1/6 and whole leg is load-bearing on
  knowledgeC/per64k (chunked-alone viols +2840/+99) with no
  separating feature; gcdleg is 2 tiny census cells.
- **NO-GO chunked-candidate swap for e01near**: chunked@e05
  on erb_dec = 3,061,423 > Apple 3,054,764 (would break the
  LB win); on rules-shot1 chunked@e05 is slower than the
  whole candidate anyway (475ms vs ~180ms).

## Bed gates (fx4 vs tip, same manifests)

Manifests rebuilt from source columns (corpus copies in the
originating lanes' scratch are gone): fresh 314/315 files
(turn_metadata_1-001 live DB changed size on disk; its 4
cells were 4 of the tip-48), holdout2 311/312
(session-names-018 gone; its e09 cell was 1 of tip-30).
Baselines recomputed on the available rows; gate applied
as viol-set inclusion (0 new) on those rows.

| bed | cells | tip viols | fx4 viols | new | fixed |
|---|---|---|---|---|---|
| census2 | 564 | 0 | 0 | 0 | — |
| freshhold | 1256 | 44 | 43 | 0 | BetterDisplay e05 |
| holdout2 | 1244 | 29 | 29 | 0 | — |
| large bucket subset | 104 | 13 | 12 | 0 | BetterDisplay e05 |

Plen diffs vs tip (complete enumeration, excl. live-DB
drift cells app-004/client-010/server-011, verified by a
tip-vs-tip rerun — fx4 vs same-time tip differs only on
torchDF_onnx):

- census2 (4): words-16777216 e05/e09 +918 (still <=Apple
  by -10396/-10078), mixed-16777216 e05/e09 -581.
- fresh/large (5): BetterDisplay e05/e09 -8296,
  DeepFilterNet3-006/010 e01 +78, torchDF-011 e01 +29
  (all to ==Apple ties, still passing).
- holdout2 (2): torchDF_onnx-002 e05/e09 +1,254,416
  (wide@e09 10,108,659 vs whole-pair 8,854,243; still
  <=Apple by -7,481,920 / -831,193). This is the one real
  size-retention loss: the whole@e09 parse finds repeats
  wide-prime chunking misses on this file. Gate-legal
  (<=Apple, enumerated); BetterDisplay-class cells inside
  the >2MiB bucket all retain or improve.

Bucket plen totals: base 794,055,636B; tip -794,233B vs
base; fx4 -810,640B vs base (fx4 buys 16,407B more than tip).

## ABBA — large bucket (>2MiB real, 26 files / 104 cells)

Method: batch_driver port_enc leg totals, warmup run per
driver discarded, 6 rounds rotated order (fx/base/tip),
medians + paired ratios. Same protocol reproduces holdout2:
tip/base 1.91x here vs their 2.00x.

| driver | median ms | rounds ms |
|---|---|---|
| base `1e1860c19` | 5074 | 5398 5419 5062 5086 4842 4895 |
| tip `fc509f21e` | 9676 | 12138 9765 9662 9237 9167 9691 |
| fx4 (this lane) | 6969 | 7439 6920 7043 6858 6755 7017 |

- tip/base: med-of-med 1.907x, paired median 1.901x.
- **fx4/base: med-of-med 1.373x, paired median 1.385x**
  (pairs 1.378 1.277 1.391 1.348 1.395 1.434). Target
  <1.30x **not met**; excess 1895ms over base (tip excess
  4602ms; this lane removes 59% of it).
- Excluding BetterDisplay (per-file batch medians):
  fx4/base ~= 5758/4846 = 1.19x. BetterDisplay alone is
  982ms (52%) of the residual excess.

Per-file extremes (batch ABBA, single-file manifests,
5 alternating rounds, medians; fx4/base):

| file | ratio | excess ms |
|---|---|---|
| BetterDisplay-v5.1.1-000 (29.2MB) | 5.31 | +982 |
| ml-df_dec-001 | 1.78 | +50 |
| ml-erb_dec-004 / -002 | 1.76 / 1.75 | +68 / +49 |
| image-rules-shot1-048 | 1.53 | +339 |
| DeepFilterNet2-004 / -008 | 1.49 / 1.46 | +32 / +28 |
| macho-ctest-019 | 1.41 | +99 |
| dragnet_HTML.tar-013 | 1.30 | +68 |
| ggml-vocab-command-r-006 | 1.25 | +42 |
| claude-logs-lzma-032 | 1.23 | +40 |
| DeepFilterNet3-006 / -010 / torchDF-011 | 0.88 / 0.97 / 0.94 | -42 / -6 / -11 |
| knowledgeC-010, opus, qwen2, falcon, llama-bpe | 0.87-1.08 | -31..+28 |
| remaining 10 files | 0.97-1.20 | -8..+73 |

Residual attribution (1895ms): BetterDisplay 982ms — e01
whole leg +215ms is irreducible under the size gate
(every chunked/wide/stitch variant viols by +229K..+1.96M;
wide@e09 candidate is slower than whole@e01), e05/e09 wide
legs +690ms are prime-insert cost at the adaptive prime
(16MiB fixed would be slower; 8MiB floor is NO-GO per
torchDF). rules-shot1 339ms — e05 kbzip candidate is
load-bearing, e01 e01near candidate wins -17,342B from a
stock that passes Apple by only 76B (no runtime feature
separates it from LB wins; margins overlap). Diffuse
~570ms across 24 files — far-parallel scan residual,
pool/long-period detector scans, and a tip-vs-base e05
chunked-leg serial regression (~+20% at w1 on ctest,
detectors ablated out) that predates this lane.

## Other gates

- `make test`: ROOT-TEST-GREEN rc=0 (BUILDDIR in scratch).
- ASan+UBSan: test_api_contract 235 pass rc=0; batch dual
  --full on large bucket breaks=0, plen identical to fx4.
- Strict exact-fit scratch (`lzmesh_encode_strict` at
  query size): BetterDisplay e05/e09, words-16M e09,
  torchDF_onnx e05/e09 all succeed, plen == non-strict,
  roundtrip ok (query term covers wide legs).
- Workers spot: BetterDisplay e05/e09 plen identical at
  workers {1,4,default} (wide legs use the chunked driver).

## Reproduction (scratch)

```
S=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixlarge/tmp-api-tmp/work
cc -O2 -std=c11 -Iport/include -o $S/batch_fx4 \
  /Volumes/NVME/lzmesh-cleanroom-ws/evidence/lane-reports/perfharness1-src/batch_driver.c \
  port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread
$S/batch_fx4 dual $S/manifest-large.tsv --levels e00,e01,e05,e09 --full
$S/batch_fx4 dual $S/manifest-fresh.tsv --levels e00,e01,e05,e09 --full
$S/batch_fx4 dual $S/manifest-holdout2.tsv --levels e00,e01,e05,e09 --full
$S/batch_fx4 dual /Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/parent-verify/finalcensus2/manifest.tsv --levels e00,e01,e05,e09 --full
make BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixlarge/tmp-api-tmp/build-final test
```

Files changed: `port/src/lzmesh_enc.c` (4 commits above),
`REPORT.md` (this file; invariance report in git history).
No merge/push.

FIXLARGE DONE-WITH-NOGO gates-green(census2=0,fresh43<=44/0new,holdout2=29/0new,maketest=GREEN,asan-clean,strict-spot-ok) abba tip1.91x->fx4 1.37x(med)/1.39x(paired) target<1.3 NOT-MET residual=BD-e01-whole+rules-LB-cands+diffuse-leg-regression plen fx4-base=-810640B BD-e05-viol-fixed


