# HINT-P10-MF-L9 (p10-memo, literature + own-source — matchfinder round 2)

BUILDS ON: HINT-P9-MF-L9 (gap table, 4 bets, B1-B4 beds all still open —
no P10 code lane has reported census numbers yet). This memo adds one NEW
own-source find (F1, zero takes-risk), concrete literature numbers for the
P9 bets (F2/F3), and a byte-ident-preserving row design (F4). Wall: own
source @ed9443a8 + literature only. No Air compute.

## F1. LOAD FUSION (new; biggest zero-risk bed)

OWN SHAPE (enc.c @ed9443a8): h1 = load7B*C1 >> (64-hb) (:229), h2 =
load5B*C2 >> (64-hb) (:233), h3 = load3B*C3 >> 20 (:237). Loads are LE
(:225-227), so w5 and w3 are BIT PREFIXES of w7: w5 = w7 & 0xFFFFFFFFFF,
w3 = w7 & 0xFFFFFF. But slot_best (:10921) and u2_insert (:299) call
load_n 3x per pos (7B = ld32+ld16+byte, 5B = ld32+byte, 3B = ld16+byte:
~8 loads + OR/shift glue per pos), and head_eq re-loads the same bytes
again at verify.

FIND: under the ALREADY-PROVEN h1 guard (pos+7<=size, :10932) all three
tiers' bytes are in-bounds. ONE ld64 feeds all three hashes (mask down).
Same at insert (guards :307/:311/:314 nest the same way). Hash INPUTS
identical => takes-identical by construction; byte-risk 0. Partial fuse
(ld32 w5 + derive w3) applies in the pos+5<=size-but-not-7 strip.

PRECEDENT (same-pointer multi-width hash): zstd double-fast hashes both
widths from ONE position —
`ZSTD_hashPtr(ip+i,hBitsS,mls)` + `ZSTD_hashPtr(ip+i,hBitsL,8)`
(zstd_double_fast.c fill fns, BSD; fetched 2026-09-29). Port inverts it
(one wide load, masked derivations) but the mechanism is the same.

GATE (P8-T2-ASM-FIRST rule): otool slot_best/u2_insert FIRST. clang may
already CSE the overlapping memcpy-loads into one ldr. If fused: F1 DEAD,
cite asm. If 3 load chains survive: fuse + FULL battery (must be 0 NEW by
construction; any NEW = mask bug, not a bed).

## F2. CHAIN-CAP LADDER (concrete numbers for P9 bet 2)

zlib configuration_table (deflate.c, zlib license; via docs.rs
cloudflare-zlib-sys vendor copy): {good,lazy,nice,chain} =
L1 {4,4,8,4}, L2 {4,5,16,8}, L3 {4,6,32,32}, L4 {4,4,16,16},
L8 {32,128,258,1024}, L9 {32,258,258,4096}.
Port analogs: W9 walk (:10993, uncapped `steps<size`) + S2 MX walk
(:10819, D3-shadow-stopped but uncapped) + u37_extend (no nice-stop;
NEON path exists :10584, so extend is NOT the cost — walk + probe is).

BED: run the W9/S2 depth census (P9 B2), then try caps on the
4/32/256/1024/4096 ladder measuring TAKES-DIVERGENCE per cap, not just
speed. A cap with 0 divergence on full+hold+fresh = free. Expect S2
(D3-stopped) to cap cleaner than W9 (pure-overflow walk).

## F3. SKIP-AHEAD FORMULA (concrete numbers for P9 bet 3)

LZ4 skip trigger (lz4.c via lz4-oxide PORTING.md, BSD):
LZ4_skipTrigger = 6; searchMatchNb = accel<<6;
step = (searchMatchNb++ >> 6). Steps: sixty-four 1s, then 2,3,4...
quadratic-ish growth, bounded worst case. Port analog: i5_catchup/flood
per-pos scans + L1 gap windows (WSTORE removed some already).
BED: skip-coverage census (P9 B3) decides headroom; any skip shape must
re-prove takes (skips change stores). Candidate: skip only NEVER-queried
flood interior (YF already declines never-touched S: :10977 — the oracle
may not read what the port stores there).

## F4. ROW+OVERFLOW (byte-ident-preserving row design, refines P9 bet 1)

P9 bet 1 (zstd row-MF #2494, +24..+111%) has a takes problem: capped rows
drop older writers, but W9/S2 walks are ORDER-sensitive (newest-first,
first-verifier-wins, strict E4). REFINE: bounded newest-K row + overflow
pointer preserves newest-first order EXACTLY (row holds newest K links +
head tags, overflow chains the rest in order) => takes-ident possible.
Cost model: if chain-depth census (P9 B2) shows p99 <= K, ~all probes
serve from ONE cache line + tag compare; overflow path keeps the tail
correct. K=4/8 ladder; K as #writers, not bytes. S2 first (D3-stop keeps
walks short already => small K wins), W9 second.

## ORDER

1. asm checks (F1 fusion? probe-path headroom) — 1 bed, kills or greens F1.
2. B1 tier-win census + B2 depth histograms (P9 beds, still the gate).
3. F1 fuse (if live) -> F2 cap ladder -> F3 skip study -> F4 row prototype.
Expectation unchanged from P9: 10-50% steps, each battery-gated; no 35x
in literature. F1 is the only free lunch on the menu, and only if the
compiler hasn't eaten it.
