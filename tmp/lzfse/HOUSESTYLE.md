# HOUSESTYLE — Apple codec idioms for LZMESH RE (LZFSE house-style read)

Status: partial. LZFSE *source* unfetchable on allowed domains (evidence §0).
Everything below grounded in: developer.apple.com docs (fetched 2026-09-16),
SDK compression.h (Apple-published header), docs/03-clean-room-re.md anchors.
Zero LZFSE source lines read. Zero code copied. Symbols + paraphrase only.
Part A (docs/02) treated as UNPROVEN per brief — not cited anywhere here.

## §0. Source-availability verdict + fetch log

2026-09-16: opensource.apple.com no longer hosts source. Legacy routes dead:
- 1× `GET /` → 200 shell. `GET /releases` → 200 shell, text: source code
  downloadable "from their respective GitHub pages", "Loading Releases..".
- 1× `GET /tarballs/LZFSE/` → 404 "Not Found" (9 B).
- 41× versioned tarballs (`LZFSE-1,2,3,4,202…202.1.2,203…230`) → all 404, 9 B.
- 8× `/source/…` (`LZFSE/`, `LZFSE/LZFSE-<v>/`, `libcompression/`, `xnu/`,
  `lzfse/`, `LibCompression/`) → all 404 shell (6176 B, "can't be found").
- 3× `/api/releases`, `/data/releases.json`, `/releases/macos` → 404 shell.
- 1× `http://…/tarballs/LZFSE/` → 302 → https 404.
- 1× `GET /projects` → 200 (39576 B), featured-projects only, no LZFSE entry.
- Site JS bundle names `github.com/apple-oss-distributions` as content host —
  FORBIDDEN domain under this brief, not contacted.

Fetched OK (developer.apple.com, all 2026-09-16, `.md` endpoints):
- U1 `/documentation/compression.md` (6744 B): framework overview.
- U2 `/documentation/compression/compression_lzfse.md` (3280 B): LZFSE = LZ77
  match finder + FSE (tabled ANS) for literals and match metadata; ratio ≈
  zlib-5 at 2–3× speed; energy-efficient; buffer + stream APIs.
- U3 `/documentation/compression/compression_algorithm.md` (5013 B):
  algorithm-selection hierarchy incl. LZMESH/LZRAVEN/LZBITMAP positioning.
- U4 `/documentation/compression/COMPRESSION_LZMESH.md` (2851 B): APPLE-DOC
  LZMESH (kept OUT of §3 contrast per "03 only" rule; supplement §4).
- U5 `/documentation/compression/COMPRESSION_LZMA.md` (3127 B): level-6
  encoder-only, any-level decoder; buffer + stream.
- U6 `/documentation/compression/compression_encode_buffer(_:_:_:_:_:_:).md`
  (2403 B): 6-arg shape, scratch optional, 0-on-error.
- U7 `/documentation/compression/compression_decode_scratch_buffer_size(_:).md`
  (1481 B): per-algorithm scratch query.
- U8 `/documentation/compression/data_compression_algorithm.md` → 404 page
  (15658 B); bad URL guess, no content. Same 404 class (same byte count):
  paren-less `compression_encode_buffer.md`, `compression_decode_scratch_buffer_size.md`
  guesses; superseded by U6/U7.

Local Apple-published (not web):
- H1 SDK `…/MacOSX.sdk/usr/include/compression.h` (19026 B, mtime Aug 8
  16:34): enum values, LZ4 frame doc, buffer/stream API contracts. Full read.

## §1. lzfse_decode_lmd structure (from allowed materials only)

1a. Confirmed shape (developer doc U2): LZFSE = LZ77-style match finder +
    Finite State Entropy (tabled ANS) encoding literals + match metadata.
    Ratio ≈ zlib level 5, 2–3× faster both directions. No block/magic detail
    in docs.
