# LZMESH Stage-6 Implementer Spec (SPECFINAL-v12, 27-only)

Version: v12 = v10+v11 dual-merge (SPEC-MERGE-R1: both PASS,
both C1-retracted; VERIFY-R7 fork-REFUTED + VERIFY-R8 v11-PASS
reconciled; SUPERSET — v10 fuller S3.7 + v11 3+31-notation
note folded, choice recorded in DEF2-CERT-R9 §3); body
otherwise verbatim from v10. v10 = v9 + S3.7 C1-RETRACT
(SPEC-APPLY-R7 per U34-REEXAM-R1: w23 formula RETRACTED,
behaviorally-34-free statement + no-34-either-side record;
C2 lane-tag + C3 count notes). v11 = v9 + S3.7 C1-RETRACT
(SPEC-APPLY-R8; V10-FORK repair re-based on v9, fork later
refuted as timing-artifact per VERIFY-R7 §2). v9 = v8 + S5.7.e
encode-scratch table (SPEC-APPLY-R6 first-hand: E00 323468 /
E01 1372044 / E05 1388428 / E09 8728460 + 0x4000-iff-level>1
rule CONFIRMED); body otherwise verbatim. v8 = v7 + S5.6 pool
evidence (Q37+Q38 519/500 POOL-CONFIRMED) + S5.7.a battery
evidence (Q39/Q40 77/77 DET+RT + level-delta table); body
otherwise verbatim. v7 = v6 + S5.6 band-rule PROBABLE->
CONFIRMED (Q36 lane-verdict). v6 = v5 minus R2-F1 blank line
before S4.8 (ordered revert per SPEC-AUDIT-R2 §5 branch-1).
Date: 2026-09-18. V2 FROZEN bible; v2 line-cites stay valid
via V2-V3-MAP.md. Changelog: S5.6 pool close (v6-G3 scale
note RETIRED; 56 band cleans; G2 now 24 candidates) + S5.7.a
battery77 fold; F1 line carries; S5.6 R38 extension otherwise
unchanged. v4 scope: see DEF2-CERT-R3 §3 (499d499 recorded).
v7 scope: see DEF2-CERT-R4. v8 scope: see DEF2-CERT-R5.
v10 scope: see DEF2-CERT-R7 §3 (C1-RETRACT recorded).
v11 scope: see DEF2-CERT-R8 §3. v12 scope: see DEF2-CERT-R9 §3
(dual-converge recorded; v10+v11 both superseded).

Version: v2 = SPECFINAL v1 + 37 spec-query rulings folded (16 PROVEN /
20 PROBABLE / 1 OPEN-guess). V1 text preserved; amended clauses carry
[AMENDED Qn]. Amendment log: AMENDLOG.md in this directory.

Scope: clean-room Stage-6 implementer spec, sections S1-S7 + appendices.
Wall: KICKOFF full; 03 full; 02 lines 1-1001 only (scaffold format); 10
lines 133-298 once; FINDINGS full sequential; no LZMESH-doc search.
27-only: no Pal/26.5 values as evidence; 26.5 legs discarded per scope.
Numbering: S1-S5 follow docs/02 Part A scaffold numbering as used in
FINDINGS Part-A verdicts; S6-S7 per KICKOFF areas (distance; reserved
bits) with local clause numbers. Every clause cites CR ids.
Tags: [holds-host/sim27] = byte-identity replayed host27+sim27-24A434;
[single-host27] = host27 only (breadth via R-130).
Severity: MAJOR = blocks byte-identity/conformance claim; MINOR = edge,
bounded, or wording residual. Each OPEN carries implementer instruction.

## S1 — Container framing and API surface

### S1.1 One-shot buffer API only
Rule: The port MUST drive LZMESH through the four one-shot buffer
functions only (encode/decode buffer + encode/decode scratch size).
No LZMESH streaming path exists; streaming init returns -1 for all
four levels in both directions, state stays NULL, destroy returns -1.
The port MUST NOT ship LZMESH lane/cursor/flush/reinit code.
Evidence: CR-1028, CR-1029, CR-1032, CR-1040, CR-1041, CR-1042,
CR-1043, CR-1044 [holds-host/sim27 for buffer paths; stream-absence
single-host27].
OPEN: none.

### S1.2 Selector set and rejection
Rule: The port MUST accept exactly {0xE00, 0xE01, 0xE05, 0xE09}.
E02-E04, E06-E08, E0A-E0F MUST encode to 0 with scratch 0/0.
Dispatch mask is 0x223 (bits 0,1,5,9); invalid levels reject pre-S0.
Dispatch runs pre-S0: invalid dispatch rejects before S0
zero-handling (DISP x0 all 12 invalid; T2 absent). n=0+valid ->
ff. Invalid+n=0 untested -> R-102 closes via 2-cell deck.
[AMENDED Q21 PROBABLE interim]
Evidence: CR-992, CR-1030, CR-1031, CR-1022, CR-1143, CR-1178,
CR-964, CR-1010, CR-1012, CR-130
[single-host27; selectors holds-host/sim27 via CR-1084/CR-1143].
OPEN: none.

### S1.3 Full-integer selector match
Rule: API boundary MUST accept FULL 0xE00-form ONLY (0xE00/0xE01/
0xE05/0xE09; all else -> 0; full-integer match, no low-byte masking).
Wide ids (0x10000, 0x1E05, 0x100E05, 0x80000E05, negatives) MUST all
return zero. Interior MUST dispatch on the BARE value after sub-0xE00
(0->L0 1->L1 5->L5 9->L9 else fail-0). Port entry comparison MUST
match full-form (flip chosen-A line at entry); bare below the strip
point. [AMENDED Q20 PROVEN; entry line flipped A->layered]
Evidence: CR-1030, CR-1033, CR-022, CR-964, CR-040, CR-1010,
CR-1012, CR-1013 [single-host27].
OPEN: none.

### S1.4 Selector-blind decode
Rule: The decoder MUST take no level input; one shared decoder
decodes all four levels (E05 decoder decoded E00/E01/E05/E09 outputs
308/308 and 184/184). Stream sniffing MUST NOT route LZMESH:
identify on E05 bytes returns -1 and no msh arm exists.
Evidence: CR-993, CR-1030, CR-1032, CR-1152, CR-1291 [holds-host/sim27].
OPEN: none.

### S1.5 Scratch size table
Rule: Decode scratch MUST be 65536 for all selectors. Encode scratch
MUST be E00 323468, E01 1372044, E05 1388428, E09 8728460
(0x4ef8c/0x14ef8c/0x152f8c/0x852f8c). Undersize encode scratch is
fatal (64B SIGSEGV); undersize decode scratch is silent heap overflow
with correct output and MUST fail harness gates.
Evidence: CR-1031, CR-1206, CR-1208, CR-1212, CR-1306, CR-1332,
CR-1338 [holds-host/sim27].
OPEN: none.

### S1.6 NULL scratch equivalence and determinism
Rule: NULL scratch MUST be byte-identical to caller-supplied scratch
of canonical size. Re-encodes MUST be byte-identical (determinism);
re-decodes MUST be byte-identical.
Evidence: CR-1031, CR-1086, CR-1206, CR-1212, CR-1231 [holds-host/sim27].
OPEN: none.

### S1.7 API edge vectors
Rule: The port MUST reproduce: enc0 = 1B `ff` (valid selector
only; invalid+n=0 -> R-102 per Q21); dec0 = 0; enc1(`A`) =
7B `00 01 00 00 00 41 ff`; truncation returns 0; tiny dst returns a
silent correct prefix. NULL dst is legal only at cap 0 (else SIGSEGV
iff cap suffices); NULL src legal iff len 0; no errno signalling.
Evidence: CR-1031, CR-1042, CR-1074, CR-1206, CR-1209, CR-1212,
CR-1143 [holds-host/sim27].
OPEN: none.

### S1.8 Sizer by block walk, no magic sniff
Rule: Callers MUST size decode output by walking blocks summing
decoded_size to 0xFF; MUST NEVER trust rc==cap (silent partials both
gens). No magic sniff exists; algorithm id travels out-of-band.
Sizer MUST be framing-only: tags + C1-C7 + truncation + END-exact
+ zero trailing (02 S2.8 walk verbatim). Payload-invalid (footer
modes/counts, Kraft, replay C13-C21) MUST be decoder-only; walk-ok
+ decode-0 forges exist as proof. [AMENDED Q9 PROVEN]
Sizer MUST gate by analogy: reject src with bit31 set, mirroring
the S6.5 entry gate. >2G inputs unprobed either way (U4); gate
conformance on <=2G inputs only. [AMENDED Q10 PROBABLE interim]
Evidence: CR-1044, CR-1327, CR-1329, CR-1146, CR-076, CR-077,
CR-078, CR-042, CR-053, CR-125 [holds-host/sim27].
OPEN: none (S1.8).

## S2 — Block structure and container walk

### S2.1 Tags
Rule: Block tags MUST be 0x00 (RAW), 0x01 (COMP), 0xFF (END).
Any other tag MUST reject with 0. Reject census is 0-only; no -1,
no partial, no errno.
Evidence: CR-1092, CR-1152, CR-1209, CR-1291 [holds-host/sim27].
OPEN: none.

### S2.2 RAW block shape
Rule: RAW block = tag 0x00 + u32 decoded_size + size bytes + END
handling per S4.8. Raw copy MUST be memmove-class over
min(ds,remaining) INCLUDING trailing bytes, then reject checks run;
ds0 MUST copy 0 bytes and reject. Recents carry across RAW (S3.12).
Evidence: CR-1096, CR-1100, CR-1102, CR-1208, CR-1209 [holds-host/sim27].
OPEN: none.

### S2.3 COMP block header
Rule: COMP block MUST be tag(1) + ds u32LE @1 + bo u16LE @5 + fo
u16LE @7; offsets from block byte 0; block len = fo+10. Reject
any other width/base/len reading. Footer_offset MUST satisfy
fo<ds (strict C6) and bo<=fo (C5); bo<9 rejects (C4). ds0 rejects
(C2). Per-block COMP iff D>fo; D<=fo (including D==fo) MUST take RAW.
[AMENDED Q1 PROVEN]
Evidence: CR-965, CR-969, CR-1010, CR-1013, CR-1096,
CR-1102, CR-042, CR-053, CR-102, CR-125, CR-585 [holds-host/sim27].
OPEN: none.

### S2.4 C6/C7 strict gates
Rule: C6 (fo<ds) and C7 (no trailing bytes past END region) MUST be
strict `<`, never `<=`. 9xlen2 (19<19) and RAW-1000 reject. Sizer/
walk side MUST reject when END does not land exactly (trailing
bytes past END / gap); decoder side MUST return on END and ignore
trailing (S4.8). Pin vectors: RAW-1000+END exact -> sizer accept;
RAW-1000+END+k trailing -> sizer 0 AND decoder 1000. Fallback:
probe lacking END entirely -> S4.8 exhaustion rule (written==cap
? written : 0). [AMENDED Q8 PROBABLE]
Evidence: CR-1096, CR-1098, CR-1102, CR-1253, CR-1291, CR-053,
CR-092, CR-093, CR-094, CR-095, CR-125, CR-127 [single-host27].
OPEN: none.

### S2.5 Footer layout
Rule: Footer MUST be five u16 in order: modes, tok_count, len_count,
lit_count, dist_count. Modes pack m1|m2<<3|m3<<6|m4<<9 with
m1=lit, m2=tok, m3=len, m4=dist (fetch order). Mode nibbles ascend
bits 2:0/5:3/8:6/11:9 = lit/tok/len/dist; Append/Fetch call order
A1..A4/F1..F4 = lit,tok,len,dist (RAW 0, REPEAT 1, HUFFMAN 2).
Footer COUNT slots stay tok,len,lit,dist (separate fact, unchanged).
Harness modes-[1,1,1,0] (=0x49) is symmetric and cannot
disambiguate; confirm with an asymmetric-modes vector.
[AMENDED Q2 PROVEN; labels flipped A->B]
Count gates C8..C12 keep 02 S2.6 meanings (C8 tok!=0; C9 tok<=ds;
C10 len<=ds; C11 lit<=ds; C12 dist<=tok). Inferred modes/count0/
lane/Kraft/bitmap concepts belong to S2.6/S3.3/S3.7/S3.8 fetch/
header clauses; label fetch gates distinctly, never C8..C12.
[AMENDED Q12 PROVEN; naming only]
Counts feed the S5.4 spend identity and the S3 cursor.
Evidence: CR-1019, CR-1290, CR-1332, CR-1334, CR-050, CR-073,
CR-332, CR-052, CR-042 [single-host27].
OPEN: none.

