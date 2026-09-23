# EQUIVDIFF.md — SIMD-idiom scalar-equivalence differential (host macOS 27.0)

Target: host `/usr/lib/libcompression.dylib` via own harness (lldb in-process only).
Host build: macOS 27.0 26A428 arm64e [MEASURED sw_vers/uname].
Msh funcs (host file addrs [MEASURED syms.log via lldb image lookup]):
decode-scratch 0x191751bd8+8, decode 0x191751be0+0xE48, fetch 0x191752a28+0xE4,
enc-scratch 0x191752b0c+0x34, encode 0x191752b40+0x1F5C, flush 0x191754a9c+0x9A4,
append 0x191755440+0xC0, encIO 0x191755500, decIO 0x191756bf4.
Sim refs (offsets/shapes): sibling SEMANTICS.md/TBL.md/SIMDCENSUS.md (allowed).
Spec refs: 02 S2-S5 lines 1-1001 (allowed), 03 §7 method (allowed).
Tags: MEASURED/SYMBOL/INFERRED+chain/APPLE-DOC per clause.
Verdicts: EQUIV = observed bytes == own scalar model; DIVERGE = exact-byte mismatch.
Codegen diffs (reg/unroll/incr/callee) noted, not DIVERGE (bytes still match).

## Verdict rollup

IDIOMS=22, EQUIV=22, DIVERGE=0.
Direct-lldb confirms: F1/F2/C1/C2/C3B/C9/RBIT/V1/V2-retained/V3/HD1/HE1/HC/HF/HA (15).
Black-box + census (lldb shape OPEN): C3A/C4A/C4B/C6A/C7A/C8/CRAW-overlap (7, all EQUIV functional).

## Black-box base (all EQUIV)

- 6404/6404 pass [MEASURED probe.log]: SELFTEST 82 (degenerate exact `ff`/`00 01..41 ff`/`00 02..42 ff`
  [02 S2.7], run27 exact 27B [02 S3.13], rbit scalar 64+8+2, fwd-copy 16x48 grid), ROUNDTRIP 6033
  (runs, periods 2/3/4/8/16/64, overlap d1..32 x l2..128 + tails, lit0..40 x m2..40, rbit-k 64,
  random a2..256, small 0..40), UNALIGNED 289 (17x17 src/enc/dst offsets 0..32, no faults).
- selectors accepted: 0xE00/0xE01/0xE05/0xE09 only [MEASURED]; scratch 65536/1388428 [MEASURED,
  matches 03 §7.3]; x5=0xE05 on 4/4 entry hits [MEASURED entry2.log].
- 692 streams walk-exact (WALK_FAIL 0, SUM_MISMATCH 0) [MEASURED walk.log]: 144 raw + 555 comp blocks.
  Modes observed 9 combos incl 0000/0101/0111/0220/1110/2200/2202/2212/2222; each mode 0/1/2 fires
  in each substream position (12/12) [MEASURED]. TRUNC 3/3 -> 0; UNDERSIZED cap100 -> 100 + prefix ok
  [02 S4.5]; CORRUPT 13 zero + 7 len-correct/20 [02 S4.6].
- Footer flips 5/5 [MEASURED flip.c]: T1 Huffman+empty-bs -> 0; T2 mode3 -> 0; T3 mode7-dist -> 0;
  T5 Huffman-count0-dist -> 0; T6 text-mode3 -> 0. T4 flags[15:12]=0xF -> decode OK (10000B match)
  [MEASURED]: OF-03 RESOLVED (ignore, not reject) — for spec writer (no LZMESH write here).

## F — flush 4s block

### F1 lane-init — EQUIV (direct, exact numbers)

