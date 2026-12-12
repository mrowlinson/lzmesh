# RAMPREVCAP — masked-prev dispatch extended to span>4MiB (e01), threshold 4MiB shipped

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramPrevCap/wt/r`, branch
  `lanes/ramPrevCap` off `5a8dc4169`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramPrevCap/tmp-api-tmp/`
  (harness in `work/`: shape/bed generators, ABBA driver, census driver,
  base/t8/t4/t4m variant builds). Machine: Apple M5 Max, 18 cpu, load
  5-9 during measurement (sibling lanes active); ABBA interleaved,
  medians authoritative. ST = `LZMESH_MT_DISABLE=1`.

## Site (task 1)

Single whole-stream dispatch site in `port/src/lzmesh_enc.c`
(`lzmesh_u37_build`): `prev_masked = (level==1 && prev_span >
LZMESH_PREV_THRESH_POS)`, function-pointer dispatch to stock vs masked
(`_w`) parse bodies, allocated once per build. Tip constants:
`PREV_THRESH_POS = 1<<24` (16MiB), `PREV_CAP_ENTRIES = 1<<23` (ring
cap 8,388,608 entries = 32MiB, mask `CAP-1`). `lzmesh_u37_build_xq`
forwards to `lzmesh_u37_build` (same site). The MT r10 chunk parse
(`lzmesh_r10_parse_chunk`) is a *separate* site with stock parse
always; its prev span is chunk+prime with chunk <= 4MiB and
chunk+prime <= 8MiB, i.e. prev <= 32MiB by construction — bounded,
not an uncapped fallthrough, left untouched per brief (same-site
rule). e05/e09 allocate no prev (big/small tables).

Prev logical bytes vs span at tip: `4*span` up to 16MiB (64MiB at
16MiB = the ramHWM 67.1MB figure), then flat 32MiB ring above 16MiB.

## Shipped change (+14/-3, `port/src/lzmesh_enc.c` only)

1. `LZMESH_PREV_THRESH_POS (1u<<24) -> (1u<<22)` (16MiB -> 4MiB).
2. Masked allocation `CAP_ENTRIES -> min(CAP_ENTRIES, prev_span)` at
   the same site (`prev_masked && prev_span > CAP ? CAP : prev_span`).

Why (2) is required for a 4MiB threshold: with the tip alloc
expression, spans in (4MiB, 8MiB] would allocate the full 32MiB ring
— up to +16MiB *more* than tip's `4*span` there. With min-alloc:
when span <= CAP every masked index satisfies `ins&mask == ins < span`
(all masked link/walk indices derive from positions < size =
prev_span), so span entries suffice and the age test `pos-qq > CAP`
can never fire (pos-qq < span <= CAP) — masked bodies are
token-identical to stock in that band at stock alloc size. Above
CAP the ring is exactly the tip masked path. Net prev curve:
`min(4*span, 32MiB)` for span > 4MiB, never above tip anywhere.
Mask semantics (tip, unchanged): a walk processes its first
candidate regardless of distance; the chain is truncated only
*after* a candidate more than CAP (8MiB) behind the query pos.
So token diffs vs tip can occur only where a >8MiB-back 2nd-or-deeper
link would have won. Cap value itself untouched (ramCHAIN scope).

## Sweep (task 2): thresholds 4 / 8 / 16MiB

Variants built from tip source: base (16), t8, t4 (plain), t4m
(4MiB+min-alloc = shipped). ST e01, 40 shapes (words/dense4/mixed at
1/4/5/6/8/9/12/16MiB + pool/longrep/farrep + smalls):

- Sizes t8 == t4 == t4m everywhere; vs tip: **39/40 byte-identical**,
  sole diff `pool16m +572B` (2984951 -> 2985523; Apple 3509390).
- All <=8MiB shapes byte-identical under every variant (identity
  proof above, empirically confirmed).
- Plain t4 RSS == t4m RSS (untouched ring tail is not resident), but
  plain t4's *logical* alloc in (4MiB,8MiB] exceeds tip — rejected in
  favor of t4m; t8 is equivalent to t4m above 8MiB and stock below.
  Shipped 4MiB because: no size growth >Apple anywhere, no perf
  regression >3% anywhere (below), HWM monotone vs tip under both
  RSS and logical-alloc metrics — the brief's narrowing triggers
  never fired.

