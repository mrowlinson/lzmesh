# Stage 2 — entropy-coder signatures, static (03 S6.3-6.9)

Target: iOS 27.0 sim dyld cache (cryptex mount, read-only) + own extraction.
Workdir files: out27/libcompression.dylib nm-270.txt data-syms.txt table-inventory.txt
table_sizes.py sweep.py sweep-results.txt sweep-run2.log controls.py disasm-tv.txt FINDINGS.md

## Provenance anchors [MEASURED]
- cache primary 2043297792B + .01 1786019840B + .atlas 625262 + .map 458923, UUID 5827BB56-52E1-3D0B-AC02-7A3201246563, arm64 iOsSimulator OS27 1826img 1subcache
- extraction 6377472B sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- nm 654 = 450t+113s+54T+5d+32U; _compression_decode_buffer x1; PAC insns 0
- Msh 11/11 [SYMBOL]: 7 code (decode_buffer 0x25d29ffac +3612B, FetchStream +224B, encode_buffer 0x25d2a0edc +7908B, Flush +2344B, AppendStream +184B, 2 scratch stubs) + 4 data (rep_distance @0x25d30033c/16B, rep_distance4 @0x34c/16B, rep_distance8 @0x35c/72B upper, maxDistance @0x3a4/28B upper)

## S6.3 geometry [MEASURED]: __text 396484 __const 486961 __cstring 311. No size inference (Brotli dict tables named: _kBrotliDictionaryData 122784B, _kStaticDictionaryWords 126820B).

## S6.4 Huffman: STATIC NON-FIRE (all sub-checks)
- bl_order needle whole-file: 2 hits FIRES (control): fileoff 780696=_bl_order+0 [SYMBOL], 746500=breverse.brev8+256 [MEASURED]
- find_permutations Msh span (132B): 3 runs len 10/12/9, ascending tails+boundary bytes only. PERM=NONE [MEASURED]
- find_permutations full __const: 195 runs; top-25 ALL named non-Msh (Brotli ctx 0..39 x4, _lut_rle, FSE mtable pattern, deflate x2, Brotli kStorageOrder=kCodeLengthCodeOrder=[1,2,3,4,0,5,17,6,16,7,8,9,10,11,12,13,14,15], LSym 0..16, dict bytes, kCmdLut, Rav/lzma repeat_perm) [MEASURED/SYMBOL]
- Kraft Fraction-exact: rep_distance 28565/2^30, rep_distance4 4223/32768, rep_distance8 675/65536 — all !=1 [MEASURED]. Full-const maximal <=15-runs >=16B: 2347 tested, 6 exact, ALL degenerate (max<=7, zero-dominated, inside _kStaticDictionaryHashWords/_kDistanceCacheOffset) [MEASURED]. Synthetic [1,2,3,3]->True control [MEASURED]
- Length limit: rep_distance* maxes 30/15/16; 30>15 -> NOT length arrays [MEASURED]
- LUT hunt (sym<<4)|len, n={1024,2048,4096,8192} x mb={10,11,12,13,15}, 243480 u16: 0 windows [MEASURED]. Controls: lzbitmap tables correctly rejected (lows incl 0; e.g. fast_unpack_dist hist {(1):638,(2):286,(3):126,(4):54,...} non-pow2) [MEASURED]; synthetic 2-sym LUT fires runs=[1024,1024] pow2 [MEASURED]
- Anchors present x6 [SYMBOL]: _HuffmanBufferDecodeWithLengths _readHuffmanTable _HuffmanCreateTreeWithCounts _BrotliBuildHuffmanTable _lzx_huffman_tree_read_code _lzx_huffman_tree_compute_lookup_from_code_len

## S6.5 buckets: SWEEP FIRES on reference tables; NO Msh bucket table
- w=4: 14 runs: 9 named non-Msh nondecr=True (BrotliInsBase 0..22594/24e, BrotliCopyBase 2..2118/24e, LSymVBase 0..60/20e, MSymVBase 0..312/20e, DSymVBase 0..229372/64e, pos_slot 0..24576/30e, StoreCommands.kInsertOffset 0..22594/24e, base_length 0..224/28e, base_dist 0..24576/30e) + 5 dict-data coincidences nondecr=False [MEASURED]
- w=2: 4 runs: RavGetLitLamContext.lut x2 (ref), zlib litlen_base 3..227/28e, distance_base 1..24577/30e [MEASURED]
- w=1: 78 runs, all delta-1 trivials; 1 touches Msh rep_distance4+5 (5..15, 11e tail) [MEASURED]
- Magnitude: no nondecr table tops near 2^24 (max legit 229372 LZFSE-D) [MEASURED]. Min-match-9: NO table starts at 9 (w4 firsts {0,2,dict}; w2 {1,16031,3}) [MEASURED]
- maxDistance words {0,0,0,4096,65536,1048576,0x80000000}, deltas non-pow2, none=16777216 [MEASURED]. INFERRED(weak): no static window corroboration.

