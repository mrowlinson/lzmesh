# invariance — intra-scratch overflow poison (R3-1), cap/chunk output invariance (R3-3), uninit-memory prefill (R3-4)

Base tip `085e180cb` (lanes/invariance). One shared harness in scratch
(`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/invariance/tmp-api-tmp/work/inv_harness.c`,
binaries `bin/inv-rel` + `bin/inv-poison`, evidence `ev/*.tsv|log`):
modes `plen|cap|poison|stream|oddw|prime-time|prefill|decprefill|one|nest`.
dst guard: mmap with PROT_NONE pages before/after `dst+cap` in poison mode.
Apple oracle via dlopen `libcompression` (subset rows only).

Census-subset (own regenerable, mirrors `scaling/gen_subset.py` + extras;
the 564-cell evidence bed is not in this WT): 37 files × 4 levels = **148
cells** (bench corpus, text/mixed/rand/alpha/periodic/runs/zeros, hex,
fib, pool64k/pool4k, tile4096/2048 flip variants, runs8m, nearraw, distrand).
Hill-climb bests: not regenerable cheaply — routes2 lane scratch is absent
in this environment (checked) — noted, not run.

Commits: `0bd9d9248` poison instrumentation (gated), `1ab9f39d0` R3-3 cap
bound-retry fix, `c949cf545` poison free-path fix, `5f9d33b5d` R3-3 odd-W
stream fix. No merge/push.

## 1. R3-1 poison run — CLEAN (0 faults in codec; 1 instrumentation bug fixed)

Instrumentation (WT sources, `#ifdef LZMESH_DEBUG_POISON`, default off,
helpers compile to no-ops when off; ASan required when on): workspace heap
free payloads + 64B gutter after every carve + header-reserve/pad gaps
poisoned, carves unpoison exactly the requested range, realloc copy ranges
exposed transiently under the heap mutex, deactivate hands the block back
accessible; prev-profile overlay gets poisoned 64B gutters between its
keys/poss sub-regions in the toks carve; stream ctx unused-history prefix +
segment slack poisoned (stage left accessible by design). Carve sites found
via scratch-size terms (`LZMESH_U1_SCRATCH_*`, `lzmesh_u1_scratch_for`,
`LZ_U1_DEC_SCRATCH`, overlay/land/`s4_alloc32` sites): all encoder/decoder
scratch flows through the workspace allocator except the overlay above and
the stream-ctx regions, both instrumented. Decision: **keep gated**
(zero-cost when off; gates below).

Run: scratch-entry (`encode_ex` at query+2MiB poison slack) vs malloc-entry
at caps {plen-1, plen, plen+1, bound}, guard dst, roundtrip on every success.

| set | cells | cap-rows | scratch==malloc | roundtrip | faults |
|---|---|---|---|---|---|
| census-subset | 148 | 592 | 592/592 | all ok | 0 |
| families (below) | 11 | 44 | 44/44 | all ok | 0 |
| **total** | **159** | **636** | **636/636** | **all ok** | **0** |

Families: h3_multi reproducer (byte-identical regen from
`test_encfuzz2_huf_end.c`, e01 workers=1), cls8 true (lag 3MiB+37 donor),
cls8 fake (sampled-aligned, detector-replica construction → routes cls10
span-failed candidate, R11CLS-verified), cls8 mut4096, gcd synthetics
s1 tile4096f5 (cls2 mean903 gcd4096 want1), s3 tile2048f5 (mean905 gcd2048
want1), s2 tile4097f5 control (gcd4097 want0), hex300k e09.

First poison run aborted in `lzm_ws_insert_free` freeing a sub-8B carve
(`calloc(1,1)`): fl_next write landed in the poisoned tail past the old
request — instrumentation bug, not codec. Fixed `c949cf545` (expose
payload[0..8) on free); rerun clean above. No codec fault in 636 rows.

Targeted nested case (both keep-bests fire, cap between legs):
**gcd-s1 e01** — tile4096@5% flips, 8MiB. Dispatch gcd clause fires
(R11CLS cls2 mean903 gcd4096 want1 → stitch-vs-whole keep-best) and the
whole leg's outer pool keep-best fires and wins (white-box probe:
memo-stock 1385723 → whole 1090707, pool_strong=weak=1). Leg sizes:
whole 1090707, stitch-forced 1385230, final=min=1090707. Poison caps
{min-1, min, between=1237968, max, bound}: scratch==malloc and roundtrip
ok on all 5 (between-legs success returns the whole-leg canonical bytes).
Secondary: gcd-s3 e05 legs whole 1084988 vs stitch 1085027 (39B apart),
same clean result; its outer pool leg evaluates but does not win.

Poison-build streaming (ctx poison armed): full stream matrix 111 rows,
diverge=0, all roundtrips ok, 0 faults. Poison-build decoder prefill:
648 cases, 0 fails (see §4).

## 2. R3-3 cap invariance — FIXED (bound-retry), residual below plen documented

Census files at caps {bound, plen, plen+1} (296 cap-rows = 148 cells × 2),
canary-checked dst. Pre-fix (tip):

| class | rows | meaning |
|---|---|---|
| OKB (== bound bytes) | 238 | canonical |
| OK0 (0, Apple also 0 on subset) | 44 | allowed |
| DIVBYTES | 12 | tight-cap success with different (smaller) bytes |
| DIV0 | 2 | 0 where Apple succeeds |

