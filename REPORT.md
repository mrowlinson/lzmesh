# routes2 — keep-best cap/alloc (R2-5), streaming-vs-buffer (R2-6), cls=8 adversarial (R2-9), determinism (R2-13), stitch gcd (R2-15)

Base tip `2e243bed8` (lanes/routes2). All harnesses/generators in scratch
(`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/routes2/tmp-api-tmp/work/`):
deterministic xorshift generators, PROT_NONE guard-page dst (dst+cap on a
page boundary), Apple oracle via dlopen `libcompression` (same plumbing as
`abench.c`), link-time malloc/calloc/realloc counter (DYLD_INSERT_LIBRARIES
does not interpose this two-level-namespace binary — verified: count stays 0
even with `DYLD_FORCE_FLAT_NAMESPACE=1`; the linked shim counts exnull
control calls, so it is sensitive), leg-size instrumented copy of enc.c
(scratch only), detector/stitch replicas copied from source.

Commits: `8ccdf7efc` R2-5 cap rule, `a8e56d9c1` R2-6 streaming parity,
`8ed78d41d` R2-9 span verify, `7d0f5c2b6` R2-9 cls=10 candidate keep-best,
`4f000476d` R2-15 gcd-leg keep-best, `bdfae8def` R2-5 oversize guard.

## 1. R2-5 keep-best cap/alloc — FIXED (cap), CLEAN (alloc)

Cells: near-raw (plen>85% n) at n = 255KiB, 256KiB−1, 256KiB, 300KiB,
2MiB−1, 2MiB; stock-wins and candidate-wins kinds where findable by seed
search (12 cells; 2MiB−1 stock-wins + 2MiB candidate-wins added manually,
2MiB candidate-wins only at 77% plen — noted). Leg sizes from the
instrumented build; caps {min−1, min, max−1, max}, PROT_NONE-guarded dst.

Baseline (pre-fix, saved `item1_baseline.json`): cap-fail on the larger
(stock) leg aborted the smaller-leg success in **every** candidate-wins
cell (`w!=0` gates in encode_whole keep-best blocks skipped candidates
when stock returned 0 at tight cap), and cap==max returned 0 in all
stock-wins cells (stock working-room decline, again blocking the exact
stock success).

Fix (`8ccdf7efc`): `lzmesh_kb_stock_retry` — at tight caps (stock 0, or
dst_capacity < capacity-independent tmp size) re-encode stock into the
leg tmp buffer and copy back iff it fits and is no larger; candidate
copy admits on `w==0` in run/small/near-raw/pool blocks and in the
cls=8/cls=9 dispatch legs. Post-fix, all 12 cells × 4 caps:

| cap | port return | Apple at same cap |
|---|---|---|
| min−1 | 0 (12/12) | 0 (12/12) |
| min | min_leg (12/12), sha == big-cap sha | 0 or alen>min |
| max−1 | min_leg (12/12) | 0 or alen (≥port) |
| max | min_leg (12/12) | 0 or alen (≥port) |

No guard faults (48/48 runs rc=0); port success bytes are
capacity-independent for cap ≥ min (Apple convention analogue);
where Apple succeeds at cap, port ret ≤ Apple ret in every row.

Alloc: 22 cells (12 cap cells + poolkb e01/e05, cls9 e09, cls8 e05/e09,
smallkb e01/e05/e09, loose e01, runkb) × entries {exnull control,
exscratch@query, strict@query}: scratch entries **shim=0, ws
fb_delta=0, ret/sha identical** to exnull in 22/22; exnull control
shim 33…802 (sensitive). Second-leg buffers are ws-macro-routed and the
existing query already covers them (poolwin term + intercepts) — no
bound amendment needed. Strict at cap==min identical 12/12.
One regression found by make test and fixed (`bdfae8def`): oversize
claims relied on the old `w!=0` gate order to skip src probes;
`lzmesh_encode_whole` now refuses `src_size > LZMESH_U1_DS_MAX` up
front (api_contract oversize segfault → 227 pass under ASan).

## 2. R2-6 streaming vs buffer — FIXED (parity), residuals documented

Cells: cls=8 far-repeats (lags 3MiB+37…12MiB+37, 32KiB donor, 16MiB,
e05/e09; isolated 4KiB donor@8MiB), keep-best small (100KiB e01/e05/e09),
near-raw (300KiB/1MiB e05), loose-span e01 (`/usr/bin/curl`, reproduces
226546 ≤ Apple 226767). Streaming: 4KiB feeds, big-dst and
drain-limited (64KiB dst chunk = mid-stream flush) variants — **flush ==
big-dst size/sha on every cell** (feed invariance holds). Buffer trace
via `LZMESH_R11_TIME=1` (cls=8); streaming has no R11CLS (by design).

