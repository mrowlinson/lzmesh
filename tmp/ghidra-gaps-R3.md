# ghidra-gaps-R3 — O1 narrowed (blocked-on-O3 + intent); O3/O4 dump lists refined (27.0 addrs)

- status: GAP-ATTACK-FLUSH. no fresh Ghidra runs (no project/dylib).
  gaps-R2 + all 9 priors re-read first (gaps-R1, lazy-R2, window-R1,
  hash-R1, L9-R1, emit-R1, rep-R1, L0-R1, L1L5-R1). every new claim
  re-derived FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/ (14-encdecomp-270.txt = D:nnn,
  13-enclist-270.txt = E:nnn, 265 mirrors, 20-decomp-diff.txt,
  11-inventory-*.txt). no evidence dirs touched, no .c port sources
  read, no main-LZMESH reads, no ghidradec/ghidraxref reads (out of
  brief scope).
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
- verdict: ledger UNCHANGED at 23 CLOSED + 3 OPEN (of 26). no new
  closes available from transcripts — all three opens attacked
  first-hand to exhaustion this run. new this run: O1 narrowed to
  blocked-on-O3 + residual-intent (with a testable-when-O3-closes
  theory); O3 dump list grows to 4 funcs + Huffman-layer version
  delta found (764B vs 872B); O4 dump list grows to 4 funcs +
  decoder version delta found (3612B/903 vs 3584B/896) +
  oracle-probe viable for the narrow token question. no gap blocks
  encoder reimplementation.

## 0. R2 cite verification (spot-checks, no new errata)