### S2.6 Empty-substream mode rule
Rule: A substream with count 0 MUST use mode RAW. HUFFMAN or REPEAT
with count 0 MUST reject. Holds for len0 (21/27/28 triple),
lit0/tok0 (confounded, same rule), dist0-HUFFMAN (same rule).
Evidence: CR-1091, CR-1093, CR-1094, CR-1254, CR-1262 [single-host27].
OPEN (MINOR R-010): dist0-HUFFMAN + clean lit0/tok0 variants unprobed.
Implementer: implement the general count0-RAW rule; gate conformance
on len0 vectors only until R-010 closes.

### S2.7 Degenerate vectors
Rule: Empty input MUST encode to single byte `ff` and decode to 0.
Single byte `A` MUST be `00 01 00 00 00 41 ff`. min2-ACCEPT: S3.13
27B forge MUST decode 16777216 with sha e6c907c2.
Evidence: CR-1031, CR-1084, CR-1098, CR-1143, CR-1145 [holds-host/sim27].
OPEN: none.

### S2.8 Container walk
Rule: The walk MUST verify sum(ds)==n, END lands exactly, zero
trailing bytes. Last-block footers legitimately differ from
middle-block footers (end-lookahead re-emit); leading-block bytes
stay prefix-identical while totals change emission via tail-absorb.
Terminator overhang +2 MUST clamp to ds, never reject.
Evidence: CR-920, CR-972, CR-1064, CR-1090, CR-1102, CR-1128,
CR-1165 [holds-host/sim27].
OPEN: none.

### S2.9 Prefix causality
Rule: Parse MUST be prefix-causal (same prefix parses identically;
pre-cut mutations shift the cut, post-cut mutations do not).
Emission is total-size dependent via tail-absorb: the same prefix
with different n may emit a different leading block. Tails 1-8 MUST
absorb; tails >=9 MUST split.
Evidence: CR-955, CR-957, CR-958, CR-972, CR-1183, CR-1184
[holds-host/sim27].
OPEN: none (S2.9).

## S3 — Entropy coding and match representation

### S3.1 Four substreams
Rule: Each COMP block carries four substreams: literals, tokens,
lengths, distances. Each has an independent mode (S3.2) and its own
Huffman table when HUFFMAN. Fetch order is lits/toks/lens/dists.
Evidence: CR-1019, CR-1256, CR-1290, CR-1332, CR-1334 [single-host27].
OPEN: none.

### S3.2 Modes RAW/REPEAT/HUFFMAN
Rule: Mode 0 = RAW byte region, 1 = REPEAT one byte x count
(const fill via memset), 2 = HUFFMAN via lane DecodeIO after own
header. Decoder dispatch: w4==0 memcpy, ==1 memset, ==2 DecodeIO;
modes 3-7 reject. Single-value streams decode as HUFFMAN even
though the encoder emits REPEAT. A bitstream without H is legal.
Evidence: CR-1090, CR-1093, CR-1192, CR-1256, CR-1291, CR-1332
[single-host27].
OPEN: none.

### S3.3 Lane framing and index
Rule: No lane-header exists at region start. Region MUST be lane
payloads [bo,bo+payload) + index at END (payload..fo). index_bits
= last_byte>>3 (1..23); index_size = max(4,(7*ib+12)>>3); seven
packed LSB-first fields = lane0..6 byte lens; lane7 = remainder;
starts cumulative, each <= payload; field read via u32le load
(S3.3.f read idiom, not a header struct). Substream boundaries are
lane bit-positions (headers chain per S3.6), not byte offsets.
Dissection: c_code200k ib5 index `39 ca 18 5f 2c` -> fields
25,17,18,17,17,15,17 lane7=18; empty case S3.13 (bo==fo==16).
[AMENDED Q3 PROVEN]
index_bits MUST be range-only 1..23 (no minimality); ib0 and
ib24+ reject. region MUST exceed index (S3.3.b). starts MUST be
<= payload before use (S3.3.d, checked even when lanes unused).
Over-long L7, unused-nonempty, and empty payload rules follow
E-decode tolerance: over-long ACCEPT, empty-payload
(region==index) REJECT.
Evidence: CR-1090, CR-1093, CR-1094, CR-1134, CR-1186, CR-1190,
CR-1291, CR-069, CR-070, CR-100, CR-101 [single-host27].
OPEN (MINOR R-018/U-G1-ibtrunc): ib1 with L0=2 field truncation
unprobed. Implementer: implement range+region+starts checks; leave
truncation behavior to decode-Apple comparison.

### S3.4 Bit-reader and equality
Rule: Offset==payload (S3.4.b equality) MUST pass, not fail. 8B
lookahead overread into index is tolerated (E-decode). Guard pages
never crash (4/4). Refill is sentinel-based 64-bit LSB-first.
Evidence: CR-1091, CR-1093, CR-1094, CR-1255 [single-host27].
OPEN (MINOR R-018/U-G1-lane7): F-lane7 byte-proof pattern prefix
open. Implementer: allow equality + overread; gate on cell-59
ACCEPT vector.

### S3.5 Batching
Rule: Symbol batches MUST be 40 per batch round-robin over 8 lanes
(i%8); suffix batches 16 per batch with all-lanes refill including
packed lengths (33 = packed7+sym26). Per-symbol refill is forbidden.
Batch-40/16 crossings MUST decode (lit40/41, dist16/17 vectors).
Evidence: CR-947, CR-1090, CR-1093, CR-1256, CR-1262 [single-host27].
OPEN: none.

### S3.6 Substream order and suffix onset
Rule: Headers chain in fetch order; the 2nd HUFFMAN header continues
at the continued offset and MUST be parsed (2nd Kraft-over rejects).
Lit-first replay: literal runs emit before the match in the same
token. Distance suffix routes through lanes iff d>=9 (d<=8 sb=0,
no lane bits; d=9 sb=1 first suffix bit).
Evidence: CR-1090, CR-1093, CR-1141, CR-1256 [single-host27].
OPEN: none.

### S3.7 Huffman tables
Rule: maxlen MUST be 10 (symbols) / 5 (meta), enforced by build
param and quantum rebuild; no 15 anywhere. Lengths come from
package-merge with quantum capped at maxlen; overflow doubles
quantum and rebuilds (plain-Huffman+clamp is forbidden). The
v9 w23 weight formula is RETRACTED (U34-REEXAM-R1 C1, no
basis): no oracle observes value 34 anywhere (Q28 end-to-end
0/14 CONSTRUCT), and the coordinator decompile shows no
34-valued construct in the decode path (no scalar, table,
context, or bound) — no 34 on either side. Under its only
self-consistent reading the retracted formula was behaviorally
34-free (range capped <= maxlen; "34" = 3+31 notation, 3..11
capped <=10, never a value, not a rescue); as a whole it still
owes Q28 §8 .need gates (weight-ledger,
boundary-consistency, head-fit). Codes MUST be canonical
ascending per-length, stored bit-reversed LSB-first; Kraft MUST
gate exact (==0x10000 else fail). Decode tables are 2^maxlen
via table-index (tree-walk forbidden). =10 ACCEPT iff
meta[10]!=0 + main-max10 + Kraft1024 both levels. [C1-
RETRACTED per U34-REEXAM-R1; C2 "u34" = Huffman-lift probe-
lane tag, zero 34-valued content; C3 "10:34" = histogram
count, not a value]
Evidence: CR-1057, CR-1058, CR-1060, CR-1062, CR-1090, CR-1253,
CR-1256, CR-1262 [single-host27].
OPEN: none (S3.7).

### S3.8 Two-level headers
Rule: Per HUFFMAN substream from lane 0 MUST: refill -> 11x3b meta
-> refill -> 32b group bitmap (LSB-first, nonzero) -> build meta
table (Kraft 1024) -> decode used=8*popcount lengths via S3.5
batched round-robin across ALL 8 lanes (no re-align) -> scatter
ascending (set bit g <- next 8 values -> length[8g..8g+7]) ->
build 256-symbol table (Kraft 1024) -> decode count symbols. Codes
canonical ascending, bit-reversed LSB-first, 2^maxlen table-index;
maxlen 10/5. Decoder inputs = transmitted lengths (package-merge
encoder-side only). Dissection: h_skew250 lane0
`09 00 00 00 00 02 00 00 0c` (meta0=1 meta1=1 rest 0; bitmap 0x100).
[AMENDED Q4 PROVEN]
Bitmap MUST be non-zero; meta max 7; extra-zero-group tolerated.
Degenerate single-value meta MUST map to two 1-bit codes. Kraft
exact 1024 both levels; over/under/single-len10-sum1 all reject.
Evidence: CR-1058, CR-1060, CR-1090, CR-1093, CR-1253, CR-073,
CR-074, CR-020, CR-021 [single-host27].
OPEN: none.

### S3.9 Token grammar
Rule: token = (lit<<6)|(sel<<3)|len with sel = new?4:rep.
Format-min is len 2 (S3.9.b). The encoder MUST use rep in {0,1,2}
when new==0 and MUST never emit sel 3 (rep3 dead: 0/289266 toks +
0/28388 site hits); the decoder MUST still accept the 32 rep3
values as grammar-legal. S3.9.c 9-claim is NOT a universal parser
floor (fresh 3-8 coded); see S7.3.
S3.9.b is an accept-rule (mc0 legal, MUST accept), not a
reject-rule; grammar-expressible ml>=2 always; nothing to reject.
Harness len<2 vector MUST expect accept (mc0 -> ml2). [AMENDED
Q16 PROVEN]
Category correction: no sel field exists for new=1; sel 5/6/7 =
new-dist tokens with len_short 8..15/16..23/24..31 (bits 4:3 are
len-hi). Rejecting them breaks most real matches. sel3 (rep3):
decoder MUST accept all 32 values; encoder MUST never emit. u3b
G-u3-4 fail-closed MUST flip. Harness sel5/6/7 forge MUST expect
accept. [AMENDED Q17 PROVEN; conflict resolved for dec-u2]
Evidence: CR-959, CR-960, CR-961, CR-962, CR-963, CR-1107, CR-1113,
CR-1228, CR-1230, CR-064, CR-145, CR-063 [single-host27].
OPEN: none.

### S3.10 Length codec
Rule: decode_len(short,escape) MUST: short!=escape -> short; else
extra=*cur++, extra==255 -> u32le REPLACES extra (cursor+=4),
return escape+u32 (ff case).
Escapes: lit 3, rep-len 7, new-len 31. Rest 255
(value=escape+255) -> 5B (`ff ff 00 00 00` = ff + u32le 255).
lit_run = lit (decoded lit value; pre-emit counted in total;
total=(first?1:0)+sum lit_run+sum ml==ds). Only exact byte-count
step: extra 254->1B / 255->5B (lit_run 257->1B / 258->5B). "L195"
names no separate boundary in evidence; implement escape+extra.
Worked: S3.13 (`07` + `ff f6 ff ff 00` -> mc16777213 ml16777215);
N263/264/265 ladder. [AMENDED Q5 PROVEN]
rep (new=0): len_short 0..6 direct, 7->escape. New (new=1): 0..30
direct, 31->escape. Base = escape+extra via lenbytes (ff->u32
chain per Q5). match_length = match_code+2; mc0 legal (FORMAT min
2). Vectors: run64 `07`+`36` (mc61 ml63); N34 `74` (len20); N35
`7f`+`00` (mc31 ml33); rep7esc `c7`+`41 01 01`; N200p3 `bf`+`a4`.
[AMENDED Q6 PROVEN]
C16 (len decode) runs before any copy of that token.
Evidence: CR-982, CR-1096, CR-1138, CR-1141, CR-1307, CR-066,
CR-064, CR-102, CR-103, CR-063 [single-host27].
OPEN: none.

