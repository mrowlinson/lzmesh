# HUFFCALL — Msh→Huffman call-site analysis (27.0 sim dylib)

Target: `../stage0/libcompression-ios270-sim.dylib` (read-only; own nm/disasm under this dir).
Method: `otool -tvV` full `__text` (99,121 insns), `bl`-target enumeration + enclosing-symbol
attribution + pre-site arg-shape windows. Disassembly stays in this dir; below = structure only
(callers, addrs, arg shapes, immediates). No control-flow transcription (03 §8/§10).
Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC.

## 0. Positive controls (method works)

- `_compression_decode_buffer`: 1 hit in own nm dump [SYMBOL].
- `bl` targets symbolicated lib-wide; numeric-target sweep resolving into Huffman ranges: 0 [MEASURED].
- Non-`bl` transfers to `*Huffman*` names lib-wide: 1 (`0x25d2d4d40 b _BrotliStoreHuffmanTree`,
  Brotli-internal, non-target) [MEASURED].
- `blr` inside all Msh spans: 0 → `bl` enumeration is complete [MEASURED].
- Stubs resolved via otool comments: `0x25d377e54`=_memcpy, `0x25d377e6c`=_memset,
  `0x25d377e60`=_memmove, `0x25d377d7c`=_bzero, `0x25d377d70`=`__stack_chk_fail` [MEASURED].

## 1. Enumeration: Msh → Huffman-family `bl` sites

| # | Caller (single-fn spans, §5) | Site | Target | Count |
|---|---|---|---|---|
| D1 | `_MshDecoderFetchStream` | `0x25d2a0e98` | `_HuffmanBufferDecodeIO` | 1 |
| E1 | `_MshEncoderAppendStream` | `0x25d2a3718` | `_HuffmanBufferEncodeIO` | 1 |
| — | (none) | — | `_HuffmanBufferDecodeWithLengths` direct | 0 |
| — | (none) | — | `_HuffmanBufferEncodeWithLenghts` direct (note typo `Lenghts` in symbol) | 0 |
| — | (none) | — | `_HuffmanCreateTreeWithCounts` direct | 0 |
| — | (none) | — | `_readHuffmanTable` | 0 |
| — | (none) | — | `_ReadHuffmanCode` | 0 |
| — | (none) | — | `_lzx_huffman_*` (4 fns) | 0 |

Zero-count controls (actual callers, proves sweep sensitivity) [all MEASURED caller+addr]:

- `_HuffmanBufferDecodeWithLengths` ← `_HuffmanBufferDecodeIO` ×2 (`0x25d2a4e84`, `0x25d2a4f2c`).
- `_HuffmanBufferEncodeWithLenghts` ← `_HuffmanBufferEncodeIO` ×2 (`0x25d2a39f8`, `0x25d2a3a1c`).
- `_HuffmanCreateTreeWithCounts` ← `_HuffmanBufferEncodeIO` ×2 (`0x25d2a3838`, `0x25d2a3960`).
- `_readHuffmanTable` ← `_zlibDecodeBuffer` (`0x25d2d8b3c`), `_zlibDecodeBufferSafe` (`0x25d2d9498`).
- `_ReadHuffmanCode` ← `_BrotliDecoderDecompressStream` ×3
  (`0x25d2bbf18`, `0x25d2bbf50`, `0x25d2bc194`), `_DecodeContextMap` (`0x25d2bda54`).
- `_lzx_huffman_*` ← `_lzx_decode_buffer` ×9 (`0x25d2dac88`, `0x25d2daca8`, `0x25d2daccc`,
  `0x25d2dacd8`, `0x25d2dad04`, `0x25d2dad18`, `0x25d2dad34`, `0x25d2dad84`, `0x25d2daf74`)
  + lzx-internal ×4 (`0x25d2ac23c`, `0x25d2ac26c`, `0x25d2ac448`, `0x25d2ac5c8`).

Chain links (full Msh-internal fan-out) [MEASURED]:

