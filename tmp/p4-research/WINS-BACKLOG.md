# P4-RESEARCH WINS-BACKLOG — ranked nearest-wins post-P3

STYLE: caveman. numbers-first. base dd4517a1. docs-only; port/ untouched
(`git diff dd4517a1 -- port/` empty on lanes/p4-research).
Parents: HOTSPOTS=tmp/p1-profile/HOTSPOTS.md, NEON-STRATEGY=tmp/p2-research/,
P3=tmp/byteexact/LANE-P3-PARENT.md + LANE-P3-MERGE.md.

## 0. ranked backlog (nearest wins first)

| rank | win | hotspot (fun:line, %) | exp gain | difficulty | byte-risk |
|---|---|---|---|---|---|
| W1 | default-off predicate hoist (veb/f2/f3/i5_tr) | veb_nostore enc:11282 19.4 + tc_skip enc:11364 10.7 (e09-s21) | L9 enc +15-30% | EASY-MED | ZERO-LOW |
| W2 | PGO builds | parse/dispatch spread (all) | enc +6-48%, dec L1/L5/L9 +13-66% (measured) | EASY | ZERO |
| W3 | word-load head ops | load_n enc:143 + head_eq enc:169 + i5_heq enc:11203 (5.5-40M calls/enc) | L9 +10-20%, L5/L1 +5-10% | EASY | ZERO |
| W4 | u35_put word accumulator | u35_put enc:8551 16.5 (e00) | e00 +10-15% | EASY | LOW |
| W5 | match_copy d>=8/n8-15 word path + d<8 overlap | match_copy dec:450 31.0 (dec-g4) | match-rich dec +10-20% | MED | LOW |
| W6 | decode_sym bounds hoist | decode_sym dec:1180 in substream 88-97 (alphabet dec) | alphabet dec +10-20% | MED | LOW |
| W7 | u37_owned memoize + fuse | owned enc:13064 27.4 (e05), 6 calls/enc x 4 passes | e05 +10-20% | MED | LOW |
| W8 | pack1 skip-solve (Huffman-fits) | pack1_solve enc:6712 48.6 (e00) / 16.0 (e05) | e00 +10-20%, e05 +5% | MED-HARD | MED |
| W9 | S2 per-link micro (cap DEAD) | s2_mx_best enc:10597 23.9 (e01) | L1 +5-10% | EASY-MED | LOW |
| W10 | hist 4-bank interleave | u35_lengths enc:8297 26.4 self (e00) | e00 +2-5% | EASY | ZERO |
| W11 | rank_assign radix sort | rank_assign enc:7971 4.9 (e00) | e00 +3% | EASY | ZERO |
| W12 | 8-lane decode unroll (scalar ILP) | substream loop dec:1300 (alphabet dec) | alphabet dec +5% | MED | LOW |
| W13 | replay dispatch micro + prefetch | replay dec:1693 43.2/77.1 (dec-g4) | match-rich dec +3-5% | MED | LOW |
| W14 | i5_catchup loop micro | catchup enc:11815 25.6 (e09-g4) | L9-g4 +5-10% | MED | LOW |
| W15 | e05 minors fuse (k2/u19/u27/v2sm) | 5.8/4.0/4.0/2.1 (e05) | e05 +3-5% | EASY | LOW |
| W16 | N5 table-fill recheck | memset 0.5-2.9 (is fills) | ~0 — CLOSE | TRIVIAL | ZERO |
| W17 | N3 NEON run-split | owned (see W7) | SUPERSEDED by W7 scalar-first | — | — |
| W18 | N4 hist NEON | lengths hist (see W10) | SUPERSEDED by W10 scalar-first | — | — |
| W19 | L0-dec PGO regression fix | L0 dec -10% under PGO | recover +10% L0-dec | EASY | ZERO |
| W20 | slot head-value memo (LZFSE trick) | slot_best enc:10717 2.6-4.9 | +2-5% enc | MED-HARD | ZERO-MED |

Rule (P3 lesson): no item without a measured distribution behind it. Every
gain above cites sec1/2/4 counts. Chain-cap style guesses stay OUT (W9 kills one).

## 1. oracle gap post-P3 (SOURCE 1: own black-box timing, this machine)

