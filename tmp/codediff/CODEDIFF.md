# CODEDIFF — Pal (26.5) vs Msh (27.0) structural diff

Workdir (this dir only): `/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/codediff/`
Inputs (read-only): `../stage0/libcompression-ios265-sim.dylib`,
`../stage0/libcompression-ios270-sim.dylib`, `../stage0/TARGETS.md`.
Method: `nm -an` addrs + next-symbol sizes; `objdump --disassemble-symbols`;
`otool -Iv` stub map; `otool -l` sections. Block = branch-target census
leaders (classic; calls do NOT split). Counts = MEASURED; names = SYMBOL;
interpretations = INFERRED + chain.

Stubs (otool -Iv, SYMBOL): 265 `__stubs` @0x5affc (29):
chkfail=0x5affc bzero=0x5b008 memcpy=0x5b0d4 memmove=0x5b0e0 memset=0x5b0ec.
270 `__stubs` @0x25d377d70 (30): chkfail=..d70 bzero=..d7c memcmp=..e48 (NEW)
memcpy=..e54 memmove=..e60 memset=..e6c. No Msh fn calls memcmp.

## 0. nm addrs + sizes (next-symbol distance, MEASURED/SYMBOL)

| fn | 265 addr | 265 size | 270 addr | 270 size | ΔB |
|---|---|---|---|---|---|
| decode_scratch | 0x1ac48 | 8 | 0x25d29ffa4 | 8 | 0 |
| decode_buffer | 0x1ac50 | 0xE00/3584 | 0x25d29ffac | 0xE1C/3612 | +28 |
| FetchStream | 0x1ba50 | 0xE0/224 | 0x25d2a0dc8 | 0xE0/224 | 0 |
| encode_scratch | 0x1bb30 | 0x38/56 | 0x25d2a0ea8 | 0x34/52 | -4 |
| encode_buffer | 0x1bb68 | 0x1EDC/7900 | 0x25d2a0edc | 0x1EE4/7908 | +8 |
| Flush | 0x1da44 | 0x888/2184 | 0x25d2a2dc0 | 0x928/2344 | +160 |
| AppendStream | 0x1e2cc | 0xB8/184 | 0x25d2a36e8 | 0xB8/184 | 0 |

Tables (next-symbol gaps = upper bound incl padding, SYMBOL):
rep_distance 16B both; rep_distance4 16B both;
rep_distance8 gap 52B (0x7b48c→0x7b4c0) vs 72B (..35c→..3a4);
maxDistance gap 72B (0x7b4c0→0x7b508 _kLSymbolVBits)
vs 28B (..3a4→..3c0 _kBrotliInsBase). True sizes unresolved (U1).

## 1. decode_buffer — verdict: CHANGED (1 real + codegen noise)

Counts 265→270: insns 896→903 (+7); BB 123→121 (-2); targets 54→53;
back-edges 23→23; fwd 76→74; cond 70→70; uncond 17→16; cb 7→6; tb 5→5;
bl 7→7; ret 1→1; adrp 11→9.
Calls (same multiset): memcpy×2 (@1aeb4,@1b79c / @..0214,..0b10),
FetchStream×4 (@1afa8,1afc8,1afe8,1b008 / @..031c,..033c,..035c,..037c),
chkfail×1 (@1ba4c / @..0dc4). No dropped/added calls.
Table refs: guard×2 both; pre-table const ×1 both (0x7b448 / 0x..00318,
each 36B before rep_distance, ldp-q32B→spill — same role);
rep_distance ×2 both; rep_distance4 ×2 both; rep_distance8 ×4 vs ×2
(see D3 — placement only, uses equal).