- dispatcher `_compression_decode_buffer` → `_msh_decode_buffer` ×1 (`0x25d2e9230`).
- dispatcher `_compression_encode_buffer` → `_msh_encode_buffer` ×1 (`0x25d2e8e88`).
- `_msh_decode_buffer` → `_MshDecoderFetchStream` ×4
  (`0x25d2a031c`, `0x25d2a033c`, `0x25d2a035c`, `0x25d2a037c`).
- `_msh_encode_buffer` → `_MshEncoderFlush` ×2 (`0x25d2a2cbc`, `0x25d2a2ce4`).
- `_MshEncoderFlush` → `_MshEncoderAppendStream` ×4
  (`0x25d2a30e8`, `0x25d2a3100`, `0x25d2a311c`, `0x25d2a3134`).
- `_HuffmanBufferEncodeIO` → `_CountsCreateWithBuffer` ×2
  (`0x25d2a37f8` w3=`0x100`, `0x25d2a3914` w3=`0xb`).

Internal signatures (dispatcher arg setup) [MEASURED regs; mapping INFERRED-strong: same 6-reg
shape as public ABI 03 §7.4 + identical sibling-codec (lzvn/brotli/lzbitmap) setup]:

- `_msh_decode_buffer`(x0=dst, x1=dst_size, x2=src, x3=src_size, x4=scratch, w5=level&0xff).
- `_msh_encode_buffer`(same 6).
- `_msh_decode_scratch_size`: `mov w0,#0x10000; ret` = 65536 const [MEASURED].
- `_msh_encode_scratch_size`(w0=level): 0→`0x4EF8C` (323468); 1→1372044; 2..8→1388428;
  ≥9→8728460 [MEASURED arithmetic; level-mapping INFERRED: w0=5 yields documented 1388428].

## 2. Site D1: decode `0x25d2a0e98 → _HuffmanBufferDecodeIO`

Caller `_MshDecoderFetchStream` [SYMBOL]; site on w4==2 path (cold tail after `ret@0x25d2a0e84`,
rejoins shared epilogue `b 0x25d2a0e7c` — single function, §5). Other w4 paths: 0→memcpy
(`0x25d2a0e18`), 1→memset (`0x25d2a0e5c`), else→ret -1 [MEASURED].

Arg shape (pointer-shape only):

- x0 = `[S,#0x70]` — scratch carve-end = Huffman workspace base; ws = `[x0, x0+0xa10)` (§4).
- x1 = entry-x1 passthrough — lane-state, decode STACK `x29-0xe0` (=`sp+0x110`), 128B zeroed
  `0x25d2a0190-0x25d2a019c` (4×32B; stops at canary `[x29,#-0x60]`) [MEASURED].
- x2 = entry-x2 passthrough — carved substream dst (scratch-resident) [MEASURED+chain].
- x3 = entry-x3 passthrough (`mov x3,x19; x19`=entry x3) — footer u16 count [MEASURED].
- x4 = `[S,#0x60]` = src + scalar (bitstream base; SRC-derived, not scratch) [MEASURED+chain].
- w5 = `[S,#0x6c]` (upper32 zero) — bitstream-len scalar [MEASURED].
- Passthrough proof: no x1/x2 writes dominate the `bl` on the w4==2 path (56-insn fn) [INFERRED-strong].
- Ret map: `cmp w0,#0; csetm w0,eq` → 0→-1, nonzero→0 [MEASURED].

S struct = `sp+0x90` (decode stack, 128B). Field init [all MEASURED]:

- S+`0x00-0x1F` = 32B copied from `__const 0x25d300318` (`adrp+ldp q0,q1` `0x25d2a0008-0x25d2a0014`):
  8× u32 `1` (`01 00 00 00` ×8 hexdump). Bytes `[0x25d300310,0x25d30033c)` unattributed;
  first 8B = `01 02 04 08 10 20 40 80`.