Adversarial beds (long pattern P, short-head decoy Pp sharing 64B,
positions tuned around the 8MiB window; ST e01):

| bed | layout | tip -> shipped | note |
|---|---|---|---|
| bedA_far2nd_12m | P@100k, Pp@4.2M, P@11.5M | +53B (2523314->2523367) | far 2nd link masked out; Apple 2552364 |
| bedE_far2nd_9m | P@50k, Pp@3M, P@8.8M | +50B ST (1892857->1892907) | Apple 1914502; MT-default route = tip bytes |
| bedF_deep_12m | P + 10x Pp decoys + P@11.5M | +59B (2516420->2516479) | Apple 2544795 |
| bedB_farhead_12m | P@100k, P@11.5M (P is head) | identical | head candidate found at any distance |
| bedC_near2nd_12m | 2nd link dist < CAP | identical | window boundary respected |
| bedD_far2nd_16m | 16MiB, 16B-head decoy | identical | decoy loses on score before window |

## Perf (ABBA, ST, 9 rounds, best-of-5 reps/round, tip -> shipped)

| cell | median ratio | |
|---|---|---|
| words16m | 0.983 (-1.7%) | placebo t8->t4m (same masked path): +1.9% ⇒ noise band ±2% |
| words12m | 0.985 (-1.5%) | |
| words9m | 0.989 (-1.1%) | |
| dense4_16m | 0.987 (-1.3%) | |
| pool16m | 0.992 (-0.8%) | |
| mixed16m | 0.996 (-0.4%) | |
| words5m | 0.999 (-0.1%) | masked-identity band, no cost |

No cell regresses >3% (none regress at all beyond noise); smaller
32MiB ring likely offsets the mask/age ops. RAM7's earlier
+2.2..4.5% was for always-masked indexing variants at <=cap spans,
not this two-body dispatch (already shipped at tip for >16MiB).

## HWM (task 3)

Process RSS (scratch harness incl. src+dst buffers, ST e01,
getrusage ru_maxrss), tip -> shipped:

| shape | tip MiB | shipped MiB | d |
|---|---|---|---|
| words16m | 134.2 | 102.1 | -23.9% (-32.0MiB) |
| dense4_16m | 144.7 | 112.8 | -22.1% |
| pool16m | 124.9 | 92.9 | -25.6% |
| words12m | 102.8 | 86.8 | -15.6% |
| words9m | 79.3 | 75.3 | -5.0% |
| words5m | 47.9 | 47.9 | 0 (identity band, alloc unchanged) |

Encoder-peak estimate vs ramHWM baseline (ST e01 peak 6.82 B/B at
16MiB = 109.1MiB): prev saving at 16MiB is exactly 32MiB
(64MiB -> 32MiB ring) ⇒ **-29.3%** peak. Logical prev alloc curve
(shipped): 4MiB->16MiB span: `4*span`; >8MiB span: flat 32MiB;
never exceeds tip at any span. The `lzm_build_bound` scratch-size
fit is unchanged and remains a valid upper bound (actual <= tip
everywhere now).

## Gates (shipped WT build)

- **Census** (46 shapes+beds + 25 unit vectors, x e00/e01/e05/e09 =
  284 cells, CLI-default route): **viols=0, dual-decode failures=0,
  full-decode failures=0** (port->Apple and Apple->port both exact).
  Size diffs vs tip: **3 cells**, all e01, all growth far under
  Apple: bedA +53B (2523367 vs Apple 2552364), bedF +59B (2516479 vs
  2544795), pool16m +572B (2985523 vs 3509390). (ST-route bedE +50B
  above is the only additional diff; its MT-default census bytes
  equal tip via the r10 chunk route.)
- **Determinism**: workers 0/1/2/8 x ST/MT identical hashes on
  words5/9/12/16m, pool16m, mixed12m, bedA.
- **ASan+UBSan**: clean (rc=0, hashes match -O2 build) on 5/6/9/16MiB
  shapes + beds + MT — validates min-alloc bounds in the identity
  band.
- `make test`: **ROOT-TEST-GREEN**.

## Files changed

- `port/src/lzmesh_enc.c` only (+14/-3): threshold define, alloc
  expression, explanatory comments. No decoder/API/cap changes.