- Scalar (own, from prose): u=(E+0x30-0x20)>>3; lane[i].base=i*u; bitpos=base<<3; cap=base+(u-16).
- OBSERVED host (A1/A5 fresh, 4 flushes: text1K/rnd16/run/text50K + 7 multi) [MEASURED lanes.log,
  f2exact*.log]: E+0x30=0x2156C always; u=17065; lanes:
  b0=0 bp0=0 c0=17049; b1=17065 bp136520 c34114; b2=34130 bp273040 c51179;
  b3=51195 bp409560 c68244; b4=68260 bp546080 c85309; b5=85325 bp682600 c102374;
  b6=102390 bp819120 c119439; b7=119455 bp955640 c136504; w0=w1=w5=0 all lanes.
  Matches scalar EXACT (8/8 lanes x4 flushes). Matches SEMANTICS inferred numbers (sim) — two-build
  arithmetic corroboration [INFERRED-strong: sim static + host dynamic agree].
- Static shape host flush+0x280-0x338: dup.4s x3, mul.4s x1, shl.4s x1, add.4s x2, st1.s x4
  [MEASURED flushdiff.log] == sim F1 static (dup3/mul1/shl1/add2/st1.4) [SIMDCENSUS E5].
- Edges: bases 1B-granular (17065 unaligned) [MEASURED]; stores u32/lane+8/12/16 4-aligned
  [INFERRED-strong: SEMANTICS + host mem 4-aligned]; tails none (fixed 8 lanes) [MEASURED];
  overlap none (24B stride disjoint) [MEASURED]; wrap unreachable (vals <2^21; saturating 0 Msh
  both builds [SIMDCENSUS + host census 0]) [INFERRED-strong]; no sat insns [MEASURED].

### F2 lane-sum — EQUIV (direct, 11/11 exact + both branches)

- Scalar: sum=Σ(bitpos-8*base) u32; sum==0 -> skip compaction (cbz taken) else compact.
- OBSERVED host w11 at cbz (flush+0x6e0) vs scalar from 192B lane dump [MEASURED f2exact/fcx]:
  run10K 0==0 taken; text50K 4==4; text1K 498==498; rnd16 22883==22883;
  multi500K 45543/88806/172713/175481/180316/181554/183126 all match. 11/11 exact.
- Static host F2 (+0x670-0x6DC): ld1.s x12, add.4s x2, shl.4s x1, sub.4s x1, addv.4s s0,v0,
  fmov w11,s0, cbz w11 [MEASURED] vs sim ld1 x6/add x1/fmov w8 [SIMDCENSUS/SEMANTICS]:
  codegen DIVERGE (unrolled 2x: 4 vectors v0-v3 vs 2; dest w11 vs w8), semantics EQUIV (sums match).
- A4-pre vs F2-post (text1K): 484 -> 498 (+14 suffix bits, dist n=6) [MEASURED lanes.log].
  All-RAW still writes lanes (text50K sum 4, not 0) [MEASURED] — RAW≠lane-silent (suffix/header?).
- Wrap unreachable (bitpos<2^21, sum<2^25) [INFERRED-strong]; read-only [MEASURED].

## C — copy loops (reference: byte-forward per 02 S4.4.a)

### C1 firstbyte — EQUIV (direct shape + functional)

- Scalar: if written==0 { dst[0]=lit[0]; lit++; written=1; }.
- Host TRIG `strb w9,[x17]` @file 0x19175256c NEXT `mov w25,#1` [MEASURED cshapes.log]
  (sim x16 vs host x17 reg DIVERGE [SEMANTICS-predicted]; semantics EQUIV).
  Fires per stream (2/2 decodes: 'A' then 'T') [MEASURED copyloops.log].
- Functional: all 6033 round-trips + 692 walks pass (firstbyte correct wherever first block
  compressed) [MEASURED]. Byte-aligned always safe [MEASURED]; disjoint (dst vs scratch carve)
  [INFERRED-strong: carve bound-check per SEMANTICS].

### C2 literal bulk 16B — EQUIV (direct shape + functional)

- Scalar: while dst<end { dst[0:16]=lit[0:16]; dst+=16; lit+=16; } (+tail/clamp TBD).
- Host TRIG `str q0,[x0],#0x10` @file 0x191752664 NEXT `cmp x0,x10` [MEASURED cshapes.log]
  (x0=dst cursor; matches sim mnemonic [SEMANTICS C2]).