### S3.11 Distance codec
Rule: symbol MUST be (sb<<3)|low3; d=(8<<sb)+low3+8*suffix-7 (u32).
Suffix i MUST come from lane i%8 LSB-first, in a separate pass
after the 4th substream from continued bitpos (no re-align),
batch-16 all-lanes refill. Slot MUST advance over ALL distances
incl sb=0 (0 bits). Wrap-concat across rounds. Worked: B2 RAW
suffix h_tiny60 dsyms `0c 0a 09 14` -> sb1,1,1,2 bytes
`02 03 03 05` -> suf 0,1,1,1 -> d 13,19,18,37; M2 dc8 / M3 dc9
(suf8->lane0) / M4 dc19 (no mark at 16). Corners sb0-HUFFMAN +
unaligned-sb3 -> Q19/R-011. [AMENDED Q7 PROVEN modulo R-011]
sb inverse: v=d+7, sb=floor(log2 v)-3; d_max(sb)=2^(sb+4)-8
(sb0->8, sb8->4088). [AMENDED Q32 PROVEN; no flip needed]
Even d, U-sb3 aligned, and sb0-aligned-RAW all MUST accept.
Limits/wrap live in S6.
Evidence: CR-947, CR-953, CR-1090, CR-1130, CR-1134, CR-1220,
CR-1290, CR-158, CR-156, CR-157, CR-074, CR-109 [single-host27].
OPEN (MINOR R-011): sb0-HUFFMAN (D01-D05) + unaligned-sb3 (E04)
need the H1 harness. Implementer: implement i%8 + all-slots-advance
incl sb=0 (Q7); gate on RAW-lane vectors until R-011 closes.
[AMENDED Q19 PROBABLE interim]

### S3.12 Recents
Rule: recent[4] MUST init {1,1,1,1} with 16B atomic move-to-front
shift per token (S3.12.a). Recents MUST carry across blocks
including across RAW (S3.12.b/c, D4-crosses-RAW proven). RAW path
MUST save/restore recents; encoder restores on RAW fallback.
Evidence: CR-1099, CR-1102, CR-1289, CR-1332, CR-1334 [single-host27].
OPEN: none.

### S3.13 Canonical vectors
Rule: The port MUST reproduce: 16M-run S3.13 27B (flags 0x0009,
lit1/tok1/len5/dst0) accepted all legs; min2-ACCEPT 27B->16777216;
E00 'A'22 COMP (tok 0xC0); fresh-22 pair (n21 RAW 27B / n22 COMP
23B modes-[1,1,1,0]); E00-flip pair (120 RAW / 121 COMP).
Evidence: CR-1067, CR-1084, CR-1088, CR-1139, CR-1144, CR-1198,
CR-1238 [holds-host/sim27].
OPEN: none (S3.13).

## S4 — Decoder and replay conformance

### S4.1 First byte and lit-first
Rule: Entry position is 1 with the first byte literal. Replay MUST
be lit-first: the token literal run copies (zero-fill overrun, no
check) before dist-resolve (C14) + C13. First-block lit0 MUST
reject iff literal_count==0 (02 S4.1.b verbatim: first block
compressed AND literal_count==0 -> reject). First token's lit
field irrelevant (first-byte rule emits literals[0] pre-token;
litc==0 => no literals[0]). [AMENDED Q18 PROVEN; flipped A->B]
No ghost reads (D8-first-L12 rejects).
Evidence: CR-906, CR-928, CR-1096, CR-1102, CR-1291, CR-075,
CR-080 [single-host27].
OPEN: none.

### S4.2 Window, scratch layout, ceilings
Rule: Refs MUST resolve cross-block within the output window
(window >=16M; 64K scratch is NOT the window). Scratch layout MUST
be buffers 32B-rounded + 2576 tables, order
u32dist,dsyms,len,lit,tok, whole-stream lifetime; tables-LAST with
(end-S)+0xa10<=0x10000, end aligned. REPEAT-lit ceiling:
round32(R)+64+2576<=65536, i.e. R<=62880 exact boundary
(62880 ACCEPT / 62881 REJECT); RAW wall is C6-first, not scratch.
Multiblock totals >64K MUST be allowed (80004 ACCEPT). T62912
ACCEPT / T62913 REJECT (Pal-derived ceiling FORBIDDEN; use 27.0
F1 model 2576+32+32+round32up).
Evidence: CR-1097, CR-1102, CR-1150, CR-1151, CR-1155, CR-1257,
CR-1287, CR-1294 [single-host27].
OPEN (MINOR U-G1-maxlen11): lengths>10 unreachable via meta
(0..10 only); dead-check status open. Implementer: enforce maxlen
10; do not probe >10 behavior.

### S4.3 Check order and semantics (C13-C21)
Rule: Intra-token order MUST be: lit-len-decode incl C16 (fails
before any copy) -> lit-copy (zero-fill overrun, no pre-reject) ->
dist-resolve C14 -> C13 post-literal strict (reject iff d==0 or
d>w, w = total bytes written so far) -> match-len-decode C16 ->
match-copy -> end checks (C17 tok-exact/C18 lit-overhang/C19/C20
leftover/C21 whole-token remainder) after full replay. C15
collapses into C18 (not observable as pre-check). C16-before-C15
is logical; C14-vs-C16 order is UNRESOLVED (see OPEN). Guards are
loose mid-loop (token_end proxy) with tight exactness at block
end; C13 is tight on both fast and slow paths.
C15 MUST be unobservable as pre-check (collapses into C18).
Mid-loop lit-copy MUST zero-fill overrun without pre-reject. All
lit accounting enforced at block end: consumed<litc -> C18 reject;
token-run overhang -> zero-fill then C18 reject; MATCH overhang ->
truncate to ds (C17 clamp-down); tokens-remain-after-fill -> C21.
Matrix: underuse->C18 / exact->pass / overhang->C18 /
match-over->truncate. [AMENDED Q14 PROBABLE; full overhang-vs-
leftover matrix awaits battery]
Evidence: CR-949, CR-950, CR-951, CR-952, CR-953, CR-1090, CR-1096,
CR-1102, CR-1256, CR-1288, CR-1291, CR-076, CR-077, CR-078
[single-host27].
OPEN (MINOR R-015/R-016): C14-vs-C16 order (W6-71) + C13/C15,
C13/C16, C15/C16 PC pairs need lldb PC order; end-check relative
order C17..C21 open (R-116). Implementer: implement E1-model order;
gate C14-vs-C16 on dst-prefix vectors, not on order asserts.
Implement E1 C14-first interim; gate on dst-prefix vectors per
S4.3, never on order asserts. PC order OPEN per R-015 (W6-71
lldb). [AMENDED Q15 PROBABLE interim]
Implement numeric/E1-model end-check order interim; gate on
dst-prefix vectors + dual-fault cells vs Apple, never on order
asserts. Relative order OPEN per R-116. [AMENDED Q13 PROBABLE
interim; tracked R-116]

### S4.4 Copy, clamp, overlap
Rule: Match copy MUST be bytewise-forward for overlap (d<len,
incl d==1 ~4-5GB/s; no d==1 memset in Apple) and wide
memmove-class for d>=len. Term-clamp: intra-token MATCH overhang
MUST truncate to ds (any amount tested 1..3+); LIT overhang MUST
reject C18; whole-token remainder MUST reject C21. Raw path is
memmove-class (overlap-safe all dirs); in-place decode is safe
iff unread framing (terminator/next-header) sits outside
dst[0:written] (R5-03 vs R5-03d isolates framing-clobber).
Overrun bytes MUST be treated as reject, never emitted as zeros.
Evidence: CR-1096, CR-1099, CR-1100, CR-1102, CR-1208, CR-1239,
CR-1277 [single-host27].
OPEN (MINOR R-014): 1+16 speculative match copy (16B before check,
cap-clamped not ds-clamped) has 2 evidences, needs GAP-04 ladder
confirmation. Implementer: implement clamp rule; do NOT emit
speculative bytes; gate on prefix vectors.

### S4.5 Truncation and partial output
Rule: Errors MUST return 0-only (no -1, no partial codes, no
errno). Short dst MUST return cap with correct prefix (silent
truncation); big dst MUST return ds, never cap. Truncation (19/23)
MUST return 0. Cap-stop order: cap5 stops before bad tag (ret5),
cap20 hits it (ret0). Encode has no trunc-cap (caps1..10 all ret0).
Evidence: CR-1031, CR-1096, CR-1098, CR-1102, CR-1146, CR-1209,
CR-1212 [holds-host/sim27].
OPEN: none.

### S4.6 Silent corruption acceptance
Rule: Data-bit flips MUST decode silently (wrong bytes, no error
signal); 12/12 forge controls prove harness sensitivity. Pad flips
(61/61) MUST decode byte-identical (pads ignored). corrupt@256
MUST return 4096 + 635B prefix identically all legs.
Evidence: CR-1126, CR-1146, CR-1209 [holds-host/sim27].
OPEN: none.

### S4.7 No-sniff rule
Rule: The port MUST NOT sniff LZMESH via ZLIB (false-accept
hazard) or via stream identify (returns -1, no msh arm). Foreign
ZLIB/LZFSE/LZ4 bytes MUST decode to 0; algorithm id travels
out-of-band.
Evidence: CR-1032, CR-1044, CR-1146, CR-1327 [holds-host/sim27].
OPEN: none.
### S4.8 END handling and loop order
Rule: The decoder MUST return on END and ignore trailing bytes
after END (16B ignored). Loop order: cap-stop before bad tag;
tag16 stops exact; staged fail-prefixes abort early (21B/9B).
C7-tail garbage MUST be ignored with no over-read.
Evidence: CR-1098, CR-1102, CR-1209, CR-1255, CR-1261 [single-host27].
OPEN: none (S4.8).

## S5 — Encoder

### S5.1 Determinism
Rule: The encoder MUST be deterministic: same input + level MUST
produce byte-identical output across runs and across NULL vs
explicit scratch. Cross-leg single-sha holds (10x L0 + cross-leg).
Evidence: CR-1031, CR-1086, CR-1158, CR-1206 [holds-host/sim27].
OPEN: none.

### S5.2 Byte-compare against Apple
Rule: Conformance MUST be byte-compare vs Apple output per cell,
never formula-alone. Absolute T2/spends/foots/cuts are
generator-coupled (OUR 31520 vs T2SRC 31552, same mechanism) and
MUST NOT be hardcoded as universals.
Evidence: CR-1064, CR-1066, CR-1067, CR-1069 [holds-host/sim27].
OPEN: none.

### S5.3 Block loop and two gates
Rule: Level dispatch MUST be plain cmp w5 on the BARE value below
the strip point (0->L0 litonly, 1->L1, 5->L5, 9->L9, else fail-0);
entry matches full-form per Q20; no cost/score. TIER-1 per-block:
COMP iff D>fo (fo vs D, never sizes); tail-13-COMP kept over
18B RAW; D==fo->RAW. TIER-2 whole-input: keep iff pre-ff outpos<=n
(<= keeps); fresh-21-RAW vetoed, n22 kept despite total>input.
S5.3.a terminator: rep0 len-2 (token min(run,3)<<6|0x00), class by
R (0:00, 1:lit+40, 2:80, >=3:escape+C0), lc = R-3>=255?5:1, +1
first block; non-final overhang-2 terminators MUST be emitted.
No COMP-vs-RAW size compare exists anywhere.
Evidence: CR-964, CR-965, CR-966, CR-967, CR-968, CR-969, CR-979,
CR-982, CR-986, CR-1010, CR-1011, CR-1013, CR-1099, CR-1102,
CR-1112 [holds-host/sim27].
OPEN (MINOR R-100): n=1 fo=10 shape + fo model generally open.
Gates take (D,fo)/(outpos,n) as inputs; implement TIER-1 D>fo +
TIER-2 outpos<=n exactly. Implementer: implement both gates
exactly; gate on boundary pairs (21/22, 110/111, 74/75, 41/42,
52/53, tails D9/D13). [AMENDED Q37 PROBABLE interim; CR-1010,
CR-1012, CR-1013]

