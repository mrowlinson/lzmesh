# HINT-P10-TABINIT (p10-memo, literature + own-source — init round 2)

BUILDS ON: HINT-P9-TABINIT (T2 landed memset-class; remaining = traffic;
calloc/nt DEAD — all stand, not re-argued). This memo adds: FULL init
inventory with a line-ref'd ceiling table (Q0), one concrete double-touch
(Q1), analytic occupancy bounds (Q2), and the in-tree valid-bit precedent
(Q3). Refs enc.c @ed9443a8. No Air compute.

## Q0. INIT INVENTORY + CEILING TABLE (analytic, no bed needed)

Per-u37_parse-call clears (:12482-12551). hb = min(cap, log2(n+1)+5),
cap 18 L1/L5, 21 L9 (:110-118):

| level | arrays cleared | n=256K bytes | n=1M bytes |
|---|---|---|---|
| L1 | stored n (calloc) + head 2^hb*4 (hb18=1MB) + f3arr 16K | ~1.3MB | ~2.1MB* |
| L5 | big 2^hb*4 (hb18=1MB) + small 16K + f3arr 16K | ~1.0MB | ~1.0MB |
| L9 | big (hb21=8MB) + small 16K + f3arr 16K + i5v/i5m/i5ts 3n (calloc) + qlink 4n x2 (calloc+memset!) + ysp 2n (calloc) | ~11.3MB | ~21MB |

* L1/1M: hb stays 18 (capped); stored grows to 1MB.
E00 has NO finder tables (level 0 => hb 0); its 57x gap is huffman-solve
(h6 malloc :9591), not this lane.

CEILING (M1 published ~68GB/s unified BW; memset ~stream speed):
L9/256K 11.3MB ~= 170us vs ~50ms encode (5MB/s port) ~= 0.3%.
L1/100K-alpha 1.3MB ~= 20us vs ~14ms (6.9MB/s) ~= 0.15%.
CONCLUSION: post-T2 init traffic is SUB-1% on matchfinder levels. The
TABINIT lane's remaining headroom is ~0.1-0.3% UNLESS (a) the B2
re-measure contradicts this arithmetic (then the cost is NOT traffic —
re-open), or (b) E00/h6 is in scope (different path, needs own bed).
PIVOT CRITERION: if B2 re-pins init remainder <1% on all MF levels,
CLOSE the lane and cite this memo. (Cache-pollution second-order: 8MB
memset evicts working set from the shared SLC; touched-list would reduce
pollution too — but sub-1% is sub-1%.)

## Q1. QLINK DOUBLE-TOUCH (concrete, zero behavior change)

:12520 qlink = calloc(n, 4) then :12535 memset(qlink, 0xFF, 4n). The
calloc zeroing is PURE WASTE (every byte overwritten with FF): 8n
traffic for a 4n array. FIX: malloc + memset = halves qlink traffic
(1MB saved at n=256K L9). Fully overwritten => malloc-uninit reads
impossible => byte-risk 0. (Siblings stored/i5v/i5m/i5ts/ysp are
calloc-zero-READ — calloc correct there, no play. Sparse bitmaps are
already near-optimal under calloc: page-granular first-touch.)
BED: FULL battery must be 0 NEW by construction; time on Air.

## Q2. OCCUPANCY UPPER BOUNDS (uniform-hash 1-e^(-writes/slots))

Same-slot h1/h2 overwrite (h1-last-wins, :294-298) only LOWERS occupancy,
so these bound the touched-list/epoch/sparse-set headroom from above:

| table | case | writes/slots | occ bound |
|---|---|---|---|
| big[] | L9/256K | 2n/2^21 = 0.25 | ~22% |
| big[] | L9/1M | 2.0M/2M = 1.0 | ~63% |
| big[] | L5/256K | 2n/2^18 = 2.0 | ~86% |
| big[] | L5/64K | 0.5 | ~39% |
| head[] | L1/100K | n/2^18 = 0.38 | ~32% |
| small[4096] | any n>~20K | >>1 | ~100% (touched-list DEAD) |
| qlink[4n] | L9 | ~n/n | ~100% (touched-list DEAD; Q1 only) |

READ: touched-list is LIVE only for big[] at L9-small/mid + L1-head;
DEAD for small/qlink (always full). P9 B1 census still pins exact
(gated by this table: don't bed small/qlink occupancy — bounded at
~100% analytically).

## Q3. VALID-BIT PRECEDENT (in-tree + production)

IN-TREE: prev[n] (L1, 4n bytes) needs NO clear — the S4 stored-bitmap
(:12510) guards validity. The codebase ALREADY SHIPS the valid-bit
pattern; big[]/small[]/head[] are the remaining candidates for the same
treatment (epoch array = multi-bit stored-map; touched-list = explicit
touched set). Any proposal here must beat S4's bar: +1 bit/byte bitmap
vs +1 load/probe (epoch) vs O(writes) list.
PRODUCTION (epoch/generation validity): slotmap generational indices
(orlp/slotmap README, Zlib license; fetched 2026-09-29) — keys carry
versions, reuse bumps version, stale keys fail O(1) with no clearing.
Same shape as P9's epoch bet; cite for the design review, not the code
(Rust, not vendored).
CLASSIC (sparse-set O(1) clear): Briggs & Torczon 1993 (carried from
P9; fits NOTHING here post-Q2 except maybe L1-head at small n — census).

## ORDER

1. Q1 malloc+memset (free, battery-gated) — do first, alone.
2. B2 re-measure (init remainder per level) vs Q0 ceilings.
3. If remainder >= 1% anywhere: P9 B1 census on big[]/head ONLY (small/
   qlink excluded by Q2) -> touched-list prototype where occ <50%.
4. Else: CLOSE lane, cite Q0. Epoch only if B4 shows probe headroom AND
   occupancy high (contradictory pair — expect never).
