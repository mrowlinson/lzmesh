# Table-driven Huffman decode survey (P8-memo, for P9)

STYLE: caveman. base 26339400. sources = public open-source 3rd-party decoders
ONLY (zlib-ng, zstd) + our source. wall-clean: no Apple artifacts.
GOAL: map proven table-decode designs onto our u6h T1 (86-95% of alphabet dec).

## 0. verdict (what transfers, ranked)

1. GUARD HOIST (zlib-ng MIN_HAVE/MIN_LEFT): 1 pre-loop check replaces 3/sym.
   easiest P9 win. fits u6h directly (count-bounded substream).
2. WIDE PEEK (zlib-ng REFILL u64 / zstd lookBitsFast): 1 u32 load replaces 3 ldrb.
   P8 asm proves ours unfused. needs 4B-readability gate (same as #1's gate).
3. LANE-UNROLL x8 (zstd 4X interleave): our 8 round-robin lanes ARE 4 streams x2.
   unroll x8 = per-lane reg state, kills 5 mem/sym, 8 parallel chains for OoO.
4. 2-SYM TABLE (zstd X2): possible but gated on length histogram (beds first).
   20-bit direct = 4MB L1-hostile; 2-level or short-code-pair table needs data.
5. NOT: multi-level root+sub (we need none: maxlen 10 fits 1K direct already),
   NOT: entry repack alone (our ldrh is fine; zstd's u16 pack is same shape).

## 1. our T1 today (full: T1-REPROFILE-P8.md)

- shape: maxlen-10 DIRECT table, 1024 x u16 `(len<<8)|sym`, 2KB L1-hot.
  per sym: 3 byte loads + shift/or/mask + tab ldrh + guards (dec:1300-1331),
  8-lane round-robin (li++ wrap branchless), out[i] post-inc store.
- cost/sym (P8 asm audit, steady state): 8 loads (4 lane-state stack + 3 stream
  + 1 tab) + 2 stores + 6 branches + ~14 ALU. serial bpos->peek->tab->len->bpos.
  ~10.5c/sym measured (e09-s21, 305 MB/s / 3.2 GHz).
- already good: direct table (no tree walk), branchless li/out, L1-resident tab.
  gaps: unfused byte loads, 3 guard branches/sym, lane-state stack traffic,
  1 sym/chain/link (no ILP across syms — serial bitpos per lane).

## 2. zlib-ng (inflate): root+sub tables + hoisted guards + u64 refill

SRC: inftrees.h (entry + sizes), inflate.c (build + slow loop), inffast_tpl.h
(fast loop), inflate_p.h (bit macros). all develop branch, cited sec6.

table:
- entry `code` = {u8 bits, u8 op, u16 val}, 4B [inftrees.h].
  op: 0 = literal, low-4 = table-link index bits, 0x10 = len/dist base,
  0x40 = invalid, 0x60 = end-block.
- 2-LEVEL: root lenbits=10 (lits/lens) / distbits=9 (dists) [inflate.c:906-915];
  codes longer than root chase `lcode[val + extra-bits]` sub-tables
  [inflate.c:952-957]. sizes via `enough 286 10 15` = 1332 + `enough 30 9 15`
  = 592 entries [inftrees.h comment]. 15-bit maxlen FORCES 2-level (2^15 direct
  = 128KB, too big); our maxlen 10 needs no levels (we already won this).
- fixed tables for fixed blocks (inffixed_tbl.h): prebuilt, zero build cost.

bit buffer + loop [inffast_tpl.h:154-176, inflate_p.h]:
- `hold` (u64 accumulator) + `bits` (count), held in REGISTERS across the loop
  (LOAD/RESTORE macros only at entry/exit).
- REFILL(): ONE u64 load (`hold |= load_64_bits(in, bits)`), conservative +48b
  accounting. refill-once-per-iter, zero per-sym load chain on the bitstream.
- per sym: `here = lcode[hold & lmask]; DROPBITS(here.bits)` = mask + table
  load + shift. op dispatch: literal fast-path first (LIKELY), len->dist chain,
  invalid/end cold.
- GUARD HOIST (the key trick): entry requires avail_in >= MIN_HAVE (8B) and
  avail_out >= MIN_LEFT (258B) [inffast_tpl.h:24-25 + NOTES]; inner loop has
  ZERO bounds checks — the 48-bit/iter worst case is proven against the
  guarantees. bounds re-check only at loop exit / slow path.

map to u6h:
- our 1K direct table == their root table with maxlen<=rootbits (degenerate
  1-level case). nothing to copy in table SHAPE; we are already minimal.
- copy #1: REFILL-analog = u32 peek per sym (1 load vs 3) + per-lane hold/bits
  in registers across an unrolled iter (sec4 hook 3).
- copy #2: MIN_HAVE/MIN_LEFT-analog = ONE pre-loop check per lane
  (remaining-bits >= count_this_lane * 10 + slack) replacing 3 guard branches
  x count syms. our count is KNOWN per substream (tighter than theirs).
- skip: sub-tables (no need), fixed tables (our tables are per-block dynamic;
  build is <1% — nothing to amortize).

## 3. zstd HUF: direct X1 + dual-symbol X2 + 4-stream interleave

SRC: lib/decompress/huf_decompress.c (dev branch) + lib/common/huf.h. cited sec6.

X1 (single-symbol) [huf_decompress.c:332,525-531]:
- entry HUF_DEltX1 = {u8 nbBits, u8 byte}, 2B; table 2^tableLog direct.
- per sym: `val = BIT_lookBitsFast(Dstream, dtLog); c = dt[val].byte;
  BIT_skipBits(Dstream, dt[val].nbBits);` = peek + tab load + skip. NO guards
  in-loop (stream bounds proven by reload protocol + end checks).
- our u16 entry (len<<8|sym) is the same 2B shape with len/sym packed
  endian-opposite. equivalent cost (1 ldrh). no repack win alone.

X2 (dual-symbol) [huf_decompress.c:956,1269-1276]:
- entry HUF_DEltX2 = {u16 sequence, u8 nbBits, u8 length}, 4B; ONE lookup emits
  0-2 syms (`memcpy(op, &dt[val].sequence, 2)`, advance by length).
- table still 2^tableLog entries (same index width!): short-code pairs share
  entries that single long codes would waste. cost/sym halves when pairs hit.
- gate: needs enough short codes that pair-entries dominate; single-sym entries
  (length 1) still correct, just no win. OUR gate: u6h length histogram unknown
  — bed it before designing (count lens per substream over corpus; if mean len
  <=5, pairs cover well at 10-bit peek).

4X interleave [huf_decompress.c:~640-700, 1492-1495]:
- 4 INDEPENDENT BIT_DStreams decode 4 output quarters in ONE loop, 16 syms/iter
  unrolled (4/stream). independent bitpos chains = OoO ILP across streams.
- OUR ANALOG IS EXACT: 8 round-robin lanes = 8 independent bitpos chains already
  interleaved by format. unroll main loop x8 -> 1 sym/lane/iter, per-lane
  (p, cap, bpos, hold) in registers. strictly better than 4X (8 chains, and our
  interleave is free — no quarter bookkeeping, no endSignal sync: lanes share
  one `count` trip count with li = i&7 implicit by unroll slot).

fast loop (BMI2/ARM path) [huf_decompress.c:731,791-810]:
- u64 bits[4] per-stream accumulators; `index = bits>>53` (11-bit table);
  u16 entry: low 6b = nbBits, high 8b = sym (pack matches our (len<<8)|sym
  with 6-bit len field — same 1-ldrh+extract shape).
- 5 syms/stream/iter UNROLLED (20/iter), ctz-based bulk reload between iters.
- lesson: unroll (5x) + wide table (11b) + zero in-loop guards + bulk reload.
  our version: unroll x8 + 10b table + guard hoist + u32 peek (reload-per-sym
  stays, but 1 load not 3; per-lane hold across unroll kills even that for
  7 of 8 syms if bits budgeted — 8 syms x <=10b = <=80b > 64b, so hold 2x u64
  or refill mid-iter; detail for P9 design).

tableLog discipline [huf_decompress.c:144-148,355-414]:
- DTableDesc{tableLog} + rescaleStats: table sized to actual max length, capped
  (HUF_TABLELOG_MAX 12; fast path <=11). build cost budgeted, never oversized.
- ours: maxlen FIXED 10/5 by format (no rescale decision). build already <1%.

## 4. transfer table (technique -> u6h fit)

| # | technique | source | u6h fit | exp gain | risk |
|---|---|---|---|---|---|
| T-a | guard hoist (1 pre-loop check) | ng MIN_HAVE/MIN_LEFT | EXACT (count known) | 2-3 br/sym gone (~15-25% T1) | low (proof per lane) |
| T-b | wide peek (u32/u64 load) | ng REFILL / zstd lookBits | EXACT (4B gate = T-a gate) | 2 loads + 3 ALU off chain (~10-20% T1) | low (tail handling) |
| T-c | x8 lane-unroll, reg state | zstd 4X | EXACT (8 lanes = 8 chains) | 5 mem/sym gone + ILP (~20-35% T1) | med (code size, tail) |
| T-d | per-lane hold across unroll | zstd bits[4] / ng hold | GOOD (80b/iter > 64b: 2x u64 or mid-refill) | folds into T-c | med |
| T-e | 2-sym table entries | zstd X2 | GATED (need len histogram) | up to ~40% IF pairs hit | med-high (table mgmt) |
| T-f | entry repack | both (u16/u32 entries) | NONE (ldrh already minimal) | ~0 | — |
| T-g | root+sub tables | ng 2-level | NONE (maxlen 10 = 1-level) | ~0 | — |
| T-h | fixed/prebuilt tables | ng inffixed | NONE (build <1%) | ~0 | — |

- T-a+T-b+T-c stack multiplicatively (different bottlenecks: branches / loads /
  ILP). combined P9 target: T1 86-95% -> ~60-75% of dec (1.3-1.6x alphabet dec).
- T-e needs beds first: per-substream length histogram over p1 corpus
  (mean/min/max len, pair-coverage at 10b peek). file as P9 job-jar item.

## 5. P9 recommendations (ordered)

1. P9-T1a guards: implement T-a (+T-b in same edit: shared 4B gate). single lane,
   unit + FULL battery gates. predict: -2 loads -2 br/sym.
2. P9-T1b unroll: T-c (+T-d) on top of T1a. predict: -5 mem/sym + OoO ILP.
   perf gate: alphabet dec +25-50% combined with T1a (re-profile-gated, % not MB/s).
3. P9-T1c beds: length-histogram beds for T-e go/no-go (no code until data).
4. P9-don't: entry repack, sub-tables, fixed tables, meta/build work (sec4 T-f..h
   + T1-REPROFILE sec5). all ~0, all distraction.

## 6. citations (exact)

zlib-ng develop (github.com/zlib-ng/zlib-ng):
- C1 entry: inftrees.h `typedef struct { u8 bits, op; u16 val; } code` + op table.
  https://raw.githubusercontent.com/zlib-ng/zlib-ng/develop/inftrees.h
- C2 root sizes: inflate.c `state->lenbits = MAX_LEN_ROOT_BITS` (10),
  `state->distbits = 9` + zng_inflate_table(LENS/DISTS...) calls.
  https://raw.githubusercontent.com/zlib-ng/zlib-ng/develop/inflate.c
- C3 sub-table walk: inflate.c `here = state->lencode[last.val + ...]` (+dist).
- C4 fast loop: inffast_tpl.h `here = lcode[hold & lmask]; DROPBITS(here.bits)`,
  MIN_HAVE/MIN_LEFT entry notes, 95%-of-time comment header.
  https://raw.githubusercontent.com/zlib-ng/zlib-ng/develop/inffast_tpl.h
- C5 bit macros: inflate_p.h REFILL() (u64 load), NEEDBITS/BITS/DROPBITS,
  LOAD/RESTORE (registers across loop).
  https://raw.githubusercontent.com/zlib-ng/zlib-ng/develop/inflate_p.h
- C6 sizes: inftrees.h `enough 286 10 15` -> ENOUGH_LENS 1332,
  `enough 30 9 15` -> ENOUGH_DISTS 592.

zstd dev (github.com/facebook/zstd), all lib/decompress/huf_decompress.c:
- C7 X1 entry+core: `HUF_DEltX1{nbBits,byte}` + HUF_decodeSymbolX1
  (lookBitsFast -> byte + skipBits).
  https://raw.githubusercontent.com/facebook/zstd/dev/lib/decompress/huf_decompress.c
- C8 X2 entry+core: `HUF_DEltX2{sequence:u16,nbBits,length}` + HUF_decodeSymbolX2
  (memcpy 2B, advance by length).
- C9 4X: HUF_decompress4X1/4X2_usingDTable_internal_body (4 BIT_DStreams,
  16 syms/iter unrolled) + HUF_decodeStreamX1/X2 tails.
- C10 fast loop: HUF_4X1_DECODE_SYMBOL (`index=bits>>53`, u16 entry low6=nbBits
  high8=sym) + HUF_5X1_RELOAD_STREAM (ctz bulk reload), 5 syms/stream/iter.
- C11 tableLog: DTableDesc{tableLog} + HUF_rescaleStats + HUF_TABLELOG_MAX.
  (lib/common/huf.h for HUF_DTable/HUF_TABLELOG_MAX constants.)

ours (base 26339400):
- C12 T1 loop: port/src/lzmesh_dec.c lz_u6h_substream :1470-1483,
  decode_sym_fast :1287-1335, u6h_build :1200-1271.
- C13 numbers: tmp/p8-memo/T1-REPROFILE-P8.md (this lane).

## 7. APPLIED-HINTS

- none (public-source survey + own-source numbers; no memo/hint consumed).