Baseline: every cls=8 streaming cell exceeded Apple (donor lost beyond
the MT prime cap (≤4MiB) and slot survival in segment-sized finder
tables); W=256KiB keep-best/loose cells exceeded Apple by segment
boundaries.

Fix (`a8e56d9c1`, streaming-only gating, buffer bytes untouched):
segment prime = full retained window (e00 keeps driver cap), finder
tables sized by virtual span + sampled distant prime inserts
(recent 256KiB full) under `lzmesh_stream_prime_fast`, segment-local
keep-best/loose-span parity legs mirroring encode_whole bands
(incl. RAW-declined-seg e09 candidate mirroring the cls=8 e05 leg),
and a **latent history-roll bug fixed**: the roll kept the *oldest*
history bytes instead of the newest (only the tail was ever read
before; full-window prime exposed stale bytes → invalid streams,
caught by roundtrip checks: W8 lag12M was BAD before, OK after).

Post-fix (all roundtrips OK, `rt` mode):

| cell class | W=32MiB stream vs Apple | W=8MiB | W=256KiB |
|---|---|---|---|
| cls8 lags 3M…8M+4K (e05/e09) | ≤ Apple (10/10) | ≤ Apple (10/10) | donor lost (window) |
| cls8 lag 12MiB+37 | ≤ Apple | RAW loss (lag>W, documented) | RAW loss |
| donor4K@8MiB | ≤ Apple | ≤ Apple | loss (window) |
| smallkb 100KiB | = buffer ≤ Apple | — | = buffer |
| nearraw 300K e05 | = buffer | — | +48B over Apple (boundary framing) |
| nearraw 1MiB e05 | = buffer | — | +6950B over Apple (4 segs) |
| curl e01 loose | = buffer 226546 | — | +2375B over Apple (segment framing) |

Residuals: W=256KiB (minimum window) excesses are per-segment framing
overhead — inherent to bounded segmentation (docs/API.md already
quantifies 5.4× periodic at W=256KiB); `nearrawkb-1MiB-e09` at W=32MiB
stream == buffer > Apple by 135B is a pre-existing whole-stream e09
gap cell, not streaming-specific. Lag > W losses remain documented
window semantics (REFUSE_FAR_LOSS flag covers refusal).

## 3. R2-9 cls=8 adversarial — FIXED (detector), residuals documented

30 cells/family (15 seeds × e05+e09, n=8MiB), comparators: forced
chunked (`LZMESH_MT_CHUNK=2MiB`), forced whole (`LZMESH_MT_DISABLE=1`),
route via R11CLS, replica detector stats. Families: (a) sample-aligned
fake (flips only at bytes covered by no sampled window — sampled
windows repeat verbatim at lag 4MiB+37, unsampled differ every ~256B),
(b) phase-offset true repeats (lags 3MiB/4MiB/5MiB +37…+45, 32KiB),
(c) boundary (D=2MiB run≈3, D=2MiB+1 run≤2, D=2MiB+1 run≥3,
replica-selected seeds), (d) per-period mutation (1 flip/4096B in copy).

Baseline vs post-fix (span-verify `8ed78d41d` + cls=10 `7d0f5c2b6`):

| family | intent (base→now) | size≤chunked | time≤1.2×whole-forced |
|---|---|---|---|
| (a) fake | 30/30 fire → 28/30 cls≠8 (2 cells seed111: verified verbatim sub-span, maxrun 4) | 0 fails both | 20 fails → 28 fails (cls10 = whole+chunked legs, see below) |
| (b) phase-true | 0 fails → 0 | 5 fails (e09) → 5 | 16–18 fails |
| (c) D=2MiB / run2 | 0 → 0 | 0 → 0 | 0 → 0–1 |
| (c) D+1 run3 | 0 → 0 | 5 fails (e09) → 5 | 6–7 fails |
| (d) mut4096 | 0 → 0 | 0 → 0 | 16–18 fails |

Fix: run-of-3 must pass a contiguous verbatim span check
(donor vs copy, first hit → current hit+32B); span-failed runs record
an unverified candidate → **cls=10 keep-best whole-vs-chunked**
(min wins; whole leg byte-mirrors the cls=8 path). Pure-chunked on
candidates was measured first and **rejected**: it introduces 3 census
viols (fakefar chunked = Apple+31788; whole parse legitimately takes
the ~255B inter-flip spans) — the census gate (viols=0) outranks the
(a) time assert, which is mutually unsatisfiable with it on fakefar
shapes (cls10 time = whole+chunked by construction).