### S5.4 Budget machine and caps
Rule: Budgets MUST be B0 0x4000 -> B1 0x8000 (computed by
doubling, never an immediate) -> B2+ 0xF3F0 sticky clamp;
stop-init 0x4000 quirk; stop=lit+rem recomputed AFTER every token,
frozen on no-match steps. Loop iff pos<stop AND pos+9<=size.
Spend per token MUST be run + lenbytes(1, or 1+4 if extra>=255) +
1 + (5 iff new-dist); first input byte FREE. Overshoot is +0..+6
(1 token); observed px0 16385-16390, px1 32768-32774, capped
62448-62454. TEST2: absorb iff (pos_or_stop)+9>E (9B scan floor);
x1=E absorb else x1=lpos+rem with (rem<=39 || max(tc,lc)<0x4000)
else +0. Tail<=8 absorbs, tail>=9 splits (shared b.hi). S5.4c:
tok pre-check (interior tok<=16384; tail race may emit tok16385
which Apple decoders reject); len post-account (block ends after
tok reaching len>=16384; {16384,16385} observed, both decode).
Precheck (len+lit+tok+5xdist)/16>0xf40 MUST fail -1 (not raw).
Short-tail hashing: loadable-heads-only stands; choice
byte-invisible. Parser 9B look-ahead gate (pos+9<=size;
both-paths) dominates: rem<9 takes never happen regardless of
hashing; tail hashing pollutes nothing observable (stream end; no
later positions). Keep A (no overread). [AMENDED Q30 PROBABLE;
CR-150, CR-330]
Evidence: CR-977, CR-979, CR-982, CR-983, CR-984, CR-985, CR-986,
CR-987, CR-988, CR-990, CR-1014, CR-1015, CR-1016, CR-1017,
CR-1019, CR-1118, CR-1119, CR-1120, CR-1122, CR-1156, CR-1183,
CR-1184 [holds-host/sim27].
OPEN (MINOR CAPS-FAIL-SIDE/R-057): rem>39 AND max>=0x4000 branch
(x1=lpos+0) static-certain, dynamic unobserved; len>=16386
unobserved (mixed-parity cells open). Implementer: implement the
static branch; gate conformance on observed caps only.

### S5.5 Mode selection and rollback
Rule: Mode tests MUST be exact: 0->RAW; all-equal->REPEAT;
8n<=n+73 (n<=10)->RAW; speculative HUFFMAN write + rollback iff
bits>=8n (bitcounts restored, bytes stale-overwritten); tok-RAW
at counts 10-13, HUF at 14 (single-step (13,14]). Test4 (11-13
RAW / multi-distinct rollback) MUST exist (T5 n=51 u=44 case).
Rollback residue PROVEN in output pads (S5.5.b counts-restored /
bytes-kept, residue survives into pads). Const73 header cost.
Evidence: CR-1059, CR-1062, CR-1104, CR-1141, CR-1183, CR-1258,
CR-1262 [single-host27].
OPEN (MINOR R-081/U4): test4 lower edge 11..50 unbisected.
Implementer: implement tests + rollback; gate on T1/T5 + Q00/R02
pad vectors.

### S5.6 Lane padding (S5.6.b replacement)
Rule: S5.6.b pads-zero is REFUTED. RULE-PAD1: for k=8L-C>0, pad
bit 0 (file bit m=C mod 8 of lane final byte) MUST be 1 iff lane
suffix-assigned ((distc>=8) OR (lane<distc)), else 0 — exact over
4538/4538 lanes. [DEF-2-FLIPPED per VERDICT-R37; EXTENDED per
VERDICT-R38]
Row (a) [SELECT — few-token emit gate]: on the few-token path
(tc<=2) with distc==0 and lit-HUF single-HUF, a lane whose
(lastL,k) is in B-TAB MUST emit P==B-TAB(lastL,k) exactly, and a
lane whose (lastL,k) is outside B-TAB MUST emit P==0:
B-TAB (7,6)->32 (7,7)->96 (9,4/5/6)->8 (9,7)->72 (10,4/5)->8
(10,6/7)->40; final byte = data|(P<<m); k MUST stay in 0..7;
all other pad bits zero. [(10,k) rows PROMOTED to SELECT per
VERDICT-R38; fail-closed DISCHARGED]
Row (b) [REJECT as universal — distc==0 gate]: distc==0 alone
MUST NOT imply B-TAB emission. At tc>=8, listed (lastL,k) lanes
decline or smear and unlisted lanes carry nonzero residue (1-6
lanes/cell), including coincidental B-mimics (P=32/96 on unlisted
lanes); tc=3..7 is a mixed transition band (see below).
Locus rule [SELECT]: pad emission is a pure function of (lastL,k)
+ path gate; lane index plays no role.
Transition band [CONFIRMED — pool rule ADOPTED per Q36]: at 3<=tc<=7,
nff<=1 -> clean, nff>=2 -> smear (aux = block[9:bo]; nff = aux
ff-count). Pool rule: tc<=2-or-(3..7-and-nff<=1); 289/289 fresh
band cells 0 exceptions (nff<=1 clean 48/48 incl tc5/6 crux-12,
nff>=2 smear 241/241). TENSION-RESOLVED per VERDICT-R38 (Q26
side: Q28's 12 fresh tc5/6+nff1 cleans across 7 textures
contradict Q25's 24+ tc>=5+nff<=1 smears 12-0; tc-split
alternate REFUTED; tc-split recheck STRUCK-MOOTED, never owed).
Band CONFIRMED (NOT SELECT — grade CONFIRMED, SELECT stays
on the tc<=2 emit path): Q36 lane-verdict BAND-CONFIRMED (bar
>=18/20 both arms: clean 20/20 tc7+nff<=1 dc0 + smear 19/19
in-scope dc0; 40/40 self rt-ok; 120/120 cross EQ; 0 splits).
v6-G2 corner-cell FILLED (19 tc7+nff1 lanes all clean +
E5-6788 tc7+nff0 strongest; hunter was Q35 §3, verdict Q36).
v6-G3 pool-scale: CLOSED — Q37+Q38 pooled 519/500 tc7
(103.8%; 24 clean + 495 smear class; clean 24/24 PASS-clean;
smear 495/495 PASS-smear class, 493-494 in-scope; self
519/519 rt-ok; cross 1557/1557 EQ; 0 splits; 0 refuses; 0
counter-examples; POOL-CONFIRMED per Q38; Q38 fresh 171 tc7
= 2 clean + 169 smear, 1900-enc harvest, 9.0% yield).
Scale note RETIRED (was 289+39=328, below 500); pool rule
holds at 500-scale, 519/519 consistent. Q28 CONFIRMED +
Q36 BAND-CONFIRMED carried (Q38 §3).
Listed-emission clean now observed at tc7 (20 Q36 + 24 pool
cleans); clean above tc4 = 12 crux + 20 Q36 + 24 pool = 56
band-rule cleans. TWIN-G2 tc7+nff1 pooled 35 (Q36 19 + Q37
15 + Q38 1).
Implementer: gate conformance on tc<=2 STANDS (framing-side
only; decoder-grade of the 24 clean candidates still owed per
Q36 §5c via Q38 §5 (G2 carried); Q37 census-dist arm
unrecorded — pooled in-scope split 517-518 carries Q37 §5c);
treat band cells as CONFIRMED-rule, never SELECT-emit.
(10,k) [SELECT — row-(a) extension]: lastL=10 closes exact:
(10,4)->8 x68 (10,5)->8 x73 (10,6)->40 x77 (10,7)->40 x57,
(10,0/1/2/3)->0 x281 (k=0 vacuous); 556/556 fresh emit-path
(tc<=2) lanes 0 violations; P-value sets singleton per key;
locus flat (every key hits all 8 lanes) + 4 same-cell same-key
pairs; band-path cross-confirms (band nff<=1 conforms, nff>=2
smears, same physics as (7/9,k)). Fail-closed clause
DISCHARGED per VERDICT-R38. (10,k) joins B-TAB row-(a) above;
NO UNTESTED remainder on the emit path. Decoder-ignores-pads +
encoder-must-emit unchanged.
Decoders MUST ignore pads (61/61 forge-identical); byte-identity
encoders MUST emit them (665/1128 nonzero-pad lanes).
Evidence: CR-1114, CR-1124, CR-1125, CR-1126, CR-1127, CR-1128,
CR-1195, CR-1258 [single-host27] + U34-Q23/Q24/Q25/Q26/Q27/Q28
hunter chain (emit-path tc<=2 pooled 2429 cells 0 miss; (10,k)
556/556 exact; band pool-rule 289/289 0 exceptions; row-(b)
pooled non-emit + smear; locus flat + 16 matched pairs; lastL9
pooled x3+ per key exact; lastL10 pooled x3+ per key exact)
+ U34-Q37/Q38 pool (519/500 POOL-CONFIRMED; 24/24 clean +
495/495 smear; 519/519 self rt-ok; 1557/1557 cross EQ; 0
splits).
CLOSED (was MINOR U3/GATE): B-hi gate RESOLVED — few-token emit
gate tc<=2 replaces the L00-path/distc=0 discriminator question.
The U3 discriminator (non-L00 distc=0 hunt) RAN; comparison
reached; row (a) SELECTED, row (b) universal REFUTED. Q28
EXTENSION per VERDICT-R38: (10,k) SELECTED into row (a),
band-pool-rule ADOPTED-CONFIRMED per Q36 (Q35 hunt + Q36
20/20+19/19 lane-verdict; twin R2 dual-source: R38 quotation +
S5.6 direct verbatim-identical, P1/P2/P3 3/3 corroborated),
tension RESOLVED Q26-side, R37-FLIP STANDS (11/21 count
unchanged).

