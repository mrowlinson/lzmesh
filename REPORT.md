# PERFHUF — Huffman table-build/emit speed (byte-identical)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfHUF/wt/r`, branch
  `lanes/perfHUF` off `7afc21cf3`. Scratch only under
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfHUF/tmp-api-tmp/work`
  (tip + new drivers/benches built there from tip/new sources).
- Gates: census2 (564 cells) **viols=0, dualfail=0, fullfail=0**;
  **byte-identical vs tip** (batch_driver encdump both sides: 564 TSV
  rows identical, 560 unique `.portenc` files 0 diffs; 4 rows are
  duplicate-tag rows on identical inputs); `make test` **ROOT-TEST-GREEN**.
- Semantics preserved exactly: candidate order and
  strictly-smaller-replaces unchanged everywhere; every fast path
  falls back to the stock finish/canon on any envelope doubt;
  candidate generation changes only where provably identical
  (proofs inline). No cap changes, no candidate-type drops.

## 1) Profile: share of encode in table build/score/emit (tip)

Thread-CPU timers (ST, instrumented scratch build) + counters:

| shape/level | table-region CPU/enc | breakdown |
|---|---|---|
| sparse-e00 (8MiB) | tryq 2.16 ms (~23% enc) | finishes 331/enc (2.4/block) 1.23 ms incl canon 0.56; rank_assign 0.44; pr3 0.13; qfloor(s3) 0.16 |
| mixed-e05 (4MiB) | core ~7.1 ms (~10% enc) | freq8 1.56, solve 2.42, flip 0.88, mkcand 1.20, fo_part+index 0.92, lanevec 0.22, qfloor 0.21 |
| words-e05 / mixed-e01 / dense4-e01 | core 5-8% enc | same shape, canon 0.35-0.64 ms/enc inside solve/flip/mkcand |
| inc-e05 | attempts wasted | 1106 stream attempts/enc, 0 HUF (all rollback): freq8+solve+finish spent then discarded |

Census-wide counters (564 cells, tip): u35 blocks 14371, finishes
17676; core attempts 42307, HUF streams 14737; canon calls 168069;
rank_assign 110585; index_pack 81294. Freq8 microbench (n=512..65535,
dense): freq8 = scalar = 4-lane (0.28 ns/B) — lazy cnt8 (scalar first)
measured 2x worse when HUF passes, no win when RAW; **not shipped**.

## 2) Speedups shipped (all in `port/src/lzmesh_enc.c`)

- **u35 score-only keep-best** (`lzmesh_u35_tryq_score`): candidates
  scored without canon codes/meta-codes; mfreq from the candidate's
  known length counts; meta lane bits walk the shared gather order;
  lane data bits over the support only (cnt8 arm); `fo` by formula
  (layout bo is n-only; payload/idxsz via index_pack arithmetic;
  lane gates vacuous here — any doubt returns -1 and the full
  `lzmesh_u35_tryq_finish` decides). Full finish runs **once for
  the winner** (+ per-candidate fallback outside the envelope).
  Finish itself now tries `canon_fast` (counted lens) before stock
  canon, stock deciding on any decline.
- **Rank orders once** (`lzmesh_u35_rank_orders` + `lzmesh_u35_deal`):
  one sort per tryq / per HUF stream serves asc-flip and qfloor
  deals (was one rank_assign sort per candidate). Provable skips:
  asc flip when no equal-freq ties (asc deal == desc deal);
  qfloor pair when its multiset equals cand0's (deals duplicate
  cand0/asc exactly). Kraft guards route any doubt to the verbatim
  original generation+finish loop.
- **Core score-only candidates**: `g1_finish` skips canon/meta-canon
  when Kraft-exact-provable (stock canon otherwise); flip deals via
  order and copies the bitmap (same support); mkcand takes counts +
  order; chosen candidate's codes materialized once (`canon_fast`
  first, stock fallback, fail-closed). Rollback gate bits unchanged.
- **Exhaustive/descent scoring**: `lzmesh_r6_fo_part_fast` computes
  payload+idxsz arithmetically (same success checks as
  `index_pack`; final vector still goes through the real pack and
  the `fo != best_fo` fail-closed check). Lower-bound prune in both
  searches: `part >= ceil(sum(bitc)/8)+4`, so
  `bo + ceil(sum/8)+4 >= best_fo` cannot strictly improve — skipped
  provably. Combo order unchanged (tie behaviour preserved).
- **Lanevec support-only** (dead syms contribute 0 via cnt8).
- **Measured and reverted**: fast qfloor/solve multiset core
  (tryq_fast-style one-sort two-queue). Timers: 2.2 us/call vs stock
  s3 1.6 us/call (radix fixed cost dominates small streams);
  mixed-e01 ST wall +5% with it, gone without it. Package-merge
  proper already lives in pr3_exact10 for unsym<=64.

Thread-CPU timer deltas (ST, tip -> new, per enc):
mixed-e05 core regions 7.09 -> 4.90 ms (solve 2.42->1.85,
flip 0.88->0.15, mkcand 1.20->0.36, canon 1.77->0.62,
rank 0.82->0.41 incl orders 0.30, fo_part+index 0.92->0.18);
words-e05 solve/flip/mkcand/canon roughly halved;
sparse-e00 finishes 1.23->0.56 + score 0.61, rank 0.44->0.15.

## 3) Exhaustive <=64 revisit

Census-wide: all 5071 core selections take exhaustive (descent
never fires), 40959 combos (8.1/call avg). Cost per combo is now
LB-prune + formula score (~0.1 us). Cap left at 64: raising it
changes selection vs tip wherever descent would have stopped
early (byte-identity risk), and at <=64 combos the cost is
already in the noise. MT neighbors untouched.

## 4) Keep-best win-rates (census2, 564 cells, tip counters)

u35 (14371 blocks): asc offered 3005, wins-at-turn 843 (28%);
qfloor-desc 251 -> 20 (8%); qfloor-asc 162 -> 13 (8%).
Core (14737 HUF streams): cand0 chosen 12708 (86%), idx1 1648
(11%), idx2 325, idx3 59. **Every candidate type wins somewhere —
none dropped.** Only the provable-identical skips above ship
(no-tie asc, equal-multiset qfloor), which by construction cannot
change any output.

## Perf measured (wall ABBA, machine load ~13/18 — noisy ±7%)

Final 11-round interleaved MT ABBA (tip -> new medians):
sparse-e00 11.14 -> 10.82 ms (-2.9%; earlier sessions -7..-10% ST),
sparse-e01 +5.2% (noise band), inc-e00 -4.3%, inc-e05 +0.6%,
dense4-e01 +7.0% / dense4-e05 -1.3% (sign flips across sessions),
words-e01 +0.2%, words-e05 +2.8%, mixed-e01 -0.6%, mixed-e05 +1.2%.
Thread-CPU timers (load-immune) show the Huffman regions
consistently faster (section 2); wall deltas under current load
are within noise — parent quiet ABBA re-verify at merge is the
arbiter. No cell's output bytes changed (gate above).

## Files changed

- `port/src/lzmesh_enc.c` only (encoder emit/selection; no
  decoder/API changes).

PERFHUFONE huf_gain=mixed/e05:-3% sparse_e00=11.14/10.82ms byteident=yes
