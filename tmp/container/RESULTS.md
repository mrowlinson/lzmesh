# container + error-semantics black-box RESULTS

Host macOS 27.0 26A428 arm64. Toolchain xcrun clang 21.0.0. Live host codec only,
own C harness + scripts, `-lcompression`. All paths absolute. Sources in this dir.
[MEASURED] `dec_scratch=65536 enc_scratch=1388428` via API.

Build:
`xcrun clang -g -O2 -o <dir>/cre <dir>/cre.c -lcompression` (same for
`foreign.c`, `xdec.c`, `mesh_probe.c`). R3.34: binaries rebuilt in-session from
sources in this dir, never carried.

## 1. Block-walk exactness [MEASURED]

WALK_OK=13/13 corpora + 3/3 window streams = 16/16 total. Zero failures.

Rule used: `00`→`5+u32le(ds)`; `01`→`u16le(f1@7)+10`; `FF`→end; else fail.
Terminator lands final byte, trailing 0, in every Apple output. `sum(ds)=input len`
every stream. Raw payload byte-identical at correct output offset every RAW block.
Roundtrip decode matches input every non-empty corpus; empty `ff` decodes to 0 bytes.

Corpora (in_len → enc_len, blocks):
- empty 0→1: [END]. bytes `ff`.
- 1B `A` 1→7: [RAW ds=1]. `00 01 00 00 00 41 ff`.
- 2B `AB` 2→8: [RAW ds=2]. `00 02 00 00 00 41 42 ff`.
- zeros64 64→23: [COMP ds=64 f0=12 f1=12].
- run64k 65536→27: [COMP ds=65536 f0=16 f1=16].
- text100k 100000→79: [COMP ds=100000 f0=62 f1=68].
- rand100k 100000→100006: [RAW ds=100000]. Overhead +6.
- seq102k 102400→289: [COMP ds=102400 f0=273 f1=278].
- mixed200k 200000→50137: [COMP 66324][RAW 32768 @66324][COMP 100908]. Mixed raw+comp.
- text1M 1000000→84: [COMP ds=1000000 f0=17 f1=73]. Single block, 1M decoded.
- mixed2M 2097152→1050785: 18 COMP + 1 RAW(2008 @2095144). 19 blocks.
- period16 262144→49: [COMP ds=262144 f0=33 f1=38].
- zeros1M 1000000→27: [COMP ds=1000000 f0=16 f1=16]. Same 27B as 64k run.

Window streams (extra walk validation, §4): 1M→19 blocks, 16M→270 blocks,
12M+64k→203 blocks. All sum_ok, term_ok, roundtrip True.

COMP field observations (opaque u16 pair, no semantic claim):
- f0>=9 in 100% (34/34 COMP blocks). f0<=f1 in 100%. f1<ds in 100%.
- f0==f1 seen on runs/zeros (empty middle region): (12,12),(16,16).
- max f1=62465, max blen=62475 (mixed2M). max single-block ds=1000000.
- min COMP blen=22 (zeros64, f1=12).

RAW_IDENTITY_ALL=yes. 5 RAW blocks checked (ds 1,2,100000,32768,2008), all
`payload==input[out_off:out_off+ds]`.

## 2. Error semantics matrix [MEASURED]

TRUNC_ALL_ZERO=39/39. 4 streams × 9-10 cuts (0,1,2,5,9,len/4,len/2,len-10,len-2,
len-1). Every truncation dec=0 with cap=true. Full controls decode correctly.

UNDERSIZED: cap<true → dec=cap, prefix correct, no error signal. 4 streams × 7 caps.
- cap=0 → dec=0. cap=true → dec=true. cap>true → dec=true.
- PREFIX_OK=21/21 non-zero decodes (`dout==orig[:len(dout)]`).

BADTAG_REJECT=253/253. Tags 02-FE each forged into single-block stream, all dec=0.
2nd-block tag corrupt (5 values) all dec=0. Single-byte streams 00/01/02/7F/FE/FF
all dec=0 (FF-alone = empty stream success-with-0, indistinguishable by return).

TRAILING_IGNORED=12/12. Appending 1/1/4/10B after FF still decodes full length
with correct prefix (tested 1B, 100kB, empty streams). Zero-trailing is encoder
property, not decoder enforcement. Early-FF yields prefix: cut after block0+FF →
dec=66324 prefix_ok; after block0+1+FF → dec=99092 prefix_ok.

