# SPECDRAFT.md — DRAFT Part-B clauses S1–S7 (transcribed verdict chains)

Status: DRAFT. Lives in `tmp/specdraft/` only. Feeds Stage-6 blind-build + DERIVATION.
Scope: verdict chains from `FINDINGS.md` CR-001–CR-1190 only. No new claims.
Style: clauses in spec English (RFC-2119 MUST/SHOULD/MAY). Notes terse.

## §0 Conventions

S-map (KICKOFF scope labels, per CR-1036): S1 u16le semantics; S2 block
interior; S3 entropy params + tables; S4 match+length; S5 block-splitting;
S6 distance; S7 reserved bits. Part-A cross-refs (S2.1, S3.7, …) cited per
clause where FINDINGS verdicts name them.

Holds tags (per CR-1039): H3 = holds-host/sim/Pal (multi-leg byte-identity);
H2 = holds-host+sim27 (two Apple builds agree); H1 = holds-host-only
(single Apple build 27.0; GAP-03 breadth open); HS = static-only structure
ground, NO behavior claim (R3.39).

Collision citations (per CR-1039): CR-347..363, 376..383, 411..417, 463..464,
485..489 cited with sense tags (i/ii/iii + section). Audit: CR-1037.

## S1 — u16le semantics

### D-S1.1 Header integers + walk
A stream is a sequence of blocks followed by one END byte (0xFF). A RAW
block header is tag u8 (0x00) + decoded_size u32le (5 bytes total). A COMP
block header is tag u8 (0x01) + decoded_size u32le + boff u16le + foff
u16le (9 bytes total). A decoder MUST walk: 0x00 → 5+u32le(ds); 0x01 →
u16le(fo@7)+10; 0xFF → end. Evidence: CR-053, CR-273, CR-342, CR-344.
Holds: H1. OPEN: none.

### D-S1.2 Footer order
Every COMP block ends with a 10-byte footer of five u16le fields in this
order: flags @+0, tok_count @+2, len_count @+4, lit_count @+6, dist_count
@+8. The four count fields give the substream symbol counts; flags packs
the four substream modes. Evidence: CR-304, CR-305, CR-1019. Holds: H1.
OPEN: F1-x2 origin (CR-332).

### D-S1.3 Framing checks C1–C7 (exact boundaries)
A decoder MUST enforce: C2 ds≠0; C3 ds≤MAX (see D-S1.4); C4 bo≥9
(8 rejects); C5 bo≤fo (equal accepts, +1 rejects); C6 fo<ds STRICT
(fo==ds rejects); C7 fo+10<remaining STRICT (exact-fit with zero
following bytes rejects; one following byte accepts). Evidence: CR-052,
CR-348(ii-DROPE), CR-353(ii-DROPE), CR-356(ii-DROPE), CR-1098. Holds: H1.
OPEN: R1 mechanism C7-vs-1B-lookahead (CR-357(ii-DROPE) U1).

### D-S1.4 MAX + signed-fused guard + entry gate + no total cap
MAX_SIZE is 0x7FFFFFFF exactly in both directions: ds=MAX accepts,
ds=MAX+1 rejects, ds=0x80000000/0x80000001/0xFFFFFFFF reject. The guard
is per-block C3 (mechanism: signed-fused `ldur; cmp #1; b.lt`, no
0x7fffffff literal). There is NO total-decoded cap: multi-GB totals
across blocks (2x1G, 3x1G) decode with exact partials. Entry gate: if
bit31 of (src_len|dst_cap) is set the call returns 0 (cap≥0x80000000
rejects, cap=MAX accepts). Evidence: CR-1188, CR-1189, CR-1131, CR-051,
CR-1036. Holds: H1. OPEN: raw bit31 mechanism (CR-051 U1); srclen-half
>2G input (CR-1188 U4).

### D-S1.5 Count gates
tok_count MUST be nonzero (C8). A decoder MUST enforce tok≤16384
explicitly, independent of the S4.2e scratch sum (a 51792-sum block with
tok16385 is rejected). len≤16385 is accepted (post-account overshoot).
HUFFMAN mode with count 0 MUST be rejected for every substream (it MUST
be RAW). A substream offset equal to its payload end is allowed
(S3.4.b equality passes). Evidence: CR-1118, CR-1119, CR-1120, CR-1122,
CR-1091. Holds: H1. OPEN: len ceiling above 16385 (CR-1120 U5);
dist0-HUFFMAN cell (CR-1091 U-G1-dist0).

### D-S1.6 Scratch arithmetic
Decoder scratch is 65536 bytes. Per-block carved parts are rounded up to
32 bytes; tot = round32(tok)+round32(len)+round32(lit)+round32(dist)+
round32(4·dist)+2576 MUST satisfy tot≤65536 (REPEAT-lit ceiling shape
R≤62880, boundary 62880/62881 exact). Multi-block totals MAY exceed
64K. C15 bound is round32(litc): cursor+run≤round32(litc) else reject.
Evidence: CR-845, CR-921, CR-1097, CR-376(ii-TABSP), CR-903. Holds: H1.
OPEN: slack-16B purpose (CR-381(ii-TABSP) OPEN-1); multi-token C15
running cursor (CR-906 U1).

### D-S1.7 Lane-index integers
ib = last>>3; index_size = max(4,(7·ib+12)/8); 7 lane fields LSB-first +
implicit lane7. Region MUST exceed index size (S3.3.b); starts≤payload
(S3.3.d, checked before use). ib range is 1..23 behavioral: ib0
rejects, ib1..23 accept, ib24+ rejects (V1-05/V1-06 pair). No
minimality: ib23/ib17 with small lanes accept; over-long L7 accepts.
Evidence: CR-358(ii-HUFFM), CR-1090, CR-1093, CR-1094, CR-1186. Holds:
H1. OPEN: OF-04 encoder-side ib23 reachability + ib14/15+ (CR-1036,
CR-1038).

### D-S1.8 Query integers
Decode scratch query returns 65536 for every accepted selector. Encode
scratch queries return E00 323468, E01 1372044, E05 1388428, E09
8728460. Unknown selectors return 0,0. Evidence: CR-306, CR-1031,
CR-1030. Holds: H3 (R5D5 identical all legs, CR-1143). OPEN: none.
API detail: see APPENDIX-API-SAFETY.

## S2 — block interior

### D-S2.1 Stream grammar + tags + trailing
Tags 0x00/0x01/0xFF only. All 253 values 0x02–0xFE are invalid before
END at every position; termination≡truncation: written iff
written==cap else 0. After the first END, all following bytes are
ignored regardless of length/content/validity. The empty stream returns
0 with mlen 0; success-0B vs failure is indistinguishable by
construction. Evidence: CR-262, CR-263, CR-264, CR-333, CR-1101. Holds:
H1. OPEN: full validation-matrix order (CR-268); U-G1 orders (CR-1094).

