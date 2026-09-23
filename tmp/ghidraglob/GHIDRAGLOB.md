# GHIDRAGLOB.md — globals/consts/params/structs (Ghidra headless + r2 + lldb)

- status: LIVE. verdict: **GHIDRA-GLOB NEW-FINDINGS (F1–F14)** + NONE-CONFIRMED list + unresolved.
- inputs (Apple binaries only): 27.0 ipsw-extracted `out/libcompression.dylib` 6377472 B
  sha256 `010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3`
  (nm 654, arm64 non-PAC, __text 396484 __const 486961 __cstring 311);
  26.5 sim standalone 961088 B sha256 `5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e`
  (nm 621, arm64 non-PAC, __text 371132 __const 485569 __cstring 311);
  host macOS 27 libcompression via lldb only (no extraction).
- reads: KICKOFF-CLEANROOM.md, docs/03 (full), docs/02 lines 1–1001, docs/10 one window
  (133+166), sibling tmp/ghidraverify/GHIDRAVERIFY.md. No other LZMESH reads. No doc greps.
- method: Ghidra 12.0.4 analyzeHeadless full analysis both binaries + GlobDump.java postScript
  (sigs/refs/listing, NO decompiler output anywhere); r2 6.2.2 byte cross-checks;
  own lldb harness `glob_probe.c`. No commits.

## A. Import + full analysis (task a)

| binary | RC | funcs | bodies (B) | total | insns | vs nm |
|---|---|---|---|---|---|---|
| 27.0 | 0 | 7/7 Msh | 8/3612/224/52/7908/2344/184 | 14332 | 2/903/56/13/1977/586/46 = 3583 | EXACT |
| 26.5 | 0 | 7/7 Pal | 8/3584/224/56/7900/2184/184 | 14140 | 2/896/56/14/1975/546/46 = 3535 | EXACT |

- logs: `logs/10-ghidra-27-glob.log`, `logs/10-ghidra-265-glob.log` (GLOB-DONE both).
- tables: `tables/11-glob-27.txt` (4831 lines), `tables/11-glob-265.txt` (4769).
- calls wrapped in `scripts/run_timeout.py` (no /usr/bin/timeout on macOS). No license hang.
- 7 IMPORTED funcs + 4 IMPORTED table labels per binary; 3 bogus 1-B ANALYSIS `MshCopyFirst16`
  funcs on data labels (27.0, noise); C++ data-symbol names lack Mach-O `_` prefix in 27.0
  extraction (`_ZL…` vs 26.5 `__ZL…`) while C++ code syms keep it — extraction artifact (§B5).

## B. CONST (task b)

### B1. Named tables ×4 — addrs + sizes + values, r2-confirmed, 27.0 ≡ 26.5

| sym (27.0 / 26.5) | addr27 | addr265 | nm span | structural | bytes (hex) |
|---|---|---|---|---|---|
| rep_distance | 25d30033c | 7b46c | +16 | **16 B** (span = struct; Rav-identical) | `001112121414121518121416181a1c1e` |
| rep_distance4 | 25d30034c | 7b47c | +16 | **16 B** | `000506060805060708090a0b0c0d0e0f` |
| rep_distance8 | 25d30035c | 7b48c | +72 / +52 | **16 B** (first 16 stable; tails differ → separate consts) | `00090a090c0a0c0e10090a0b0c0d0e0f` |
| maxDistance | 25d3003a4 | 7b4c0 | +28 / +72 | **28 B = u32[7]** (tighter bound 27.0; 26.5 tail differs) | `{0,0,0,16,65536,1048576,134217728}` |

- stability: first 16/16/16/28 B byte-identical 27.0 vs 26.5 (r2 logs `13-r2-tables-*.txt`).
- Rav copy `_ZL18RavCopyMatchUnsafePhS_j.rep_distance` @25d31f180 +16 =
  `001112121414121518121416181a1c1e` — Msh/LZRAVEN identical (`15-r2-ravrep.txt`).
