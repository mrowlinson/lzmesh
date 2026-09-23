# VERDICT2 — Stage-2 verdict firming (03 §6 re-run with sigs.py)

Target: iOS 27.0 sim extraction, sha256 010fdddf…75ae3, 6377472 B [MEASURED: own shasum].
sigs.py sha256 216c7c18…2487ea9, imported read-only from sibling path [MEASURED].
Own geometry: __text 396484, __const 486961 @398096 (base 0x25d300310),
__cstring 311, DC.const 4616 @888832, D.data 1152 @897024, common 4608 zerofill
[MEASURED: own size -m / otool -l]. Own otool -tv: 98551 insns, this dir only.
Sibling inputs: FINDINGS.md + sweep-results.txt + sweep.py (run2 = results + 1 log trailer line).

## §6.4 Huffman — STATIC NON-FIRE (all sub-checks) [MEASURED]

| check | sibling | mine (sigs.py) | adjudication |
|---|---|---|---|
| bl_order whole-file | 2 @746500,780696 | 2, same offs/owners | MATCH; control fires, needle=DEF_BL_ORDER |
| perms Msh span | 3 (10/12/9) | 3, same offs+vals | MATCH; ascending tails + boundary zeros |
| perms full __const | 195, top-25 named non-Msh | 195, top-25 identical off/owner/vals | MATCH |
| deflate-order perms | 2 | 2 @0xb6404,0xbe998 | MATCH |
| Kraft rep_distance* | 28565/2^30, 4223/32768, 675/65536 | identical | MATCH, all !=1 |
| Kraft maximal ≤15-runs | 2347 tested, 6 exact degenerate | 2347, 6, same offs/vals | MATCH |
| length limit | maxes 30/15/16 | same | MATCH; 30>15 falsifies length-array |
| LUT hunt grid 10×(n,mb) | 0 windows /243480 u16 | 0 windows /243480 u16 | MATCH |
| lzbitmap LUT controls | rejected (lows incl 0) | same via sigs.lut_runs, full hists §R3.30 | MATCH |
| synthetic LUT | fires {2:512} | fires {1:1024} via sigs.lut_runs | MATCH-conclusion; construction differs (note 1) |
| anchors | 6 Huffman SYMBOL | 6/6 ×1 each in nm-270.txt | MATCH |

Note 1: sibling replicated each entry consecutively; mine interleaved 0..511 twice.
Both pow2-only → both fire. Detector validity proven either way.
Extras (hunt completion): rep_distance8-full72 Kraft 352931/65536 !=1;
maxDistance-as-bytes !=1; head-gap44 !=1; whole-176B-Msh-region !=1 [MEASURED].

## §6.5 buckets — FIRES on reference tables; NO Msh bucket table [MEASURED]

sigs.bucket_scan (adds nondecr filter + mod-wrap deltas) vs sibling raw-delta scan:

| w | sibling | sigs | adjudication |
|---|---|---|---|
| 4 | 14 (9 named T + 403816-dict T + 4 dict F) | 13 (10 T + 3 dict sub-runs) | ALGO-DIFF, data identical (note 2) |
| 2 | 4, all T | 4, identical | MATCH |
| 1 | 78 (75 T + 3 dict F) | 86 (75 T + 11 wrap-artifacts) | ALGO-DIFF, data identical (note 3) |

Note 2: sigs enforces nondecreasing + reseeds: 615988/616108/616196 dict runs become
contained sub-runs @616012/616128/616216; 616332 yields no ≥8 sub-run. 9 named tables
bit-identical (BrotliIns/CopyBase, LSym/MSym/DSymVBase, pos_slot, kInsertOffset,
base_length, base_dist). No Msh table at any width either way.
Note 3: sigs `(v[i+1]-v[i]) % mod` counts 255→0 wraps as delta-1 → 11 extra runs
(first=255). Sibling raw subtraction the conservative read. Both: sole Msh touch =
rep_distance4+5 delta-1 tail (5..15, 11e) — trivial ascending bytes, not a bucket table.
Cross-checks: first==9 → 0 runs [MEASURED]; tops [60..229372 legit, max 229372 LZFSE-D;
dict coincidences to 959590450] — no legit top near 2^24 [MEASURED].
maxDistance 7×u32 = {0,0,0,4096,65536,1048576,0x80000000} identical [MEASURED];
deltas [0,0,4096,61440,983040,2146435072] — prose refinement: one delta (4096) IS pow2,
no run, none =16777216 (note 4). INFERRED(weak): no static window corroboration.
FINDINGS prose miscount: "5 dict nondecr=False" → actual 4 (403816-dict is nondecr=True
per sweep-results line 119-120 AND my replication). Data tables unaffected.