### D-S2.2 Raw block
A RAW payload is verbatim; a lone RAW stream costs ds+6 (5B header +
END). RAW entry needs only the 5B header (R2): no full-fit gate.
RAW decode writes nothing to the table window. Evidence: CR-273,
CR-350(ii-DROPE), CR-354(ii-DROPE), CR-352(ii-DROPE), CR-380(ii-TABSP).
Holds: H1. OPEN: raw pos-advance framing (CR-357(ii-DROPE) U2).

### D-S2.3 COMP interior layout
Header 9B / byte region / bitstream / footer 10B. Byte-region substream
order is lit→tok→len→dist. The byte cursor MUST NOT pass bo; it MAY end
early and the gap is ignored. REPEAT substreams occupy exactly 1 byte.
Evidence: CR-305, CR-377(i-C14ADJ), CR-1090, CR-1162. Holds: H1. OPEN:
none.

### D-S2.4 Entry gate R1 + fail-loud truncation
A COMP block is entered only if ≥1 source byte follows it
(fo+10<remaining); the gate fires before any output and is
cap-independent. Truncation anywhere inside the stream yields hard 0;
a content-correct prefix left in dst is silent, never success. One byte
(the next tag) flips a boundary cap from 0 to written. Evidence:
CR-353(ii-DROPE), CR-355(ii-DROPE), CR-356(ii-DROPE), CR-348(ii-DROPE),
CR-349(ii-DROPE), CR-351(ii-DROPE). Holds: H1. OPEN: U1 mechanism
(CR-357(ii-DROPE)).

### D-S2.5 Capacity short-circuit R3 + advance R4
written==cap (mid-block OR boundary-exact) returns written immediately;
END and following bytes are unconsumed and unvalidated. Otherwise a
completed block with written<cap advances; source-exhausted yields 0,
tag-FF returns written, else the next block. Evidence: CR-354(ii-DROPE),
CR-351(ii-DROPE), CR-350(ii-DROPE), CR-781. Holds: H1. OPEN: U3
RAW-block-end boundary stop (CR-357(ii-DROPE)).

### D-S2.6 Degenerates + threshold
empty→`ff` (1B); 1B→7B (`00 01 00 00 00 41 ff`); stored/compressed edge
at 21/22 bytes exact (Z21 raw-27B, Z22 comp-23B). Evidence: CR-273,
CR-344, CR-382(ii-HASHM), CR-1031, CR-1167. Holds: H3 (R5D1–D3 exact
all legs, CR-1143). OPEN: none.

### D-S2.7 First-byte rule
At global output offset 0 the first literal byte is emitted before any
token (w25==0 strb path). First-block lit0 rejects (S4.1.b). Evidence:
CR-290, CR-326, CR-468(i-COPYE), CR-1096. Holds: H2 (sim+host shapes
EQUIV, CR-326). OPEN: none.

### D-S2.8 Terminator
Non-final COMP blocks end with a len2 rep0 terminator whose 2 bytes sit
past ds (ds excludes them). Intra-token MATCH overhang is truncated to
ds; LIT overhang rejects (C18); whole-token remainder rejects (C21).
Evidence: CR-382(ii-HASHM), CR-851, CR-1099, CR-1102. Holds: H1. OPEN:
U5 precedence wording (CR-1140).

### D-S2.9 Mixed/multi-block + cross-block + recents
Mixed raw+comp streams decode; cross-block matches resolve against
total written bytes (raw-prev and comp-prev both accept; C13 uses the
total). Recents persist across blocks and across RAW (raw save/restore
proven: D4 crosses RAW). Evidence: CR-344, CR-415(ii-CHAIN),
CR-488(i-CHNEDGB), CR-1100, CR-468(i-COPYE). Holds: H1. OPEN: 3+ comp
chains (CR-489(i)); far cross-block d>8 (CR-417(ii)).

### D-S2.10 Prefix causality + globals + determinism
Fully-inside-prefix blocks are byte-identical incl offsets; there is no
fixed block grid. Global fallbacks (sum>input, S5.4d) discard all blocks
and break prefix identity — a port MUST implement both globals.
Re-encoding is byte-identical (10x single-sha + cross-leg single-sha).
Evidence: CR-279, CR-855, CR-792, CR-1086. Holds: H3 for determinism
(CR-1086); H1 for fallback shapes. OPEN: none.

## S3 — entropy params + tables

### D-S3.1 Mode select Tests 1–5
Per substream: count0→RAW; single distinct value→REPEAT; count≤10→RAW
(boundary 10/11 exact: n=110 lit17 takes HUFFMAN; tok counts 10–13 RAW,
14 HUFFMAN); 8n≤n+73→RAW; speculative HUFFMAN write with rollback iff
bits≥8n (bitcounts restored, bytes stale-overwritten), else HUFFMAN.
Test3 runs before Test4. Evidence: CR-348(i-ADJUDICATION), CR-302,
CR-332, CR-1059, CR-1104, CR-380(i-C14ADJ). Holds: H2 (dispatch shapes host+sim,
CR-332). OPEN: ret-to-mode mapping residuals (CR-332).

### D-S3.2 Mode values + flags-hi + empty-RAW
Only modes {0,1,2} are emitted; modes 3–7 reject (180/180 forged).
Flags bits 12..15 are ignored on decode. Empty substreams are RAW
(S3.2.b); HUFFMAN with count0 MUST be rejected (see D-S1.5).
Evidence: CR-050, CR-333, CR-1091. Holds: H1. OPEN: none.

### D-S3.3 Huffman header
11×3b meta lengths + 32b group bitmap on lane0 + packed lengths +
symbols round-robin i%8 + 256-entry main table. Meta alphabet is
{0..10} (16-symbol meta falsified: Kraft 193/128 etc). Length values
are meta-Huffman codes, never raw 4-bit lengths. Evidence:
CR-358(ii-HUFFM). Holds: H1. OPEN: none.

### D-S3.4 Kraft gate (universal)
Meta Kraft==1 AND main Kraft==1 are enforced exactly (Fraction;
k1024==1024) across lit/tok/len/dist mains + meta: ACCEPT iff 1024
(12/12), REJECT iff ≠1024 (22/22, incl under 64/128/256/512, over
1536/2048, meta-under/over). Empty table (used=0) rejects. Evidence:
CR-361(ii-HUFFM), CR-463(ii-HUF2), CR-378(ii-TABSP). Holds: H1. OPEN:
check placement early-vs-late (CR-361(ii) U2).

### D-S3.5 Max lengths
Main encoder max is 10; the decoder accepts max-10 tables (146 syms at
len10 observed). Lengths 11+ are unrepresentable on the wire (value
set {i:meta[i]≠0} ⊆ {0..10}; code-set exhaustion) so a >10-reject
branch is unobservable black-box. Meta encoder max is 5; the decoder
accepts meta 6/7 iff Kraft-valid; field cap is 7. Evidence:
CR-359(ii-HUFFM), CR-360(ii-HUFFM), CR-362(ii-HUFFM). Holds: H1. OPEN:
U1 >10-reject mechanism presence (CR-360(ii)); maxlen-11 dead-check
(CR-1094 U-G1-maxlen11).