- rep use (decode, both): `ldrb w,[xTbl,x23]` indexed by match distance, guarded
  `cmp w23,#0xf` (base/8) and `cmp w23,#0x7` (rep4). Sites 27.0: 25d2a0a14/0a20/0a40
  + 25d2a0b80/0b8c/0bac (2 regions × 3 tables). 26.5 adds 2 PARAM-type addr-takes
  (0001b50c/1b7ac, x6=table+w3=4+w4=0x1f setup; same w3/w4 pattern exists 27.0 @0398).
  Exact downstream role of loaded bytes: minor-open (values 0..30, copy-loop remainder path).
- maxDistance use (encode, both): 6 identical triples `sub#8/cmp#6/csel/ldr u32[idx]`.
  Sites 27.0: 25d2a18b8/1b58/2638/28d8/2afc/2bdc.
  Sites 26.5: 0001c53c/c7e4/d2bc/d564/d780/d860.
  Mechanism (F1): len via 8-B word loop (`eor+rbit+clz`, +3/+5 pre-verify → init +11/+13);
  `idx = min(truelen,6)` (the `sub#8` absorbs the +8 loop bias — verified S1 init w8=3/w12=11);
  `cap = maxDistance[idx]`; **reject iff dist >= cap** (`cmp w21,w9; b.cs REJECT`
  @25d2a1b60/64; same shape all 6). So: len 0–2 → cap 0 (never, unreachable: min true 3);
  len 3/4/5 → caps 16/65536/1048576; len ≥ 6 → 134217728 (0x8000000, exclusive).
  MINMATCH9-compatible: this filter gates distance, parser selection minimum lives elsewhere.

### B2. Unnamed consts (no symbol either build)