- Unaligned-safe: 289/289 unaligned (dst+1..32, src+.., no faults) [MEASURED probe.log].
  Apple permits unaligned q loads/stores (fault-free) [INFERRED-strong].
- Tails: lit-run 0..40 + all lengths round-trip [MEASURED]; exact tail/clamp split (16B loop vs
  CLIT memcpy near cap) OPEN (U-next, shape only — bytes EQUIV).

### C3A match prefix site A (x10) — EQUIV (black-box; lldb shape OPEN U1)

- Scalar: overlap-correct 16B prefix (8+1+1+1+4+8 with T-remap; net dst[0:16] byte-forward).
- lldb: A-side (x10) not fired in watched runs (run+text hit B-side) [MEASURED cshapes/steady].
  A/B discriminator unknown (not first-vs-later block: single-block inputs hit B; not small-vs-large
  dist: d45 text hit B-loop x11) [INFERRED-medium]. Multi-block round-trips pass (15-block 500K ok)
  [MEASURED] — A correct on whatever inputs hit it (if any).
- Census: host decode has T-load ldrb shape class (ldrb x36) + 8B/4B/1B stores [MEASURED];
  sim A-addrs in SEMANTICS (0x0a2c..0x0a80). Direct A-shape needs discriminator hunt (U1).

### C3B match prefix site B (x11) — EQUIV (direct shapes + functional)

- Host TRIGs (dist1 run, dst[0..8) watch) [MEASURED cshapes.log]:
  `str x15,[x11]` @0x191752800 (8B+0) NEXT `cmp w23,#7` (T2 gate);
  `strb w16,[x11,#1]` @0x191752824 NEXT `ldrb w16,[x14,#2]`;
  `strb w16,[x11,#2]` @0x19175282c NEXT `ldrb w14,[x14,#3]`;
  `strb w14,[x11,#3]` @0x191752834 NEXT `add x14,x11,#4`;
  `str w14,[x11,#4]` @0x191752844 (4B+4) NEXT `add x14,x11,#8`.
  (+8B at +8 inferred, outside watch [INFERRED-strong: 8+1+1+1+4+8=6-store idiom matches sim].)
- Gates: w23<=7 (T2), w23<=3 (bytes) fire on dist1 [MEASURED]. Overlap-correct bytes (run 10K ok,
  dist1..15 x len2..128 all round-trip) [MEASURED]. T1/T2/T3 values/index-hist OPEN (U11, sibling
  TBL D1-D2 scope; semantics proven without them).

### C4/C7 large-dist single 16B (A x10 / B x11) — EQUIV (black-box; lldb OPEN U2)

- Scalar: dist>=16: dst[0:16]=src[0:16], src=dst-dist (non-overlap: src+16<=dst).
- Black-box: overlap d16..32 x l2..128 + tails all pass [MEASURED probe.log].
  Single-q0 (no writeback) not caught by watches (steady hits were post-inc loop; singles fire at
  short-match path len<17?) [MEASURED cshapes/steady]. Boundary d16 + unaligned-dst covered
  black-box (289 unaligned incl odd offsets) [MEASURED]. Direct shape OPEN (U2).

### C6/C9 overlap 16B loops — C9B EQUIV direct; C6A/C9A/C6B EQUIV black-box (U1/U4)

- Scalar: while dst<end { dst[0:16]=src[0:16]; dst+=16; } forward (overlap-correct for d>=1 given
  prefix handled first 16 + T1-adjusted distance [INFERRED-medium SEMANTICS]).
- Host steady TRIG `str q0,[x11],#0x20` @file 0x1917528e4 NEXT `cmp x11,x10` [MEASURED cshapes.log,
  resolve.log, steady.log]: fires at dst+4096/+9000/+32768 on run+text (B-side x11 loop).
  Incr DIVERGE: host #0x20 (32B post-inc) vs sim #0x10 [SEMANTICS D3-predicted] — codegen (unrolled
  2x? companion store not in watch PCs; loop-body audit 1-2 insns OPEN U4). Semantics EQUIV
  (steady bytes correct: 50K text + 10K run + 500K multi all ok) [MEASURED].