### D-S3.6 used + degenerate meta
used = 8×popcount(group_bitmap). The S3.8.d degenerate pair (3 zeros →
two 1-bit codes) works at 16 and 256 symbols. Evidence: CR-462,
CR-361(ii-HUFFM), CR-1059. Holds: H1. OPEN: none.

### D-S3.7 Canonical rebuild
Lengths are built by package-merge with quantum limit: w23 =
min(34−clz(nSym),maxlen), maxlen 10 sym / 5 meta; any depth>w23 doubles
the quantum and rebuilds (NOT plain-Huffman+clamp; no maxlen-15
anywhere). Codes are canonical ascending per length, bit-reversed
LSB-first, packed u16 (len<<12)|revcode, Kraft-gated (≠0x10000 → −1).
LUT is 2^maxlen×u16 (sym<<8)|len bit-reversed strided; packing proven,
MSB-contiguous falsified. Evidence: CR-1057, CR-1058, CR-377(ii-TABSP),
CR-1062. Holds: H2 (Pal26+host same shape, CR-1056). OPEN:
build-order/sort-algo untraced (CR-381(ii-TABSP) OPEN-3).

### D-S3.8 Table window
Table window is [S,S+2576) at S=padded-tokens-end: LUT 2048B @S, slack
16B @S+2048, lengths[256] @S+2064, symbols[256] @S+2320. Single shared
slot, last-HUFFMAN-wins in S3.6 order (NOT 4 slots, NOT additive).
Fixed 512B touched iff ≥1 HUFFMAN else 0; slack + tail [S+2576,65536)
untouched; RAW blocks write nothing. Stale-prefix carryover: last
prefix fresh + earlier remainder iff earlier maxlen>last. Evidence:
CR-376(ii-TABSP), CR-379(ii-TABSP), CR-380(ii-TABSP), CR-381(ii-TABSP).
Holds: H1. OPEN: slack purpose, multi-block lifetime, non-lit maxlen
cap-or-rare, dist suffix footprint (CR-381(ii) OPEN-1..5).

### D-S3.9 Batching
40 symbols/batch, 16 suffixes/batch, refill-together; lane i%8;
suffix pass runs after the symbol pass; /40 via magic 0xCCCCCCCD.
Batch crossings (lit40/41, dist16/17) accept. Evidence: CR-1058,
CR-487(i-CHNEDGB), CR-1090. Holds: H1. OPEN: LUT prefetch
staggering mechanism (CR-1059 area).

### D-S3.10 Lane assignment + pads
Distance-i suffix reads from lane i%8 LSB-first (see S6). RULE-PAD1:
for k>0 pad bits, first pad bit = 1 iff lane suffix-assigned
((distc≥8) OR (lane<distc)) — 4538/4538 exact. RULE-PADHI: remaining
pad bits nonzero only on the L00 path per the (lastL,k) value table
(P ∈ {8,32,40,72,96}); all other lanes zero above bit0. A decoder
MUST ignore the pad region (61/61 pad-mutations decode byte-identical;
data-bit flips corrupt). Evidence: CR-1124, CR-1125, CR-1126, CR-1128,
CR-1130. Holds: H1. OPEN: U3 gate L00-path-vs-distc=0 (CR-1128);
lane pad bit1=1 quirk (CR-492 U6).

### D-S3.11 Suffix slot timing
The suffix lane slot advances over ALL distances including sb=0
(reads nothing). Evidence: CR-947. Holds: H1. OPEN: none.

### D-S3.12 Forward reader
The Huffman reader is a forward reader over built tables (u16
(sym<<8)|len; rbit index; Kraft==65536 in 2^16 space; lengths≤10 by
meta-alphabet; memcpy-doubling replication; 8x sentinel refill).
Evidence: CR-947, CR-378(ii-TABSP). Holds: H1. OPEN: none.

### D-S3.13 Count0-HUFFMAN + S3.4.b equality + lookahead tolerance
Covered by D-S1.5 for count0. S3.4.b offset==payload passes; the 8B
lookahead may overread into the index and the suffix still resolves
(E-decode tolerance). Evidence: CR-1091, CR-1094. Holds: H1. OPEN:
U-G1-lane7 byte-proof (CR-1094); U-G1-ibtrunc (CR-1094).

### D-S3.14 HUFFMAN leftover
Leftover lit/len/dist bits in HUFFMAN substreams reject exactly like
RAW (C18/C19/C20 after full replay). Evidence: CR-1090, CR-1093.
Holds: H1. OPEN: none.

## S4 — match+length

### D-S4.1 Token grammar
Token = (lit<<6)|(sel<<3)|len with sel = new?4:rep; rep_index is 2-bit
(sel3/rep3 grammar-legal on decode). Fresh short catalog: 0xe1(m3) …
0xe6(m8); lit0 long: 0x28(m10) 0x2a(m12) 0x2c(m14) 0x2e(m16) 0x32(m20);
escapes 0xe7(m9 lit>0) 0xea(m12) 0xee(m16) 0xf2(m20); rep: 0xc0(m2)
0xc1(m3) 0x0f(rep1 esc) 0x47/0x87(rep0 esc). Format min match length is
2; code 0 with len2 is legal; zero-length is not encodable (nearest
mlen≡0 mod 2^32, i.e. 2^32, rejects). Evidence: CR-487(ii-AM3C),
CR-416(ii-CHAIN), CR-344, CR-879. Holds: H1. OPEN: both-escape token
field order (CR-492 U7).

### D-S4.2 Length ladder
Escapes 3/7/31; value 255 writes 5 bytes (0xff + u32le, R−3≥255 ⟺
R≥258; 257 never special-cased). Cursor needs1/needs4 exact; C20
exact-end; count0+escape rejects. lit_run 0..40 never gates acceptance.
Evidence: CR-468(i-COPYE), CR-486(i-CHNEDGB), CR-486(iii-CHNEL),
CR-488(iii-CHNEL), CR-979, CR-1141. Holds: H1. OPEN: lit_run semantic
beyond ds-shift; R>40 ff+u32 (CR-489(iii) U1).

### D-S4.3 LEN32 u32 cap
Match length and literal run values ≥2^32 reject; 2^32−1 accepts
(clamped). Threshold exact: mlen 4294967295 ACCEPT, 4294967296 REJECT;
u32 wrap decodes mod 2^32 then gates. Evidence: CR-416(ii-CHAIN),
CR-417(ii-CHAIN). Holds: H1. OPEN: lit-run overflow ≥2^32 predicted
REJECT unproven (CR-417(ii)).