## §6.6 FSE/tANS — NON-FIRE [MEASURED]

fse_freq_scan k=256 full __const: 0/243225 windows (sigs, 1.6 s) = sibling 0.
Synthetic sum-4096 fires [MEASURED]. VBase/VBits relation 63/63 True on LZFSE control
[MEASURED]. Msh span: zero-run+boundary [0]×16+[16] @398241 only [MEASURED].
Anchors: lzfse_decode_lmd, getDSymbolFromValue.sym, kDSymbolVBase/VBits,
fse_adjust_freqs, FSE_mask_lsb64.mtable ×2 — all present [SYMBOL]. No cursor (static).

## §6.7 rANS — NON-FIRE [MEASURED]

CDF runs ≥16: 0 in TEXT+DATACONST+DATA × w{2,4} via sigs.is_cdf (terms 4096/16384/65536).
Sibling tested 4096/65536 only; sigs adds 16384 — still 0, strictly stronger [MEASURED].
__common 4608 zerofill N/A static [MEASURED]. Synthetic CDF fires incl 16384-term.

## §6.8 range-coder — NON-FIRE (all 4) [MEASURED]

u16==1024: __const n=572 maxlen=2 total=580; whole n=664 maxlen=2 total=672 — identical.
memset_pattern16: import present [SYMBOL]; 11 call sites, callers =
lzx_huffman_tree_compute_lookup_from_code_len ×1, rav ×2, Brotli ×8, Msh 0 [MEASURED].
Text patterns (own otool): lsr#11 72/0, (lsr|asr)#5 209/0, #0x800 44/0, #0x1000000 4/0 —
all identical [MEASURED]. Msh movk-lsl#16 ×9 → {0x4EF8C(+0x100000 orr),
0x2156C, 0x97CB4C1DB100 ×4 sites, 0x3779B100 ×3 sites}, none =1<<24 [MEASURED].

## §6.9 ctx-mixing — NON-FIRE [MEASURED]

Stretch: 2938 prefilter survivors → 0 sigs.is_stretch fires (sibling 0).
Synthetic antisymmetric fires [MEASURED]. Squash: 0 (sibling 0). cosl quantiser LUT 65B
monotonic 0..15 @0x25d377100 [SYMBOL+MEASURED]; cosmix/cosl 21 syms reference-only
(R3.23-24). Msh span 132 B cannot host 256/4096 LUT [MEASURED].

## Extras — confirmed with one count correction [MEASURED/SYMBOL]