FOREIGN_REJECT_LZMESH=4/4. LZFSE/ZLIB/LZ4/LZMA Apple payloads (10kB text:
213/91/233/152B) into LZMESH decoder → all dec=0. Control LZMESH 79B → 10000 match.
CROSS_REVERSE: LZMESH payload into foreign decoders:
- text100k-79B → zlib 74 (FALSE-ACCEPT, garbage, not prefix), lzfse/lz4/lzma 0.
- run64k-27B → all 0. rand100k-RAW → zlib 200000 (fills cap, garbage), others 0.
ZLIB_FALSE_ACCEPT=2/3 LZMESH payloads. Garbage confirmed (`is_correct_prefix=False`).

BITFLIP c03-23B (46 flips: 23 off × bit0+bit7, cap=true): ZERO=31 SILENT=2 SAME=13.
BITFLIP c05-79B (79 flips bit0, cap=true): ZERO=24 SILENT=44 SAME=11.
- SILENT = dec=true_len with wrong content (no checksum). c05 payload flips
  off9-50 → first_diff tracks off-9 (0..44), correct_prefix=first_diff.
- SAME with cap=true mostly = masked forgery (returns cap with correct prefix):
  ds-byte flips making ds>truth, terminator flip (FF→FE). Re-test with cap=true+1000
  → all become ZERO (8/8 targeted: ds_LSB,ds_b2,ds_MSB,term flip cap=big → 0).
- Always ZERO both caps: f0/f1/payload-mid/footer flips (structural).
- ds_byte3 flip (ds 65536→0) → ZERO both caps. ds=0 always rejects.

FORGED_DS (4 streams × 8 values × 2-3 caps):
- forged=0 → dec=0 always (all caps, RAW+COMP).
- forged>=0x80000000 → dec=0 always (all caps). Boundary exact: 0x7fffffff behaves
  as oversized (cap→cap, big→0); 0x80000000 rejects. MAX guard at 2^31 [MEASURED].
- forged>true (up to 0x7fffffff): cap=true → dec=true (masked, prefix_ok);
  cap>true → dec=0. No case returns true+1 with cap>true.
- forged<true (COMP): tiny → 0, larger → forged (truncated, prefix_ok). Threshold
  stream-dependent: c05 (100k text) rejects 1..68, accepts 69+ (THRESH=69);
  c04 (64k run) rejects 1..16, accepts 17+ (THRESH=17). [MEASURED]
- forged<true (RAW): 99999/100000 → 0 (walk lands mid-payload, next tag invalid).

## 3. Min-match sweep [MEASURED]

Construction: prefix 4k text + 4k random256 (forces COMP), planted copy length L at
distance D from random part, pad to constant total 8792. Baseline same with random
tail. gain=base_enc-actual_enc. 0xE05 only.

D=1024 seedA, L=1..600: STEP_AT=14. L=1..13 gain=0 ea=4781 flat. L=14 gain=2
ea=4779 (-2). L=15+ gain+1/byte (ea -1/L): L=50→37, 100→87, 200→187, 400→387,
600→589. No large bucket steps; minor jitter only: L=37 dEa=0; L=292 dEa=+3;
L=329/330 -2/0; L=343 -5; L=598/600 -2. All |dev|<=5B.
MINMATCH_EFFECTIVE=14 (this context).

Confirmatory steps: D=4096→15, D=1024 seedB→16, D=256→14. Typical 14-16.
Outlier D=2048 (2 seeds): gain=0 to L=90, gain=3 at L=100. STEP_AT≈100.
Distance sensitivity L=50, P=12288: found (gain≈20) at 4/14 distances
(256,1792,4096,8192); missed (0) at 10/14. Finding is content/hash-dependent,
not distance-monotonic.

Large-D thresholds (same-seed L sweep, D fixed): D=4M: L=256→0, 512→21,
1024+→+1/byte (THRESH≈512). D=12M: L≤16384→0, 32768→15315, 65536→48083
(THRESH≈16-32k). Threshold grows with D. [MEASURED]

## 4. Window sweep + cross-block [MEASURED]

Construction: prefix D random256, copy prefix[:L] (distance exactly D), baseline
independent tail. L=4096 valid for D>=4096; L=256 for full 256..16M range.
(D<L points in v1 run discarded as length-mismatched.)