### D-S4.4 C13 post-literal strict
After emitting the first literal + the token lit-run, reject iff d==0
or d>w where w = total bytes written so far. Exact boundary d==w
accepts (6 edges: 33/9/17/24/25/120). w accumulates across tokens and
blocks (raw+comp). No pre-literal check; tok-shape independent;
cap-invariant. Evidence: CR-486(i-CHNEDGB), CR-410, CR-415(ii-CHAIN),
CR-488(i-CHNEDGB), CR-949, CR-950, CR-951, CR-952, CR-953. Holds: H1.
OPEN: multi-token w accumulation; C13 vs C15/C16 ordering multi-token;
dist>8 large-d exact (CR-953, CR-489(i)).

### D-S4.5 C14 new-dist exhausted
Referencing a new distance beyond dist_count rejects (C14-folded
count checks). Evidence: CR-345, CR-1096, CR-1090. Holds: H1. OPEN:
C14-vs-C16 order W6-71 (CR-1094 U-G1-c14c16).

### D-S4.6 Intra-token order E1
Per-token order: lit-len-decode (C16, before any copy) → lit-copy
(zero-fill overrun, no check) → dist-resolve (C14) → C13 → match-len
decode (C16) → match-copy → end checks. Matches-before-lits
speculation is falsified; replay is lit-first. Evidence: CR-1096,
CR-1093. Holds: H1. OPEN: end-check relative order C17..C21 (CR-1102
U2); U-G1-c13c15/c13c16/c15c16 (CR-1094).

### D-S4.7 C16 + C17 clamp/spill
C16 length overrun faults during length decode before any copy. C17 ==
after within-token clamp: over-write is clamped to the block end
(spill ACCEPT, next block intact), under-write rejects. Evidence:
CR-1096, CR-414(ii-CHAIN). Holds: H1. OPEN: none.

### D-S4.8 C15 collapse + term-clamp
C15 is not observable as a pre-check: full replay runs, then end-reject
(C15≡C18 outcome); no per-token C15 stop. Clamp rule: intra-token
MATCH overhang truncated to ds (any amount); LIT overhang → C18;
whole-token remainder → C21. Apple emits non-final overhang-2
terminators. Evidence: CR-1099, CR-1102, CR-1096. Holds: H1. OPEN:
multi-token C13 zero-fill extent (CR-1102 U1); overrun zero-source
(CR-1102 U9).

### D-S4.9 C21 dedicated
Tokens remaining after the output fills reject via dedicated C21
(last-token-else-C21; ds-under exact edges). Evidence: CR-345,
CR-414(ii-CHAIN), CR-417(ii-CHAIN), CR-1099. Holds: H1. OPEN: none.

### D-S4.10 Overlap copy
Match copy is forward byte-by-byte memmove semantics: overlap d<l,
edge d==l, disjoint d>l byte-exact; periodic phases p1–8 exact;
minimal 1B-lane0 suffix d9–65 parses; L-sweep d=8 exact; window to
2^24 exact. RAW path is memmove-class (host _platform_memmove;
sim _memcpy; disjoint-equivalent). Evidence: CR-410, CR-463(i-COPYE),
CR-464(i-COPYE), CR-465(i-COPYE), CR-466(i-COPYE), CR-467(i-COPYE),
CR-468(i-COPYE), CR-470(i-COPYE), CR-329, CR-1100. Holds: H2 for
disjoint-equivalence (CR-329). OPEN: in-place/overlap framing hazard
(CR-329 U8; CR-1100 E5); nonzero suffix + non-pow2 d; d>2^24 (CR-471).

### D-S4.11 Clamp
Undersized dst returns ret==cap with the exact prefix and no error
signal, including mid-match clamps. Exact-cap TRUNC accepts;
exact-buffer hides a missing END; big-cap returns ds, never cap.
Evidence: CR-470(i-COPYE), CR-345, CR-417(ii-CHAIN), CR-781, CR-1097.
Holds: H1. OPEN: none.

### D-S4.12 Recents
Init (1,1,1,1); decoder MTF-4 uniform incl sel3; sel encodings
rep0=0/rep1=−1/rep2=−2/new=dist>0. The encoder NEVER emits rep3/sel3
(0/289266 toks + 0/28388 site hits; candidate search slots 0–2 only,
structural fallthrough, no 4th check) but the buffer is 4-wide
maintained (init/MTF/shift/save/restore all 4-wide). Rep fast-path is
immediate (no lazy/filter/backext). Recents persist across blocks and
across RAW (E3 D4-crosses-RAW STRONG). Evidence: CR-466(i-COPYE),
CR-930, CR-959, CR-960, CR-961, CR-962, CR-963, CR-874, CR-876, CR-877,
CR-878, CR-879, CR-880, CR-881, CR-1100. Holds: H2 (two-build
static+dynamic, CR-874/CR-881). OPEN: rep slots 1–3 L2 (CR-492 U5);
U-01 rep-bound insn; U-04 suffix/u32 paths (CR-963).

### D-S4.13 Fresh/rep floors
E05: fresh 3 / rep 2. E01: fresh 6 / rep0 2. E00: never. L2-new never;
L2 floor 0/4 takes all levels; rep-min L2 rep0. min9 is REFUTED as an
emission gate (gain-rule/economic only): fresh L3–L8 emitted routinely,
L3 taken even when unprofitable, break-even L6. Evidence: CR-1112,
CR-491(ii-AM3C), CR-383(ii-HASHM), CR-1071, CR-791. Holds: H1. OPEN:
L9 full-search-vs-probe (CR-340); Q1b true-Kstar floor (CR-340).

### D-S4.14 Hash widths + filters + L1 stride
L5: verify widths H1 7B / H2 5B / H3 3B, order H1→H2→H3 first-pass
wins, ext-starts 7/5/3. Filter dist<maxD[min(len,6)] STRICT, ONLY H2/H3
takes; maxD[7]=[0,0,0,4096,65536,1048576,2147483648]; fresh max-d
L3 4095 / L4 65535 / L5 1048575 encoder-side ONLY (decoder accepts
beyond-bound). Rep order rep0(2B)→rep1(4B)→rep2(4B)→hash, first-hit
short-circuits; rep gates rep0 L2 / rep1-2 L4 any dist; no gain gate;
lazy fresh-only; final take always. L1: single 6B hash
(C=0x5D97CB4C1DB10000, hb=min(18,36−clz(size+1))), 6B verify, stride
step=1+(pos−anchor)>>8, anchor init 1, HIT iff P-VIS AND S-VIS
(skipped miss-gaps NOT inserted), backext≤7, rep0 2B immediate, loop
guard pos+9≤size. E00: no match finding at all. Evidence: CR-924,
CR-925, CR-926, CR-927, CR-928, CR-929, CR-930, CR-931, CR-932, CR-933,
CR-934, CR-771, CR-772, CR-774, CR-775, CR-1005, CR-1006, CR-1008.
Holds: H2 (host+Pal xref, CR-927; 3-build maxD, CR-933). OPEN:
hash-key width U4 (CR-383(ii)); hash/chain/evict U1 (CR-800);
step3+ visits (CR-1007 U3); hash-funcs exact (CR-912 U1).