### S5.7 Levels and hash bits
Rule: S5.7.a selectors {E00,E01,E05,E09} per S1.2. S5.7.b
grammar-shared: levels change parse only, never grammar (same
nblk growth = parse diff; L9==L5 byte-identical 63/64 main).
S5.7.c parse rows: L0 no match finding (tc1 dc0 litc==dec);
L1 rep0-2B check + single-hash probe, no lazy, miss-gaps not
filled. step(pos)=1+((pos-anchor)>>8), anchor init 1. VIS chain:
v0=anchor, v_{n+1}=v_n+step(v_n) (step1: every pos <=257; step2:
anchor-parity only 257..511; step3: every 3rd from 513:
513,516,519,522,525...). P-VIS <=> probe P in chain; S-VIS <=>
source S=P-d in chain (visited => inserted; skipped miss-gaps
NEVER inserted). L1 take <=> P-VIS AND S-VIS. On take at P,
anchor <- P (take shifts anchor; flips step2 parity). Goldens:
P255 HIT; P258 MISS; P259 HIT; P513 HIT; P516 MISS (VIS +
S488 UNV); P519 HIT. Residuals U1..U5 (R-095..R-099) stay gated
per-cell. [AMENDED Q28 PROVEN core; U1..U5 OPEN]
L1 fresh floor: neither bare constant universal; floor is
geometry/texture-dependent inside S7.3's (3,7] envelope. B(4)
REFUTED (L4 MISS 13/13 d8..d512). A(6) stands nominal (clean-gap
6/6 seeds L6+ hit; L1FAST geometry shows 7: L6 MISS / L7 HIT
adjacent). Implement probe/minlen rule (Q28); gate E01 fresh-6/7
cells per-cell vs Apple; never assert a universal constant.
S5.7c/S5.8 "6" = nominal row; S7.3 "(3,7]" = cross-texture
envelope. [AMENDED Q34 PROBABLE; no flip; R-024]
L1 rep floor rep0>=2; L5 full 3rep+3hash
+ lazy chooser; L9 = L5 + full +1 search (2^21 table) with
dense-short low-alpha splits (worse-allowed +1/+3B; lazy-may-lose
+2B allowed). S5.7.d hash_bits = min(cap, floor(log2(size+1))+5),
cap 18 (L1/L5) / 21 (L9), L0 exempt; steps at 2^k-1; sub-16K
unobservable (W1 nulls); clamp-21 flat 131071-2097151; onset 465.
Hash consts C1/C2/C3 + formulas per CONST-TABLE. Hash word load
order MUST be LE p[0]-low (platform + format LE convention; all
ints LE). One-line flip check: byte-identity on any hashed
(non-tiny) cell decides finally. [AMENDED Q25 PROBABLE; CR-942,
CR-1307, CR-1316]
Battery77 [CONFIRMED per Q40; Q39 pilot]: DET 77/77 (E01 x2
byte-identical, 0 wobble; 385 encodes = budget); RT self
308/308 + cross 231/231 (X00/X05/X09 77/77 each — E01 blobs
decode EQ under every other level decoder; cross matrix =
E01-blob x other-level decoders per Q40 §1/H3 assumed
Q38-style — full every-blob-x-every-decoder matrix UNRUN if
coordinator rules otherwise). Level-delta table (E5
construction n=2645, 77 fresh seeds f14050-14126): E00 tc1
77/77, pinned shape (bo15/m10/lc5/litc2645/dc0, len
2151-2154); E01 spread tc1-13, modes {2,10,18}, dc0 fixed,
collapse-to-E00-shape 11/77 byte-equal 11/11 (TRUE
identicals); E05 tc99-136, modes1170 74/77 + modes1042 3/77
(bo90/104/94 — E05/E09 bo NOT fixed); E09 tc99-136,
modes1170 73/77 + modes1042 4/77; E05==E09 byte-eq 33/77,
len+tc-eq 46/77 (near-twins with per-input jitter;
1042-shape level-jittered per seed 14086). Framing: ib=9
universal 308/308; end_ok 308/308; fo=len-11 308/308.
Q40 G1 (E05/E09 bytes) CLOSED; G2 (collapse byte-eq) CLOSED;
G3 (lc/litc/dc census) CLOSED; G4 (cross) CLOSED; G5
(end_ok/fo) CLOSED. NEW H1: modes1042 sub-shape trigger
unknown (hunter lane); H2 E05 tc ceiling 136 > pilot 128
(sampling, combined pool 127 seeds).
Evidence: CR-924, CR-925, CR-926, CR-928, CR-929, CR-932, CR-934,
CR-993, CR-995, CR-997, CR-1004, CR-1005, CR-1006, CR-1007, CR-1008,
CR-1022, CR-1023, CR-1024, CR-1027, CR-1047, CR-1214, CR-1215,
CR-1216, CR-1218, CR-1316, CR-1321, CR-896, CR-897, CR-898, CR-899,
CR-900, CR-148 [holds-host/sim27 for
selectors/clusters; hash values single-host27 + sim27-24A434].
OPEN (MINOR U-X3-sub16K/U1): sub-16K micro-cause + L9 alpha/len
boundary (alpha 8/16/32 x len) open (U1). Implementer: implement
formula+clamp+scope; gate on W2Xb discriminator + W2b clamp
vectors; do not claim sub-16K visibility.
S5.7.e encode scratch (first-hand via
compression_encode_scratch_buffer_size): E00 323468 (0x4EF8C);
E01 1372044 (0x14EF8C); E05 1388428 (0x152F8C); E09 8728460
(0x852F8C). Rule: low-20-bit base 0x4EF8C + 0x4000 iff bare
level > 1 (E05-E01 = 16384 = 0x4000 exact; E05/E09 low bits
0x52F8C, E00/E01 low bits 0x4EF8C). Decode scratch 0x10000 all
four (S1.5). [SPEC-APPLY-R6]

### S5.8 Lazy chooser and finder
Rule: Finder: 3 rep probes (slot0 2B head tag0; slot1 4B -1;
slot2 4B -2) then 3-hash lookup (7B/5B/3B heads, ext-start 7/5/3;
5B-head zero-extended 64-bit stands, LE low-byte packing, one-fn
flip check via byte-identity on 5B-head cells [AMENDED Q31
PROBABLE interim; CR-149, CR-151]);
5B+3B takes pass maxDistance graduated filter (len cap 6,
dist<maxD[min(len,6)] strict, ONLY H2/H3); take codes
rep0=0/rep1=-1/rep2=-2/fresh=dist>0; never sel3. Lazy: backext
MUST extend-to-mismatch (cap-7 DEAD, EXT-full to 24) + take
immediately, +1 rival ignored iff backext applies; long-take iff
len>39 (L>=40, sharp 39->40; trap flips 38/39 recorded
off-by-one vs spec wording, implement observed); cost
score=4*len-(bitlen(dist)+5)-4*extralits, strict >. +1 rival
extralits: +1 skipped literal; grammar-forced (rival parse at p+1
MUST cover byte p as a literal; coverage identity
total=(first?1:0)+sum lit_run+sum ml==ds). [AMENDED Q35 PROVEN;
no flip needed; CR-064, CR-137]
+1rep0 TRUE-rep0 wins d>=-1 REP-coded; +1 hash cost-compare (L5
single probe, L9 full search + backfill); +2 rep0-ONLY wins d>=0
REP-coded, rep1@+2 never. Candidacy by probe-recency (R==H
REP-code, H-alone NEW-code), NOT fixed rep-first. Residual order
detail beyond the pinned part tracked (R-020/R-021/R-043/R-044
duel/tie batteries); no byte-identity claim on duel cells
meanwhile. [AMENDED Q27 PROBABLE interim]
L5 short rule: direction next-minus-cur, dl>0 (skip-iff-next-
sufficiently-longer; skip-iff-current-longer inverts lazy intent).
len_next<=6 skip iff 4*Dlen>Dsb+4+P, P>=10 nominal 12, thresh6.
Caller-flippable; decide finally via L5 byte-identity on
short-rule cells. [AMENDED Q33 PROBABLE]
L9 short rule: L>=5 H0 exact (skip iff 4*(L-7)>(sb_n-sb_f)+4
strict>), L<=4 short-blocked TAKE. Precedence: short-block-first;
+2 after +1-loses; chain backext->long->cost->+1rep0->+1hash->
+2rep0-only. Step5-vs-6 fine order explicitly OPEN; no
+byte-identity claim on order-sensitive cells meanwhile
+(R-020/R-039/R-044). [AMENDED Q36 PROBABLE interim; CR-339,
+CR-340]
Ties: incumbent-ties stay, +1-duel-ties to recency; rep-tie
lowest-slot-wins (34/34).
Floors economic: E05 fresh3/rep2, E01 fresh6/rep0-2. E01 no lazy.
Evidence: CR-929, CR-930, CR-931, CR-933, CR-934, CR-1023, CR-1027,
CR-1075, CR-1077, CR-1078, CR-1082, CR-1112, CR-1113, CR-1114,
CR-1116, CR-1228, CR-1231, CR-1279, CR-1280, CR-1283, CR-1285,
CR-1307, CR-1308 [single-host27].
OPEN (MAJOR R-002/finder-cluster): F5 finder-skip +1..+5
mechanism (trigger NOT run length; corr far-probe) blocks
byte-identity finder ports. Trigger mechanism OPEN per R-002.
Interim normative: implement AND-gate + step fn as shipped; NO
byte-identity claim on skip-affected cells until R-002 predicts
F5 delays byte-exact; decoder unaffected. [AMENDED Q29 PROBABLE
interim; tracked]
GUESS [OPEN Q26]: h1 last-write-wins stands interim for h1/h2
same-slot collision winner (one-line flip). No in-scope evidence
pins insert order; R-002 battery (insert/order limbs) subsumes.
Instruction: forge same-slot collision cell (two heads -> same
slot, distinct positions/takes), byte-compare vs Apple; flip to
h2 on mismatch. Do NOT assert winner in conformance until cell
runs. [AMENDED Q26 OPEN-guess]
OPEN (MINOR R-026/39-OFFBYONE): 38/39 vs 39/40 wording
off-by-one. Implementer: implement observed 38->39 flip; record,
do not "fix" toward spec text.

### S5.9 Non-parity encoders
Rule: Non-identical ports MAY emit one parse (S5.9.a), MUST label
per S5.9.b, and MUST NOT gate conformance on byte-identity.
E09-loses (+1..+132) and lazy-may-lose are normal and MUST NOT
be asserted away. Byte-identity encoders MUST implement BOTH E05
single-probe p+1 + 2^18 first-hit AND E09 full-search p+1 + 2^21
first-hit with IDENTICAL lazy cost models.
Evidence: CR-1049, CR-1067, CR-1069, CR-1181 [single-host27].
OPEN: none (S5.9).

## S6 — Distance limits and wrap

### S6.1 Lane assignment and wrap-concat
Rule: Suffix i MUST come from lane i%8 with wrap concatenating
across rounds (2nd-use t8 5961 proof, 3rd-use last-5F64 proof).
All-RAW blocks MUST still route suffixes through lanes. sb0
MUST advance the lane slot with 0 bits (L0 0B / L1 offset 0).
Evidence: CR-1130, CR-1134 [single-host27].
OPEN: none.

### S6.2 sb24..28 boundaries
Rule: sb24/25/26/27 min/max/mid MUST all ACCEPT (G24/H25/I26/J27
vectors incl J27b 2G ds2147483642 sha876cb22); bytes=d-1 MUST
reject C13. k28 edge: sb28 low0..4 MUST ACCEPT up to d2147483645
(dsMAX, bytes=d); low5+ MUST reject (ds>MAX unrepresentable).
Evidence: CR-1131, CR-1134 [single-host27].
OPEN: none.

### S6.3 sb29+ u32 wrap
Rule: (8<<sb) MUST be computed in u32 (0 for sb>=29);
d' = (low+8*suf-7) mod 2^32 MUST ACCEPT iff 1<=d'<=bytes.
sb29+ always-reject is FALSIFIED (L29max d'7 ACCEPT, L31mid d'1
ACCEPT, W29s0l7 d'0 REJECT, L29maxFIX d'4294967288 REJECT).
Field sb 0..31 all legal values.
Evidence: CR-1132, CR-1133, CR-1134 [single-host27].
OPEN: none.

### S6.4 U-sb3 and even-d
Rule: U-sb3 aligned (sb3 suffix from lane0 bitpos 0) MUST ACCEPT
(E01 tail2e2f core + E02/E03/E05). Even d 2..16+ MUST ACCEPT (no
parity gate; F01..F08). sb0-aligned-RAW MUST ACCEPT.
Evidence: CR-1130, CR-1133, CR-1134 [single-host27].
OPEN: none.