- A-side (x10) + exact end/tail split (loop vs C8) OPEN (U1/U3); lens 17..128 + non-multiples all
  round-trip [MEASURED].

### C8 tail byte loop — EQUIV (black-box; lldb OPEN U3)

- Scalar: while dst<end { *dst=*(dst-dist); dst++; } (reference semantics, exact, no overrun).
- Black-box: every len 2..128 (all remainders mod 16/32) x dist 1..32 round-trips [MEASURED];
  byte-exact tails implied (any tail bug corrupts output; 0 fails/6033).
- lldb: byte tail at match ends not watched (watches at 0/4096/9000/32768; tails at ends) [MEASURED].
  Direct strb-loop shape OPEN (U3; sim addr 0x0c48 in SEMANTICS).

### CRAW raw-block copy — EQUIV (direct callee + functional)

- Scalar: dst[0:n]=src[0:n] (n=min(remaining,decoded_size,cap)).
- Host callee _platform_memmove (libsystem_platform.dylib), trigger-next `str x6,[x3],#8` inside
  memmove reading src+39 [MEASURED resolve.log] vs sim _memcpy [SEMANTICS]: callee DIVERGE
  (memmove overlap-safe; memcpy requires disjoint) [INFERRED-strong]. RAW src (stream) vs dst
  (caller buf) disjoint in tests [MEASURED]; in-place src==dst untested (U8; API contract?).
- 144 raw blocks walk-exact + round-trip [MEASURED walk.log/probe.log]; unaligned src/dst pass
  [MEASURED]; trunc->0, undersized->cap+prefix [MEASURED].

### CLIT literal-run copy — EQUIV (functional; same callee note)

- Scalar: dst[0:n]=lit[0:n] (clamp path near dst cap).
- Disjoint (dst vs scratch literals) -> memcpy/memmove both correct [INFERRED-strong].
  Covered by literal-heavy round-trips + undersized-cap clamp (cap100 prefix ok) [MEASURED].
  Direct bl-target log OPEN (host memmove assumed same stub as CRAW; sim memcpy per SEMANTICS).

## RBIT — match-length ctz x22 — EQUIV (direct 30 chains + scalar 74 + black-box 64)

- Scalar (own): xor=wordA^wordB (nonzero, mismatch path); tz=ctz(xor); extra=tz>>3 (0..7);
  wD=wE+extra; len=wD-8 (=prev+extra).