1b. Entry surface (H1 + U6/U7): enum `COMPRESSION_LZFSE = 0x801`. Buffer API
    6-tuple (dst, dst_size, src, src_size, scratch-or-NULL, algorithm).
    Scratch optional (NULL = self-alloc, perf hit), reusable across serial
    calls. Encode → 0 on error/truncation. Decode → dst_size on truncation
    (NO error signal), 0 on error. Stream API also supported (init/process
    with FINALIZE + STATUS_OK/ERROR/END; END detected from stream content).
1c. In-binary anchors (03 §6.6, §7.7 — symbol refs only): `_lzfse_decode_lmd`
    (the L/M/D decode routine this brief names); `_getDSymbolFromValue.sym`;
    `_kDSymbolVBase`, `_kDSymbolVBits`; `_fse_adjust_freqs`;
    `_FSE_mask_lsb64.mtable`. Structural notes per 03: 4-way split (L-symbol,
    M-symbol, D-symbol, literal streams); distance via VBase+VBits
    (base + extra-bits, prefix-sum-of-powers invariant); FSE decode tables
    sized 1<<L with freq-sum == 1<<L killer test; freq-adjust helper implies
    transmitted/normalized frequency tables.
1d. NOT verified (source blocked, stated nowhere in allowed mats): exact
    `lzfse_decode_lmd` signature; L/M/D stream order and interleave; block
    magic bytes/layout; table-build routine layout; FSE state struct layout;
    decode scratch size. Deliberately absent below — no memory-stated facts.
1e. Closest DOCUMENTED Apple framing idiom (H1, LZ4 section): buffer = block
    sequence + end header; 3 header kinds (compressed / uncompressed / end);
    4-byte ASCII magics (`62 76 34 31`, `62 76 34 2d`, `62 76 34 24`) each
    followed by u32le size fields; "compressed block may reference data from
    the previous block" (cross-block window). Treat as the house template;
    LZFSE/LZMESH instances each need own confirmation.

## §2. RE-usable patterns (prose only, no code)

P1. Enum-encoding idiom. H1 values `0x100,0x101,0x205,0x306,0x702,0x801,
    0xB02,0xD05,0xE05`: high byte = codec family, low byte = level/variant
    (zlib-5 → 0x205, lzma-6 → 0x306). Predicts LZMESH `0xE0x` = level family.
    Use: hunt dispatch table keyed on full enum; expect several `0xE__`
    keys → one decode address.
P2. Generic-entry dispatch. No per-codec public exports; one
    `compression_{en,de}code_buffer` fans out via in-`__AUTH_CONST` table
    (03 §4.2). Use: capture enum→address mapping live in lldb (03 §7.4);
    never trust unrebased pointer dumps (F2).
P3. Three-way block framing. H1 LZ4 + U4 LZMESH both: data blocks (×2 kinds)
    + end marker. Use: expect 3-way tag dispatch at block top; terminator
    check first (cheapest conformance test, 03 §7.8).
P4. 4-byte ASCII magic + u32le sizes. H1 documents `bv41`-family magics with
    trailing le sizes. Use: scan Msh-owned `__const` for 4 printable-ASCII
    bytes adjacent to small ints; pair each magic with its size-field width
    by construction (LZMESH tag/length fields per 03-expected container work).
P5. Split symbol streams. LZFSE house shape = separate literal / L / M / D
    streams (03 §6.6). Use: expect ≥2 distinct input cursors and ≥2 distinct
    output copy loops; count copy sites via output-cursor watchpoint before
    reading any loop body (03 §7.5).
P6. Base + extra-bits distance tables. `_kDSymbolVBase`/`_kDSymbolVBits`
    pattern: parallel base/extra arrays, successive base deltas all pow2 and
    non-decreasing (03 §6.5). Use: run w=1/2/4 bucket sweep over full
    `__const`; disambiguate by magnitude (distances → ~2^24, lengths → <2^9).
P7. Tables built into scratch, seeds in `__const`. House discipline: static
    tables small (orders, bases, seeds); decode LUTs materialized into caller
    scratch at block open (03 §7.6). Use: pre/post scratch diff IS the table
    inventory; static-only table census undercounts by design.