### D-S4.15 Lazy cost model
score = 4·len − (bitlen(dist)+5) − 4·extralits; take p+1 iff
4·Dlen+Ddistbits>4 (strict >; ties STAY). rep0 dist-cost <4 units.
Long-take: len>39 takes immediately (sharp 39→40; 38/39-trap
off-by-one recorded, do not "fix"). Backext extends to mismatch (cap-7
dead; extends past 24) and takes immediately, ignoring +1. +1rep0:
TRUE-rep0 wins d≥−1 REP-coded; +1-hashed cost-compare NEW-coded;
+2 rep0-ONLY wins d≥0 (rep1@+2 never, to +10). Candidacy by
probe-recency, NOT fixed rep-first (R==H→REP-code, H-alone→NEW-code).
+1-duel ties → recency; incumbent ties → incumbent. Short rule (L5):
len_next≤6 skips iff 4·Dlen > Dsb+4+P with P≥10 (nominal 12; thresh6;
+8 refined to +10+). Depth = p+1 hashed ONLY (p+2/p+3 hashed absent;
p+2 rep0 per step7). First match taken whenever longest. Evidence:
CR-790, CR-789, CR-788, CR-1112, CR-1113, CR-1114, CR-1116, CR-1077,
CR-1078, CR-1080, CR-1082, CR-1081, CR-1115, CR-1110, CR-1181. Holds:
H1. OPEN: U-F4-L9 L9-short split B34/B35 (CR-1082); U-F4-Pupper
(CR-1082); 39-OFFBYONE-1 (CR-1183); U2 cost-model confounds (CR-1027);
backext cap-7 distinguishing cell (CR-1027 U4); rep penalties
backext/long-match exact (CR-790 OPEN); +2 behavior isolation (CR-319
U6); p+2 rep0 U9 (CR-800).

### D-S4.16 Chains + 16M + S3.13 + far recall + neutrality
Single match length to 16777215 accepts; chains D2–128 + ROT + NEW4
slot reuse exact; S3.13 27B→16M vector exact (sha e6c907c2). Far recall
K3 d=32971 (E05 2^18 evicted, E09 2^21 retains). L9 horizon: plateau
HIT ≤48M all seeds, decay band 52–64M, floor MISS ≥96M; E01 window
(≥24M) EXCEEDS E05 (<16M) — inverted. The decoder is neutral: it
accepts all valid-grammar alternatives incl wrong-distance
(ACCEPT-mismatch, no checksum); arbitration is encoder-side
finder/discovery. Evidence: CR-412(ii-CHAIN), CR-413(ii-CHAIN),
CR-415(ii-CHAIN), CR-416(ii-CHAIN), CR-485(ii-AM3C), CR-490(ii-AM3C),
CR-1048, CR-1187. Holds: H1. OPEN: far cross-block d>8 (CR-417(ii));
U1 decay mechanism; U5 64M-seed1 outlier; U6 cliff 48–52M (CR-1185).

## S5 — block-splitting

### D-S5.1 Budgets + doubling + init
b0=16384, b1=32768, b2+=62448 (0xF3F0 single site). Update:
new=min(2·budget,62448) via lsl#1+csel-lo. B1=32768 exists ONLY as
doubled value + stored new — zero 0x8000 literals in the codec (any
0x8000 literal is a provenance red flag). Init: budget=remaining=
stop=16384, litpos=1, first byte pre-emitted, counts zero. Levels
change NOTHING here (no level test on the split path). Evidence:
CR-274, CR-277, CR-886, CR-887, CR-888, CR-890, CR-891, CR-892, CR-893,
CR-895, CR-1015, CR-1017. Holds: H2 (host+sim sites, CR-886/CR-891).
OPEN: U6 26.5-Pal consts (CR-887); U7 host-0x8000-census (CR-895).

### D-S5.2 Spend + weight5 + terminator
spend = tok+lenc+litc+5·distc; per-token lit+lenc+1 (+5 new-dist);
weight-5 DECISIVE (140K+ samples; E01 steady tok≈10407≈62448/6).
Terminator +6 (tok1+lenc5 appended after budget): parse-spend==B
exactly, footer-spend==B+6. E00/E01 exactness is TIGHT vs E05 loose
(−36..+6). Non-final sums budget+2..+7; final +10..+59. Evidence:
CR-277, CR-278, CR-865, CR-894, CR-988. Holds: H1. OPEN: +5-newdist
dynamic trace (CR-894 U5); per-token weights path-level (CR-1018 U1).

### D-S5.3 TIER-1 / TIER-2 gates (S5.3 rewrite)
S5.3-step-3/4-as-stated are dead (wrong units; no COMP-vs-RAW size
compare exists anywhere). TIER-1 per-block: COMP iff D>fo (strict;
D==fo→RAW incl tail-13-COMP kept over smaller RAW). TIER-2
whole-input: keep iff outpos≤n pre-ff (fresh-21-RAW veto; n22 kept
despite total>input). T2RAW≥1 = veto (T2keep is the common ff-tail).
E1 flicker = outpos(n) non-monotonic; single-block flip locus
fo≤n−10. Evidence: CR-965, CR-966, CR-967, CR-968, CR-969, CR-1010,
CR-1011, CR-1012, CR-1013. Holds: H1. OPEN: pre-S0 invalid gate site;
L0-threshold sweep; fo model; L5/L9 bodies (CR-1012).

### D-S5.4 S5.4c caps (c1–c5)
c1 tok pre-check: the parser ends the block before emitting tok 16385
when input remains (interior tok≤16384 always; 193+ at-cap, 0 over).
c2 tail race: input exhausting exactly at tok16385 emits tok16385 —
which Apple decodes to 0 (self-inconsistent pair R65802/R131552,
measure-zero). c3 len post-account: block ends after the tok reaching
len≥16384; observed {16384,16385} with carrier parity (1B→16384;
2B→parity; 5B→16385; 6B→16384); len16385 always decodes. c4 decoder:
tok≤16384 explicit (NOT scratch), len≤16385 accepted. c5 stop: no
freeze-coast; overshoot ≤1 tok. Evidence: CR-1118, CR-1119, CR-1120,
CR-1121, CR-1122. Holds: H1. OPEN: len≥16386 mixed-parity (CR-1119
U1/U5); U1 caps-taken/freeze+term-skip dynamic (CR-887).

