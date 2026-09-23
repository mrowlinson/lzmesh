# SIMDYN.md — simulator dynamic via named breakpoints (03 §7.7 approach 2)

Device UDID 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1, iOS 27.0 (24A434), iPhone 16, Booted. Driven simctl only. No Simulator.app. [MEASURED]
Probe own probe-sim.c, built xcrun --sdk iphonesimulator clang -arch arm64 -g -O0 -lcompression. Launched via simctl spawn (plus sleep/wait-for-debugger variants for attach). lldb attach to own probe only. [MEASURED]
Part A treated UNPROVEN throughout. No Part A clause cited as fact.

## DISPATCH — 0xE05 to implementation mapping

- compression_decode_buffer __TEXT.__text +301540. msh_decode_buffer __TEXT.__text +2412. [SYMBOL+MEASURED: image lookup, 15+ runs same offsets]
- br set -n both: pending at dyld_start, 1 location each added on lib load, both hit in sequence. [MEASURED]
- Public entry x5=0xE05. msh entry x5=0x5. x0-x4 identical (dst, dst_size, src, src_size, scratch). [MEASURED: A1k x3=0x1B=27; rand16 x3=0x9484=38020]
- Backtrace msh frame called from compression_decode_buffer +528. main at probe-sim.c decode line. [MEASURED]
- MshDecoderFetchStream __TEXT.__text +6024. HuffmanBufferDecodeWithLengths __TEXT.__text +22840. Both resolve via image lookup -rn, 1 match each. [SYMBOL]
- libcompression image index 25 of 50 (0-49), path $DYLD_ROOT_PATH/usr/lib/libcompression.dylib, cache-resident (no standalone file). Slid base stable across all runs (msh addr 0x25D29FFAC every run). [MEASURED]
- Positive control _compression_decode_buffer resolves. [MEASURED per R3.5]

## COPYLOOPS — output-cursor write-site inventory, 5 distinct PCs

All in msh_decode_buffer, all inline (bt msh → compression+528 → main, no helper frames). No MshCopyFirst16 frame observed in output path for these inputs. [MEASURED]

- S1 msh+2392 (__text+4804): A1k off0 new 0x41; rand16 off0 new 0x01. First-byte site, both inputs same PC. [MEASURED]
- S2 msh+3288 (__text+5700): A1k off512 new 0x41. [MEASURED]
- S3 msh+3232 (__text+5644): A1k off1016 new 0x41. [MEASURED]
- S4 msh+2796 (__text+5208): rand16 off32768 new 0x0B0F0F0B; rand16 off65528 same PC. Steady-state complex site. [MEASURED]
- S5 msh+2624 (__text+5036): rand16 off8000. Early-mid site, distinct from S4. [MEASURED]
- Count 5. Watch sizes 8 except where noted. First-hit per offset (no auto-continue flood). [MEASURED]
- Unresolved: A1k off1 (2 attempts, breakpoint planted at correct slid addr but process ran to exit 0 without stopping; transient lldb miss, decode verified ran enc=27 dec=1024). Completeness beyond probed offsets/inputs open. [MEASURED attempts]

## CURSOR — input direction FORWARD

- 3 read watches rand16 enc=38020: +10000 (WP1), +19000 (WP2), +28000 (WP3). Hit order WP1 → WP3 → WP2. [MEASURED]
- WP1 at HuffmanBufferDecodeWithLengths +876. WP3 same helper +912. Same-phase Huffman reads low-before-high. FORWARD. [MEASURED+SYMBOL]
- WP2 at msh_decode_buffer +1120, after both Huffman hits, different function. Later phase (region/block unknown, Part A unproven so no layout assumed). Not backward evidence (cross-phase, not same-cursor decrement). [MEASURED, INFERRED chain: different PC/function = different phase]
- Read-path backtrace: MshDecoderFetchStream → HuffmanBufferDecodeIO → HuffmanBufferDecodeWithLengths. [SYMBOL+MEASURED]
- Register sample at msh+1120 read (src=enc, watch enc+19000): x11=enc+16727 sole register inside [src,src+size]; x12=scratch+35232, x13=scratch+18976; x5/x19/x21/x22/x23/x24/x27 high-entropy 64-bit (e.g. x27=0x88214BD46F7F93E0 vs x24=0x08214BD46F7F93E0, top-bit pair). [MEASURED] x11 INFERRED cursor candidate (chain: sole in-range pointer near watch addr; offset gap 2273 unexplained → weak, needs lane-base confirmation).
- No decreasing-cursor observation in any run. ANS conclusive tell (decrement) absent. [MEASURED non-fire]