P8. Direction + shape tells for coder family. ANS reads input BACKWARD
    (decrementing cursor, one-run watchpoint verdict, 03 §6.6/§7.5); Huffman
    reads forward with Kraft-sum == 1 exactly (Fraction, never float) and
    LUT run lengths all pow2 with histogram attached (03 §6.4); FSE
    frequencies sum to exactly 1<<L (03 §6.6).
P9. Return-convention shape. size_t single-exit: 0 = error, bytes = success,
    dst_size = silent truncation on decode (H1/U6). Use: validation cascades
    of early-`return 0` mark container-constraint checks; truncation path
    returns capacity with correct prefix, no flag.
P10. Symbol-vocabulary anchors. Quadruples
    `*_{encode,decode}_buffer` + `*_{encode,decode}_scratch_size`; triples
    `*DecoderFetchStream` / `*EncoderAppendStream` / `*EncoderFlush`
    (03 §2.1); Huffman helpers `_lzx_huffman_tree_read_code`,
    `_lzx_huffman_tree_compute_lookup_from_code_len`,
    `_HuffmanBufferDecodeWithLengths`, `_readHuffmanTable`,
    `_HuffmanCreateTreeWithCounts`, `_BrotliBuildHuffmanTable` (03 §6.4);
    FSE helpers `_fse_adjust_freqs`, `_FSE_mask_lsb64.mtable` (03 §6.6);
    static-table suffix idiom `__ZL…<Func>.rep_distance*` / `.maxDistance`
    (03 §2.1/§5). Use: attribute-before-disassembly (03 §5); anchors map
    house shapes before Msh-local reading.
P11. String poverty. `__cstring` 311–748 B total, zero algorithm/error/format
    strings (03 §6.3). Use: never depend on string xrefs; symbol + table
    geometry is the map.
P12. Encoder-only levels, level-free wire. H1/U5: LZMA level-6-encode /
    any-level-decode; zlib level-5-encode / any-level-decode. Use: expect
    LZMESH `0xE0x` variants to decode under one decoder with NO level field
    on wire; confirm by cross-decode matrix, not by hunting a level field.
P13. Window = output buffer, sequential decode. H1: blocks reference prior
    decoded bytes. Use: expect no per-block history reset; matches may span
    blocks; parallelism-per-block is format-wrong until proven otherwise.
P14. Self-terminating streams. Stream docs: END detected from input content
    even without FINALIZE. Use: end marker is content, always present,
    decoder stops AT it; truncated input (no marker) ≠ error unless output
    incomplete (pairs with P9).

## §3. Contrast: LZFSE-known vs LZMESH-hypothesis (LZMESH side 03-only)

| # | Aspect | LZFSE known (U2/H1/03-anchors) | LZMESH hypothesis (03-only) | Look for / rule out |
|---|---|---|---|---|
| C1 | Entropy coder | FSE = tabled ANS (U2 verbatim) | Length-limited canonical Huffman (03 §6.1 APPLE-DOC; max ≤15) | Kraft==1 exact + pow2 LUT runs → Huffman; freq-sum 1<<L + backward cursor → NOT Huffman, stop per 03 R3.29 |
| C2 | Reader direction | Backward expected (ANS tell, 03 §6.6) | Forward expected (Huffman) | Input-cursor watchpoint, one run (03 §7.5); decreasing = LZMESH≠Huffman |
| C3 | Stream split | 4-way: literal + L/M/D symbol streams (03 §6.6) | Count unknown in 03 | Count output copy sites (03 §7.5); ≥2 distinct loops expected; name each before reading bodies |
| C4 | Block framing | Per-block magic asserted by 03 §8 precedent, VALUES unverified (U1) | raw/compressed/end + compressed-block footer w/ params + reserved flag bits (03 §6.1) | 3-way tag dispatch; footer field walk; reserved-bits accept/ignore/reject matrix |
| C5 | Distance coding | VBase+VBits base+extra (03 §6.6 anchors) | Bucket table expected reaching ~2^24 (03 §6.5); `maxDistance` symbol bounds it | w=1/2/4 bucket sweep; top≈2^24 = distance table; hundreds = length table |
| C6 | Min match | Unknown (allowed mats silent) | 9 bytes, length table should open at 9 (03 §6.5) | First length-bucket entry == 9 corroborates; else re-measure black-box |
| C7 | Decode scratch | Unknown (allowed mats silent) | 65536 exactly, tables materialize here (03 §6.1/§7.3/§7.6) | Pre/post scratch diff; changed extent = table sizes; NOT the window |
| C8 | Window | Unknown (allowed mats silent) | ≥16,777,216 B = 2^24, flat gain, output-buffer window (03 §6.5) | `maxDistance` value vs 2^24; cross-block match probe |
| C9 | API surface | Buffer + stream (U2/U6) | Buffer-only, no streaming path (03 §6.1) | Stream-init on LZMESH enum must fail; single-shot decode loop shape |
| C10 | Level encoding | Single enum 0x801 (H1) | OPEN in 03; R3.38 mandates probing 0xE00–0xE0F + cross-decode test | If multi-level: P12 predicts encoder-only, no wire field; any wire level bit = surprise |