### D-S5.5 S5.4d global + collapse + three fallbacks
(tok+lenc+lit+5·dist)>>4>0xF40, i.e. sum≥62480 → WHOLE single-RAW
GLOBAL fallback (third fallback beyond S5.3.b two levels; NOT
per-block, NOT total>input, NOT tot-triggered). Collapse windows
byte-exact (seed1234 T3 111612..111694 83B, T4 174056..174187 132B,
seed99 41B); start-tail26 invariant; non-final sums ≤62455 so fires
final-only. Max tot 65168 margin 368 is STRUCTURAL (sum cap +
round32 waste), never a checked const; encoder is budget-aware with
structural margin (bound tot≤65186), but the decoder MUST keep the
65536 gate for foreign/hand blocks. Evidence: CR-852, CR-856, CR-857,
CR-861, CR-863, CR-865, CR-866, CR-838, CR-845, CR-854. Holds: H1.
OPEN: U1 window-END mechanism 67..158 (CR-857/CR-866); U6 non-final
negative (CR-857); S5.4d never-fired max sum (CR-846 U2).

### D-S5.6 TEST2 +9 + stop/RECOMP + CUTHEAD + end-gate
TRUE +9 TEST2 = parser look-ahead: absorb iff (pos_or_stop)+9>E
(unsigned strict); x1=E absorb, else x1=lpos+rem split with
(rem≤39 || max(tc,lc)<0x4000). 9B scan floor: never scan with E−pos<9.
stop=lit+rem recomputed AFTER every token, frozen on no-match. Loop
iff pos<stop AND pos+9≤size. CUTHEAD: pos+9>size→FINAL end=size else
end=C; C = lit+(rem if rem>39 && max<0x4000 else 0); SPLIT iff
size−pos_exit≥9; T = 9+(pos_exit−C). SECOND +9 (Flush) is an
independent COMP_HEADER reserve (outlen+9 vs cap), same value by
coincidence. Terminator per R class (0:00, 1:lit+40, 2:80, ≥3:
escape+C0) with lc=(R−3≥255)?5:1. Evidence: CR-977, CR-978, CR-979,
CR-980, CR-982, CR-983, CR-984, CR-985, CR-986, CR-987, CR-990, CR-1014,
CR-1016, CR-1017, CR-1019. Holds: H2 (Pal+Msh same bytes, CR-976/983).
OPEN: U4 rem>39 AND max≥0x4000 dynamic (CR-982); U1 caps-FAIL side;
U2 39-gate rationale; U4 L9 dynamic (CR-990).

### D-S5.7 Overshoot + tail rules
Tail ≤8 absorbs (final-Flush); tail ≥9 splits (mid-Flush); T2 = b1→b2
fires on spend≥32768 (first-T2 31498, first-T3 79893 BASE). T1 fires
iff budget-cut AND tail (T=9+overshoot; T ∈ {9,10,18,24} observed).
Trailing type: 9–61 RAW, 70+ COMP per C6 fo<raw (N01 trail70 fo69 COMP
kept though total79>raw70). Tn=cum_budget+9 (L0: 16394/49162/111610).
No output step at budget; enc ±1/0/−5 at splits legal. Evidence:
CR-971, CR-972, CR-975, CR-955, CR-958, CR-892, CR-1016, CR-1000,
CR-1064, CR-1065, CR-1067. Holds: H1. OPEN: U1 T10-vs-T9 1B; U2 T
formula; (61,70] single-byte threshold (CR-975 U2); U6 T2 budget2.

### D-S5.8 Lattice + C(P) + M(P) + prefix (heuristic-only)
m=round(P/250) lattice quantization (first-match-start on lattice
L=k·m, prefix=L−P; sawtooth slope −1 within teeth, +m jumps at wrap;
P-only arithmetic; seed/S/TOTAL-independent). C(P) table 13pt span 21
(8221..8242); C = 8214+prefix+ln; ln 6/7/11 by P+prefix vs 256. M(P):
enc=P+33 EXACT P9..256 (R²=1.0); P≤8 overhead 26..28; P≥512 overhead
38..60 non-monotone. Prefix +1/B exact L0..194, +4 step @L195
(S3.10.b exact; S4.1 lit_run=lit−1). A port MUST encode-actual +
compare per S5.3; MUST NOT hardcode C(P)/8232-S/prefix/m (wraps flip
gates: P2951 COMP vs P2952 RAW); formulas are heuristic-only (S5.9.a,
labeled, never byte-identity refs). Evidence: CR-868, CR-869, CR-870,
CR-871, CR-872, CR-873, CR-812, CR-816, CR-818, CR-819, CR-823, CR-824,
CR-826, CR-828, CR-829, CR-1136, CR-1137, CR-1138, CR-1141. Holds: H1.
OPEN: lattice origin m(P) map; prefix(P) dense map; P7000-pre well+step
mechanism (CR-1140 U4); lit-slack ovh(P) non-monotone (CR-1140 U3);
S-mod-10 gating (CR-807); multi-token regime (CR-1140 U1).

### D-S5.9 E00 Huffman-literals-only
E00 = match-finder disabled, generic container/Huffman path: every COMP
block is tok=1 dist=0 litc==ds single 0xC0 (lit-run-escape +
rep0-len2 terminator contributing 0), literals via REPEAT/HUFFMAN or
per-block RAW; whole-input single n+6 fallback; D-shape
16385/32768/62448-cap+tail; FB16385 SB32768 Bcap62448; lit==ds tok1
ln5/1 dis0; flags 0009-runs/000a-HUFFMAN/0049-smallrun; E00 threshold
n*=22 (same value as E05, distinct path). E00 ignores period-2/8/64
and exact-32KB-dup. L0 chain content-independent (63/63 exact);
overshoot +8 absorbed; tail bands 9–12 RAW, ≥13 COMP mini. Evidence:
CR-904, CR-901, CR-902, CR-905, CR-274, CR-999, CR-1164, CR-1165,
CR-1139, CR-1170. Holds: H1. OPEN: E00 P8 thresh (64,128] (CR-1140
U2); 'A'×n coincidence (CR-1140 U6); E00-encode byte-identity
(CR-906 U6).

### D-S5.10 L1 fast path
rep0 2B-check (emits m2/D1) + single 6B-hash probe (takes L≥7, blind
L≤6 AT VISITED positions — parity rule, not length rule) + immediate
take; no lazy, no filter, no chains. See D-S4.14 for stride/VIS.
Evidence: CR-877, CR-897, CR-899, CR-900, CR-928, CR-1005, CR-1008.
Holds: H2 (CR-927). OPEN: 7B-word vs minlen-7-filter (CR-899 U2);
L1-T4 zero single-input (CR-423 U5).