L=4096 gains: 4k→4059, 8k→4042, 16k→4061, 32k→4056, 64k→4051, 128k→4046,
256k→3960, 512k→3964, 1M→3977, 2M→3721, 4M→3605/3718 (2 seeds),
8M→1250/3296 (seed-varying), 12M→0/0 (both seeds miss at 4k),
16M→2666/1798 (both seeds hit). Flat ≈4050 to 128k, gentle falloff to 4M,
variance-dominated beyond. WINDOW_OK=16777216 (gain>0 both seeds, roundtrip True).
L=256 gains: 256→233, 512→228, 1024→226, 4k→223, 16k→225, 64k→215, 256k→124,
1M→141, 4M/8M/12M/16M→0. Short matches stop paying at large D (threshold effect).

CROSS_BLOCK=3/3 proven: D=1M (19 blocks, dest blk 18), D=16M (270 blocks, dest
blk 269), D=12M+L64k (203 blocks, dest blk 202). All sum_ok, term_ok,
roundtrip True. D >> last_block_ds in each (e.g. 1048576 >> 4351), source in
block 0, dest in last block → match spans blocks. Decoder resolves cross-block.

## Evidence lines (all numbers)

WALK_OK=16/16 (13 corpora + 3 window). RAW_IDENTITY_ALL=yes (5/5).
DEGENERATE: empty=`ff`; 1B=`00 01 00 00 00 41 ff`; 2B=`00 02 00 00 00 41 42 ff`.
TRUNC_ALL_ZERO=39/39. UNDERSIZED_PREFIX_OK=21/21, no-signal (dec=cap).
BADTAG_REJECT=253/253 + 5/5 2nd-block. TRAILING_IGNORED=12/12.
FOREIGN_REJECT=4/4. ZLIB_FALSE_ACCEPT=2/3 (74B, cap-fill, garbage).
BITFLIP_ZERO=55/125 SILENT=46/125 SAME-MASKED=24/125; big-cap unmasks 8/8 to ZERO.
FORGED: ds0→0; hi-bit→0 (2^31 boundary); over→cap-or-0; under-thresh c05=69 c04=17.
MINMATCH=14 (D1024; confirmatory 14/15/16; outlier D2048≈100).
WINDOW_OK=16777216. CROSS_BLOCK=3/3. SCRATCH 65536/1388428.

## Unresolved / needs sibling lanes

1. Minmatch variance mechanism (14 vs 100 vs 16k): hash-find vs parser-cost vs
   distance-table-group overhead. Needs interior (table/matcher) analysis. [INFERRED
   chain: same-hash longer-L hits while shorter misses → length threshold, not
   find-failure; threshold grows with D → distance-dependent cost.]
2. Tiny-forged thresholds (69/17) cause: likely first-literal/token structural
   minimum. Needs footer/replay analysis.
3. SAME-content flips (c03 off11/12, c05 off56/57/59/65-67): equivalent-mode
   (RAW vs REPEAT count=1) or ignored reserved bits or pad bits. Needs footer/bit
   ownership (sibling interior lane). Observed only, no claim.
4. ZLIB false-accept passthrough head (RAW case starts matching then diverges):
   zlib stored-block behavior, outside LZMESH scope. Noted only.
5. Window beyond 16M untested (task range ends 2^24). 12M/L4k double-miss vs 16M
   double-hit shows seed variance dominates point estimates at large D; per-D
   thresholds (§3 large-D) are the robust quantity, not single-L gain.
6. Raw/compressed size threshold, selectors, determinism: sibling lane, not probed.

## Files in this dir

Vectors (`vectors/`): empty_ff, raw1_A, raw2_AB, comp_zeros64_23B, comp_run64k,
comp_text100k_79B, raw100k, mixed200k_3blk (exact Apple bytes).
Logs: walk_all, raw_identity, err_trunc/under/badtag/trailing/foreign/cross/
earlyterm/bitflip/bigcap/forged/forged2/tinyforged, minmatch/minmatch2/minmatch3,
dist_sens, outlier_D2048, window/window3, largeD, verify_window.
Sources: cre.c/foreign.c/xdec.c/mesh_probe.c + 16 .py drivers. Corpora 13 + encoded
13 + decoded roundtrips. Rebuild: `xcrun clang -g -O2 -o cre cre.c -lcompression`.