## §4. APPLE-DOC LZMESH supplement (U4; outside §3 by brief rule)

- Replaces LZFSE + zlib; LZ77 + length-limited Huffman + lazy parser; better
  ratio than both, much faster encode, 3.5× zlib decode on Apple silicon.
- Buffer = block sequence + end-of-stream marker; raw (header + bytes,
  emitted when incompressible → bounded expansion); compressed (header +
  data, ≤4 GB decoded per block); end = single-byte marker.
- Compressed-block footer records encoding params; headers + footers reserve
  flag bits for future extensions. Buffer API only. 64 KB decoder scratch.

## §5. Unresolved

- U1. LZFSE source unreachable on allowed domains (§0 evidence). Need: wall
  exception for Apple-owned `github.com/apple-oss-distributions` (or
  `github.com/lzfse/lzfse`, Apple BSD-3) — or an Apple-shipped local copy.
  Blocks: §1d items, U2–U6.
- U2. `lzfse_decode_lmd` signature + internal structure unverified.
- U3. LZFSE literal/L/M/D order, interleave, per-block counts unverified.
- U4. LZFSE block magic values/layout unverified (P4 pattern only).
- U5. LZFSE scratch size + table-build layout unverified.
- U6. FSE state struct layout unverified (generic 03 §6.6 shape only).
- U7. Apple-binary confirmation (`nm`/lldb/Ghidra on libcompression)
  deliberately NOT attempted — out of this subtask's fetch-charter; needs a
  binary-chartered follow-up. Highest value: §7.5 cursor watchpoints + §7.6
  scratch diff + P1 dispatch capture.
- U8. developer.apple.com sample-code/WWDC canvass skipped (low yield for
  decode_lmd structure; API-usage level only).

## §6. Wall-compliance log

- Web: ONLY opensource.apple.com + developer.apple.com contacted (curl -sL,
  UA Mozilla/5.0, ≤20 s timeouts). No github, no search-result hosts opened.
- Repo reads: KICKOFF-CLEANROOM.md; 03 full (1200 lines); 02 lines 1–1004
  (content unused, Part A unproven); 10 lines 133–298. No other repo files.
- Local reads: files created here + SDK compression.h (Apple-published).
  No binary touched: no nm/otool/lldb/Ghidra/ipsw/dyld_info/vtool/strings.
- No third-party source read. No code copied (BSD-3 notice moot; R3.40
  honored). Prose + symbol names + paraphrased structure only.
- Scratch: ONLY `/Users/mrowlinson/Projects/LZMESH/tmp/re/lzfse/`.
  Contents: HOUSESTYLE.md (this file), fetched `.md` docs, probe `.html`,
  `main.js` (migration evidence). Nothing written elsewhere.

— End. 14 patterns (P1–P14), 10 contrast rows (C1–C10), 8 unresolved (U1–U8).