- S+`0x50` = entry x2 (src) `@0x25d2a0018`; S+`0x58/0x5C` = scalars `@0x25d2a00b8`;
  S+`0x60` = x9 `@0x25d2a01ac` (x9 = src+scalar, or src+0 if empty bitstream `@0x25d2a01a0-0x25d2a01a8`);
  S+`0x68` = scalar `@0x25d2a00ac`; S+`0x70` = x11 `@0x25d2a0178` (carve end);
  S+`0x6C` = w11 `@0x25d2a0300`.
- Scratch carve: `[sp,#0x78]`=scratch, `[sp,#0x80]`=align32(scratch) `@0x25d2a0030-0x25d2a0038`;
  carve base `[sp,#0x70]` = `(scratch+0x1f)|0x1c` = align32−4; 32B-round bumps (`&~0x1f`);
  distances ×4 (`lsl#2 @0x25d2a0130`); bound check `(end−scratch)+0xa10 ≤ 0x10000`
  `@0x25d2a017c-0x25d2a0188` (`0xa10`=2576, `0x10000`=65536 immediates) [MEASURED].
- Block header reads: `ldurh [x17,#0x5/#0x7]` `@0x25d2a00a4/0x25d2a00b0` (x17 = src+w30 block ptr);
  `decoded_size` = `ldur w11,[x17,#0x1]` `@0x25d2a0084` [MEASURED offsets].

F-sites (decode→FetchStream), uniform shape; x0=S, x1=lanes (all 4) [MEASURED]:

- F1 `0x25d2a031c`: x2=x14-reg, x3=`[footer,#0x6]` (`ldrh @0x25d2a011c`, same x16 as footer ptr),
  w4=flags`[2:0]` (`and #0x7`).
- F2 `0x25d2a033c`: x2=`[sp,#0xb8]`, x3=`[footer,#0x2]`, w4=flags`[5:3]` (`ubfx #3,3`).
- F3 `0x25d2a035c`: x2=`[sp,#0xc0]`, x3=`[footer,#0x4]`, w4=flags`[8:6]` (`ubfx #6,3`).
- F4 `0x25d2a037c`: x2=`[sp,#0xd0]`, x3=`[footer,#0x8]`, w4=flags`[11:9]` (`ubfx #9,3`).
- Count-offset order +6/+2/+4/+8 non-monotonic [MEASURED]. Footer ptr = src+scalar
  (`add x16,x2,w22 @0x25d2a00f4`; memcpy `@0x25d2a0214` on disjoint raw path — no clobber).
- Mode semantics 0/1/2 = memcpy/memset/Huffman shapes [INFERRED-medium from callee shapes].

## 3. Site E1: encode `0x25d2a3718 → _HuffmanBufferEncodeIO`

Caller `_MshEncoderAppendStream` [SYMBOL]; entry `cbz w3`→ret 0; `bl` before first `ret` (solid).
Entry saves x0→x20(E), x2→x19, x3→x21.

Arg shape:

- x0 = `[E,#0x20]` = align32(scratch) (`E+0x20` := x9 `@0x25d2a0f78`;
  x9 = align32(entry-x4) `@0x25d2a0f70-0x25d2a0f74`; x4 intact from entry — zero writes) [MEASURED+chain].
- x1 = entry-x1 passthrough — lane-writer, Flush STACK `sp+0x20` (~`0x120`B NEON-init
  `@0x25d2a305c` loop ×2, `x8+=0x60` to `0xc0`; const q2 = u32 `0,1,2,3` `@__const 0x25d300370`
  hexdumped) [MEASURED].
- x2 = `[E,#0x28]` = scratch carve-top + `0x10000` (round32(prev+`0x10<<12`) `@0x25d2a0fc8-0x25d2a0fd8`) [MEASURED].
- x3 = entry-x2 passthrough = E sub-ptr; x4 = entry-x3 passthrough = E sub-count (w-loads) [MEASURED].
- Ret map (3-way `@0x25d2a371c-0x25d2a3720`): <0→memcpy RAW-copy, ret 0; 0→ret 2; >0→single-byte
  store + `[E,#0x18]` bump, ret 1 [MEASURED]. Mapping ret→mode (0/1/2 ≈ RAW/REPEAT/HUFFMAN)
  [INFERRED-medium: consistent with EncodeIO internal early rets §4].