DIVBYTES cells: alpha2-1m e01/e05/e09 and alpha4-256k e01/e05/e09 at both
caps — ret equals the e00-form size (131935 / 65831) and bytes are
byte-identical to the e00 bound encode (sha-verified): the level parse
declines for working room at tight cap and the u37 fallback emits the
u36m/e00 form. DIV0 cell: fib-8m e09 at plen and plen+1 — all forms
decline; Apple returns 17586 (== our bound plen) there.

Apple subset (first 6 sorted files × 4 levels × 2 caps = 48 rows):
Apple ret 0 on 18, >0 on 30. Pre-fix ours canonical on 28/30 Apple-success
rows (2 fib DIV0). Post-fix 30/30, and ours succeeds canonical on the
18 Apple-0 rows too (our plen < Apple size there).

Fix `1ab9f39d0`: dispatch wrapper re-encodes once at the bound
(src+src/8+4096) into a tmp buffer for tight caps and returns the
canonical bytes whenever they fit the capacity; otherwise the inner
result stands. Post-fix: **296/296 OKB**, canary 0. Bound-capacity bytes
unchanged by construction (tmp encode is the bound encode; plen gate
diff 0, §5). Strict entry: a tmp carve refusal under a strict workspace
counts as a strict refusal → 0, matching strict semantics (grow scap).

Residual (documented, by design): below plen (e.g. alpha at plen-1) a
tight call can still succeed with the smaller fallback form instead of
0. It is a valid encoding (roundtrip ok, scratch==malloc at same cap in
§1) and returning it is strictly more useful than 0; byte-identity vs
bound is guaranteed only for cap >= canonical plen (and at ample cap).
The chunked-decline whole form at cap >= n+6 is the same documented
class and is preserved.

## 3. R3-3 chunk invariance + priming cost — CLEAN on feeds; odd-W bug FIXED

Streaming (W=1MiB; small inputs ≤256KiB × e01/e05/e09: feeds
{full, 1B, 7B, 4KiB, random} with the 4KiB feed also dst-sliced at 64KiB;
text-1m W-sweep {256KiB, 1MiB, 8MiB, 32MiB} e05 + e09@8MiB; pool4k-2m;
e00 full-vs-1B spot): **24 groups, 0 divergent, every output roundtrips**
(111 rows rel; identical rows under poison build).

Odd-window probe (multi-segment text-1m): pre-fix rt=0 at W=300001 and
W=1048577 (both levels). Root cause: history roll anchored valid bytes
at `hist+window` while `seg == hist+align16(window)`, so the prime
virtual buffer was shifted by align16(W)-W bytes and primed matches
decoded wrong. Fix `5f9d33b5d`: roll anchors at the aligned span.
Post-fix rt=1 on all odd-W cells (both builds); aligned-W stream bytes
byte-identical pre/post (rel stream diff empty).

Priming cost (64MiB, update+finish timed, ABBA 3 rounds, medians):

| input | level | W | med 4KiB | med 1MiB | ratio |
|---|---|---|---|---|---|
| zeros+text 64MiB | e05 | 8MiB | 0.2310s | 0.2318s | 0.996 |
| zeros+text 64MiB | e05 | 1MiB | 0.2532s | 0.2535s | 0.999 |
| zeros 64MiB | e01 | 8MiB | 0.0946s | 0.0953s | 0.992 |

All ratios ≪ 1.2× — no per-call priming quadratic (priming is
per-segment, feed-size independent). No fix needed.

## 4. R3-4 prefill — CLEAN (no uninit dependence found)

Encoder scratch prefilled {0x00, 0xFF, seeded-random}: census-subset
37 files × {e01, e05} + 5 family cells via `encode_ex` at exact query
size, compat+strict APIs on a subset (first 4 files + families),
streaming ctx storage prefilled before init:

| surface | groups | bad |
|---|---|---|
| encode_ex | 79 | 0 |
| compat + strict | 26 | 0 |
| streaming ctx | 2 | 0 |

(rets and hashes identical across prefills in every group; independent
recheck of the TSV: 107 groups, 0 bad.)

Decoder: 6 sources × 3 levels × 9 mutants (valid, truncations
{1, len/3, len-1}, bitflips {10, mid, last}, garbage 4KiB/64B) × caps
{full, half} × paths {NULL scratch, caller scratch prefilled 00/FF}:
dst prefilled 0x00 vs 0xFF — **648 cases, return values equal and
first-ret-bytes equal in all, 0 fails** (rel and poison builds).

## 5. Gates

| gate | result |
|---|---|
| census-subset plen vs tip (148 cells, poison off) | identical (diff 0 lines) |
| poison on vs off plen (148 cells) | identical (diff 0 lines) |
| make test (poison off) | ROOT-TEST-GREEN rc=0 |
| ASan spot | test_api_contract under ASan+poison: 235 PASS rc=0; full poison/stream/decprefill/oddw runs under ASan+UBSan clean |
| affected units post-capfix | api_contract 235, ramapi 553, cli_cap 16, encfuzz2 5, edges 6 — all rc=0 |

No merge/push. Scratch artifacts (harness, corpus, TSVs):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/invariance/tmp-api-tmp/work/`.