### D-S5.11 L5 vs L9
C1 dominant: L5 +1 = one 7-gram probe (len<7 blind: +1len≤6 0/41;
+1len7 22/22); L9 +1 full-search incl short (len4 5/5, len5 25/25,
len6 11/11); step 6-vs-7 sharp. C2 cost: L9 accepts +2/+3/+4 same-sb,
rejects +1 same-sb, accepts +1 near-vs-far; L5 accepts whenever seen.
C3 p-pick: p-find MOSTLY equal (137/137 see-p, 45/45 ties); single
s3tie exception (L5→d60, L9→d9, 3/3 det). C4 tables: exact sizes
E00-base 323468, E01 +4·2^18, E05 +16384, E09 +4·2^21−4·2^18;
behaviorally silent. S5.7.d hash_bits: NO behavioral effect found
(formula-wrong OR effect-nil). L9 = L5 + full +1 search: splits only
dense-short low-alpha (40/46 identical); E09-loses normal (+1..+132,
myopic cost). R65802: E01 splits n6 (avoids), E05/E09 emit tok16385
(rejected). Evidence: CR-317, CR-318, CR-319, CR-320, CR-321, CR-322,
CR-323, CR-1024, CR-1048, CR-1118, CR-956. Holds: H1. OPEN: +1len3
(CR-318 U1); L5 threshold below +3 + formula + +2 (CR-319 U2/U6);
s3 chain-walk-vs-head proof (CR-321 U3); wrong-vs-nil (CR-323 U5);
L9 alpha/len boundary (CR-1027 U1); hash_bits large-file (CR-1027 U6);
L9-NONMONO-1; L9-short B34/B35 (CR-1082).

### D-S5.12 Level dispatch + selector set + sizes
Accepted {0xE00,0xE01,0xE05,0xE09} ONLY (384/384 + 18/18 + 65536-row
zeros elsewhere; full-int match, no masking). Dispatch: plain cmp w5
(0→L0 1→L1 5→L5 9→L9 else fail-0; mask 0x223 bits 0,1,5,9; 6th-arg
select; invalid rejected pre-S0, DISP x0). One shared decoder (E05
decodes all levels 308/308; scratch dec 65536). Encode sizes: E00
323468 / E01 1372044 / E05 1388428 / E09 8728460; clusters
{E00}{E01}{E05,E09} (57/64 E01==E05==E09; 63/64 E05==E09).
Evidence: CR-992, CR-997, CR-1022, CR-1027, CR-1030, CR-1031, CR-964,
CR-1019, CR-993. Holds: H3 (selectors+scratch identical all legs,
CR-1084/CR-1143). OPEN: none.

### D-S5.13 E00/E01 partition + chooser quirks
Total partition: E00-COMP 891/891 litonly-L; E01-COMP 376/376
match-driven-M (e01L empty; counts alone do not separate — need token
byte + litc). Chooser crisp ±1B, content-dependent, ratio-driven
(zeros 22, BR2 50, text 127, p32n100 never). Quirks: J8 flicker
n121–123 C / n124–127 R / n128+ C deterministic; tail-13 COMP kept
over smaller RAW; fresh-21 RAW structural floor; BR2 inversion
(E01>E00 kept); text-tail-104 vs fresh-127. E01 splits NONE to 1M
(single-block huge-D, D=1M). Evidence: CR-936, CR-937, CR-938, CR-939,
CR-940, CR-941. Holds: H1. OPEN: estimator exact formula; fresh-22
gate mechanism; S5.5-test3-vs-4 isolation; multi-H decode (CR-941).

### D-S5.14 Conformance policy (S5.2/S5.9)
Byte-identity requires T1+T2 exact (single-path fails every
match-rich family). Non-identity ports MAY single-parse (S5.9.a: any
valid parse decodes), MUST label (S5.9.b), MUST NOT gate conformance.
Conformance gates MUST byte-compare vs Apple, never round-trip/fuzz/
ratio/formula alone (S5.2.b). Lazy-may-lose and E09-worse paths MUST
be transcribed, never overridden. Evidence: CR-799, CR-800, CR-808,
CR-819, CR-829, CR-873, CR-1067, CR-1069. Holds: H1. OPEN: 49-vs-38
count discrepancy (CR-799).

## S6 — distance

### D-S6.1 Formula + symbol split + transmitted value
d = (8<<sb)+low3+8·suf−7, with sb=sym>>3, low3=sym&7, suf the lane
suffix value. Transmitted t = v>>3 fully (field sb+1 bits LSB-first:
sb suffix bits + leading 1; pad zeros ABOVE bit sb; excl-leading
matches the v>>3 writer). Suffix-bit cost sb(d)=⌊log2(d+7)⌋−3.
Evidence: CR-349(i-ADJUDICATION), CR-376(i-C14ADJ), CR-377(i-C14ADJ),
CR-378(i-C14ADJ), CR-953, CR-764, CR-1130. Holds: H1. OPEN: none.

### D-S6.2 Suffix lanes
Suffix i reads from lane i%8 LSB-first with wrap-concat across rounds
(2nd-use t8-5961, 3rd-use 5F64 proofs); suffixes route through lanes
even when all substreams are RAW; sb=0 advances the slot reading
nothing; sb0 0-bit keeps L1 offset 0. Evidence: CR-1130, CR-947.
Holds: H1. OPEN: D01..D05 sb0-HUFFMAN + E04 unaligned-sb3 (CR-1133,
need H1 harness).

### D-S6.3 Written-vs-read split (C14)
Per lane: off = Huffman bits before suffixes (0 pure), sum = Σsb.
The encoder writes sum suffix bits LSB-first in planted order + L +
pad0, with L=1 iff sum>0 and (off+sum)%8≠0 (fits same byte), else
L=0; lane bytes = ceil((off+sum)/8) always. The decoder consumes
exactly sum per lane (reads sb per distance; ignores L + pad):
20/20 lead flips accept-same, 11/11 suffix flips misdecode/reject,
5/5 pad flips accept-same. A port MUST write L iff fits (byte-identity)
but MUST NOT require it on read; MUST read exactly sb per distance.
S5.6.b pad-zero holds for total=written, not total=sum. Evidence:
CR-376(i-C14ADJ), CR-377(i-C14ADJ), CR-378(i-C14ADJ), CR-379(i-C14ADJ),
CR-380(i-C14ADJ), CR-381(i-C14ADJ), CR-382(i-C14ADJ). Holds: H1. OPEN:
E-decode dis-HUFFMAN lanes; sum16/24-omit; F-lane7; tolerance-forge;
second-build (CR-383(i-C14ADJ)).

### D-S6.4 sb width steps
No symbol-width step at filter bounds: sb same across 4095|4096 (9|9),
65535|65536 (13|13), 1048575|1048576 (17|17); dsym+1 low3-only,
lanes/region same. sb steps at v=2^n i.e. d=2^n−7 (4089, 65529,
1048569). Lane-byte steps at sb8|9 and sb16|17. Suffix onset at d=9
exactly (d≤8 sb=0, d=9 sb=1; P8→P9 +6B shape). Evidence: CR-765,
CR-766, CR-767, CR-768, CR-769, CR-1137, CR-1141. Holds: H1. OPEN:
sb-step edges direct probe 4088|4089 etc (CR-769); nonzero suf
(CR-769).