| id | addr27 | addr265 | bytes | size | refs |
|---|---|---|---|---|---|
| U1 ones | 25d300318 | 7b448 | nine u32 `1` (36 B) | ≥36 B | decode `ldp q0,q1` @25d2a0010 → stage [sp,#0x90]; 265 @0001acb4 |
| U2 ones | 25d300380 | 7b49c | eight u32 `1` +4 zero B (27.0); nine u32 `1` (26.5) | 32–36 B | encode `ldp` @25d2a0fe8 → [sp,#0xb8/#0xc8] + ctx+0xa4/0xb4; 265 @0001bc60 |
| U3 iota | 25d300370 | — (1s, unref) | u32 `{0,1,2,3}` | 16 B | **27.0 flush only** `ldr q2` @25d2a3040 → `mul v1.4S` (F3) |
| U4 bitmask | 25d300310 | n/a | `{1,2,4,8,16,32,64,128}` | 8 B | no Msh ref (context; r2-confirms DATA not cold-code) |

- U1/U2/U3 sit inside rep_distance8's nm span (27.0 +72) — that span is a literal pool,
  not one table (F5). Rep8-tail bytes [16..72) and maxDistance-tail (26.5 [28..72))
  differ per build → build-specific filler, only referenced parts recorded above.
- predecessor symbols: 26.5 `_kCmdLut` ends exactly @7b46c (U1 in its computed span);
  27.0 has no data symbol below 25d30033c (Msh tables first in __const there).

### B3. Black-box const cross-check

| const | verdict | evidence (27.0; 26.5 same unless noted) |
|---|---|---|
| C=0x5D97CB4C1DB10000 | CONFIRMED, 1 build + 2 muls | x16: `mov #0x1db10000` @127c + `movk cb4c<<32` @1280 + `movk 5d97<<48` @1284; `mul` @1288/12ac + `lsr x25` |
| C'=0x995D97CB4C1DB100 (C-fam) | NEW (F2), 4 builds + 7 muls | x7: `mov b100` + `4c1d<<16/97cb<<32/995d<<48`; muls @17ac/180c/1c5c/252c/258c/29ec/2a48. Low56 = C>>8 low56; top byte 0x99 (relation open) |
| C<<8=0x97CB4C1DB1000000 | NEW (F2), 3 builds + 6 muls | x30 (LR as GPR!): `mov b1000000` + `4c1d<<32/97cb<<48`; muls @17b4/1800/2534/2580/29f4/2a3c |
| C32=0x3779B100 | NEW (F2), 3 builds (27.0) / 4 (26.5) + 6 muls both | `mov b100`+`movk 3779<<16`; `mul w`+`lsr #0x14` (12-bit idx → 4K table @x4). Extra 26.5 build = remat noise (same 6 use shapes) |
| hb (hash_bits) | CONFIRMED formula | w22 = min((w5<9)?18:21, 36−clz(w3+1)) @1014–1038; x25 = 64−w22 @10c0–10c4. 26.5 same (@bc64–bc98) |
| 16384 / 0x4000 | CONFIRMED ×5+ | scratch-size term (ea8/265 bb40); encode @1004 (sp cap), @1084 (bzero len), @2c9c (ccmp cap); `movi #0x40,LSL#8` @100c; toks partition 0x4000 (live) |
| 32768 | via mechanism (no literal) | budget `lsl #1` doubling 0x4000→0x8000→cap (no 0x8000 imm in span; swept) |
| 62448 / 0xF3F0 | CONFIRMED | flush `mov #0xf3f0` @35b4; `min(budget<<1, 0xf3f0)` @35b8–35c4; store pair @35d8. 26.5 @1dc50 |
| 0xF40 | CONFIRMED | flush `(sum + 5×dist_count)>>4 > 0xf40 → reject` @2ec0–2ed8 (×5 = +0x70 dist_count). 26.5 @1db58 |
| 39 / 0x27 | CONFIRMED ×3 | encode `cmp #0x27` @1ba8/2928/2c98. 26.5 @c834/d5b4/d91c |
| 257 / 0x101 | NOT FOUND (open) | zero hits in 7 funcs (Ghidra) + both Huffman helpers full-range (r2 pd 872/516 B) both builds |
| tok/len 16384 caps | CONFIRMED | 0x4000 init @1008 ([sp,#0x10c]); 39+0x4000 ccmp/csel @2c98–2ca4; toks buf partition 0x4000 live; bzero(buf,0x4000) @1088 |
| MAX 0x7fffffff | CONFIRMED | encode `mov` @f14 + `min(x1,MAX)` @f18–1c; `lsr x3,#31` input guard @edc–e8; decode `(x3\|x1)>>31` guard @ffdc–ffe4 |
| 0x100000/0x800000 | CONFIRMED (hash B) | scratch formula or-terms (ebc/ec0; 265 bb30/bb34); = 4×2^18 / 4×2^21 |
| 18 / 21 | CONFIRMED | `mov #0x15/#0x12` @1014/1018 (+cmp w5,#9). 26.5 @bc64/bc68 (w10/w13) |
| 0x2156c | OPEN (role) | encode `mov 0x156c`+`movk 2<<16` @f64–68 → [sp,#0x68]; 136556, unconsumed-in-window |
| 0x1f / 0x7 / bit31 | CONFIRMED | len_limit 31 `mov #0x1f` @039c; token `and #0x7` (many); MAX-bit `tbnz #0x1f` (decode); err-bit31 rets |
| 0x100 flush cmp | OPEN (role) | `cmp w11,#0x100` @2f30, single; context = vector-loop region |

### B4. Calls out (29 total, identical counts + target classes both builds)

| caller | target | n | sites 27.0 |
|---|---|---|---|
| decode | FetchStream (in-span) | 4 | 031c/33c/35c/37c (lits/toks/lens/dists) |
| decode | memcpy | 2 | 0214/0b10 |
| decode | __stack_chk_fail | 1 | 0dc4 |
| encode | memcpy | 4 | 11e8/2004/2350/2d5c |
| encode | bzero | 2 | 1088 (buf,0x4000) / 10a8 (x23, 4<<hb) |
| encode | Flush (in-span) | 2 | 2cbc (x1=w9+w8) / 2ce4 (x1=x3) |
| flush | AppendStream (in-span) | 4 | 30e8/3100/311c/3134 (lits/toks/lens/dists) |
| flush | memcpy | 3 | 35ac/3650/36dc |
| flush | memmove | 1 | 34d8 |
| flush | __stack_chk_fail | 1 | 36e4 |
| Fetch | HuffmanBufferDecodeIO @25d2a4d74 | 1 | 0e98 |
| Fetch | memcpy / memset | 1/1 | 0e18 (RAW) / 0e5c (REPEAT) |
| Append | HuffmanBufferEncodeIO @25d2a37a0 | 1 | 3718 |
| Append | memcpy | 1 | 3780 (RAW fallback) |
| scratch ×2 | — (leaf) | 0 | — |

- no malloc/free anywhere in span (scratch caller-provided; dispatcher allocs/frees — lldb §C).
- Fetch mode wiring: w4==0 → memcpy, ==1 → memset (REPEAT = const fill), ==2 → DecodeIO.
- Append returns mode: EncodeIO bit31 → memcpy path → 0 (RAW); EncodeIO 0 → 2 (HUFFMAN);
  single-distinct → strb path → 1 (REPEAT). Modes packed `m1\|m2<<3\|m3<<6\|m4<<9`
  (@3104/336c/33d0) into footer flags (§D).

### B5. Ref census + extraction artifacts

- 27.0: 1057 Ghidra refs = 539 stack + 472 in-span + 23 __const + 19 stub/other-text + 4 bogus.
- 26.5: 1028 refs = 518 stack + 476 in-span + 24 __const + 4 GOT (stack_chk_guard, CORRECT)
  + 4 EXTERNAL + 17 stubs (classifier-range artifact only).
- bogus 27.0 `2618d7af8` READ ×4 (decode prologue @ffd0 + epilogue @0d70, flush @2dec/2f80)
  = `___stack_chk_guard` via missing `__got` (27.0 extraction `__got: 0`; 26.5 has it).
  F2-style ipsw-rebuild artifact; code/const clean. (`14-analyze-*.txt`.)
- C++ data-sym underscore loss (27.0 `_ZL…` vs 26.5 `__ZL…`, §A) — cosmetic, addrs unaffected.
- `cold.2` nm-span (+212) overruns the __text/__const boundary (@…310); true code ends ≤…310
  (r2 disassembles …310+ as DATA; U4/U1 live there). Upper-bound artifact, not overlap.

## C. TYPE — param recovery per function (task c)

- Ghidra: all 7 = `undefined f(void)`, cc=unknown, 0 params. **Type recovery FAILED —
  nothing usable.** Frames: decode 512 / encode 384 / flush 368 / Fetch 32 / Append 48 /
  scratch 0/0. All vars `undefinedN` locals. Manual derivation below, lldb-confirmed.

| # | function | signature (derived + live) | evidence |
|---|---|---|---|
| 1 | msh_decode_scratch_size | `size_t (int level)` — ignores arg, returns 0x10000 | 2 insns `mov w0,#0x10000; ret`; lldb x0=5 |
| 2 | msh_encode_scratch_size | `size_t (int level)` — L0:0x4ef8c L1:0x14ef8c L2–8:0x152f8c L9+:0x852f8c | 13-insn formula (26.5: 14, same values); lldb x0=5; API 1388428 = 0x152f8c |
| 3 | msh_decode_buffer | `size_t (dst, dst_len, src, src_len, scratch)` — 5 args; x5 passed (=5) never read | prologue: sizes check (x3,x1), scratch align (x4), `mov x5,x3` redefines x5 @0020; single ret @0da0; lldb x0=dec x1=0x10000 x2=enc x3=0x1b x4=scratch x5=5 |
| 4 | msh_encode_buffer | `size_t (dst, dst_cap, src, src_len, scratch, level)` — 6 args | prologue: `min(x1,MAX)`, x4 align32, `cmp w5,#9` @101c, x19=sp+0x38 ctx; lldb x0=enc x1=0x20000 x2=in x3=0x10000 x4=scratch x5=5 |
| 5 | MshDecoderFetchStream | `int (ctx, lanes, dst, count, mode)` — 0 ok / −1 fail (callers test bit31) | full 56-insn listing: mode→memcpy/memset/DecodeIO; ctx=x0 fields +0x50–0x70; lldb 4 hits (counts 1,1,5,0 × modes 1,1,0,0) |
| 6 | MshEncoderAppendStream | `int (ctx, lanes, src, count)` — returns mode 0/1/2 (RAW/REPEAT/HUFFMAN) | full 46-insn listing; x1 passthrough; lldb 4 hits (counts 1,1,5,0); modes observed decode-side 1,1,0,0 |
| 7 | MshEncoderFlush | `int (ctx, flush_len)` — bit31 = err | prologue x19=x0, x20=x1; lldb x0=stack-ctx x1=0x10000; static 2 sites, 1 live hit (single-block input) |

- lldb (own `glob_probe.c`, host arm64e, launched-slide stable 0x19630…):
  stops: decode_scratch 0x19630dbd8 / encode_scratch 0x19630eb0c (×2: probe + dispatcher
  internal) / encode 0x19630eb40 / flush 0x196310a9c (bt: encode+7808) / decode 0x19630dbe0 /
  Fetch 0x19630ea28 (×4) / Append 0x196311440 (×4). Logs `23/24/25-lldb-*.txt`.
- dispatcher (F14): `0xE00`-family gate = bitmask `0x223` (bits 0,1,5,9 → 0xE00/1/5/9);
  impls called with `and w5,w26,#0xff` (= level byte 5); NULL scratch → dispatcher
  mallocs (scratch_size) + frees post-call (bl pair @+944/+956).
- note: host lldb resolves Msh locals by name (pre-run `image lookup` works) — the
  "54 exports" limit binds extraction, not live debugging.

## D. STRUCT — field maps with offsets (task d)

### D1. Encode stack ctx @x19 = sp+0x38 (220 B used of 328; alias: ctx+off = sp+0x38+off)

| off | width | RW | role (evidence) |
|---|---|---|---|
| +0x08 | w | R | unknown scalar |
| +0x10 | x | R ×3 | out-block base (footer dest base @3668; `add x8,w9` + strh footer @3690–36b4) |
| +0x18 | w | RW | encoded block length (`str w12=off+10` @3670; bounds vs +0x1c) |
| +0x1c | w | R | block-length limit |
| +0x28 | x | R ×4 | lane/bitstream state ptr (Append x1 = sp+0x20 staging, separate) |
| +0x30 | w | R | unknown scalar |
| +0x38/+0x40 | x/w | R/RW | LITERALS ptr + count (Append s1 src @30dc; len @2eb8; footer+6 @36a8) |
| +0x48/+0x50 | x/w | R/RW | LENGTHS ptr + count (Append s3 @310c/3110; footer+4 @36a0) |
| +0x58/+0x60 | x/w | R/RW | TOKENS ptr + count (Append s2 @30f0/30f4; footer+2 @3698) |
| +0x68/+0x70 | x/w | R/RW | DISTANCES ptr + count (Append s4 @3124/3128; footer+8 @36b0; ×5 term @2ec4–2ecc) |
| +0x78 | x | R | unknown ptr |
| +0x80–0x8f | q | R | recent-distances vector area (`ldp q1,q0,[x19,#0x80]` @36b8; 4-B-shifted `stur` @0x84 = move-to-front by one u32 — hypothesis, structural) |
| +0x90/+0xa0 | w | RW | unknown scalars (block state; +0xa0→+0xc4 shuffle @36c0–36c4) |
| +0xa4–0xb3 | 16 B | vec-RW | ones init (U2 `ldp` staged @0ffc) → per-block vector state (`ldur/stur q` @36b8–36c8 swap with +0x80 area) |
| +0xb4–0xc3 | 16 B | vec-RW | ones init, same |
| +0xc4 | w | RW | unknown scalar |
| +0xc8 | w | RW | BUDGET doubling state (init 0x4000 via `str d0,[sp,#0x100]` @1010; `min(<<1,0xf3f0)` @35b8–35c4) |
| +0xcc | w | RW | budget copy / parse-stop limit (init 0x4000; read ×5; parse reads via sp+0x104) |
| +0xd0 | w | RW | block counter-ish (w20 shuffle @35e0) |
| +0xd4 | w | W | per-block limit (init 0x4000 @1008; `stp` @35e4) |
| +0xd8 | w | RW | unknown scalar |

- init (encode): `stur q0` zeros +0x88–0xd7, then U2 ones → +0xa4–0xc3, (0x4000,0x4000) → +0xc8/+0xcc.
- Append call order (flush): s1 lits (+0x38) / s2 toks (+0x58) / s3 lens (+0x48) / s4 dists (+0x68).
- footer writes: `strh` flags/+2/+4/+6/+8 @3694–36b4; header `sturh footer_off,[x4,#7]` @3664.
- full 69-access census: `tables/15-x19-flush.txt`; encode init-only 7: `tables/15-x19-encode.txt`.

### D2. Decode stack ctx @sp+0x90 (Fetch x0; ones-staged)

| off (ctx+; abs sp+) | width | role |
|---|---|---|
| +0x00–0x1F (+0x90) | 8×u32 | ones init (U1 `ldp` @0010 → `stp [sp,#0x90]`) |
| +0x50 (+0xE0) | x | byte_region base (`ldr` + cursor → memcpy src @0e04–0e0c) |
| +0x58 (+0xE8) | w | byte_region cursor (RW: bounds-checked += len @0e20–0e28) |
| +0x5c (+0xEC) | w | huffman-mode gate (== +0x68 check @0e6c–0e74) |
| +0x60 (+0xF0) | x | lanes/state ptr → DecodeIO x4 |
| +0x68 (+0xF8) | w | byte_region limit |
| +0x6c (+0xFC) | w | lanes/state flags → DecodeIO w5 |
| +0x70 (+0x100) | x | lanes ptr → DecodeIO x0 |

- Fetch calls (decode): x0=sp+0x90, x1=x29−0xE0 (lane state), x2=dstbuf (scratch),
  w3=count (footer ldrh +6/+2/+4/+8), w4=mode (flags `&7` / `ubfx 3,6,9`) — order
  lits/toks/lens/dists @031c/33c/35c/37c; bit31-tested rets. Log `20-ctx-fetchcalls.txt`.

### D3. Scratch layouts (live: 64 K 'A' → 27-B 1-token block, counts 1,1,5,0)

- decode scratch (65536): substream bufs 32-B-aligned from +0, order
  dists/dist_syms/lens/lits/toks (empty = 0 B): lens@+0x0, lits@+0x20, toks@+0x40
  (Fetch x2: 0x767c800020/…40/…00/…00, run1). Buf order/rounding matches S4.2.e shape;
  Huffman-space offset not live-confirmed (no HUFFMAN-mode substream in this input).
- encode scratch (1388428 = 0x152f8c): substream SRC bufs (Append x2, run3, base 0x760e800000):
  lits@+0x2200, toks@+0x11800 (partition 0x4000), lens@+0x15800 (partition 0x4020),
  dists@+0x19820. Pre-buf header 0x2200; hash-table region = 0x100000 (hb≤18) / 0x800000
  (hb 19–21) per scratch formula + `bzero(x23, 4<<hb)` @10a0–10a8 (boundary offsets open).
- params flow: `hash_bits` w22 → table index shifts; `x4` scratch aligned +32 in both
  entry funcs (`(x4+0x1f)&~0x1f`).

## E. Verdict

**GHIDRA-GLOB: NEW-FINDINGS F1–F14** (each: addr + bytes + transcript above).

- F1 maxDistance u32[7] = {0,0,0,16,65536,1048576,134217728} + inlined filter
  (reject iff dist ≥ cap[min(truelen,6)], 6 sites, eor/rbit/clz len, +11/+13 inits).
- F2 hash quartet: C 0x5D97CB4C1DB10000 (x16, 2 muls) + C' 0x995D97CB4C1DB100 (x7, 7)
  + C<<8 0x97CB4C1DB1000000 (x30-as-GPR, 6) + C32 0x3779B100 (w, 6; lsr#20 → 4 K table)
  + hb = min(cap, 36−clz(size+1)), x25 = 64−hb.
- F3 27.0 flush NEON-ized vs 26.5 scalar (1 movi): iota {0,1,2,3} @25d300370 + vector
  block (own ctx: mul @3044, st1/dup/add loop @30b0–3134; range consistent with sibling
  SIMD census); +40 insns / +160 B flush delta core.
- F4 rep_distance bytes 27.0 ≡ 26.5 ≡ LZRAVEN copy (@25d31f180), all r2-confirmed.
- F5 rep_distance8 structural = 16 B (nm spans +72/+52 are literal pool; tails differ).
- F6 unlabeled ones-runs U1/U2 (ldp-staged init vectors) + bitmask U4; no symbols either build.
- F7 budget machine: vec-init (0x4000,0x4000) @1010 → `min(<<1,0xf3f0)` @35b8 → `stp` @35d8;
  reject `(sum+5×dists)>>4 > 0xf40` @2ed0–2ed8.
- F8 scratch: decode const 0x10000; encode 4-level {0x4ef8c,0x14ef8c,0x152f8c,0x852f8c}
  (same values, 13 vs 14 insns); bzero (16 K buf + 4<<hb hash table).
- F9 substream/mode/footer wiring: Fetch modes from flags ubfx 0/3/6/9; Append returns
  0/1/2 packed <<0/3/6/9; counts footer order +2/+4/+6/+8 = toks/lens/lits/dists;
  ctx pairs (0x38,0x48,0x58,0x68)+(counts); REPEAT = memset (const fill).
- F10 all-7 signatures (Ghidra gave void×7; derived + lldb §C).
- F11 call graph: 29 calls, Fetch×4/Append×4/Flush×2, zero malloc/free in span.
- F12 LR-as-GPR (x30 const, saved via x27/x22 across bls) + x7/x30/x6 preservation
  across Flush (@2cb0–2cc8).
- F13 27.0 extraction artifacts: GOT-less canary ref, C++-underscore loss, cold-span bound.
- F14 dispatcher: 0x223 selector mask, level-byte `and #0xff`, NULL-scratch malloc/free.
- NONE-CONFIRMED (swept, no delta): table bytes (4), hash consts + mul census (7/6/2/6),
  filter triples, budget/b38 consts (0x4000/0xf3f0/0xf40/39/MAX/18/21), call counts,
  footer/mode values, scratch values, frame sizes (exc. noted deltas), w24 remat (4 vs 3
  builds, identical 6 uses — codegen noise).
- build deltas (26.5→27.0): +192 B total = +28 decode (table-site refactor, +7i)
  −4 encode_scratch (56→52 B, 14→13i, same values) +8 encode (+2i) +160 flush (NEON, +40i);
  Fetch/Append/scratch-decode same. Only behavioral const delta: U3 iota use (27.0-only).
- UNRESOLVED: (1) 257 — no 0x101/#257 in span + Huffman helpers full-sweep, both builds;
  (2) 0x2156c const role (@f64–68 → [sp,#0x68]); (3) rep-byte exact semantic role
  (consumer downstream of ldrb sites); (4) flush dual-site roles (1 live hit);
  (5) encode-scratch hash/buf boundary + header-0x2200 contents; (6) bzero#1 buf identity
  ([sp,#0x10], presumed toks buf by 0x4000 size); (7) ctx minors +0x08/+0x1c/+0x30/+0x78/
  +0xd4/+0xd8/+0x90/+0xc4 roles; (8) flush `cmp #0x100` @2f30 role; (9) C' top-byte 0x99
  relation (low56 = C>>8); (10) lens partition 0x4020 (+0x20 vs toks 0x4000).

### Transcripts (all under tmp/ghidraglob/)

- `tables/11-glob-27.txt`, `tables/11-glob-265.txt` (Ghidra dumps, GLOB-DONE both).
- `tables/12-symsizes-*.txt` (own nm next-symbol sizes), `tables/14-analyze-*.txt`
  (ref classes/datarefs/census/movk), `tables/15-x19-*.txt` (ctx field census).
- `logs/01-…-27.txt` (nm/file/size), `logs/02-…` (26.5 verify + bounds both),
  `logs/10-ghidra-*-glob.log` (import+analyze), `logs/13/15-r2-*.txt` (r2 const dumps),
  `logs/16/17/18/19/20/21-ctx-*.txt` (insn contexts), `logs/22-lldb-dispatch.txt`,
  `logs/23/24/25-lldb-*.txt` (entry regs/appends/scratch).
- `scripts/GlobDump.java`, `glob_analyze.py` (fixed), `glob_bounds.py`, `glob_ctx.py`,
  `run_timeout.py`; `glob_probe.c` + binary + `lldb_trace*.cmds`.
- `glob27-proj/`, `glob265-proj/` (Ghidra projects).
- no decompiler output stored; no Apple bytes redistributed (addrs + short const hex only).

ghidra-glob end. 2026-09-17. No commits (per brief).