## S6.6 FSE/tANS: NON-FIRE
- freq-sum k=256: 0/243225 windows sum in {256,1024,4096,16384,65536} [MEASURED]. Synthetic sum-4096 control fires [MEASURED]
- VBits: Msh span has only zero-run+boundary artifact (398241: 0x16+16) [MEASURED]. Reference _kDSymbolVBits/VBase relation VBase[i+1]==VBase[i]+(1<<VBits[i]) verified True x63 (control) [MEASURED]. Anchors x5 present [SYMBOL]. No cursor claim (static).

## S6.7 rANS: NON-FIRE
- CDF runs>=16 ending 4096/65536: 0 in TEXT+DATACONST+DATA x w={2,4} [MEASURED]. __common zerofill 4608B N/A static [MEASURED]. Synthetic CDF control fires [MEASURED]

## S6.8 range-coder: NON-FIRE (all 4)
- u16==1024 runs: __const n=572 maxlen=2 total=580; whole-file maxlen=2 [MEASURED]
- memset_pattern16: import present [SYMBOL]; 11 call sites ALL in lzx_huffman/Brotli/rav, 0 in Msh [MEASURED]
- lsr#11 text72/msh0; lsr-asr#5 text209/msh0; #0x800 text44/msh0; #0x1000000 text4 (Brotli/rav/Shift)/msh0 [MEASURED]
- Msh movk-lsl#16 x9 reconstruct {0x4EF8C(+0x100000 orr), 0x2156C, 0x97CB4C1DB100, 0x3779B100}: none = 1<<24 [MEASURED]

## S6.9 ctx-mixing: NON-FIRE
- stretch 0/119742 windows; squash 0 [MEASURED]. Synthetic antisymmetric control fires pre+full [MEASURED]
- cosl quantiser lut 65B monotonic 0..15 @0x25d377100 [SYMBOL+MEASURED]; cosmix/cosl 21 syms = reference only, NOT LZMESH (R3.23-24). Msh span 132B cannot host 256/4096 LUT [MEASURED]

## Decisive static extras [MEASURED/SYMBOL]
- Msh __const footprint = 176B @0x310-0x3BF ONLY: 19 Msh adrp -> 16 resolve to {0x318,0x33c,0x34c,0x35c,0x370,0x380,0x3a4} + 3 off-image (0x2618d7000, import-related). Decode: rep_distance* ldrb x6 + ldp32B@0x318(ones). Encode: maxDistance indexed-u32 x6 + vector loads @0x370/@0x380.
- __const head gap 0x310-0x33c (44B unnamed, read by decoder): 01 02 04 08 10 20 40 80 + u32 1 x9.
- Msh call graph (29 bl): Msh-internal + _memcpy/_memmove/_memset/_bzero/___stack_chk_fail + _HuffmanBufferDecodeIO x1 (via FetchStream) + _HuffmanBufferEncodeIO x1 (via AppendStream). Zero calls to FSE/ANS/range/cosmix.
- Full Msh-span byte map 0x310-0x3BF recorded in sweep-results.txt + disasm-tv.txt (workdir only).

## R3.25-30
R3.25 all checks run, fires+non-fires valued. R3.26 Fraction exact. R3.27 w={1,2,4} full __const. R3.28 NO dynamic corroboration (Stage 3 scope) -> family verdict MUST NOT enter 02. R3.29 Huffman static non-fire -> STOP+REPORT (this file; no family claim). R3.30 histograms reported (0 LUT cands; controls with full hist values).

## Tags
APPLE-DOC (SDK compression.h inspected): COMPRESSION_LZMESH=0xE05, buffer-only, 27.0+, zlib-replacement positioning. "Length-limited Huffman" prose NOT re-fetched (developer.apple.com JS-empty; search empty) -> unresolved, not relied upon.
INFERRED(moderate): Msh entropy tables runtime-built (176B static footprint; no static lengths/LUT/buckets/CDF/probs; HuffmanBuffer call edges) -> needs Stage 3 scratch-dump + cursor direction.

## Open/unresolved
U1 brief-path tmp/re/tables/table-inventory.txt missing -> built own inventory in workdir (118 data syms). U2 APPLE-DOC Huffman prose not re-fetched. U3 R3.28 dynamic out of scope. U4 maxDistance index range/semantics (first word 0; indexed u32 x6 encode-side). U5 3 Msh adrp to 0x2618d7000 off-image (minor).
Hygiene: no simctl (static only, no device); Ghidra 12.0.4 present unused (otool+python sufficed, no decompiler output); disasm stays in workdir; target read-only (1 extraction in workdir, sha recorded).