Method: P2 oracle_bench rebuilt (scratch tmp/p4-research/oracle_bench.c,
uncommitted) + port bench @dd4517a1, -n 7 x 3 runs, interleaved.
Oracle numbers replicate P2 within 4% every cell (stable side).
Port side load-depressed 2-4x (loadavg 93-154), so gaps below are load-adjusted:
oracle_mine / p3-merge_n35 (tmp/p3-merge/bench_cmp.txt opt medians).
Same-run (upper-bound) gaps in scratch gap.py output.

Oracle absolute (MiB/s, median, n=21): text enc 1016/294/231/176,
dec 2315/1351/1462/1479; mixed enc 812/427/326/223,
dec 2193/2315/2500/2315. (P2: 1016/303/230/193 etc — agree.)

Load-adjusted gap = oracle/port, post-P3:

| cell | text | mixed |
|---|---|---|
| enc L0 | 10.8x | 18.8x |
| enc L1 | 26.1x | 30.7x |
| enc L5 | 26.3x | 31.6x |
| enc L9 | 53.8x | 66.0x |
| dec L0 | 6.6x | 6.6x |
| dec L1 | 6.6x | 5.7x |
| dec L5 | 7.2x | 5.1x |
| dec L9 | 6.9x | 5.4x |

Gap-closure vs P2 load-adj gaps (P2: enc L0 14/52, L1 80/117, L5 47/49,
L9 666/763; dec L0 27/25, L1-L9 11/11):
- enc L9 92%/91% CLOSED (getenv+N1). L1 67%/74%, L5 44%/36%, L0 23%/64%.
- dec L0 76% CLOSED (word bit-IO). L1-L9 ~40-50% closed, flat 5-7x left.
Remaining concentrated: enc L9 54-66x, enc L1/L5 26-32x, mixed-L0 19x,
dec flat 5-7x. Zeros: port WINS (timer-resolution ties, both sub-us).

Byte-identity reconfirmed post-P3: oracle vs port out-sizes equal 22/24
cells; same 2 known mixed L5/L9 off-by-2-3B diffs as P2 (32796/32799,
32707/32708). Gap = pure implementation efficiency, same work.
Raw: tmp/p4-research/{oracle,port}_{1..3}.tsv (168 rows each, 0 failures).

## 2. post-P3 profile (own sample(1), 8 cells, ~10k samples/cell)