### S6.5 MAX guard and entry gate
Rule: Per-block C3 MUST ACCEPT ds=MAX and REJECT ds=MAX+1,
0x80000001, 0xFFFFFFFF, ds0 (C2). Guard mechanism is SIGNED-FUSED
(ldur w11,[x26,#1]; cmp w11,#1; b.lt REJECT; no 0x7fffffff in 900
insns). Entry gate: bit31 of (src_len|dst_cap) MUST reject
(cap>=0x80000000 REJECT, capMAX ACCEPT). Encode gate is
src_size-only: encode dst writes bounded by needed (cap is pure
bound, unsigned compare, no signed-arithmetic hazard); src_len
bit31 breaks size arithmetic -> gate src. Decisive probe: small
src + cap>=0x80000000 -> success predicted (over-rejecting bars
valid large-cap encodes). Tracks U4/R-106 (>2G). [AMENDED Q22
PROBABLE interim]
>MAX encode inputs MUST reject 0. 02 S1.6 MAX bounds INPUT size;
S6.5 entry gate (src bit31) bars >2G src from running at all; a
multi-RAW split of a barred input is forbidden. Apple >MAX
unprobed (U4) - zero evidence for a split path. [AMENDED Q23
PROBABLE]
NO total-decoded cap: 2x1G (total MAX+1) and 3x1G MUST
PARTIAL-exact. Forged sizes MUST return subset of {0,min(cap,true)}
(no true+1 on forged).
Evidence: CR-1144, CR-1188, CR-1189, CR-1190, CR-1291 [single-host27].
OPEN (MINOR U4): srclen-half (>2G input) unprobed. Implementer:
implement per-block C3 + entry gate; do not extrapolate >2G inputs.

### S6.6 L9 horizon and far window
Rule: L9 far-match effect: plateau HIT <=48M all seeds, decay
band 52-64M MID, floor MISS >=96M (eH==eM exact). E01 window
(>=24M) is WIDER than E05 (<16M) — inverted vs early deck.
1G/1.5G vectors: 512M/1G L9 MISS gain0; 1.5G zeros enclen27.
4M L5 max taken dist ~3M.
Evidence: CR-1187, CR-1189, CR-1190, CR-1218 [single-host27].
OPEN (MINOR GAP09-U1/U5/U6): decay mechanism + 64M-seed1 gain0
outlier + cliff 48-52M unbisected. Implementer: implement
plateau/decay/floor shape; gate byte-identity on plateau only.

### S6.7 maxDistance graduated filter
Rule: maxDistance u32[7] = {0,0,0,16,65536,1048576,134217728}
MUST gate 5B/3B takes: idx=min(truelen,6), reject iff dist>=cap
(strict <). Len 0-2 cap 0 (unreachable, min true 3). Filter is
distance-only; parser selection minima live elsewhere (S7.3).
Evidence: CR-929, CR-934, CR-1307, CR-1331, CR-1338 [single-host27].
OPEN: none (S6.7).

## S7 — Reserved bits, floors, scope

### S7.1 ib23/24 boundary
Rule: index_bits 23 MUST ACCEPT, 24 MUST REJECT (V1-05/V1-06
identical-zeros-except-ib pair); ib0 rejects; ib1..23 accept.
This is the OF-04 closure; S3.3.a wording is behavioral.
Evidence: CR-1186, CR-1189, CR-1190 [single-host27].
OPEN: none.

### S7.2 Reserved modes and bits
Rule: Fetch modes 3-7 MUST reject (causal single-flip); footer
hi-bits MUST be IGNORED (byte-identical). Reserved lit-mode with
empty substream is untested. MTF supports sel3 but the encoder
MUST never emit it (S3.9).
Evidence: CR-1208, CR-1209, CR-1211, CR-1212, CR-1291 [single-host27].
OPEN (MINOR R-119/U7b): empty-substream reserved mode untested.
Implementer: reject reserved modes whenever observed; leave the
empty-substream corner to Apple comparison.

### S7.3 Encoder floors (S3.9.c scope)
Rule: No universal 9-floor exists: E05 takes fresh>=3 / rep>=2
(flat L*=3 any r/texture/position; 40+ cells); E01 takes fresh in
(3,7] / rep0>=2; E00 never takes. Reported 7/9/14 are gain-cutoff
artifacts (cutoff map: c=+3->5, +8->6, +12->8/9, +15->9, +19->11+).
Gain-proxy MUST NOT be used as take signal (E00 gain-without-take
+ inverse take-with-negative-gain both demonstrated). Decoder
MUST NOT enforce fresh>=9 (S3.9.b min2 rules). S5.7c/S5.8 "6" is
the nominal row of the (3,7] envelope (Q34; no flip).
Evidence: CR-1071, CR-1072, CR-1073, CR-1074, CR-1075, CR-1113,
CR-1114, CR-1184, CR-1228, CR-1230 [single-host27].
OPEN (MINOR U6/R-121): S3.9.c -3B-at-9 cell geometry unreproduced;
direct G1.MINMATCH9 replication needs owner lane. Implementer:
implement economic floors; cite S3.9.c as superseded-universal.

### S7.4 Scope and breadth
Rule: This spec is 27-only: all claims hold on host27 (26A428)
and, where tagged, sim27-24A434. Pal/26.5 legs are DISCARDED per
scope and MUST NOT be cited as evidence (CR-1293/1301/1312/1319/
1336 stand). Second-build breadth for single-host27 clauses runs
via R-130 (XBLD5 matrix). 0 spec BLOCKERs (CR-1039 holds,
re-confirmed CR-1271); T-001 closed 27.0 (CR-1318); R-001 closed
(renumbered, 0 collisions); R-003 close-ready (GF4L9E envelope).
Evidence: CR-1039, CR-1271, CR-1275, CR-1283, CR-1318, CR-1336,
CR-1338 [scope record].
OPEN (MINOR R-130/breadth): single-host27 clauses await XBLD5.
Implementer: flag leg on every claim; treat single-host27 as
provisional until R-130 replays (S5.2 byte-compare still gates).

## Appendix A — PORT-MUSTS (consolidated)

Decoder ports MUST:
- P-D1: buffer API only; no streaming, no lane/cursor/flush code
  (CR-1044, CR-1032).
- P-D2: decode all levels with one selector-blind decoder; never
  sniff (CR-997, CR-1032, CR-1152).
- P-D3: enforce header gates C1-C12 + replay gates C13-C21 in
  E1-model order; C15 collapses into C18; C13 post-literal strict;
  C16 before any copy (CR-953, CR-1094, CR-1102).
- P-D4: package-merge Huffman (quantum 10/5), canonical rbit
  codes, Kraft gate, 2^maxlen table-index; batch 40/16 all-lanes
  (CR-1062, CR-1094, CR-1262).
- P-D5: suffix lane i%8 + all-slots advance incl sb=0; u32 wrap
  sb29+; k28 edge; MAX per-block C3 + entry gate (CR-1134, CR-1190).
- P-D6: 16B MTF recents, carry across blocks incl RAW; save/restore
  on RAW (CR-1102, CR-1289).
- P-D7: term-clamp (MATCH truncate / LIT C18 / remainder C21);
  memmove-class copies; ret0-dst = garbage (CR-1102, CR-1212).
- P-D8: 0-only errors; silent trunc-prefix; ds-not-cap; END-return;
  ignore trailing-after-END (CR-1092, CR-1102, CR-1212).
- P-D9: accept rep3 on decode though never emitted (CR-963).
- P-D10: ignore pads; clamp terminator overhang +2 (CR-1128, CR-1198).

Byte-identity encoder ports MUST (in addition):
- P-E1: level dispatch cmp w5; TIER-1 D>fo + TIER-2 outpos<=n
  exact; never compare COMP-vs-RAW sizes (CR-969, CR-1013).
- P-E2: budget machine exact (init/doubling/clamp/stop/spend/
  TEST2/tail rule/caps/precheck) per S5.4 (CR-982, CR-990, CR-1019,
  CR-1122).
- P-E3: mode tests + speculative rollback with residue pads
  (CR-1062, CR-1258).
- P-E4: RULE-PAD1 + RULE-PADHI exact (CR-1128).
- P-E5: L0/L1/L5/L9 parse rows + VIS/fill + hash consts + hb
  formula exact (CR-928, CR-934, CR-997, CR-1008, CR-1218, CR-1321).
- P-E6: lazy/finder exact incl F5 delays once R-002 closes;
  L5 P>=10/thresh6; L9 thresh4/H0; ties; economic floors
  (CR-1027, CR-1082, CR-1116, CR-1231, CR-1285).
- P-E7: fresh-22 + E00-flip + 21/22-run gates exact (CR-969,
  CR-1198).
- P-E8: both-paths rule: E05 single-probe + E09 full-search with
  identical cost models; E09-loses normal (CR-1049, CR-1055).
- P-E9: tokdump-READY-first ordering; spend-identity exact weights
  before budget-law claims (CR-1162, CR-1277).
- P-E10: no L9 byte-identity claim beyond the GF4L9E envelope
  (P-upper bounds as regression, no invented P4/P3) (CR-1285).

Harness MUST:
- P-H1: byte-compare vs Apple per cell, never formula-alone;
  predictions-first on boundary oracles (CR-1069, CR-923).
- P-H2: MOK + walk-exact + determinism + NULL==explicit every
  cell (CR-997, CR-1212).
- P-H3: killer vectors: S3.13 run-27B, min2-ACCEPT, fresh-22,
  E00-flip, D==fo, tail D9/D13, W2Xb discriminator, W2b clamp,
  K28e/f, wrap pair, pads forge F1/F2/F4+F3, C14-vs-C16 prefixes
  (CR-969, CR-1069, CR-1094, CR-1128, CR-1134, CR-1198, CR-1218).
- P-H4: flag leg on every claim; single-host27 provisional until
  R-130; never port absolute PCs/slides (CR-1277, CR-1311).
- P-H5: 0-spec-BLOCKER + T-001-closed-27.0 + R-002-model-scoping
  asserts (CR-1277).

## Appendix B — PERF (encode + decode)

Encode (ENCPERF2, host rig; CR-1045..CR-1049):
- E09/E05 trat: small 3.5-3.6x (code-1468, L6), mid 1.39-2.27x,
  large 1.06-1.08x (tw-1M, a8-1M), IDENT mix_1M 1.325x (pays zero
  bytes). Fixed ~+70us + per-match p+1 search; IDENT-neighbor
  trat == DIFFER trat (searching is the cost, gated by match
  presence). IDENT is NOT cheap: budget p+1 search dominant.
- Encode medians MB/s (1K-16M) per (level, corpus) committed in
  CR-1236 (same-run table). E09 ~90us fixed overhead @1K
  (hash-alloc suspected, U8). E09-vs-E05 text-1M decode ~equal
  while E09 encode slower: weigh ratio-vs-both-costs, never
  default max-level for speed.
- T-cliffs: code flip in (1K,2K] idx1467; a64 flip in (32K,64K]
  idx34632; lad2 band IDENT f<=12 / DIFFER 15-70 / IDENT f>=75.
- Level-inversion normal (E09 worse +1..+132): myopic lazy cost +
  rebalance + cascade + split-shift. Harness MUST NOT assert
  E09<=E05 bytes.

Decode (DECPERF, MacBookPro18,4 M1 Max 26A428; CR-1232..CR-1240):
- Medians MB/s committed: text+zeros CR-1233, random+mixed +
  overheads CR-1234, div-encode ratios CR-1235/CR-1236. Headline
  text-1M: E00 2054 / E01 4228 / E05 5017 / E09 5078. E00 slowest
  on text all sizes. Zeros E01+ ratios <1 (encode faster than
  decode; run-detection beats bytewise fill).
- Scaling: 1K->64K steep (amortization), 64K-4M flat-ish, NO 16M
  cliff (T3 refutes), block count irrelevant, level acts ONLY via
  stream content (F-f; identical streams decode identically).
- Hot stages (G1-G8, CR-1239): G1 Huffman ~0.45-0.5ns/symbol
  table-index; G2 wide copy ~15-30GB/s; G3 overlap/d==1 ~4-5.2GB/s
  bytewise (no Apple memset fast path); G4 raw memcpy 25-58GB/s;
  G5 token loop <=6ns; G6 block setup ~1-3us; G7 balanced-thirds
  (no stage >50%); G8 mixed<text = 527K RAW lits + replay.
- Port PERF MUSTs PM-D1..PM-D13 (CR-1240): table-index <=1ns/sym;
  batched refill; dual-path copy (wide d>=len, bytewise ONLY
  overlap); d==1 MAY memset (beats Apple, output-identical); raw
  = memcpy; REPEAT = fill; sequential blocks; scratch reused;
  suffix separate pass; token loop <=6ns; 64-bit LSB window;
  hot-path checks only (Kraft/block); NO level input to decoder.
- Caveats: heavy tails ±15% (2-3x); medians + mins; U3 encperf2
  join pending (keys CR-1236); U4 stage-ns inferred-soft; U6
  single-build; U7 tail-noise unpinned.

## Appendix C — API-SAFETY

- NULL-gate (M1): dstNULL legal ONLY cap0 (ret0); else SIGSEGV
  iff cap>=needed (enc boundary 6->7, dec 7B-stream 0->1);
  srcNULL iff len0; scratchNULL always legal; no size-query; no
  errno ever (CR-1206, CR-1209, CR-1212). M1 SIGSEGV documents
  APPLE's UB on SDK-Nonnull violation (measurement), not a port
  MUST. Ports MUST fail closed (return 0) and MUST NOT deliberately
  crash. Harness MUST expect 0, no crash. [AMENDED Q11 PROBABLE;
  harness ratification needed; CR-128, CR-129]
- ret0-dst = garbage (A3 NOTE strengthened): up to 16B speculative
  match bytes (M4) + streaming prefixes (M5) + replay partials
  (M6); NEVER assume untouched. Only header-pre-replay rejects
  leave dst untouched (C2/C3/C8/reserved/C7) (CR-1208, CR-1210,
  CR-1212).
- Scratch MUST be exact-or-larger (dec 65536 all selectors; enc
  per S1.5); harness MUST fail undersize configs (M3 silent OOB +
  correct output = worst kind) (CR-1208, CR-1212).
- NEVER alias encode src/dst (M8: raw-fallback SILENT-corrupts
  framing-valid streams); decode overlap is copy-safe but framing
  may fail -> always check ret; exact-cap safe both dirs
  (CR-1209, CR-1212).
- Ignore footer hi-bits; reject reserved modes (M7); errors
  0-only; empty enc->ff / dec len0->0; threads safe + deterministic
  (M9, 3600 ops); encode clobbers dst[ret..cap) on raw-fallback
  (M2 residue: 3B/9B determ, cap-respecting); decode leaves
  past-ret intact (CR-1208, CR-1209, CR-1212). Harness MUST NOT
  assert past-ret bytes: no exact residue-byte model proven;
  determinism + cap-respecting shape PROVEN. Upgrade to exact
  asserts needs a new OPEN (residue model). [AMENDED Q24 PROBABLE
  interim; CR-132]
- src bytes immutable across ALL calls incl post-crash (0 DIFF
  globally); 456/456 crashes = predicted NULL-deref SIGSEGV; no
  src-side zeroing; E09-onebyte crash-prob NOT reproduced 0/100
  (CR-1206, CR-1207, CR-1211).
- Encode-in-place single-comp IDENTICAL but raw-fallback corrupts
  (F5/F10); foreign bytes 360 calls all ret0 0-crash (327
  untouched + 33 partials) (CR-1209).

## Appendix D — CONST-TABLE (value + CR + 27.0 Ghidra addr)

Addrs are 27.0 sim file addrs (Ghidra imagebase 0x25d29f000);
host27 runtime = file + slide (slide varies; never port absolute).
Short @off = 0x25d2a0000+off (encode page) unless absolute given.

| # | Constant | Value | CR | 27.0 addr |
|---|----------|-------|----|-----------|
| 1 | C1 (M1) | 0x995D97CB4C1DB100 | CR-942, CR-1307, CR-1316 | builds @10c8-10d4, +11f4/2018/2364 |
| 2 | C2 (M1<<8) | 0x97CB4C1DB1000000 | CR-942, CR-1307, CR-1316 | builds @10d8-10e0 +2 sites; x30 muls @17b4/1800/2534/2580/29f4/2a3c |
| 3 | C3 (M3) | 0x3779B100 | CR-942, CR-1307, CR-1316 | builds @17c0/2540/2a00; 6 muls + lsr#20 |
| 4 | C(L1) | 0x5D97CB4C1DB10000 | CR-924, CR-1307, CR-1332 | builds @127c-1284; muls @1288/12ac |
| 5 | h1/h2/h3 | (w.C1)>>(64-hb) / (w.C2)>>(64-hb) / (w32.C3)>>20 | CR-942, CR-1316 | P-H3 +1072 (x13=120850/x14=34378 anchor) |
| 6 | hb | min(cap, floor(log2(size+1))+5); cap 18/21 | CR-942, CR-1307, CR-1332 | @1014-1038; x25=64-hb @10c0-10c4; mov 0x15/0x12 @1014/1018 |
| 7 | rep_distance | 16B 001112121414121518121416181a1c1e | CR-1331, CR-1317 | 0x25d30033c |
| 8 | rep_distance4 | 16B 000506060805060708090a0b0c0d0e0f | CR-1331 | 0x25d30034c |
| 9 | rep_distance8 | 16B 00090a090c0a0c0e10090a0b0c0d0e0f | CR-1331 | 0x25d30035c (structural 16B of +72 pool) |
| 10 | maxDistance | u32[7] {0,0,0,16,65536,1048576,134217728} | CR-929, CR-1331 | 0x25d3003a4; 6 use sites @18b8/1b58/2638/28d8/2afc/2bdc |
| 11 | rep use (dec) | ldrb w,[xTbl,x23] x6 | CR-1331 | @0a14/0a20/0a40 + @0b80/0b8c/0bac |
| 12 | msh_decode_scratch_size | rets 0x10000; +8B | CR-1265, CR-1306 | 0x25d29ffa4 |
| 13 | msh_decode_buffer | +3612B/903i | CR-1265, CR-1290 | 0x25d29ffac |
| 14 | MshDecoderFetchStream | +224B/56i | CR-1265, CR-1290 | 0x25d2a0dc8 |
| 15 | msh_encode_scratch_size | +52B/13i; {0x4ef8c,0x14ef8c,0x152f8c,0x852f8c} | CR-1265, CR-1306 | 0x25d2a0ea8 |
| 16 | msh_encode_buffer | +7908B/1977i/429blk | CR-1265, CR-1306 | 0x25d2a0edc |
| 17 | MshEncoderFlush | +2344B/586i | CR-1265, CR-1309 | 0x25d2a2dc0 |
| 18 | MshEncoderAppendStream | +184B/46i | CR-1265, CR-1309 | 0x25d2a36e8 |
| 19 | B0/caps | 0x4000 init; 0x8000 computed; 0xF3F0 clamp | CR-1015, CR-1309, CR-1332 | init @1008/1010; min(<<1,0xf3f0) @35b4-35c4 |
| 20 | precheck 0xF40 | (sum+5xdists)>>4 > 0xF40 -> -1 | CR-1309, CR-1332 | @2ec0-2ed8 |
| 21 | 39 / 0x27 | lazy-take + split gates | CR-1308, CR-1332 | cmp #0x27 @1ba8/2928/2c98 |
| 22 | MAX | 0x7FFFFFFF; guards (x)>>31 | CR-1332 | mov @0f14 + min @0f18-1c; enc guard @edc-e8; dec guard @ffdc-ffe4 |
| 23 | level dispatch | bare 0->L0 1->L1 5->L5 9->L9 else 0 (entry full-form per Q20) | CR-964, CR-1307 | cmp#4 @1108; cbz @1110; cmp#1 @1114; cmp#5 @1124; cmp#9 @112c |
| 24 | level entries | L0/L1/L5/L9 | CR-1307 | 0x25d2a15f4/1210/1608/2394 |
| 25 | tables reserve | 0xA10 = 2576 | CR-1287 | bound (end-S)+0xa10<=0x10000 @0180/0184 |
| 26 | check order | C2-signed..scratch b.gt | CR-1291 | decode+008c..+0188 (b.lt @008c BEFORE tag; b.gt @0188) |
| 27 | S-B7/S-11/S-SC | cmp #0xb7 / #0x11 / +456 | CR-1151 | decode+696/+2884/+456 (host rt 0x19630de98/0x19630e724/0x19630dda8, slide-specific) |
| 28 | Huffman helpers | DecodeIO/EncodeIO/Counts/CreateTree | CR-1295 | 0x25d2a4d74 / 0x25d2a37a0 / 0x25d2a3b08 / 0x25d2a3c88 |
| 29 | U1/U2/U3/U4 | ones/vec/bitmask consts (unnamed) | CR-1331 | 0x25d300318 / 0x25d300380 / 0x25d300370 / 0x25d300310 |
| 30 | 0x2156c / 0x100 | role OPEN (lane const / flush cmp) | CR-1332 | 0x2156c @0f64-68; cmp #0x100 @2f30 |

## Appendix E — UNRESOLVED (105 open; 4 closed noted)

Closed: R-001 (renumbered, 0 collisions) CLOSED. R-003 (L9-short)
CLOSED-envelope via GF4L9E (P4-upper m7+ / P3-upper m3 / len<=2 /
reversed-short residual, infeasible-bounded). T-001 CLOSED-27.0
(CR-1318; cross-build framing moot per scope). R-058 CLOSED-DEF-2
(VERDICT-R37; S5.6 U3/GATE RESOLVED).
Sequence: (1) R-003-done || R-002; (2) H1 R-010..014 || R-002 ||
R-015..018; (3) R-020..044 || R-050..081 (tokdump-READY first);
(4) R-082..123 || R-130 (CR-1274).

- R-002 [MAJOR/L]: finder battery (shift-map/insert/L-sweep/
  alphabet/early-miss/rhythm/load/T2-lottery); no byte-identity
  claim on skip-affected cells until F5 delays predicted byte-exact.
  h1/h2 same-slot winner OPEN-guess Q26 (insert/order limbs subsume).
- R-010 [MINOR/S]: count0-HUFF dist0 forge + lit0/tok0 variants;
  implement general count0-RAW meanwhile (S2.6).
- R-011 [MINOR/S]: D01-D05 sb0-HUFFMAN + E04 unaligned-sb3 via H1.
- R-012 [MINOR/M]: valid-header dist-HUFFMAN + HUFFMAN-lit ceiling.
- R-013 [MINOR/S]: C13-proper dist-forge + CopyFirst16-boundary.
- R-014 [MINOR/M]: 1+16 speculative ladder 1B..32B + cap variants.
- R-015 [MINOR/M]: lldb PC order C13/C14/C15/C16 on W6-71..78.
- R-016 [MINOR/M]: SGH-09 C3 reg-trace, max 2 sessions, else
  bounded-OPEN.
- R-017 [MINOR/M]: CMP-08 tc-8 census + first-8 trace.
- R-018 [MINOR/S]: F-lane7 pattern-prefix + ib1/L0=2 truncation.
- R-020 [MINOR/S]: step5 floor<-1 M0-shadow-free TRUE-rep0@+1.
- R-021 [MINOR/S]: +1 duels R-vs-H recency-fixed.
- R-022 [MINOR/S]: L0 len-3 + short rival.
- R-023 [MINOR/S]: 067 text-carrier HUFFMAN-neutral redo.
- R-024 [MINOR/M]: E01 slot x len matrix + uniform E01-vs-E05 pairs.
- R-025 [MINOR/S]: trailing-literal covered/uncovered + tokdump.
- R-026 [MINOR/M]: L=36..42 trap grid + tokdump + cost-fit.
- R-027 [MINOR/S]: isolated L9 bisection zero-background.
- R-030 [MINOR/S]: tokdump GAPF2 rep-shape (r0.5/L13-14/RAND).
- R-031 [MINOR/S]: tokdump P5-E01DD ddist=2.
- R-032 [MINOR/S]: E01 r0.0-L07 footer + tokdump + mode census.
- R-033 [MINOR/S]: N>=20 take-probability census (r0,L3).
- R-034 [MINOR/M]: N>=32K D-ladder 4K..64K.
- R-035 [MINOR/S-owner]: G1.MINMATCH9 footer-delta redo, owner lane.
- R-036 [MINOR/S]: tokdump Q-run recount to F1.
- R-037 [MINOR/S]: tokdump single-token identify.
- R-038 [MINOR/S]: 1B bisection 16827..16835 + spend audit.
- R-039 [MINOR/M]: +1/+2 content-controlled pairs.
- R-040 [MINOR/M]: +0x30/+0xC0 census + lldb write-site.
- R-041 [MINOR/S]: floor ladder L22..39 tokdump.
- R-042 [MINOR/M]: L9 isolated-gain ladder + E05 control.
- R-043 [MINOR/M]: E01 tie scan508 + tokdump.
- R-044 [MINOR/M]: non-best-rep-tie cells + tokdump.
- R-050 [MINOR/S]: t0-cell re-foot + tokdump.
- R-051 [MINOR/S]: absorb replicates + lit census.
- R-052 [MINOR/S]: B2-cut first-token-spend trace (U-G4).
- R-053 [MINOR/M]: spend-sum battery (exact weights first).
- R-054 [MINOR/M]: T3-boundary 3-block + lldb hits.
- R-055 [MINOR/M]: refusal hunt >>4>3904 + Flush-gate break.
- R-056 [MINOR/M]: lldb L0/L1 loop-back E00/E01.
- R-057 [MINOR/M]: mixed-parity len-cap cells + MOK census.
- R-058 [MINOR/M]: non-L00 distc=0 discriminator (pads gate) —
  CLOSED per VERDICT-R37 (DEF-2-FLIPPED; U3/GATE RESOLVED, S5.6).
- R-059 [MINOR/M]: trail-50..80 on U3/S256 multi-block prefix.
- R-060 [MINOR/S]: tokdump W2 U3 len-hist + split.
- R-061 [MINOR/L]: B9 refit with F1+F3+F4+F6 fixes.
- R-062 [MINOR/M]: dst-ladder + mixed COMP+RAW.
- R-063 [MINOR/M]: noisy-text variation ladder.
- R-064 [MINOR/M]: 39/40 x 16383/16384 TEXT/U3-spent grid.
- R-065 [MINOR/S]: bisect E00 P8 n* in (64,128].
- R-066 [MINOR/M]: P-dense 4K..9K x seed3 ovh fit.
- R-067 [MINOR/M]: B9-lane port 6B/4B/3B + insert + skip-parity.
- R-068 [MINOR/S]: AB x n E00-vs-E05 pair + bisect.
- R-069 [MINOR/S]: TEXT bisection 32769+ (SB max).
- R-070 [MINOR/S]: 62448+d census d1..64 (Bcap max).
- R-071 [MINOR/M]: head-sweep 0..2K margin neighborhood.
- R-072 [MINOR/S]: tail-2..60 SB-run sweep.
- R-073 [MINOR/M]: dst-ladder forensics isl41/42 (step4 trigger).
- R-074 [MINOR/S]: tokdump L38/S5 boundary.
- R-075 [MINOR/M]: L-matrix per carrier family.
- R-077 [MINOR/S]: S2-1/S2-5 +-1 variants.
- R-078 [MINOR/M]: E00-flip gen sweep + 106/186 recheck.
- R-079 [MINOR/M]: lldb S5.5-test4/S5.3-step4 site hunt.
- R-080 [MINOR/M]: multi-block-tail 67/109/158 + gens/levels.
- R-081 [MINOR/M]: tot65186 gens/levels + edge bisect 11..50.
- R-082 [MINOR/M]: lc-ladder R 200..400 (257/258 edge).
- R-084 [MINOR/S]: narrow b2/b3 equal-len hunt.
- R-085 [MINOR/M]: alph 64..256 COMP/RAW sweep.
- R-086 [MINOR/M]: ds 9..3615 tail-RAW sweep.
- R-087 [MINOR/S]: tokdump B08 b1 census.
- R-088 [MINOR/S]: alph48/80 sweep (L5 sensitivity).
- R-089 [MINOR/M]: chunk16/D>=64 collapse matrix.
- R-090 [MINOR/M]: p+1-miss forensics + tokdump.
- R-091 [MINOR/M]: d-ladder retention curve 2^18 vs 2^21.
- R-092 [MINOR/M]: K2 >=3-of-{1,5,9,13} generality sweep.
- R-093 [MINOR/M]: ENCPERF2-U5 nested band edges.
- R-094 [MINOR/M]: ENCPERF2-U6 F015 trigger.
- R-095 [MINOR/M]: L1PARE-U1 profitability byte-arithmetic.
- R-096 [MINOR/S]: L1PARE-U2 rep-partial grammar len5@next-VIS.
- R-097 [MINOR/S]: L1PARE-U3 step3+ visits beyond 525.
- R-098 [MINOR/S]: L1PARE-U4 hash-only anchor-flip isolation.
- R-099 [MINOR/S]: L1PARE-U5 even-VIS S516/P544 predicted HIT.
- R-100 [MINOR/S]: E01GE fo n=1 fo=10 shape + model.
- R-101 [MINOR/M]: E01GE pre-S0 invalid gate site.
- R-102 [MINOR/S]: E01GE invalid+n=0 ff-vs-0.
- R-103 [MINOR/M]: GAP09-U1 decay-band 52-64M mechanism.
- R-104 [MINOR/M]: GAP09-U2 E01-window >=24M.
- R-105 [MINOR/S]: GAP09-U3 raw-cap fds17-cap17 edge.
- R-106 [MINOR/S]: GAP09-U4 entry-gate srclen-half >2G.
- R-107 [MINOR/S]: GAP09-U5 64M-seed1 gain0 outlier.
- R-108 [MINOR/M]: GAP09-U6 cliff 48-52M bisection.
- R-109 [MINOR/M]: GAP10-U1 sub-16K micro-cause (tokdump).
- R-110 [MINOR/M]: GAP10-U2 +16384 CR-322/323 host27-absent.
- R-111 [MINOR/S]: GAP10-U4 T@16383-L9 2/6 rerun with tokdump.
- R-112 [MINOR/S]: GAP10-U5 onset flicker 466..512.
- R-113 [MINOR/M]: G07B9-U2 rep-min k5..19 x {1,8}.
- R-114 [MINOR/M]: G07B9-U3 backext B2-lite + crafted cell.
- R-115 [MINOR/M]: GAP06-U1 C13 zero-fill extent ORD-6/8.
- R-116 [MINOR/M]: GAP06-U2 end-check order C17..C21.
- R-117 [MINOR/M]: GAP06-U5 u32-overread page-guard.
- R-118 [MINOR/S]: GAP12-U5 early-abort 21B/9B prefixes.
- R-119 [MINOR/S]: GAP12-U7b empty-substream reserved mode.
- R-120 [MINOR/M]: GAPH34 g/m/f/cE01 counter-shapes.
- R-121 [MINOR/S]: S3.9c -3B-at-9 cell geometry.
- R-122 [MINOR/M]: DECPERF-U3 encperf2 quantitative join.
- R-123 [MINOR/M]: DECPERF-U4 stage-ns instrumented counters.
- R-130 [MINOR/L]: XBLD5 breadth matrix (all single-host27 clauses).

## §G — Edge rulings integration (APPENDIX-G-EDGE; R-C11-CLOSE / R-R15-EDGE / R-Q13-CELL)

Source: APPENDIX-G-EDGE.md §1-§3 rulings + §6 drafts D-G1..D-G4.
Log: AMENDLOG.md §EDGE-ADJUDICATION (rulings) + §G-INTEGRATION (this
integration). APPEND-ONLY: S1-S7 clause text above is unchanged; each
§G subsection below is a normative append targeting the named clause.
Read "→ Sx.y" as "append to Sx.y at next rewrite; normative now via §G".

### §G-1 Caller-cap rule (D-G1 → S4.5; R-C11-CLOSE)
Rule: Callers that size the decode destination MUST pass the S1.8
walk-exact size when no explicit cap is configured, and MUST pass an
explicitly configured cap through unchanged (env-when-set). A caller
MUST NOT substitute a small default cap when none is configured (the
TRUNC-1024 root: a 0->1024 fallback truncated oracle-full outputs;
removal verified by R5 2,698->0). [ADDED G-EDGE R-C11-CLOSE
PROBABLE; CR-1098, CR-1146, CR-1209; decode-side only per CR-1209
A2-27]
Target: append to S4.5 (decoder cap-stop-first in S4.5/S4.8 unchanged,
REAFFIRMED PROVEN per R-C11-CLOSE(b)). Caller-side only; decoder
authors change nothing for C11. Regression gate: keep R4R1/R4R2
(TRUNC) + R4R3 (REV) as pinned cells; re-run before any cap-path edit.
AMENDLOG: §EDGE-ADJUDICATION R-C11-CLOSE + §G-INTEGRATION G-1.

### §G-2 Cap-stop preempts end-check refusal (D-G2 → S4.8; R-R15-EDGE)
Rule: Cap-stop preempts end-check refusal: when cap < ds the decoder
MUST return cap with the correct prefix and skip C17..C21 refusal
(checks skipped under truncation). [ADDED G-EDGE R-R15-EDGE PROBABLE
interim; CR-077 carve-out, CR-1146, CR-1098; mechanism OPEN R-015/
R-016]
Target: append to S4.8 loop order (extends CR-1098 cap-stop-before-bad-
tag order to end-checks via the CR-077 carve-out). Implement
cap-stop-first over end-checks (check remaining-cap before firing
C17..C21 refusal); keep E1-model order otherwise. Do NOT widen:
over-accept (prefix where Apple refuses at FULL cap) is forbidden —
only the cap<ds-refusal direction is tolerated until the §G-3 cell
pins it.
AMENDLOG: §EDGE-ADJUDICATION R-R15-EDGE + §G-INTEGRATION G-2.

### §G-3 ds-only cap512 deviation record (D-G3 → S4.3 R-015/R-016 note)
Rule: The ds-only cap512 port-stricter refusal is recorded as
IMPL-DEVIATION, fail-closed-tolerated interim (normative: cap-prefix
per D-G2). Gate on the §G-3 discriminating cell (cap ladder + full-cap
control, byte-compare vs Apple), never on order asserts.
Cell (prescription, from APPENDIX-G §2): forge the ds-only cap512
family (ds-only mutation of a valid COMP stream, cap ladder {ds-1,
512, ds, ds+16} + full-cap control), byte-compare port vs Apple on
(ret, prefix bytes). Expect oracle: prefix at cap<ds, refuse-or-accept
per end-checks at full cap. Port MUST converge to prefix-at-cap<ds.
Target: append to S4.3 OPEN R-015/R-016 note; behavior PROBABLE
interim, mechanism OPEN (lldb PC order still owed).
AMENDLOG: §EDGE-ADJUDICATION R-R15-EDGE + §G-INTEGRATION G-3.

### §G-4 Dual-fault battery design (D-G4 → S4.3 R-116 note; guidance)
Rule: Dual-fault battery design per §G-4 (fault pairs x full-cap +
cap-ladder, dst-prefix observables, exact-fill confound controls,
single-fault controls). Exclude wrap-adjacent shapes until C-NEW1
(S4.4 wrap carve-out) is ruled.
Design (normative GUIDANCE, non-behavioral, no new MUST; Q13 interim
STANDS unchanged): cells trip TWO end-checks at once (C18 x C21; C17
x C21; C19/C20 x C21), each at full cap (ret + dst prefix) AND on a
cap ladder. Order NOT observable via ret (0 for every end-check fault
per App C garbage rule) — use dst-prefix bytes + cap-ladder
transitions, byte-compared vs Apple. REQUIRED confound controls: build
on exact-fill shapes (CR-1099 E2 T3/T7 + T8 base pair), never overflow
shapes (CR-077 C21-vs-overflow inseparable); run single-fault controls
alongside every dual-fault cell. Close criterion for R-116: battery
predicts Apple's (dst-prefix, cap-ladder) behavior on all pairs; only
then replace numeric order with measured order.
Target: append to S4.3 OPEN R-116 note.
AMENDLOG: §EDGE-ADJUDICATION R-Q13-CELL + §G-INTEGRATION G-4.

Note (non-normative pointers, no new rule): C-NEW1 (S4.4 wrap
carve-out) stays OPEN spec-side owned per APPENDIX-G §5 / AMENDLOG
§EDGE-ADJUDICATION; R-116 cells MUST exclude wrap-adjacent shapes
until ruled. C-NEW2 (M12-62879/80 method tension) is WATCH only; no
spec text implicated.