Deltas (D = structural, N = codegen noise):
- D1 REAL: scratch-carve bias moved + changed value. 265 folds +0xa2f
  into aligned carve (@1ace0 `add,align32,str [sp,#0x80]`), final 64K
  check raw (@1ae24 `sub;cmp #0x10000;b.gt`). 270 carves without bias
  (@..0030-38 plain align, no odd const), adds +0xa10 at final check
  (@..017c-184 `sub;add #0xa10;cmp #0x10000;b.gt`). Singleton odd
  consts in symmetric roles (each 1×, INFERRED same object).
  Effective: 265 align32(base+0xa2f)=base+0xa40 (2624);
  270 +0xa10 (2576). Δ=48B. Boundary semantics unresolved (U4).
- N1: 8-store loop peeled+reordered (B28-32 @1af1c / @..027c):
  265 counter 8 in-loop + b.ls-continue/b.eq-exit; 270 peels first
  store (`stur` out-of-loop @..0294 + folded `stur wzr` @..0298),
  counter 7 in-loop + b.hi-exit/b.ne-continue. Same 8 stores, same
  2 exit conds. Costs 1 BB + 1 uncond (matches BB -1, uncond -1 here).
- N2: rep_distance8 addr rematerialized at use (was hoisted).
  265 hoists x6=@rep8 in B37 (@1b028) + B53 (@1b508), refreshes B85
  (@1b7a8) + B105 (@1b930); uses `ldrb w12,[x6,x23]` B69 (@1b6a4),
  `ldrb w13,[x6,x23]` B89 (@1b808). 270 materializes per use:
  B67 (@..0a0c adrp#0x35c; `ldrb w12,[x11,x23]` @..0a14),
  B87 (@..0b78; `ldrb w13,[x12,x23]` @..0b80). Same 2 use sites
  (same regs w12/w13,x23). adrp 11→9, rep8 refs 4→2 explained.
- N3: guard fusion (B58-60→B57 @1b5a0 / @..0908): `cbz w2→exit`
  + `cmp;b.hs→exit` fused to `cmp w2,#0;ccmp;b.hs→exit`. cb 7→6,
  BB -1 here. Same 2 exit conds.
- N4: compare canonicalization ×2: `cmp;b.lo→exit` →
  `sub w,.., #1;cmp;b.ls→exit` (B67 @1b694 / @..09f8;
  B86 @1b7dc / @..0b48). b.lo 14→12, b.ls 6→7. Same conds.
- N5: regalloc/spill/scheduling everywhere else (17 hunk regions;
  same branch skeleton: back 23=23, cond 70=70, calls 7=7).
  Includes: tail `csel w8,wzr,w0,hi` → spill-loaded
  `ldr w8,[sp,#0x54];csel` (B121 @1ba44 / @..0db8);
  `str q0,[x11];add x11,#0x10` → post-index `str q0,[x11],#0x10`
  (B105 @1b908 / @..0c80).
Immediates: only one-side-only values are rebased table lo12s
(0x448/0x46c/0x47c/0x48c vs 0x318/0x33c/0x34c/0x35c), guard lo12
0xaf8 (270, cache addr), and D1 pair 0xa2f (265) vs 0xa10 (270).

## 2. encode_buffer — verdict: CHANGED (1 real + codegen noise)

Counts: insns 1975→1977 (+2); BB 428→428; targets 221→221;
back 112→112; fwd 198→198; ALL term counts identical (82 b, 199 cond,
26 cb, 3 tb); bl 8→8; ret 2→2; adrp 7→7. Block-align: 420/428 blocks
identical (size+term).
Calls (same): bzero×2 (@1bd04,1bd24 / @..1088,..10a8), memcpy×3
(@1be6c,1cc90,1cfdc / @..11e8,..2004,..2350), Flush×2
(@1d940,1d968 / @..2cbc,..2ce4).
Table refs: maxDistance ×6 both (same ordinal sites);
rep_distance8+off ×1 both BUT offset +0x10 (265 @1bc4c, ldp-q32B)
vs +0x24 (270 @..0fe0, ldp-q32B) — see D2.
- D2 REAL: prologue carve rewrite (B2 @1bb78 n=95 / @..0eec n=99,
  +4). Same frame 0x180, same 6 slots, different computed values
  (offsets from aligned base; MEASURED by chain trace):
  #0x70: 0x2200→0x2220; #0x90: 0x11820→0x11840; #0x80: 0x15820→0x15860;
  #0xa0: 0x19860→0x198a0; #0xb0: 0x1d860→0x1d8c0; #0x60: 0x2d860→0x2d8e0.
  Partition sizes: P2 0xF620=0xF620, P4 0x4040=0x4040 (same);
  P1/P3/P5/P6 each +0x20 (265: 0x2200,0x4000,0x4000,0x10000;
  270: 0x2220,0x4020,0x4020,0x10020). Distinct-values-per-slot +
  identical downstream consumers ⇒ INFERRED real size change, not
  reassociation. One-side-only carve consts 265:
  0x2200,0x802f,0x80f,0x11<<12,0x14<<12,0x35<<12,0x56c,0x58b;
  270: 0x221f,0xf60f,0x401f,0x402f. Which buffers grew = U5.
  Table-ref offset shift (+0x10→+0x24) rides with the same region;
  content-vs-padding unresolved (U1).
- N6: const 0x3779b100 hoisting removed (B8 @1bd34 -2, B72 @1c210 -2,
  B127 @1c6e8 -2, B354 @1d468 -2: `mov+movk w24` deleted;
  B99 @1c434 +2, B326 @1d1b4 +2, B379 @1d674 +2: materialized
  locally `mov+movk w1/w19/w21` before same `mul`). Same value,
  same muls. Net -2; +B2's +4 = +2 total. Also B127
  `add w28,w22,w21`→`w27` regalloc ripple.

## 3. Flush — verdict: CHANGED (vectorization + layout)

Counts: insns 546→586 (+40); BB 59→57 (-2); targets 35→35;
back 24→21 (-3); fwd 17→18; cond 27→27; uncond 9→9; cb 5→3 (-2);
bl 9→9; ret 1→1; adrp 2→3.
Calls same multiset, DIFFERENT linear order: 265
[memcpy@1dc40, Append×4 @1dd4c..1dd98, memmove@1e104,
memcpy@1e1d4, memcpy@1e2c0, chkfail@1e2c8]; 270
[Append×4 @..30e8...3134, memmove@..34d8, memcpy@..35ac,
memcpy@..3650, memcpy@..36dc, chkfail@..36e4].
Correspondence by arg idiom (INFERRED): 1dc40≡..35ac
(`add x0,x8,w,uxtw; add x1,x11,x12` both); 1e1d4≡..3650
(`add x0,x8,x` plain both); 1e2c0≡..36dc (`mov x2,x21;bl;b`
identical tails); memmove pair identical context
(`orr x24,x8,#0xc;sub x23,x29,#0x80;ldr w8,[x24],#0x18` both);
Append×4 identical arg pattern (`[x19,#0x38/0x58/0x48/0x68]` +
`sp,#0x20` both).
Table refs: guard-pattern ×2 both; 270 ADDS const touch
@..303c `adrp;ldr q2,[#0x370]` = rep_distance8+0x14 (gap addr;
pool-vs-table U2). 265 flush touches no const.
- D3 REAL: 2 vectorized loops (INFERRED newer-compiler auto-vec;
  source change not excludable statically).
  Site A (init/table-fill): 265 B22-23 @1dcf0 (17 insns, scalar:
  `sub w10,#0x20;lsr #3;sub #0x10` + 8× `stp/str` stride 0x18,
  `cmp x9,#0xc0`) vs 270 B19-20 @..3020 (44 insns: `dup/mul.4s`
  with q2=table const, `shl.4s`, `st1.s` lanes, same sp+0x20
  area, same `cmp #0xc0` trip). New NEON: dup.4s×3, mul.4s,
  shl.4s, add.4s×2, st1.s×4 (all in @..3034-..30c4).
  Site B (reduce): 265 B31 @1e05c (scalar: `ldp;add;sub,lsl#3`
  stride 0x18, `subs #1`) vs 270 B28 @..33f8 (4-wide: `ld1.s`×6
  gather, `add.4s;shl.4s #3;sub.4s`, stride 0x60=4×0x18,
  `subs #4`, then `addv.4s;fmov` @..3440-44). Same op shape
  (add + sub-of-<<3). back-edges -3 from unroll/vec.
- D4: block motion + tail merge (INFERRED compiler layout):
  guarded-memcpy1 region head (265 @1dc40, region 67 incl loop)
  → post-memmove tail (270 @..35ac, region 41); guard pair
  `b.hi+cbz →1db80` → `ccmp;b.ne→..364c` (jumps INTO sibling
  memcpy block = shared tail). cb 5→3.
Immediates: 265's ⊆ 270's; 270-only: 0x370 (D3 const), 0x24/0x3c/0x54
(site-A addr math), 0xaf8 (guard). No lost consts.

## 4. FetchStream — verdict: SAME (rename + rebase)

Counts identical: 56 insns, BB 11, targets 8, back 1, fwd 8, cond 5,
uncond 3, cb 1, terms identical, blocksizes identical, mnemonics
identical, immediates identical ((mn,imm)Δ=0). Only diffs: 3× `bl`
rel-offsets (same callees: memcpy @1baa0/..0e18, memset
@1bae4/..0e5c, HuffmanBufferDecodeIO @1bb20/..0e98). adrp 0 both.

## 5. AppendStream — verdict: SAME (rename + rebase)

Counts identical: 46 insns, BB 12, targets 8,
back 1, fwd 6, cond 2, uncond 2, cb 2, tb 1, ret 2; blocksizes,
mnemonics, immediates all identical. Only diffs: `tbnz` + `bl`
rel-targets (same callees: HuffmanBufferEncodeIO @1e2fc/..3718,
memcpy @1e364/..3780). adrp 0 both.

## 6. scratch_size ×2 — verdict: SAME (both)

decode_scratch: byte-identical `mov w0,#0x10000;ret` (65536 both).
encode_scratch: 14→13 (-1), BB 1=1. Same 4 consts
(0x800000,0x100000,0x4000,0x4ef8c), same cmps (9,1,0).
265: mov+csel+orr+add chain; 270: `orr w,.., #imm` fold + same
csel/add. Same value for all levels (bit-disjoint OR+ADD commute;
chain in report). Pure codegen.

## Unresolved (U1-U7)

- U1: true sizes/contents of rep_distance8 + maxDistance gaps
  (52B/72B, 72B/28B incl padding). Blocks interior-ref reading
  (+0x10/+0x24 encode, +0x14 flush-vec). Byte compare out of scope.
- U2: 270 flush `ldr q @..300370` = compiler const-pool (unnamed,
  INFERRED-likely: feeds mul.4s, no 265 counterpart use) vs Msh
  table content. Needs U1.
- U3: 270 guard-page 0x2618d7af8 unattributed in extraction
  (DATA vmaddrs disagree with code refs; TARGETS LIMIT 1).
  INFERRED GOT stack-guard by prologue/epilogue idiom + chkfail
  pairing; same ×2 placement as 265's 0xd4040 (GOT-confirmed).
- U4: decode carve D1 boundary semantics (48B effective Δ).
  Needs measurement role (black-box accept/reject near limit).
- U5: encode carve D2 — which 4 partitions grew +0x20 and why.
- U6: 270 nm `t` pair at 0x..300268 inside __const = extraction
  artifact (code addrs in const; TARGETS LIMIT noted); ignored.
  Poisons naive nearest-symbol near 0x..300310-33c only.
- U7: flush motion (D4) proven by call-arg idioms, not full CFG
  isomorphism. Residual risk: small logic change hiding in
  rescheduled blocks. Mitigator: no lost immediates, same call
  multiset, same memmove/Append contexts verbatim.