## SCRATCH_EXTENT — 65536 pre/post, 0xA5 baseline

rand16 (enc=38020, complex):
- pre all 0xA5 True. post changed 17914/65536. first 0 last 19023 extent 19024. [MEASURED]
- Ranges (gap>64 split): 0-17471 len 17472; 18512-19023 len 512. Gap 17472-18511 (1040B) still A5. Tail 19024-65535 (46512B) still A5. Unchanged 47622 all A5. [MEASURED]
- Changed-byte hist top: 0x00:5043, 0x21:946, 0x05:783, 0x01:563, 0x02:502. [MEASURED]

A1k (enc=27, degenerate):
- pre all 0xA5 True. post changed 7 bytes: (0,0xFF) (1,0xF6) (2,0x03) (3,0x00) (4,0x00) (32,0x41) (64,0x07). last 64. 18512 region still A5. [MEASURED]
- Contrast 17914 vs 7. Built tables scale with input complexity; 18512 table block absent for simple. [MEASURED]

## POST_SHAPES — §6 detectors over scratch-post (own re-derivation, no sibling sigs)

Huffman Signature A: FIRES.
- 18512 first256 as code lengths: Kraft exact Fraction sum = 1. nonzero 76. max 9. [MEASURED, definitive per 03 §6.4]
- 18768 last256: permutation of 0..255 True. Order sorted by (length,symbol): len5:22 len6:11 len7:6 len8:11 len9:26. [MEASURED, INFERRED canonical order chain: lengths + sorted permutation]
- Length-limit note: single-table max 9 within length-limited (≤15). Limit itself is encoder property, not single-table max. [MEASURED+INFERRED]
- Fast LUT: NOT FOUND in scratch at first-output time. u16 scans off 0/512/1024/2048/4096/8192 n≤2048: all runs len 1 (hist [(1,N)], trivially pow2, nibbles unconstrained 0-15). off16384 n512: hist [(1,507),(5,1)] non-pow2. off18512 n256: hist [(1,142),(2,4),(3,3),(4,1),(8,1),(85,1)] non-pow2 (run 85). [MEASURED non-fire with histograms per R3.30]

Signature B buckets: NOT FOUND in scratch. u32 0-17471 best pow2-delta run 1. [MEASURED non-fire; static __const out of dynamic scope]

Signature C FSE/tANS: NOT FIRE. 256×u16 freq-sum scan 0-19024 step2 vs 256/1024/4096/16384/65536: none. Forward cursor (above), Huffman (not FSE) symbols. [MEASURED]

Signature D rANS: NOT FIRE. r512 u16 not monotonic, last 65534 (not 4096/16384/65536). No CDF. Multi-window registers carry top-bit pairs (sentinel style), no divide/modulo update observed. [MEASURED]

Signature E range coder: NOT FIRE. 00 04 bigram count 36 scattered in 64K (no 1024-init array, no long runs). [MEASURED]

Signature F context mixing: NOT FIRE. 4096×i16 antisymmetry (stretch) at 0/2048/4096/8192/10832 all False. Monotonic 4096×i16 (squash) all False. Stateless buffer API (encode/decode/scratch_size only, no model triple). [MEASURED]

b0 0-17471: bytes min 0 max 255, u32 view small (<1000). Plausibly decoded substreams; layout NOT derived (Part A unproven, no assumption recorded). [MEASURED bytes, INFERRED weak/none]

## CODER_HINT — Huffman, canonical, length-limited, transmitted

- Verdict Huffman. Chain: Kraft=1 exact + max9 + 76-sym + sorted-permutation tables built at runtime AND named Huffman symbols in read path (MshDecoderFetchStream→HuffmanBufferDecodeIO→HuffmanBufferDecodeWithLengths) AND forward cursor (low-before-high same-phase) AND tables present-complex/absent-simple (transmitted, not fixed/adaptive) AND every other family non-fire with measured negatives. [INFERRED strong]
- R3.28 corroborated (cursor + built tables). R3.29 Huffman fires → proceed, no stop. [MEASURED]
- APPLE-DOC consistent ("length-limited Huffman", 64KB scratch; scratch size 65536 confirmed MEASURED; encode scratch 1388428 MEASURED).
- Unresolved: fast-LUT location/mechanism (absent scratch at first output); bucket/base tables (expect static __const, need static agent); +19000 msh-phase region identity; copyloop role labels (literal/match/run unassigned — needs token-aligned probes, Part A grammar unproven); A1k off1 site; hash-table sizing/behavior (encoder-side, out of dynamic-decoder scope).