Msh bounds: decode 3612, FetchStream 224, encode 7908, Flush 2344, AppendStream 184,
scratch stubs 8 + 52 — all match [SYMBOL]. Call graph 29 bl, exact histogram:
memcpy 11, FetchStream 4, AppendStream 4, Flush 2, bzero 2, stack_chk_fail 2,
memmove/memset/HuffmanBufferDecodeIO/HuffmanBufferEncodeIO ×1 — DecodeIO via
FetchStream @0x25d2a0e98, EncodeIO via AppendStream @0x25d2a3718; zero
FSE/ANS/range/cosmix [MEASURED]. adrp 19 total; const targets {0x318,0x33c,0x34c,
0x35c,0x370,0x380,0x3a4} all confirm — BUT split is 15+4, not 16+3: 4 off-image adrp
(decode prologue/epilogue + Flush ×2), all stack-guard GOT pattern
(adrp;ldr#0xaf8;ldr[x]) → 0x2618d7af8 [MEASURED]. Footprint 176 B @0x310-0x3BF
unaffected. Loads: decode ldrb ×6 (2/table, [base,x23]) + ldp q-pair @0x318 (ones);
encode ldr-u32-indexed ×6 @0x3a4 + ldp q-pair @0x380 + ldr q @0x370 [MEASURED].
Head gap 44 B = 01 02 04 08 10 20 40 80 + u32 1 ×9, byte-exact [MEASURED].
Msh span 176 B sha-prefix 12859508ac85bc86 [MEASURED].

## R3.25–30 accounting

R3.25 all §6.4–6.9 run, fires + non-fires valued ✓. R3.26 Fraction-exact ✓.
R3.27 w={1,2,4} full __const ✓. R3.28 NO dynamic corroboration → NO family clause
may enter 02 ✓. R3.29 Huffman static non-fire → STOP + REPORT (this file) ✓.
R3.30 histograms: 0 LUT candidates; lzbitmap controls full hist —
fast_unpack_dist nruns 1145 [(1,638),(2,286),(3,126),(4,54),(5,22),(6,8),(7,2),(8,9)]
pow2=False; unpack_perm [(1,910),(2,37),(3,8),(4,4)] pow2=False;
pack_perm [(1,660),(2,126),(3,36),(4,1)] pow2=False;
unpack_dist_perm [(1,2050),(2,1)] pow2=True-but-lows-incl-0 → correctly rejected ✓.

## Verdict (R3.29 STOP + REPORT — no family claim)

FIRED (reference tables only, all non-Msh): bl_order needle ×2 (zlib _bl_order +
breverse tail); bucket sweeps on 9 named Brotli/LZFSE/zlib tables; VBase/VBits
relation 63/63 (LZFSE); all synthetic positive controls.
STATIC FAMILY: NONE — every §6.4–6.9 Msh-directed check non-fires.
INFERRED(moderate): Msh entropy tables runtime-built (176 B static footprint; no
static lengths/LUT/buckets/CDF/probs; HuffmanBuffer DecodeIO/EncodeIO call edges) —
needs Stage 3 scratch-dump + cursor direction. NOT a family verdict; R3.28 bars 02.
PERM: NONE-exhausted — sigs.find_permutations lo∈{6,8,12} on 176 B Msh-read region
yields only boundary artifacts; zero 15–25 distinct-byte windows; no 19-ish
non-deflate permutation in any Msh-attributed or Msh-read byte; full-const 195 runs
top-25 all named non-Msh. Static byte hunt complete; runtime-built order needs Stage 3.

## Unresolved

U1 table-inventory path: RESOLVED — brief-path file exists, byte-identical to workdir
copy (cmp clean). U2 APPLE-DOC Huffman prose: OPEN (no re-fetch; wall bans web here).
U3 R3.28 dynamic corroboration: OPEN, Stage 3 scope. U4 maxDistance index
range/semantics: OPEN (indexed-u32 ×6 encode-side confirmed; first word 0).
U5 off-image adrp: RESOLVED — 4 stack-guard GOT loads (sibling said 3; corrected).
U6 (new): 56 B unnamed u32-ish data @0x36c–0x3a4 (zeros,1,2,3,1…), read by
encode-side vector loads @0x370/@0x380 — OPEN, needs attribution/Stage 3.
U7 (new): encode movk constants 0x97CB4C1DB100 / 0x3779B100 (mul+lsr idiom) recorded
as values only — semantics OPEN, out of §6 scope.

## Annex — 9 named bucket base[] arrays in full [MEASURED]

BrotliInsBase(24): 0 1 2 3 4 5 6 8 10 14 18 26 34 50 66 98 130 194 322 578 1090 2114 6210 22594
BrotliCopyBase(24): 2 3 4 5 6 7 8 9 10 12 14 18 22 30 38 54 70 102 134 198 326 582 1094 2118
LSymVBase(20): 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 20 28 60
MSymVBase(20): 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 24 56 312
DSymVBase(64): 0 1 2 3 4 6 8 10 12 16 20 24 28 36 44 52 60 76 92 108 124 156 188 220 252
 316 380 444 508 636 764 892 1020 1276 1532 1788 2044 2556 3068 3580 4092 5116 6140 7164 8188
 10236 12284 14332 16380 20476 24572 28668 32764 40956 49148 57340 65532 81916 98300 114684
 131068 163836 196604 229372
pos_slot(30): 0 1 2 3 4 6 8 12 16 24 32 48 64 96 128 192 256 384 512 768 1024 1536 2048
 3072 4096 6144 8192 12288 16384 24576
kInsertOffset(24): = BrotliInsBase verbatim
base_length(28): 0 1 2 3 4 5 6 7 8 10 12 14 16 20 24 28 32 40 48 56 64 80 96 112 128 160 192 224
base_dist(30): = pos_slot verbatim
All deltas pow2 + nondecreasing (verified). Deltas match sibling's (theirs truncated).