E struct = `sp+0x38` (encode stack; both C-sites). Field init [all MEASURED]:

- E+`0x00` = entry x2 (src) `@0x25d2a0f50` (x2 intact); E+`0x08` = entry x3 (src_size) `@0x25d2a0f54`;
  E+`0x10` = entry x0 (dst) `@0x25d2a0f58` (x0 intact on success path — `mov w0,#0` only on
  early-ret `@0x25d2a0ee4`); E+`0x1C` = min(entry x1,`0x7fffffff`) `@0x25d2a0f14-0x25d2a0f60`;
  E+`0x30` = `0x2156C` const `@0x25d2a0f64-0x25d2a0f6c`.
- E+`0x20` = align32(scratch) (above); E+`0x38/0x58/0x48/0x68/0x78` = scratch bump-carve ptrs
  (`@0x25d2a0f88/0x25d2a0f98/0x25d2a0fa8/0x25d2a0fb8/0x25d2a0fc4`; gaps `0x221f`-derived,
  `0xF60F`, round32(`0x401F`)=`0x4020`, round32(`0x402F`)=`0x4040`, `0x4020` — all immediates MEASURED);
  E+`0x28` = carve-top+64K (above).
- E+`0x80/0x90/0xA4/0xB4` = 8× u32 `1` from `__const 0x25d300380` (`ldp q0,q1 @0x25d2a0fe8`,
  hexdump: `01 00 00 00` ×8; same bytes as decode template); E+`0x88-0xD7` zeroed first.
- E+`0x18` = runtime counter (stored in Flush `@0x25d2a2ee8/0x25d2a2f68/0x25d2a3590`;
  init `@0x25d2a2d18/0x25d2a2d40/0x25d2a2d78`); E+`0x40/0x50/0x60/0x70` counts (Flush-stored).
- NOTE: Flush-`sp` stores (`@0x25d2a2f18-0x25d2a2f20` etc.) are Flush's own frame, not E.

A-sites (Flush→AppendStream): x0=E, x1=Flush-`sp+0x20` (all 4) [MEASURED]:

- A1 `0x25d2a30e8`: x2=`[E,#0x38]`, x3=`[E,#0x40]` (w-ldr `@0x25d2a2eb8`) [INFERRED-strong:
  sole x3-write in span; A1 reachable only via `0x25d2a3020` entry (the `0x25d2a2fb0` path
  exits back to body `@0x25d2a3014/0x25d2a301c`); residual dominance detail → U2].
- A2 `0x25d2a3100`: x2=`[E,#0x58]`, w3=`[E,#0x60]`; post: `ret1|ret2<<3 → [sp,#0x4]` `@0x25d2a3104`.
- A3 `0x25d2a311c`: x2=`[E,#0x48]`, w3=`[E,#0x50]`; post: ret3→`[sp]`.
- A4 `0x25d2a3134`: x2=`[E,#0x68]`, w3=`[E,#0x70]`; post: 7-ptr store setup (`p+0x4…p+0x1c`).
- Pair order 0x38/0x58/0x48/0x68 non-monotonic [MEASURED].

C-sites (encode→Flush): x0=E both; C1 `0x25d2a2cbc` w1=w9+w8; C2 `0x25d2a2ce4` x1=x3 [MEASURED].
x2/x3/x4/x5 from stack homes `[sp,#0x10/#0x30/#0x18]` (single stores `@0x25d2a104c/0x25d2a1068/0x25d2a106c`:
x10=align(x9), x3=src_size, (x10,x8); reload `@0x25d2a2374-0x25d2a237c`) BUT 34 bypass jumps land
past the reload → loop-carried, path-sensitive → U3 (dynamic confirm).

## 4. Huffman-internal sites (one level down; chain context)

DecodeIO entry map: x24=x0(ws), x23=x1(lanes), x22=x2(dst), x19=x3(count), x21=x4(bitstream),
x20=x5(len); guard `[x1,#0x8]` vs `w5<<3` `@0x25d2a4da4-0x25d2a4dac` [MEASURED].