### D-S6.5 sb24–28 + k28 + u32 wrap
sb24/25/26/27 min/max/mid all ACCEPT with exact ds; k28 low0..4 accept
up to d2147483645/dsMAX (max legal); low5+ rejects (ds>MAX
unrepresentable). sb≥29 wraps u32: (8<<sb) mod 2^32 = 0,
d′=(low+8·suf−7) mod 2^32; ACCEPT iff 1≤d′≤bytes (L29max d′7 ACCEPT,
L31mid d′1 ACCEPT); d′==0 rejects (C13). Field sb 0..31 all legal
values; k29+ always-reject FALSIFIED. Forged-ds K28f shape rejects.
Evidence: CR-1131, CR-1132, CR-1134. Holds: H1. OPEN: sb28-max
low7/sufmax arithmetic-always-reject unprobed (CR-1131).

### D-S6.6 Relative-only, no absolute decoder cap
Acceptance is relative (C13 d≤written) with no absolute distance cap
in the decoder; max demonstrated accepted d = MAX−5. k field 0..31
parses; k≥29 values wrap per D-S6.5. Evidence: CR-1132, CR-1038
(OF-05 decoder CLOSED by CR-108), CR-1035 (CR-109-U3). Holds: H1.
OPEN: k29+ arithmetic NOTE only (CR-1039 unobservable discipline).

### D-S6.7 Suffix-bit cost in lazy
Lazy uses bitlen(dist) costs with sb steps at 2^k−7 (not 2^k):
A08/A09/A24/B12 edges 8185/1048569/1048575/76/2097145 kill bitlen
alternatives. Evidence: CR-1080, CR-790. Holds: H1. OPEN: none
(constants per D-S4.15 OPEN).

### D-S6.8 Window + encoder cutoff
16M window OK (WINDOW_OK 16777216) + CROSS_BLOCK 3/3. Encoder: no
cutoff below 40M observed; L9 plateau/decay/floor per D-S4.16; 4M-L5
max taken dist ~3M (R6C8). Evidence: CR-416(ii-CHAIN), CR-1084,
CR-488(i-CHNEDGB), CR-1048, CR-1187, CR-1148, CR-1038. Holds: H1.
OPEN: sb24+ emergence + cutoff
shape L9 64M–2G (CR-1148 R3 → GAP-09 V2).

## S7 — reserved bits

### D-S7.1 Flags hi + res census
Flags[15:12] are 0 in all Apple output (res=0 all-102 census) and are
ignored on decode (0xF-hi accepts, 10000B match). Evidence: CR-333,
CR-1162. Holds: H1. OPEN: none (record-only, no counterexample).

### D-S7.2 Modes 3–7
Only modes {0,1,2} emitted; modes 3–7 reject 180/180 forged (incl
mode3/mode7-dist/text-mode3). See D-S3.2. Evidence: CR-050, CR-333.
Holds: H1. OPEN: none.

### D-S7.3 bit31
COMP bit31 rejects; MAX discriminator; entry gate (src_len|dst_cap)>>31
→ 0 (see D-S1.4). Raw bit31 mechanism open. Evidence: CR-051, CR-1188.
Holds: H1. OPEN: raw bit31 mechanism (CR-051 U1).

### D-S7.4 OF-02 MAX (closed)
MAX_SIZE = 0x7FFFFFFF exact both directions; per-block C3; no total
cap. See D-S1.4. Evidence: CR-1188, CR-1189, CR-1036 (OF-02
CR-635..642 record). Holds: H1. OPEN: none.

### D-S7.5 OF-04 ib bounds (closable)
ib23 ACCEPT / ib24 REJECT behavioral pair (V1-05/V1-06); S3.3.a
wording CONFIRMED (ib0 reject, ib1..23 accept, ib24+ reject).
Evidence: CR-1186, CR-1189, CR-1190. Holds: H1. OPEN: OF-04
encoder-side ib23 reachability + ib14/15+ (CR-1036, CR-1038 V1 —
behavioral pair delivered by CR-1186; coordinator to close).

### D-S7.6 OF-05 window/cutoff
Decoder side CLOSED: relative-only, no absolute cap. Encoder cutoff
below 40M unobserved; L9 horizon plateau ≤48M / decay 52–64M / floor
≥96M; E01≥24M > E05<16M inverted; E09 bound SKIP-raw d4095/d4096 all
builds. Evidence: CR-1038 (GAP-09: decoder CLOSED by CR-108; encoder
cutoff open), CR-1187, CR-915. Holds: H1 (H3 for E09-SKIP bound,
CR-916). OPEN: V2 64M–2G sweep (CR-1148 R3); V3 MAX-mechanics lldb
delivered (CR-1188; coordinator to close).

### D-S7.7 OF-08 hash_bits
No behavioral effect found on E05 (nil); L9 steps observed
(32766→32767 block1 differs; 16382/3 confounded); hb consts verified
(C1/C2/C3+hb, 3044/3044 lldb; hb=min(cap,floor(log2(N+1))+5));
L5 block1 identical 32766/7 + 65534/5 (no-dependence); clamp-21 flat
2M→4M. Formula-wrong OR effect-nil indistinguishable. Evidence:
CR-323, CR-942, CR-1084, CR-1087. Holds: H3 for nil/steps
observations (CR-1084). OPEN: wrong-vs-nil (CR-323 U5); +16384 cause
(CR-322); W1 sub-16K steps; W2 clamp-21 (CR-1038 GAP-10);
U-X3-sub16K (CR-1088).

## §X Unresolved index (S-clauses with insufficient evidence)

Clauses fully blocked (no verdict chain — NOTE, never invented
behavior, per CR-1039): none; every clause above carries ≥1 MEASURED
chain. Thinnest chains (single-build, single-lane, or mechanism-open):
D-S1.7 (OF-04 encoder-ib23 unreachable — negative); D-S3.5 (>10-reject
presence — unobservable by construction); D-S4.4 (multi-token C13
ordering); D-S4.15 (L9-short split; P-upper); D-S5.8 (lattice origin);
D-S6.6 (k29+ NOTE). P0 carries: GAP-01 renumber (citation integrity);
GAP-13-F4 U6-short (CLOSED L5 by CR-1082; L9 split open). P1 carries:
GAP-03 breadth (~60 single-build residuals; rows 1–8 closed H3 by
CR-1084/CR-1143); GAP-04 HUFFMAN edges (H1/H2 delivered CR-1090…,
H3/H4 partial CR-1151/1152). Full OPEN rollup per clause above;
GAP table: CR-1038.

Total: S1 8, S2 10, S3 14, S4 16, S5 14, S6 8, S7 7 = 77 clauses.

