# HINT-P9-SYMDEC (p9-memo, literature + own-source — sym-loop decode)

PROBLEM: sym loop is 86-95% of 4/6 decodes (HOTSPOTS-P7 H1). P8-HUFFMAN offered
3 table designs; OWN-SOURCE CHECK (dec.c @9661aafe) settles which apply:
- lz_u6h_decode_sym_fast (:1287): peek = 3 byte loads + shift/or/mask, ONE
  direct-table load tab[peek] (u16: len|sym), 4-5 branches (pos>=cap,
  byte_off+2 ladder, len check, pos+len>cap). Inlined at :1473 (63-72% of ALL
  samples) + loop/cursor :1470 (22-25%).
- Tables ALREADY direct 2^maxlen (meta 2^5, main 2^10 = 2KB u16, L1-resident).

PIVOT: P8-HUFFMAN option (2) two-level tables = ALREADY DONE (single-level
direct, better). Option (1) Moffat limit/base/offset = DO NOT BED: it wins
when maxlen is large (15+) and tables blow cache; at maxlen 10 the 2KB direct
table is strictly fewer ops. Remaining cost is the BIT READER + guards, not
the table. All bets below keep tab[] bit-identical (byte-risk ~0).

LITERATURE (reader mechanisms; same codes out):
1. WORD-AT-A-TIME bit buffer (zlib inflate hold/bits; zstd BIT_DStream, BSD):
   hold 32/64 bits, refill one u32/u64 per N symbols. Converts per-symbol
   3 loads + shift/or/mask + bound ladder -> 1 u32 load + shift in steady
   state. Port has 8 INDEPENDENT lane bitpos (round-robin i%8): 8 buffers in
   registers, refill each at its own rate.
2. GUARD-ONCE + unchecked inner loop (inflate_fast shape, zlib license):
   prove/arrange cap_bytes-2 headroom ONCE per substream-call, run the count
   loop with NO per-symbol bounds branches, tail loop for the last symbols.
   Kills 3 of the 4-5 branches/symbol. Overread discipline: bound max peek
   overread bytes (<=2 here: byte_off+2), verify tail separately. Needs
   exact-failure parity: FAIL must fire on the same symbol (bed: fuzz FAIL
   vectors pre/post, byte-identical FAIL position).
3. UNROLL x8 over lanes (own idea, ILP): 8 lanes = 8 independent bpos streams;
   x8 unroll = 8 independent tab loads in flight (hides L1 latency) + 1 lane-
   cursor update per 8 syms. x2 first (measure), then x8. Serial-within-lane
   bpos is FINE: independence is ACROSS lanes.
4. Multi-stream precedent (zstd HUF_decompress4X, BSD): 4 independent Huffman
   streams + 2 tables, interleaved decode for ILP. Port's 8 lanes are ALREADY
   independent streams — bet 3 harvests the same ILP without format change.

BEDS (lane runs):
B1. symbol/length distribution on bench corpus (P8-HUFFMAN asked; still open):
    which lengths dominate main table (skew short => unroll-friendly).
B2. asm check decode_sym_fast @ship flags: fused? branch count? (P8-T2 precedent:
    otool OUR binary first).
B3. per-symbol branch-miss + L1d-miss attribution (proves reader-vs-table split).
B4. FAIL-parity fuzz: pre/post FAIL position identical on truncated corpus.

VERDICT: T1 = bit-reader rework (word buffer + guard-hoist + x8 unroll), NOT
tables. Expect L0/L1/L5 dec +15-30% (HOTSPOTS-P7 sec8). Order: B2 asm ->
guard-hoist -> word buffer -> unroll. FAIL-parity bed (B4) gates every step.