- W1 `0x25d2a4e84 → DecodeWithLengths`: x0=ws, x1=lanes, x2=ws+`0x810`/`0x910` (csel),
  x3=popcount(bitmap)<<3 (`cnt.8b+addv @0x25d2a4e48-0x25d2a4e58`), x4=bitstream, x5=len,
  x6=`sp+0x1d` (11B meta lengths on DecodeIO STACK — unaligned +29 shape!), w7=`0xb` [MEASURED].
- W2 `0x25d2a4f2c → DecodeWithLengths`: x0=ws, x1=lanes, x2=dst, x3=count, x4=bitstream, x5=len,
  x6=x25=ws+`0x810` (256B lengths in SCRATCH; 192B zero `@0x25d2a4eac-0x25d2a4ec0` + per-set-bit
  group scatter with rbit/clz index math `@0x25d2a4ec4-0x25d2a4efc` — presence noted, no
  transcription), w7=`0x100` [MEASURED].
- Alphabets 11 then 256 [MEASURED immediates; meta/main reading INFERRED-medium].
- ws layout: `[x0,+0x810)` table area; +`0x810`/+`0x910` 256B regions; total `0xa10` = the
  scratch-bound slack [INFERRED-strong: offsets + bound check agree].

EncodeIO entry map [MEASURED `@0x25d2a37c0-0x25d2a37d0`, frame ≥`0x150`]: x20=x4(count),
x21=x3(symbols), x23=x2(`[E,#0x28]` bitbuf), x19=x1(lane-writer), x22=x0(scratch ws).
Counts buf = x24 = scratch+`0x200` (`add @0x25d2a37e4`; u32×256, reused for meta-11).

- T1 `0x25d2a3838 → CreateTree`: x0=x1=ws(scratch), w2=`0x100`, w3=`0xa` (maxlen 10), x4=count.
- T2 `0x25d2a3960 → CreateTree`: x0=ws, x1=`x29-0x70` (11B meta lengths, EncodeIO STACK),
  w2=`0xb`, w3=`0x5` (meta maxlen 5), x4=x25. Degenerate-meta: two 1-bit lengths written
  `@0x25d2a3928-0x25d2a3944` (shape only).
- L1 `0x25d2a39f8 → EncodeWithLenghts`: x0=ws, x1=lanes, x2=x23(bitbuf), x3=x26=scratch+`0x100`
  (`@0x25d2a38d0`), x4=x25 (8×group-count `@0x25d2a38e4`), x5=`x29-0x70` (stack meta), w6=`0xb`.
- L2 `0x25d2a3a1c → EncodeWithLenghts`: x0=ws, x1=lanes, x2=x23, x3=x21(symbols), x4=x20(count),
  x5=x22(scratch), w6=`0x100`.
- Pre-L1 header: 11× 3-bit writes (loop `cmp x9,#0xb @0x25d2a39a4`, `+0x3 @0x25d2a399c`) +
  32-bit group-bitmap write (`+0x20 @0x25d2a39d4`, bitmap w28) into lane-0 bitbuf [MEASURED shape].
- Mode thresholds [MEASURED]: single-symbol (counts[first]==count) → ret 1 `@0x25d2a37fc-0x25d2a380c`;
  `8n ≤ n+73` (`lsl#3` vs `+0x49 @0x25d2a3814-0x25d2a3820`) → RAW path `@0x25d2a3ac8`.
  EncodeIO ret-neg/0/pos ⇒ AppendStream RAW/HUFFMAN/REPEAT [INFERRED-medium, consistent both sides].
- L1/L2 ret check: `cbnz w0 → 0x25d2a3a98` (fail) [MEASURED].

## 5. Single-function spans (attribution exact, no anon fns)

- `_MshDecoderFetchStream` `[0x25d2a0dc8,0x25d2a0ea8)`: ret `@0x25d2a0e84` + cold tail
  `[0x25d2a0e88,0x25d2a0ea8)` holding D1, rejoins epilogue. 1 fn [INFERRED-strong].