- E4 arithmetic re-verified: (0x2156c-0x20)>>3 = 0x2154c>>3 =
  136524>>3 = 17065 = 0x42A9 ✓ (G:69's 0x42ac stays a slip).
- R2-O3 cites verified: inventory-270:19 (_HuffmanBufferEncodeIO
  872B) ✓, EXTRA :554/:555/:556/:557 (EncodeIO/CountsCreate/
  CreateTree/EncodeWithLenghts) ✓.
- R2-O4 cites verified: inventory-270:13/14 (decode_buffer 3612B /
  FetchStream 224B) ✓, :23 (DecodeIO 516B) ✓, :544 (MSH
  FetchStream callees incl _HuffmanBufferDecodeIO@25d2a4d74) ✓.
- R2-P1/O2 closes not re-derived (carried); nothing this run
  disturbs them.

## 1. O1. budget-0x28 floor — STILL OPEN, narrowed (blocked-on-O3 + intent)

### 1.1 Cross-version lock (new): deliberate constant, replicate exactly

- 265 floor asm mirrors 270 exactly: 265-E:1922 @1d91c
  `cmp w10,#0x27` (opcode 5f9d0071) vs 270-E:1923 @2c98 same
  opcode; same surrounding idiom both (ccmp maxcount vs 0x4000,
  csel cc → contribution 0, `add x0,sp,#0x38` state arg,
  `add w1,w9,w8` flush arg, `bl Flush`): 265-E:1916-1936 vs
  270-E:1916-1942.
- decomp-diff hunk (20-decomp-diff.txt:593/603): M-side vs P-side
  `if (iStack_7c < 0x28 || 0x3fff < uVarN)` — var rename ONLY
  (uVar17 vs uVar15), same ops. 265-D:494 confirms.
- exhaustive `cmp #0x27` census, encoder span: EXACTLY 3 sites
  both versions — 270-E:839 (@1ba8 L5 40-gate), E:1703 (@2928 L9
  40-gate), E:1923 (@2c98 floor); 265-E:840/1704/1922 same
  opcodes. no other 40-valued immediate in any unit anywhere in
  either enclist (remaining `#0x28` hits are all sp/x19 struct
  offsets, disjoint). the two matchlen gates share a unit
  (matchlen); the floor is the LONE byte-count 40.

### 1.2 Mechanism closed, rationale narrowed (new)

- mechanism (closed, carried + extended): floor fires only when
  budget is nearly exhausted (budget starts 0x4000, decremented
  per take; D:491-494 `budget < 0x28 → contribution 0` ⇒ param_2
  = litpos ⇒ empty trailing-lit; R2's doubling-ratchet progress
  argument stands). i.e. it vetoes degenerate ~empty blocks.
- rationale narrowed this run: the leading theory (R1: min
  compressed-block span vs framing overhead) is currently
  UNTESTABLE — minimum compressed-block size cannot be computed
  because per-stream Huffman tree cost lives inside O3's
  _HuffmanBufferEncodeIO (tree format/counts unknown; encoder
  side contributes 9B header + 10B mode/counts + ≥1 stream byte
  per emit-R1 §2-§3, but the Huffman layer's per-stream overhead
  is the dominant unknown). ⇒ O1-rationale is DOWNSTREAM of O3:
  once O3 closes, the theory becomes checkable (is 40 ≈ k ×
  min-block-overhead for small integer k?); the residual "why
  exactly 40" then remains pure design intent.
- needs: (a) O3's dump first (fresh-Ghidra, same as §2), then
  (b) intent judgment (UNKNOWABLE from any artifact — no
  comments, no alternate values, no intent evidence in any
  transcript). oracle-probes cannot reveal intent. NO behavioral
  uncertainty: value flow + mirror + mechanism fully closed;
  porters replicate `budget < 0x28 → contribution 0` exactly.

## 2. O3. Huffman payload — STILL OPEN, needs FRESH GHIDRA DUMP (4 funcs × 2 versions)

### 2.1 Absence re-confirmed first-hand (both versions)

- transcript holds exactly 4 DECOMPs (D:1/35/1765/2276); sole
  Huffman token in 270 decomp = call ref D:2300
  `iVar3 = _HuffmanBufferEncodeIO` (265-D:2266 same). zero body
  lines in either decomp file.
- enclist: unknown starts EXACTLY at the call — AppendStream body
  fully present (E:3077-3125 incl entry `cbz w3` E:3077 @36e8),
  single Huffman edge E:3089 @3718 `bl 0x25d2a37a0` (opcode
  22000094). nothing past the bl in any transcript.

### 2.2 Dump target list REFINED: 4 funcs (R2 named 3)

- _HuffmanBufferEncodeIO @25d2a37a0 872B (inv270:19, EXTRA :554).
- _CountsCreateWithBuffer @25d2a3b08 384B (inv270:20, EXTRA :555)
  — NEW vs R2: in-span EXTRA, directly adjacent (ends where
  CreateTree begins), callee of the Huffman layer; part of the
  full payload path (counts construction).
- _HuffmanCreateTreeWithCounts @25d2a3c88 1556B (inv270:21).
- _HuffmanBufferEncodeWithLenghts @25d2a429c 2776B (inv270:22).
- 265 mirrors (inv265:153/154/155/156): EncodeIO @0001e384,
  CountsCreate @0001e680, CreateTree @0001e800,
  EncodeWithLenghts @0001ee14.

### 2.3 NEW: Huffman layer CHANGED 26.5 → 27.0 (dump BOTH versions)

- EncodeIO: 764B (265) vs 872B (270) = +108B. EncodeWithLenghts:
  2660B vs 2776B = +116B. CountsCreate 384 = 384, CreateTree
  1556 = 1556 (same size; content unknown).
- contrast with C2 (encoder span semantically identical across
  versions): the Huffman layer did NOT sit still. payload bytes
  may differ across versions even for identical encoder streams.
  encoder-side contracts (modes/counts/10B header, emit-R1 §2)
  unaffected (call boundary unchanged: AppendStream 184B/46
  insns IDENTICAL both, G:90).
- needs: decompile+list dump of all 4 funcs × both versions from
  the EXISTING Ghidra project (dylib SHAs + acq notes G:§1; dump
  scripts under tmp/ghidraenc/scripts/ + tmp/ghidraprep/) — a
  re-run nobody on this box can do (no project/dylib on hand).
  oracle-probing could only yield black-box I/O pairs, not the
  format/internals — disproportionate, not recommended as the
  close path. transcript-UNCLOSABLE; stays open.

## 3. O4. unreachable tokens / decoder — STILL OPEN, needs FRESH GHIDRA DUMP (4 funcs × 2) or narrow ORACLE-PROBE

### 3.1 Absence re-confirmed first-hand (both versions)

- 270: _msh_decode_buffer @25d29ffac 3612B/903 insns (inv270:13,
  MSH :543) + _MshDecoderFetchStream @25d2a0dc8 224B/56 insns
  (inv270:14, MSH :544, callees incl _HuffmanBufferDecodeIO
  @25d2a4d74) — all IMPORTED, never dumped. zero decoder body
  lines in any transcript (no `decode` token in either decomp
  file outside the call ref class; enclist holds encoder funcs
  only).
- 265 mirrors: _pal_decode_buffer @0001ac50 3584B/896 insns
  (inv265:147, MSH :516) + _PalDecoderFetchStream @0001ba50
  224B/56 insns (inv265:148, MSH :517) → _HuffmanBufferDecodeIO
  @0001f878 516B (inv265:157).

### 3.2 Dump list + version delta (new)

- full O4 path = 4 funcs: decode_buffer + DecoderFetchStream +
  _HuffmanBufferDecodeIO (516B both versions: inv270:23,
  inv265:157) + _HuffmanBufferDecodeWithLengths (2144B 270
  inv270:24 vs 2132B 265 inv265:158 — also differs).
- NEW: decoder changed across versions too — decode_buffer
  3612B/903 insns (270) vs 3584B/896 insns (265): −28B/−7
  insns. dump BOTH versions; do not assume one decoder covers
  both (same lesson as §2.3).
- needs (primary): decoder decompile+list dump from the existing
  Ghidra project (same unavailable re-run as O3).
  transcript-UNCLOSABLE for full decoder RE; stays open.
- needs (secondary, VIABLE for the narrow question): the actual
  O4 gap is narrow — decoder parse behavior on
  encoder-unreachable inputs (token range 0x18-0x1F, (hash,m<min)
  combos). that question does NOT need full decoder RE: a
  black-box decode oracle (crafted inputs → return code / output
  bytes) closes exactly what porters need (accept/reject +
  parse rule). fresh-Ghidra primary, oracle-probe viable
  secondary — the only open item with a non-Ghidra close path.

## 4. Carried closes (23, not re-derived)

- R1 C1-C21 + R2 P1 (stored-gate = lane-capacity const 0x2156c,
  gate always-false, @2f38 = complen>=rawlen target only, lane
  scale 0x42A9) + R2 O2 (uniform litpos += litrun + 2, dead,
  compiler artifact) — full cites in ghidra-gaps-R1.md §1 and
  ghidra-gaps-R2.md §1-§2. R2 errata E1-E5 stand; no further
  errata found this run (§0). no carried close overturned.

## 5. Notes for porters (additive to R2 §5)

- O1 floor: replicate `budget < 0x28 → contribution 0` exactly;
  value is cross-version-locked (same opcode both) and
  mechanism-closed (vetoes degenerate ~empty blocks; progress
  via doubling). residual why-40 awaits O3 + intent — no action.
- O3: encoder-side stream contracts final (emit-R1 §2); Huffman
  payload bytes are version-sensitive (layer changed 26.5→27.0)
  — when O3 dumps land, verify per-version.
- O4: encoder never emits 0x18-0x1F / (hash,m<min); decoder
  behavior on such inputs is the only unknown — probeable
  black-box without waiting for dumps.
- rest per R2 §5 (stored-gate false, lane scale 0x42A9,
  litpos +2 dead, init words all-ones, x6 lifecycle).
