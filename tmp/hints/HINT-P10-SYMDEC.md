# HINT-P10-SYMDEC (p10-memo, literature + own-source — sym-loop round 2)

BUILDS ON: HINT-P9-SYMDEC (PIVOT stands: tables already direct 2^10, cost
is bit-reader + guards; B1-B4 beds still open). This memo turns the P9
bets into CONCRETE designs with margins, shapes, and precedents. Line
refs dec.c @ed9443a8. No Air compute.

## S1. U32-WORD PEEK (concrete design for P9 bet 1)

TODAY (:1287): per symbol 3 byte loads + or/shift/mask + bound ladder
(byte_off+2<cap_bytes fast path; 100% of valid syms take it per the
P6-symphoist probe note :1147).

DESIGN: split the fast region TWO ways —
- byte_off+4<=cap_bytes: ONE ld32 (unaligned) + `peek=(w>>sh)&mask`.
  Overread 0 BY CONSTRUCTION (load window inside proven bytes).
- else (last 3 bytes of lane): keep the byte path verbatim (tail).
p==NULL and pos>=cap_bits legs unchanged (FAIL order preserved).

COST OF UNALIGNED: Apple Silicon CPU Optimization Guide (3.0): unaligned
penalties appear only on cache-line/page-boundary splits during long
sequential runs; within-line unaligned LDR is free. Lane bitstreams are
sequential byte_off++ walks => ~1/32 u32 loads split a 128B line. Bed:
asm-first (P8 rule) + B3 miss attribution; expect the 3-load->1-load
swap to show even before guard-hoist.

MICRO (asm-gated, do NOT lead with): tab e=u16 len|sym + `len=e>>8`
+ `sym=e&0xFF` could become len[]/sym[] u8 pair (2 loads, no shift).
Wash-or-win on M1; bed only if S2/S3 land and reader still tops profile.

## S2. GUARD-HOIST MARGINS (precedent + port arithmetic for P9 bet 2)

PRECEDENT: inflate_fast (madler/zlib inffast.c, zlib license; fetched
2026-09-29). Entry assumptions: avail_in >= 6, avail_out >= 258,
bits < 8. Inner bound: `last = in + (avail_in - 5)`; loop runs `in <
last` with NO per-symbol input check. Margin proof in the header comment:
max 48 bits (6 bytes) per length/distance pair => 5-byte margin + the
6-available entry gate covers every iteration.

PORT ARITHMETIC: max 10 bits/symbol/lane (main), 5 (meta). One li cycle
(8 symbols, one per lane) consumes <= 80 bits = 10 bytes PER LANE worst
case, but lanes advance INDEPENDENTLY (bpos[8] array :1362). Two hoist
shapes:
(a) per-8-cycle guard: prove all 8 lanes have >=10 bytes left, run 8
straight-line decodes unchecked, re-guard. FAIL-inside-cycle: recover by
re-walking the 8 scalar (rare; FAIL rate ~0 on valid corpus).
(b) per-lane guard: per-lane bytes-left check once per 8 visits.
(a) is simpler; (b) tolerates skewed lanes. Either needs the EXACT
tail handoff: last-10-bytes-per-lane run the current guarded path.

GATE (carried from P9 B4, non-negotiable): FAIL-parity fuzz pre/post —
FAIL must fire on the SAME symbol index. Truncated-corpus vectors first.

## S3. X8 UNROLL EXACT SHAPE (for P9 bets 3/4)

OWN SHAPE: count loop (:1470) starts li=0, wraps li=(i%8) with a compare
+reset branch per symbol + out[i] store. UNROLLED (count&~7): 8
straight-line decode_sym_fast calls with FIXED lane indices 0..7, no li
update, no wrap branch, 8 stores. FAIL check after each IN ORDER (first
FAIL wins = same FAIL index as scalar). Tail: count%8 scalar.
META LOOP (:1424) is better: used=8*popcount => ALWAYS a multiple of 8
=> x8 unroll with ZERO tail. Do meta first (smaller, exact, proves the
pattern), then count.

PRECEDENT (independent-state interleave): ryg_rans interleaved rANS
(public domain; i-e-b/ryg_rans README): interleave lifts throughput
~1.8x (144 -> 266 MiB/s class) from ILP alone, same bytes out. Recoil paper (arxiv 2306.12141): "multiple coders mitigate data
dependency, ILP- and SIMD-friendly". Production: CRAM rANS 4x8 (Bonfield,
2014; 32-way in CRAM 3.1). Port's 8 lanes are ALREADY independent states
— closer to interleaved-rANS than to HUF-4X (which needed a 4-way format
change); no format change required.

REGISTER PRESSURE: 8 bpos scalars + 8 lane ptrs + caps live in the
unrolled body. ARM64 has 31 GPRs; fits, but bed the asm (spills kill it).

## S4. BUILD-SIDE CEILING (bounds P9's dec-init worry)

u6h_build (:1200): tab_n fill + len-major 10x256 scan + per-symbol
scatter, per substream (meta 32 + main 1024). P9 B3 (substream count per
decode) sizes this budget — still open. NOTE: build cost is PER
SUBSTREAM while S1-S3 win PER SYMBOL; on symbol-rich decodes S1-S3
dominate regardless. Do not optimize build before B3 reports.

## ORDER

1. B2 asm of decode_sym_fast @ship flags (fused? branch count?).
2. S1 u32 peek + tail (smallest diff, FAIL-parity bed).
3. S3 meta-x8 (zero-tail), then count-x8.
4. S2 guard-hoist on top (margins above).
5. S4 only if B3 shows build material.
FAIL-parity (B4) gates EVERY step. Expected (P9 sec8 carried): L0/L1/L5
dec +15-30% cumulative.