- `_MshEncoderFlush` `[0x25d2a2dc0,0x25d2a36e8)`: early ret `@0x25d2a2fac`; bulk body after has
  no prologue/ret of its own; 4 entries from body, 10 back-edges into body
  (to `0x25d2a2e68/0x25d2a2f38/0x25d2a2f74/0x25d2a2f78`); shared `0x170` frame + x19.
  A1–A4 + footer `strh`×5 (`@0x25d2a3698-0x25d2a36b4`, from `[E,#0x60/0x50/0x40/0x70]` — shape
  note, chain context) live here. 1 fn [INFERRED-strong].
- `_msh_decode_buffer`, `_msh_encode_buffer`: early-ret + cold-frag-rejoins-body pattern, same
  verdict. 1 fn each [INFERRED-strong].
- Consequence: enclosing-named-symbol attribution = exact caller for every site in §1.

## 6. Chain verdict (R3.28 runtime-built-table prong — STATIC support, dynamic still required)

Support (all static; R3.28 demands dynamic corroboration before spec ink):

- (a) One Huffman-family entry per direction (D1/E1); zero Msh calls to lzx/readHuffman/zlib/
  Brotli table fns → Msh entropy coding = `HuffmanBuffer*` family only.
- (b) Table-workspace args ARE scratch-resident: decode ws = carve-end + `0xa10`-bounded;
  encode ws = align32(scratch), counts @+`0x200`, group-lengths @+`0x100`.
- (c) Lengths arrays split stack-11B-meta (both directions: decode `sp+0x1d`, encode `x29-0x70`)
  + scratch-256B-main (decode ws+`0x810`, encode scratch+`0x100`/ws) — symmetric two-level build.
- (d) Two levels both sides: w7 = `0xb` then `0x100`; maxlens 10 (main) / 5 (meta) encode-side.
- (e) No `__const` pointer feeds any Huffman arg (const appears only as S/E-header ones-copy +
  NEON lane-index `0,1,2,3`) → tables runtime-built, bitstream read from src, lanes on stack.
- sizes for cross-link: ws `0xa10`=2576, bound `0x10000`=65536, encode tail reserve `0x10000`,
  gaps `0xF60F`/`0x4020`/`0x4040`, thresholds `0x49`=73 and `8n`/`n+73`, maxlens 10/5.

## 7. Unresolved

- U1. VERDICT3 lengths-array link — FORBIDDEN (sibling FINDINGS.md writer-owned; zero contact
  made, none attempted). Substitute: allocation sizes in §6.
- U2. A1-x3 single origin `[E,#0x40]` INFERRED-strong; 1 dynamic run settles
  (break `0x25d2a30e8`, compare x3 vs `[x19,#0x40]`).
- U3. C-site x2–x5 per-visit values — loop-carried, 34 bypass jumps; dynamic.
- U4. Mode-pack completion (`<<6`/`<<9`) addrs downstream of A4 — unrecorded, minor.
- U5. EncodeIO exact RAW-path (negative?) and HUFFMAN-path (0?) return values — inferred from
  AppendStream 3-way only; dynamic.
- U6. Exact ws+`0x810`/`0x910` roles (lengths vs table-A/B) — scratch-dump (§7.6) settles.
- U7. Dispatcher Msh selector gate (which `0xE??` route here) — out of scope, unexamined.
- U8. 26.5 Pal differential — out of scope (brief: 27.0 only).

## 8. Files (this dir only; nothing written elsewhere)

`HUFFCALL.md` (this), `enum.py`, `nm270-hc.txt`, `nm270-hc-an.txt`, `disasm270-hc.txt` (3.5MB),
`fetch_full.txt`, `append_full.txt`, `decscratch_full.txt`, `encscratch_full.txt`, `dec-mid1.txt`,
`dec-mid2.txt`, `site-*.txt` (D1/E1 windows), `win-*.txt` (16 chain-site windows).