Harness: P1 prof_harness.c rebuilt verbatim vs dd4517a1 lib in scratch;
same matrix tags subset; single pass (loaded box; % stable at 10k samples).
Raw: tmp/p4-research/samples/*.sample + parsed{,2}.txt (uncommitted).

enc-e09-s21: parse 46.6/83.2, nostore 19.4, tcskip 10.7, owned 5.8,
pm 3.7, h3blk 2.9/9.7, slot 2.6, g1 2.3/6.5, u19 1.2, catchup 0.9, u27 0.8.
enc-e09-g4 (n=2044, short run): parse 33.4/83.1, catchup 25.6/27.7,
nostore 6.9, owned 5.8, tcskip 4.6, direct 4.5/5.8, memset 2.9,
slot 2.6/4.2, h3probe 2.2/3.6, h3split 2.1, distsplit 2.1, extend 1.6.
enc-e05-s21: owned 27.4, pm 16.0, h3blk 12.3/39.7, parse 10.9/26.5,
g1 7.7/24.8, k2 5.8, slot 4.9, u19 4.0, u27 4.0, v2sm 2.1.
enc-e01-s22: parse 49.4/73.1, s2 23.9, owned 9.3, pm 3.5/4.0,
h3blk 2.9/10.5, g1 2.8/7.5, u27 2.1, u19 1.5.
enc-e00-s24: pm 48.6/49.0, lengths 26.4/80.5, put 16.5, rank 4.9,
emit_inner 2.9/37.9.
dec-g4: replay 43.2/77.1, mcopy 31.0, substream 16.1/18.7,
mlen 3.9/5.0, declen 2.6, build 2.5.
dec-e05-s21: substream 97.3/98.8 (decode_sym now inlined into it), build 1.5.
dec-e01-s22: substream 88.3/95.1, build 6.7, replay 3.0.

Shape changes vs P1: getenv 86-93 -> 0.0 (lock residue only). decode_sym
folded into substream (P2-bitio word peek). extend 2.6 -> 0.0-1.6 (N1
worked). NEWLY EXPOSED: veb predicates 30% (were <=0.4 under getenv),
parse-self 33-49%, s2 23.9%, owned 27.4%, pm 48.6%, put 16.5%.

## 3. DEPTH: top-3 (technique + source + mapping + measure-first)

### W1. default-off predicate hoist (L9 enc +15-30%)

- Hotspot: lzmesh_veb_nostore enc:11282-11311 (19.4% e09-s21) +
  lzmesh_veb_tc_skip enc:11364-11393 (10.7%) + f2_keyed_on enc:11398 +
  f3_storeg_on enc:11416 + i5_tr enc:11228 (per-store no-op call).
- Counts (own instrumented probe, scratch probe/probe_out4.txt, 0 RT fails):
  text-L9 enc: ns 3,336,708 + tc 1,959,654 = 5.3M calls over 195,726 pos
  = 27 no-op calls/pos. mixed: 19/pos. g4: 20.6M calls.
  Defaults: n==0 -> return 0 (nostore:11302), tc==0 -> return 0
  (tc_skip:11370). Both pure overhead when env unset.
- Why not inlined: separate sample frames; called from direct:11488-89,
  span:11650-55, flood:11754-55 (flood = per-pos loop 11744-88).
- Technique: hoist env-derived defaults to u37_parse-top ONCE
  (tc = veb_tc(), has_ns = nostore-armed?) + dispatch: default build runs
  a lean loop with ZERO predicate calls; env-set runs the full loop.
  Same for f2/f3 (cached getters -> local bools) and i5_tr (trace-armed
  flag; fprintf path untouched). Precedent: P2-getenv a3ac8c6d (per-call
  getenv -> static cache); this finishes the job (static-cache CALL tax
  -> zero calls). Industry analog: resolve-once-then-branch is universal
  (zstd ZSTD_CCtx_params resolved before hot loops; libdeflate compiles
  level params into the compressor struct, not per-symbol getters).
- Expected: kill 30% self on e09-s21 -> +15-30% L9 enc (s21-like);
  +8-12% on g4 (predicates 11.5% there). Nothing else in P4 touches this.
- Difficulty EASY-MED (3 call sites x 2 legs + parse-top dispatch;
  keep env behavior bit-exact via battery + LZMESH_VEB_*=1 runs).
- Byte-risk ZERO-LOW: ZERO when env unset (calls provably return 0;
  lean loop = same stores); LOW for env-set paths (kept verbatim, needs
  battery w/ env matrix).
- Measure first: otool -tv on OUR OWN bench binary around a flood3 site
  (confirm call vs inline — FORBID covers Apple binaries only); then
  implement + bench n=35 + full battery x2 (clean env + VEB/F2/F3/I5SLOT
  env matrix).

### W2. PGO builds (measured enc +6-48%, dec +13-66%)

- Hotspot: everywhere branchy (parse dispatch 33-49%, replay 43%,
  substream 88-97%). Makefile CFLAGS = -O2, no PGO/LTO (Makefile:20).
- Measurement (own, scratch pgobuild/ + pgocmp/, interleaved n=15,
  train = bench corpus + g4/s21/s22, llvm-profdata):
  text enc: L0 +5.3, L1 +9.6, L5 +6.1, L9 +22.1;
  text dec: L0 -8.8, L1 +33.2, L5 +38.9, L9 +65.7;
  mixed enc: L0 +5.6, L1 +10.5, L5 +24.3, L9 +48.0;
  mixed dec: L0 -10.0, L1 +60.2, L5 +12.8, L9 +33.6.
  Roundtrip+determinism green every rep (bench exits 0).
- Technique: -fprofile-instr-generate train run + -fprofile-instr-use
  ship build (Apple clang; 1 pre-existing-style warning: unprofiled
  port_cli.c). Source: own measurement; method standard LLVM PGO.
- Expected: land as opt-in make target (make pgo); +10-40% typical on
  L1/L5/L9 both directions. L0-dec -10% replicates both corpora ->
  W19 (training-mix ablation: add L0-heavy corpus to train set).
- Difficulty EASY (Makefile target + pinned train corpus + docs).
- Byte-risk ZERO (identical source; verify: battery + out-bytes
  base-vs-pgo key equality like tmp/p3-merge did).
- Measure first: n=35 quiet re-run to tighten bands (current n=15 loaded
  box; L9 text-dec base band 39-197 shows load) + train-mix ablation.

### W3. word-load head ops (L9 +10-20%, L5/L1 +5-10%)

- Hotspot: lzmesh_u2_load_n enc:143-149 (byte loop, 37 call sites) +
  lzmesh_u2_head_eq enc:169-175 (byte loop, 16 sites) +
  lzmesh_i5_heq enc:11203-11212 (17 sites) + u12_load enc:2070 +
  u18_load enc:2726 (same byte-loop shape).
- Counts (own probe): load_n calls/encode: text-L9 10.5M (54/pos!),
  g4-L9 40.8M, mixed-L9 5.5M, text-L5 5.5M (28/pos), text-L1 1.8M.
  heq: 148K-625K/encode. Every hash probe/store pays 2+ load_n + heq.
- Technique: u64 = memcpy (unaligned-safe on ARM64; Apple clang lowers
  to ldr) + mask low n bytes (LE) for load_n; head_eq = (w1^w2)&mask==0
  single-compare. Quotes:
  (a) zlib-ng deflate_quick.c:95-110: `str_val = Z_U32_FROM_LE(
  memread_4(window+strstart))` then `if (str_val == match_val)` before
  any extend — word compare gates the expensive path.
  (b) LZFSE lzfse_encode_base.c:657-684 + lzfse_internal.h:128-129:
  4-wide history_set {pos[4], value[4]}, `d = h.value[k]^x; if (d)
  continue` — XOR word-compare, no deref on mismatch; extend by
  load8+XOR (same file ~:690-700). LZFSE_ENCODE_HASH_BITS 14, WIDTH 4
  (lzfse_tunables.h:38,44).
  (c) zstd MEM_read32 stripes (hist.c:342-360) — unaligned u32 loads as
  the normal idiom.
- Expected: hot probes do ~54 byte-loop loads/pos at L9; words cut
  ~5-8 insns/byte to ~2/load -> +10-20% L9 enc, +5-10% L5/L1.
- Difficulty EASY (3 small pure functions + 2 dup loads; lever: keep
  byte-loop under #ifndef for paranoia, unit-test values incl edges).
- Byte-risk ZERO (same integers out for same bytes in; bound-exactness
  incl size-pos edge is the only review point — same as N1).
- Measure first: none needed beyond implement (pure functions); verify
  with unit differential over random buffers + full battery.

## 4. BREADTH: W4-W20 (one para each, same schema)

### W4. u35_put word accumulator — u35_put enc:8551, 16.5% e00
Per-symbol call + per-byte RMW loop (2-3 iters/symbol). Technique: 64b
accumulator per lane, flush words — EXACTLY P2-bitio's h3 win (0fd129a5)
applied to the L0 path P2 didn't touch. Source: P2-bitio precedent +
libdeflate bitbuf_t (lib/deflate_compress.c:665-719: `bitbuf |= bits <<
bitcount`, CAN_BUFFER/FLUSH_BITS). Gain: e00 +10-15%. EASY. LOW (lane
interleave i&7 + exact flush; battery proves). Measure first: confirm
put-call count/op via probe (desym-adjacent); then port P2's accumulator.

### W5. match_copy word path — match_copy dec:450, 31.0% dec-g4
Distributions (own probe): g4-L9dec 98,934 copies, 97.4% n<16;
d>=8/n8-15 = 86% of copies; s22-L9dec 99.5% d16+/n<=7; mixed has long
n32+ runs (d1/d16+). N2's 16B NEON covers ~5% of copy-bytes (P3 verdict
stands) — the prize is d>=8 WORD copies (2x u64 covers n<=16) + zstd
small-d overlap:
ZSTD_overlapCopy8 (zstd/lib/decompress/zstd_decompress_block.c:800-830):
d<8 via `op[0..3]=ip[0..3]; ip+=dec32[d]; copy4(op+4,ip); ip-=sub2[d]`
(dec32/dec64 tables quoted in full) then 8B wild; libdeflate
(decompress_template.h:578-590): "word-at-a-time copy, unconditionally
~5 words ... offset==1 ... just RLE". Our scalar (dec:405) already has
d==1 fill + d>=8 unrolled-BYTE x8 — upgrade bytes to u64 + add d2-7
overlapCopy8. Gain: match-rich dec +10-20%. MED. LOW (no overrun:
replay bounds exact; overrun-tolerant variants FORBIDDEN here — our
contract is exact-n). Measure first: DONE (d,n hists above); implement.

### W6. decode_sym bounds hoist — decode_sym dec:1180, substream 88-97%
Per symbol: NULL checks + peek (lane_cap CALL + 3 cond loads) + table +
len check + lane_cap AGAIN + bitpos add. 2 lane_cap()/symbol where
lane_cap dec:509 = call + ptr compares + sub + mul. Technique: precompute
cap-bits per lane once per substream; single check per symbol (fast path
when >=3 bytes remain); cache bitpos/ptr in locals across the 8-lane
round-robin. Source: zstd HUF bitstream (huf_decompress.c:1620-1635:
MEM_read64 + ctz refill, no per-symbol bound calls) + libdeflate
CAN_CONSUME/REFILL_BITS_IN_FASTLOOP (refill hoisted out of symbol loop).
Gain: alphabet dec +10-20%. MED. LOW (bounds verdicts identical;
fuzz + battery). Measure first: count lane_cap calls/symbol (probe says
2x desym by construction); implement + bench dec-L0/L1.

### W7. u37_owned memoize + fuse — owned enc:13064, 27.4% e05
6 calls/encode (want+size+emit x sites :16669/:17381/:17400) x up to 4
O(n) passes each (u12_period:2046 p2-8, u18_period:2709 p9-64 [56
candidates!], u19_runs:3061, own run/seen loop :13085-98). Technique:
(a) memoize per top-level encode (1-entry (ptr,size)->verdict cache;
 input immutable within encode — key scope = single encode call, never
 global); (b) fuse u19_runs + own loop into ONE pass (runs/mn/maxr/fresh
 all computable together); (c) word-compare period checks (W3).
Source: own probe (owned=6 every encode) + P1 H8 fuse note. Gain: e05
+10-20% (owned 27.4% -> ~5%). MED. LOW (pure function of bytes; cache
scope is the review point). Measure first: per-phase owned hits (have:
6/encode); check want/size/emit share the buffer (yes, same src).

### W8. pack1 skip-solve — pack1_solve enc:6712, 48.6% e00 / 16.0 e05
Package-merge O(limit*n log n) per solve, 16-84 solves/encode (own
probe: pm=16..84). Apple CONFIRMS length-limited Huffman is required
(sec6: "length-limited Huffman coding") — cannot swap algorithms. But:
when the limit is NON-BINDING (unconstrained Huffman maxlen <= limit),
package-merge = Huffman lengths (Larmore-Hirschberg: PM generalizes
Huffman; non-binding limit collapses to it — must still PROVE our
tie-breaks match). Technique: (a) fast path: counting-sort + two-queue
Huffman (libdeflate deflate_make_huffman_code comment
lib/deflate_compress.c:1255-1318: "sort the symbols by frequency ...
no heap is necessary ... only two possibilities"; zstd HUF_setMaxHeight
huf_compress.c:355-381 early-exits `if (largestBits <= targetNbBits)
return` — same shape); verify maxlen<=limit + differential vs
pack1_solve over battery freqs; (b) if binding, keep solve but counting-
sort the base (HOTSPOTS H3 note). Sources: larHir90.pdf
http://web.cs.unlv.edu/larmore/Research/larHir90.pdf (O(nL) PM) +
Wikipedia Package-merge (O(nL)) + libdeflate/zstd quotes above. Gain:
e00 +10-20% (if most solves non-binding — LIKELY: q-floor lifts rare
syms), e05 +5%. MED-HARD. MED (tie-break equivalence proof +
differential harness like test_pm_diff.c). Measure first: instrument
tryq: fraction of solves with unconstrained-maxlen<=limit (1-day probe).

### W9. S2 per-link micro; CAP DEAD — s2_mx_best enc:10597, 23.9% e01
Chain-walk (J1 uncapped) with per-link calls: wpins_s2dbg_at (INSIDE
loop :10621), i3_l1_span_hide (:10625), head_eq (:10642), extend
(:10645). Depth distributions (own probe): text avg 0.82/max 2,
g4 avg 1.01/max 3, s22 avg 0.11/max 1, mixed avg 0.39/max 795.
HIT-depth: mixed has 36 HITS at depth 65+ (of 30,816) — a chain cap
WOULD change bytes. CAP IDEA DEAD (filed so P4 doesn't retry it;
industry caps — libdeflate hc "capping the number of nodes searched"
hc_matchfinder.h:56, zstd 1<<searchLog zstd_lazy.c:267 — are NOT
portable: our D3-shadow (:10642-43: first non-verifying BLOCKS older)
+ K5 fallback (:10654-64) make order+depth load-bearing). Technique:
hoist s2dbg_at out of loop (pos-constant!), fuse span_hide+head_eq
first bytes, W3 word head-verify, hoist elig/bound checks. Gain: L1
+5-10%. EASY-MED. LOW. Measure first: DONE (depth+hits); per-link
call audit, then implement.

### W10. hist 4-bank interleave — in lengths enc:8297 (self 26.4 e00)
freq[s[i]]++ scalar + 256-copies per lengths call. Technique: zstd
HIST_count_parallel_wksp (hist.c:312-388, quoted verbatim in method):
4x256 U32 banks, 16B stripes via MEM_read32, recombine at end —
"makes better use of OoO cpus ... faster when some values are heavily
repeated". Our n = 64K-1M (above zstd's HIST_FAST_THRESHOLD path).
Gain: e00 +2-5% (hist is part of lengths-self; copies fuse too). EASY.
ZERO (counts identical). Measure first: split lengths-self (hist vs
copies vs tryq) via pc-sample or quick probe; implement if hist>=5%.

### W11. rank_assign radix — rank_assign enc:7971, 4.9% e00
Insertion sort O(n^2) by (freq desc, sym desc), n<=256, per solve
(:7992-8004, comment "O(n^2) fine" — it isn't: 4.9%). Technique: 16-bit
2-pass radix (freq<=64K) or counting sort by freq + sym-desc within
bucket; same TOTAL order incl ties (x > order[j-1] on freq ties).
Source: sort-first Huffman standard (libdeflate :1255-60 sorts by
(freq,sym) before tree build). Gain: e00 +3%. EASY. ZERO (order proof
+ differential). Measure first: none (self-evident); implement + unit.

### W12. 8-lane decode unroll — substream dec:1259-74 + :1300-10
Round-robin decode_sym with wrapping li (P2 killed the modulo; the
8-way interleave remains serial). Technique: zstd HUF_4X2_4WAY
(huf_decompress.c:1634: `#if defined(__aarch64__) define HUF_4X2_4WAY
1` + "Manually unroll the loop because compilers don't consistently
unroll" :1639-41): 4-8 independent lane states decoded in lockstep for
ILP, scalar. Our analog: 8 (bitpos,ptr) lane cursors in locals, unroll
x8, single bounds pre-check per 8. Gain: alphabet dec +5%. MED. LOW
(same symbols, same order). Measure first: try W6 first (bounds hoist
may subsume); unroll only if substream-self remains >50%.

### W13. replay dispatch micro + prefetch — replay dec:1693, 43.2/77.1
Per-token ~10 calls (lit_run, c16_ok, round32(:1790!), match_len->
decode_len, dist_resolve->suffix_bits, match_copy, ...). Technique:
(a) hoist loop-invariant validators (round32(ss[2].n) is TOKEN-
INVARIANT — lift out of loop; c16_ok/first_lit_ok fold to caller);
(b) prefetch next match src like zstd (PREFETCH_L1(match)
zstd_decompress_block.c:1026 + ZSTD_prefetchMatch :1812-20 "safe to
invoke PREFETCH() on any memory address"). libdeflate also overlaps
refill+table-preload with copy latency (decompress_template.h:556-575).
Gain: match-rich dec +3-5%. MED. LOW. Measure first: per-token call
audit (static count + probe); round32 hoist is free.

### W14. i5_catchup loop micro — catchup enc:11815-57, 25.6% e09-g4
Self = vis-fill loop (:11827-28) + thinning while (:11829-32) +
backward scan (:11842-56) + INLINED span body (i5_span:11570 absent
from samples = inlined into catchup). Technique: hoist level==1 out
of BOTH loops (branch per iter -> branch per call); fuse vis zero+thin
passes; hoist md->run/rsp/rss/u9 span verdicts to range-precompute
where span-invariant; W3 word loads/hashes. Gain: L9-g4 +5-10%. MED.
LOW. Measure first: confirm span-inlined via OUR otool (spans's veb
calls 6.9+4.6% show separately = not inlined — hoist those too, W1).

### W15. e05 minors fuse — k2_drain enc:11179 5.8, u19_want:3158 4.0,
u27_layout:4310 4.0, v2sm_deal:14299 2.1 (all e05). Four more O(n)
passes over block data. Technique: fuse into parse-owned single pass
(P1 H8 note) or into each other (u19 runs + u27 tokenize share the
run scan). Gain: e05 +3-5% combined. EASY. LOW. Measure first: caller
audit (who calls each, with what buffer); fuse pairwise.

### W16. N5 CLOSE — memset 0.5-2.9% IS the fills (P2 verdict confirmed:
compiler already lowers fill loops; u37_parse inits enc:12287-94 show
as _platform_memset, not parse-self). No hand-vectorize. Gain ~0. DONE.

### W17. N3 SUPERSEDED — run-split NEON waits on W7 scalar fuse+memo.
If owned-scan remains >10% post-W7, revive 16B veor/vceq boundary scan
(NEON-STRATEGY sec5 N3 verbatim). Do NOT schedule before W7.

### W18. N4 SUPERSEDED — hist NEON waits on W10 4-bank scalar. n=64K-1M
bank-interleave captures the OoO win without privatized NEON banks.

### W19. L0-dec PGO regression — PGO L0-dec -10% both corpora (sec3 W2).
Training mix under-represents the L0 lit-HUF path. Fix: add L0-heavy
cells (s24 + zeros + lit-HUF fallbacks) to train set, re-run n=35.
EASY. ZERO. Do with W2 landing.

### W20. slot head-value memo — slot_best enc:10717, 2.6-4.9%
Every probe derefs src[q] for head_eq (cache miss on cold q).
Technique: LZFSE history_set (lzfse_internal.h:128-129): store head
u32 IN the slot next to pos; verify by XOR without deref
(lzfse_encode_base.c:681-684). Our analog: widen big/small slots or
sidecar head words at store sites (i5_direct/span/flood, h1_store).
Gain: +2-5% enc (probe-bound cells). MED-HARD (store-site audit across
H1/I5/S2 paths). ZERO-MED (same verdicts; layout change needs full
battery + S-cell pins). Measure first: store-site census + L1D miss
rate (pmc? sample can't; infer from heq/call ratios).

## 5. industry survey (SOURCE 2: inspected current sources)

Clones (shallow, scratch ref/, deleted at task end; TECHNIQUE reference,
no code copying): zlib-ng @1c8474f, libdeflate @92e6a0d,
zstd @01b7154 (same SHAs as P2 — no drift), lzfse @e634ca5 (NEW).
Licenses: zlib-ng=zlib, libdeflate=MIT, zstd=BSD+GPLv2, lzfse=BSD-3
(Apple). No code taken.

Newly mined this wave (P2 covered NEON templates; this wave = scalar):
- zstd ZSTD_overlapCopy8 + wildcopy/safecopy (zstd_internal.h:200-240,
  zstd_decompress_block.c:795-900) -> W5.
- zstd HIST_count_parallel_wksp (hist.c:312-388) -> W10.
- zstd HUF_4X2_4WAY aarch64 unroll (huf_decompress.c:1620-1660) -> W12.
- zstd HUF_setMaxHeight early-exit (huf_compress.c:355-381) -> W8 shape.
- zstd PREFETCH_L1/ZSTD_prefetchMatch (:1026/:1812-20) -> W13.
- zstd chain caps 1<<searchLog (zstd_lazy.c:267) + libdeflate hc cap
  note (hc_matchfinder.h:56) -> W9 (NOT portable; filed as dead-end).
- libdeflate bitbuf_t (deflate_compress.c:665-719) -> W4.
- libdeflate two-queue Huffman comment (:1255-1318) -> W8/W11.
- libdeflate word-copy + offset==1 RLE (decompress_template.h:578-620,
  "unconditionally copying about 5 words") -> W5.
- libdeflate refill+preload latency overlap (:556-575) -> W13.
- zlib-ng word head-compare (deflate_quick.c:95-110) -> W3.
- LZFSE history_set 4-wide + XOR head-verify + load8 extend
  (lzfse_encode_base.c:640-700, lzfse_internal.h:88/128-129,
  lzfse_tunables.h:38/44: BITS 14, WIDTH 4) -> W3/W20.
- LZFSE fse (lzfse_fse.c) surveyed; FSE != our Huffman — no mapping.
- ARM guides: P2's refs stand (intrinsics ref, Neon PG, doc 102467,
  A76/A78 guides); no new fetch (scalar wave; N1-N3 need base NEON only).
- Papers: Larmore-Hirschberg larHir90.pdf
  (http://web.cs.unlv.edu/larmore/Research/larHir90.pdf) + Wikipedia
  Package-merge (O(nL)) -> W8; Moffat-Turpin TABLE-LOOKUP (DCC96, via
  Semanticscholar + arXiv 2108.05495: "table-based decoding techniques
  offer fast operation, provided that the table is kept relatively
  small") -> W6/W12 (our 1024-entry main table already qualifies).
  FORBID compliance: patent hits seen in search, NOT opened/cited.

## 6. Apple-published LZMESH material (SOURCE 3: NEW FINDS)

P2's exhaustion claim is SUPERSEDED: the developer-docs JSON endpoint
(not the JS shell P2 fetched) carries full Discussion text. New finds:
- https://developer.apple.com/documentation/compression/compression_lzmesh
  (via .../tutorials/data/.../compression_lzmesh.json, fetched 2026-09-28):
  "combines LZ77 with length-limited Huffman coding and a lazy match
  parser"; "decodes 3.5x faster than [zlib] on Apple silicon"; buffer =
  Raw/Compressed/End-of-stream blocks + end marker; footer records block
  params; blocks to 4GB; buffer API only; decoder needs 64KB scratch.
  Perf consequences: (a) length-limited Huffman CONFIRMED required ->
  W8 must prove skip-path equivalence, no algorithm swap; (b) lazy match
  parser CONFIRMED -> our parse structure is the right shape, wins are
  micro (W1/W3/W9/W14); (c) 3.5x-zlib decode claim: our 5-7x gap to Apple
  puts us ~at zlib speed — consistent, no contradiction.
- SDK header re-verified UNCHANGED (2 LZMESH mentions; COMPRESSION_LZMESH
  = 0xE05, buffer API only, macOS 27.0; same hierarchy paragraph).
- Sibling: COMPRESSION_LZRAVEN = 0xD05 page notes its decoder "leverages
  vector units to process multiple symbols per operation" — Apple-
  published existence proof that vectorized multi-symbol decode is viable
  in Apple codecs (supports W12-shape thinking; LZRAVEN != LZMESH).
- No format whitepaper, no level docs (0xE00/0xE01/0xE09 still our
  black-box discoveries), no man page, no WWDC LZMESH session found
  (WWDC26 search: no compression session).
- LZFSE source (Apple-open, github.com/lzfse/lzfse @e634ca5): surveyed
  sec5; relevant as technique prior (hash/extend/copy), NOT as LZMESH
  format evidence (different algorithm).
- FORBID compliance: no disassembly, no teardowns read, no patents read.

## 7. sequencing (P4 proposal)

1. W2 PGO (+W19 train fix) FIRST: zero-risk, +10-40% now, re-baselines
   every other measurement. 1 lane, 1 day.
2. W1 predicate hoist + W3 word loads: the two biggest scalar wins,
   both low-risk, disjoint code. 2 lanes in parallel.
3. Re-profile (sec2 method, 30 min) + re-rank W4-W15 by fresh %.
4. W4/W5/W6 (bit-IO/copy/decode) + W7 owned + W9 S2-micro: 2-3 lanes.
5. W8 skip-solve (needs W-measure-first probe: binding fraction) +
   W10/W11 hist/sort: 1-2 lanes.
6. W12/W13/W14/W15/W20 only if profile still shows them (gated).
Success criterion (falsifiable): text-256k enc-L9 + mixed-L9 medians
(each) improve >=20% over dd4517a1 with separated bands (n=35), AND
dec-L1/L5/L9 medians improve >=10% on text-256k, zero byteexact
regressions. Else NO-PROGRESS per standing rule.

## 8. machine / method facts

- Apple M1 Max, macOS 27.0 26A428, Apple clang 21.0.0, ship flags -O2.
- Oracle: /usr/lib/libcompression.dylib dlopen (shared-cache resident).
- Corpus: port/bench/corpus (text/mixed/zeros) + p1-profile (g4/s21/s22).
- Counters probe: scratch-only codec copies + inject.py anchors (13+3
  inserts, asserted unique); 0 roundtrip failures all runs.

## 9. APPLIED-HINTS

- none (black-box timing + profiles + public codec sources + Apple docs).

## 10. provenance

- date: 2026-09-28. lane lanes/p4-research (docs-only; port/ untouched).
- oracle TSVs, port TSVs, gap.py, samples/, parsed tables, probe/
  (probe.h/c, inject.py, probe_out*.txt), pgobuild/, pgocmp/, ref/
  clones: UNCOMMITTED scratch under tmp/p4-research/ (tmp/ ignored).
- memo: tmp/p4-research/WINS-BACKLOG.md (this file, force-added).
- FORBID compliance: no Apple disassembly (only otool proposed for OUR
  binary, not run), no LZMESH teardowns, no patents.