Residuals (documented, not fixed): (i) (b)/(c-run3) e09 whole exceeds
primed chunked by 499…681B on 10 donor-at-0 cells — but def == Apple
exactly on all 10 (release gate holds; chunked-forced beats Apple
there by prime luck); (ii) time fails are inherent route costs —
e09 whole+detector battery 1.2–1.35× detector-free whole, e05 cls8/
cls10 = stock+e09-kb double encode (~3× stock-only) by design
(cls8e05 leg exists for the heldout +18B Apple-gap cell);
(iii) seed111 fake residual is a verified-verbatim fire (size-winning).

## 4. R2-13 determinism — CLEAN

19 cells: cls8 ×6, keep-best ×10 (small ×3, near-raw ×3, runkb,
poolkb ×2, cls9), loose-span ×2, **forced exact tie** ×1
(`nearraw,seed=10077,n=300000,p1=5,p2=60,p3=40`: stock==cand9==273886
by seed search, bytes differ — public e05 sha ≠ e09 sha, tie keeps
stock). Protocol: sha256 across `LZMESH_MT_WORKERS` {1,2,3,4,6,8} ×
50 in-process repeats each, 4 busy-spinner load processes throughout.
Result: **uniq=1 within every (cell,workers) run and identical sha
across all workers, 19/19 cells** (DET-BAD []).

## 5. R2-15 gcd boundaries — FIXED (predicate size), unit CLEAN

Unit (exact-copy fold + dispatch clause in harness): gcd sets
{1,2,4096,4097,0,0∪4096,4096∪8192,4097∪8194,{6,10,15},4096∪4098,
∅,{12288,20480},{8192,12288},{4099},{2,4,4096},{3,6,9}} and predicate
tuples (mean 849/850/994/995, gcd 0/1/2/4096/4097, levels 0/1/5/9):
**27/27 OK** (incl. contains-0 identity fold, singleton gcd=lag,
outer level!=0 guard).

8 synthetics (+2 level variants): s1 tile4096/5% (cls2 mean907
gcd4096 want1), s2 tile4097 (gcd4097 want0), s3 tile2048 (gcd2048
want1), s4 tile65536 (want0), s5 tile4096/0.1% (mean997 want0),
s6 tile4097/12% (cls3 preempts, want0), s7 singleton tile6MiB/16MiB
(gcd6291456 want0), s8 tile8192 (want0). Route/gcd match expectations
on all (s6 construction misses cls2 — screen fails at 12% flips →
cls3 whole, documented).

**Predicate bug found by size assert**: on want=1 synthetics the
stitch route exceeded no-stitch whole — e05 +47…+1691B, e01
+45K…+304K (uniformly-noisy small-period tiles; sweep 4 periods ×
5 flip rates × e01/e05). Fix (`4f000476d`): cls=2 gcd-leg stitch
keep-best vs whole (whole first, stitch into tmp, min wins;
`stitch_gcdleg` scoped to that clause only, env-forced stitch
unchanged). Post-fix: want=1 cells ret == whole exactly where whole
wins, stitch bytes preserved where stitch wins (−42B cell);
size≤no-stitch tautological on this clause. s1c e09 (cls9, want0)
ret = whole+3843B is the pre-existing cls9 memo-leg delta (≤Apple in
census matrix), outside the stitch predicate.
Strict/shim on gcd-leg cell: fb=0 and strict-identical; shim residual
276 calls at workers=8 is pre-existing per-call stitch pthread_create
libc internals (baseline 290 on tip code; workers=1 → shim 0) — no new
escape class from keep-best (whole leg ws-carved on submitter thread).

## Gates

- **Census2-subset** (own regenerable 320-cell matrix, tip `2e243bed8`
  vs new tree vs live Apple, dual-encode): tip-clean subset 309 cells,
  **viols_new = 0**, diffs = 1 enumerated (tile4096 e01 gcd-leg:
  1324034 → 1019565, Apple 1387225, ≤Apple). Full-matrix tip viols
  (pre-existing residual classes) = 11, unchanged set.
  (The evidence-repo 564-cell bed/batch_driver is not in this WT;
  subset logic mirrors the gate: tip≤Apple cells must stay ≤Apple
  with diffs enumerated.)
- **make test**: `ROOT-TEST-GREEN` rc=0 (60-file unit suite incl.
  new `t_stream_farprime` pins + CLI smoke).
- **ASan spot**: probe ASan/UBSan build over cap-tight (min/min−1,
  plain+strict), cls8/cls9/cls10/gcdleg/loose encodings, streaming
  roundtrips (incl. flush variant) — all clean; `test_api_contract`
  under ASan 227 pass 0 fail. (Initial ASan run caught the R2-5
  oversize regression above, fixed in `bdfae8def`.)

No merge/push. Scratch artifacts under
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/routes2/tmp-api-tmp/work/`
(probe sources, drivers `item1.py…item5.py`, `census.py`, results JSON).