- Host: 22 rbits, shape identical 5-insn at all sampled (6/6: #1,2,3,20,21,22):
  `eor xA,xB,xC; rbit xA,xA; clz xA,xA; add wD,wE,wA,LSR#3; sub wF,wD,#8`
  [MEASURED fmovrbit.log; regs x8/x9/x11, w8/w11/w14/w21/w27 vary as sim].
  Count 22==22 sim [MEASURED census_host.log vs SIMDCENSUS].
- 30 chains at rbit#1 (encode+0x2f4) via step-inst: xor->ctz->extra->len all ok=True
  [MEASURED rbitlog.log]: extras hist {0:14, 4:7, 5:3, 7:6}; ctz {0,1,2,3,33-36,41-43,61,62,63};
  xor never 0 [MEASURED]; bases w11 {12,236,244,252,260}; lens w27=w8-8 exact.
- Scalar self-test 64/64 single-bit (k=0..63 -> k>>3) + 8/8 byte-boundary + equal->8
  [MEASURED probe.log/scalar_models.py]; black-box rbit-k 64 patterns round-trip [MEASURED].
- DIRECT coverage 4/8 extras (0,4,5,7); 1,2,3,6 via scalar+black-box (OPEN U5 for direct log at
  other sites/longer run). Bounds-check (no overread <8B remain) per SEMANTICS sampled-4
  [INFERRED-strong]; full-22 audit OPEN (U10-sim; short-remaining round-trips pass black-box).
- Wrap none (64-bit xor/rbit/clz; u32 len<2^31) [INFERRED-strong]; zero-input impossible
  (b.eq loops equal case away) [INFERRED-strong].

## V — const vector loads

### V1 decode 32B ones — EQUIV (direct, 4/4)

- OBSERVED S+0x00-0x1F = [1,1,1,1,1,1,1,1] (u32) at F1 on text1K/rnd16/run/text50K
  [MEASURED f2v1.log/f2v1m.log]. Matches TBL V1 (8x u32 1 @0x318) [MEASURED TBL].
- Purpose (S-header ones use) OPEN per SEMANTICS D4 (watchpoint consumers; out of equiv scope —
  bytes EQUIV regardless).

### V2 encode 32B ones — EQUIV (direct retained 12/16 words; 4 transient U6)

- OBSERVED at A1 (E+0x80..0xC3, 17 u32) [MEASURED lanes.log]:
  text1K [1,1,1,1, 86,60,27,37,40, 1,1,1,1,1,1,1,1];
  rnd16 [1,1,1,1, 1688,3251,2528,682,0, 1,1,1,1,1,1,1,1].
  Retained ones: E+0x80 (4x) + E+0xA4-0xC3 (8x) = 12/16 [MEASURED].
  E+0x90-0xA3 (4x+1) overwritten by parse state before A1 (input-dependent values) [MEASURED] —
  init ones transient there (init stores per SEMANTICS V2, then reused as scratch)
  [INFERRED-strong]. Exact overwrite PC OPEN (U6). Const-load EQUIV (ones reach E).

### V3 flush [0,1,2,3] — EQUIV (direct vector reg)

- OBSERVED v2 = {00 00 00 00 01 00 00 00 02 00 00 00 03 00 00 00} = u32 [0,1,2,3] at mul
  (flush+0x290) [MEASURED rbitlog.log register read]. Matches TBL V3 [MEASURED TBL].
  Functional confirm: F1 bases i*u exact (mul consumer correct) [MEASURED lanes.log].

## H — Huffman call regions (all named bps resolve on host)

### HD1 Fetch w4==2 -> DecodeIO — EQUIV (direct args/rets/guards)

- Fires: 5 calls (text1K 1 + rnd16 4) + 32 (multi500K partial) [MEASURED rets2/hcx.log];
  0 calls when no Huffman substream (mini run+text50K) [MEASURED retsmini.log].
- Args (text1K F1): x0=ws(carve-end) x1=lanes(stack) x2=dst(carve) x3=69(count) x4=bitstream-ish
  [MEASURED rets2.log]; x4=0x100051401 vs [S,#0x60]=0x51401 (image_base+off? packing OPEN U7);
  w5 (bitlen) not logged (OPEN U7; [S,#0x6c]=66 logged [MEASURED f2v1.log]).
- Ret: DecodeIO w0=count (69/2125/941/243/916) nonzero=ok -> Fetch w0=0 [MEASURED rets2.log];
  matches SEMANTICS ret map (0->-1 fail, nonzero->0 ok) [INFERRED-strong].
- Guards: w4==0/1 -> memcpy/memset path, no call (6+8 obs) [MEASURED]; empty-bitstream+Huffman
  -> decode 0 (T1 flip) [MEASURED]; Huffman+count0 -> 0 (T5) [MEASURED].

### HE1 Append -> EncodeIO — EQUIV (direct 3-way map closed)

- Map [MEASURED rets2/retsmini.log, 15 calls]:
  EncodeIO 1 (>0) -> Append 1 REPEAT (2x, single-value count1 lit/tok run);
  EncodeIO 0 -> Append 2 HUFFMAN (5x: lit69/tok941/len243/dist916+lit2125);
  EncodeIO -1 (<0) -> Append 0 RAW (8x: count<=10 or Huffman-didn't-pay);
  Append count0 -> NO call, ret 0 (1x A4 run) [MEASURED hcalls/retsmini.log].
  Matches SEMANTICS H-E1 (cbz w3->ret0; 3-way tbnz/cbz) [INFERRED-strong].
- Args: x0=ws(align32 scratch) x1=lanes(Flush stack) x2=bitbuf x3=syms x4=count
  (x3/x4 == Append x2/x3 passthrough verified 15/15) [MEASURED].

### HC encode -> Flush (C1/C2) — EQUIV (direct both sites)

- C1 block-end: 14x, x1=block-end 9876/29068/66210/103753/141008/180313/218872/... (<500000),
  caller file-off +0x... (runtime 0x...0980), x0=E, x3=src_size 0x7A120 [MEASURED hcx.log].
- C2 final: 1x multi (x1=500000) + 4x single-block (x1=1000/5000/10000/50000==src_size),
  caller 0x...09c0 [MEASURED hcx/hcalls/rets2.log]. Ret w0=0 ok 6/6 [MEASURED rets2/retsmini].
- x2/x4 constant across C1s (0x782284eda0/0x7822852da0, scratch ptrs) — not loop-varying here
  [MEASURED]; full U3 (34 bypass addrs) OPEN (SEMANTICS D7; x2-x5 per-visit on other inputs?).

### HF decode -> Fetch x4 — EQUIV (direct 4 sites + args + order + negatives)

- 4 callers runtime 0x...df44/df64/df84/dfa4 (0x20 apart) [MEASURED hcalls/rets2/hcx.log];
  x0=S x1=lanes x2=carve x3=count w4=mode [MEASURED 16+16+33 entries].
- Order/counts: F1 x3=[footer+6]=lit, F2=[+2]=tok, F3=[+4]=len, F4=[+8]=dist
  (run 1/1/5/0; text1K 69/7/11/6; rnd16 2125/941/243/916; text50K 42/2/7/2)
  [MEASURED rets2/hcalls.log]; matches 02 S2.5 footer layout (allowed) [CROSS-CHECK].
- Modes match flags (w4 vs footer): 1100/2000/2222/0000/0101-class all consistent [MEASURED].
  Ret 0 ok 16/16 [MEASURED]. Reserved 3..7 -> decode 0 (T2/T3/T6) [MEASURED].
- F1-x2 (x14-reg vs carve? SEMANTICS D5): x2 logged distinct carve ptrs (0x...020/040/000/060...),
  origin TRACE OPEN (D5; values EQUIV regardless).

### HA Flush -> Append x4 — EQUIV (direct 4 sites + end-to-end flags)

- 4 callers 0x...0df4/0e0c/0e24/0e3c (0x18 apart) [MEASURED]; x0=E x1=lanes x2=ptr x3=count
  [MEASURED 8+8+60 entries]; A1=lit A2=tok A3=len A4=dist by counts (match Fetch x3 decode-side)
  [MEASURED rets2/hcx.log].
- End-to-end ret->flags->w4: Append rets (1,1,0,0)/(2,0,0,0)/(2,2,2,2)/(0,0,0,0) == Fetch w4 same
  stream [MEASURED rets2/retsmini.log] — flags pack m0|m1<<3|m2<<6|m3<<9 correct (direct orr
  PCs per SEMANTICS 0x336c/0x33d0 not re-logged; U4-sim scope).
- Count0->ret0 (RAW empty, 02 S3.2.b) verified A4-run [MEASURED]. A1-x3==[E,#0x40] single-origin
  (SEMANTICS D6/HUFFCALL U2): x3 values logged (69/2125/...); mem-compare OPEN (1 run).

## Host-vs-sim census delta (2nd Apple build cross-check)

Sizes (host file vs sim [MEASURED census_host.log vs SIMDCENSUS]): decode 0xE48 vs 0xE1C (+44);
fetch 0xE4 vs 0xE0 (+4); enc-scratch same 0x34; encode 0x1F5C vs 0x1EE4 (+120);
flush 0x9A4 vs 0x928 (+124); append 0xC0 vs 0xB8 (+8). Order same 7.
Key idiom counts host==sim [MEASURED]: rbit 22, clz 51 (8+33+10, same G64/G32 splits),
movi.2d decode 2/encode 2 (1+1 with #0x40-lsl#8 [MEASURED flushdiff/encode inv]), adrp 9+7+3=19,
dup.4s 3, mul.4s 1, shl.4s 2, sub.4s 1, addv.4s 1, st1.s 4, tbl/tbx 0, crypto 0, cnt 0 (Msh).
Diffs (all codegen, semantics EQUIV): PAC pacibsp/retab/autibsp on host (arm64e) vs ret (arm64)
[MEASURED]; neg x8 replaces 8 sub in decode (net sub-equivalents 44==44) [MEASURED flushdiff];
flush ld1.s 12 vs 6 + add.4s 4 vs 3 (F2 unrolled 2x) + movi.2d 1 vs 2 (2nd zeroing via other)
[MEASURED]; movk +12/bfix x3/cbz-2/subs-3 in encode, ldrb+8/ldr-11/str+5/stur-9 in decode
[MEASURED] (field-width/codegen; T-shapes class present).
Tables: host resolves 7 Msh funcs + 2 HuffmanIO, zero rep_distance/maxDistance/pal (local-data
stripped; funcs global) [MEASURED syms.log] — consistent with 03 §2.3/§4 (host worst target for
tables, fine for code).
Watchpoint-PC semantics: PC stops AFTER trigger insn (loads show next cmp/add; stores likewise);
TRIG shapes read at PC-4 [MEASURED cshapes vs resolve: same PCs, resolve read PC (cmp/add),
cshapes PC-4 (str/strb)].

## Edge tables (condensed; full grids in probe.log/walk.log)

- Unaligned (C1/C2/C3/C4/C6/C9/CRAW): src/enc/dst offsets {0,1,2,3,4,5,6,7,8,9,12,15,16,17,24,31,32}
  17x17=289, all round-trip, 0 faults [MEASURED]. q0 16B + x/w/strb all unaligned-safe on Apple Si.
- Tails (C2/C6/C9/C8): lit-run 0..40, match-len 2..128 all values, dist 1..32; remainders mod 16/32
  all covered; 0 fails [MEASURED]. Exact loop-vs-tail-vs-memcpy split OPEN (shapes only).
- Overlap d<l (C3/C6/C8/C9): d1..32 x l2..128 full grid + tail-flip variants; d1-l100 run, d8-l16
  (T3[8]=16 case), d<=3 byte path, d<=7 T2 path, d<=15 prefix, d16 boundary, d>=17 large — all pass
  [MEASURED]. Byte-forward reference (own scalar_copy) self-tested d1..16 x l1..48 [MEASURED].
- Wrap (F1/F2/RBIT): F1 vals <2^21 (u=17065, bases<=119455, bitpos<=955640, caps<=136504)
  [MEASURED]; F2 sums <=183126 observed (multi) [MEASURED]; u32 wrap unreachable both
  [INFERRED-strong]; RBIT 64-bit, len<2^31 [INFERRED-strong]; saturating/narrowing 0 Msh both
  builds [MEASURED].
- Reversal (RBIT): single-bit k0..63 -> extra k>>3 (64/64 scalar) [MEASURED]; byte-boundary 8/8
  [MEASURED]; live chains ctz {0,1,2,3,33-36,41-43,61,62,63} extras {0,4,5,7} 30/30 exact
  [MEASURED]; high-bit-only -> extra 7, 0xFF..FF^0 -> extra 0 [MEASURED scalar].
- Huffman regions (HD1/HE1/HF/HA/HC): modes 0000..2222 (9 combos, 12/12 substream-mode cells)
  [MEASURED walk.log]; counts 0/1/2/5/6/7/11/42/69/243/916/941/2125 logged live [MEASURED];
  count0->no-call, single-value->REPEAT, <=10->RAW, Huffman-pay->HUFFMAN all fired [MEASURED];
  negatives T1/T2/T3/T5/T6 -> 0, T4 ignore [MEASURED flip]; C1 x1<src x14 + C2 x1==src x5 [MEASURED].

## Unresolved (OPEN; none blocks EQUIV — all functional bytes match)

- U1 C3A/C6A/C9A/C4A x10-side direct shapes + A/B discriminator hunt (B-side done; black-box EQUIV;
  lldb: multi-block + dist/len sweep with x10/x11-discerning watches).
- U2 C4B/C7B single-q0 (no writeback) direct (short-match large-dist watch; black-box EQUIV).
- U3 C8 byte-tail direct (end-of-match watch; all remainders black-box EQUIV).
- U4 C9 #0x20 companion-store audit (1-2 insns before file 0x1917528e4; unroll pairing; functional EQUIV).
- U5 RBIT extras {1,2,3,6} direct (4/8 direct; 8/8 scalar+black-box; longer run/other sites).
- U6 V2 E+0x90-0xA3 overwrite PC (init ones -> parse state before A1; retained 12/16 direct).
- U7 HD1 x4/w5 packing (x4==image_base+[S,#0x60]? w5==[S,#0x6c]? log x5/w5 at DecodeIO entry; 1 run).
- U8 CRAW in-place src==dst overlap (untested; host memmove safe, sim memcpy? needs sim + API contract).
- U9 Sim-side direct re-log (this track lldb host-only; sim numbers via SEMANTICS statics + host
  dynamics agree; full sim dynamic per SEMANTICS OPENs D1-D10 not redone).
- U10 F1 +0/+4/+20 zero-field consumers (zero confirmed 8/8 lanes x4+ flushes; read-watchpoint
  expect 0 hits OPEN per SEMANTICS D8) + rbit 22/22 bounds-audit (sampled shape-identical 6/6).
- U11 T-table bytes/histograms (T1/T2/T3 values, T2[8..15] dead, T3[8]=16 live — sibling TBL D1-D2
  scope; copy-bytes EQUIV without them; T-remap exact needs them).
- U12 HC x2-x5 full U3 (34 bypass addrs; constant here) + HA orr-PCs + HF F1-x2 origin D5 + V1/V2
  consumer purpose D4 (all values EQUIV; origins/purposes residual).

## Evidence files (this dir only; raw logs contain single-mnemonic shapes, no pasted dumps above)

- equivdiff_probe.c/probe.log (6404), walk_modes.c/walk.log (692 streams), flip.c (5/5 + T4),
  scalar_models.py (F1/F2/RBIT/copy/V), hunthuff.c, lldb_mini.c/lldb_huff.c/lldb_rbit.c/lldb_multi.c.
- lldb (all log-only bps/watchpoints, own harness, no DTrace/Frida, no Simulator.app):
  entry2.log (x5), copyloops.log (C1+C3 dist1), steady.log (forward reads + memmove + 1 store PC),
  resolve.log (msh_decode_buffer resolves; _platform_memmove), syms.log (7+2 symbols, no tables),
  census_host.log (914/57/13/2007/617/48 + fams), flushdiff.log (F1/F2 offsets + full invs),
  hcalls.log/hcx.log (F/A/C/H-IO sites+args), rets2.log/retsmini.log (3-way map + DecodeIO ret=count),
  cshapes.log (TRIG PC-4 shapes), lanes.log (F1 lanes + V2 header), f2v1*.log (V1 8x1 + F2),
  f2exact*.log/fcx.log (F2 11/11 exact), fmovrbit.log (F2 tail + rbit 5-insn x6), rbitlog.log
  (30 chains + V3 v2=[0,1,2,3]).
- Scripts: copyloops.py/steady.py/resolve.py/syms.py/census_host.py/flushdiff.py/hcalls.py/rets.py/
  rets2.py/retsmini.py/cshapes.py/lanes.py/f2v1.py/f2v1m.py/f2exact.py/fcx.py/hcx.py/fmovrbit.py/
  rbitlog.py (+entry.lldb/entry2.lldb).
- WALL: read ONLY KICKOFF-CLEANROOM.md, 03-full, 02 lines 1-1001, 10 lines 133-298 (all via
  read_file offset+limit), sibling SEMANTICS.md/TBL.md/SIMDCENSUS.md; no LZMESH-doc search;
  no forbidden contact; writes ONLY this dir; no LZMESH writes; no decompiler output in repo
  (lldb single-mnemonic shapes only, per R3.47 prose+addr discipline).
