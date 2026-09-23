# AM3CONTESTED — ambiguous-match arbitration probe

Scope: black-box Apple codec only (`compression_encode_buffer` /
`compression_decode_buffer` via dlopen `/usr/lib/libcompression.dylib`).
No LZMESH-impl reads. All artifacts local `tmp/am3contested/`.

## Provenance

- Harness: `am3_harness.c` (dlopen CLI, built `-lcompression`). `loaded_via=/usr/lib/libcompression.dylib`.
- Host: macOS 27.0 26A428 arm64. `dec_scratch(E05)=65536`, `enc_scratch(E05)=1388428`.
- Selectors accepted: `0xE00 E01 E05 E09` only; all decode under `E05`. (Matches KICKOFF.)
- Positive controls byte-exact: empty->`ff`; `A`->`00 01 00 00 00 41 ff`;
  `A`*16M -> 27B `01 00 00 00 01 ... 09 00 01 00 05 00 01 00 00 00 ff` (S3.13).
- Parser `lzmesh_parse.py` + solver `reconstruct.py`: container/footer/grammar from
  allowed Part A only, VERIFIED by exact byte reconstruction of every solved cell
  (331/331 solved; mismatches would fail loudly, none did).
- Grammar pins (MEASURED here): match_bias=2, escape additive, first-byte on,
  match copy clamped to block end (terminator `mlen=2` at `out==ds` writes 0 bytes;
  without clamp pilot replay gave 302 vs 300). Lane model confirmed by patch:
  distance-i suffix -> lane `i mod 8`, LSB-first.
- Cells: 341. ACCEPT 341/341. Roundtrip 341/341. Solved 331. RAW-fallback 10
  (COMP uneconomical, still ACCEPT+RT). REJECT 0. Unsolved 0.

## Headline verdicts

- (a) Mandated pairs `(1,9),(2,10),(4,20),(8,40)` L3..32: NO fresh L>=9 contest
  exists. Small-d overlap forces periodic spans; P covered by earlier span matches
  (or run-single). Fresh cells only at L<=d1 (all <9): short matches emitted,
  near wins. Structural proof: clean window needs L<=d1 (disjoint copies);
  d1<=8 <9 kills it. Full 120-cell matrix below.
- (a-clean, aux): 29 fresh equal-length cells (d1 9..20, L 9..d1): NEAR wins 29/29,
  all via `new`. Q-chain contests also near (d2-d1 beats d2).
- (b) Tradeoff: near wins even -23 shorter (n16x9 vs f48x32 -> d16/9).
  No crossover to Lf=32. 23/23 near (all fresh). Length does not beat distance.
- (c) Triple clean (12,40,64)x2 + (16,48,80): MIN wins 3/3 (d12,d12,d16), via new.
  Periodic triples (c-phase): covered, min-distance coverer.
- (d) Start vs mid: SAME rule. Start-clean cells byte-identical token shapes to mid
  (`0xea` lit4, `0x2a` lit0). Midbig-first regime differs (discovery, not arbitration).
- (e) Roundtrip: 341/341 ACCEPT+exact. Neutrality patches: far-encoding of near-win
  input ACCEPT+exact; near-encoding of far-win input ACCEPT+exact; wrong-distance
  controls ACCEPT+mismatch (no integrity check). Decoder accepts all valid-grammar
  alternatives. Arbitration = encoder-side (finder/discovery), decoder neutral.
- Discovery (not arbitration) controls far-wins: far wins ONLY when near plausibly
  UNFOUND (first-match regime, Q1 skipped). Q1 take/skip is filler-seed-sensitive
  (P1200: 6 skip/8; P200: 0/8). Near wins whenever Q1 inserted (~50 cells, 100%).
  Single-slot-most-recent DEAD (predicts inverse of pos-sweep). Fixed-ordinal DEAD.
  Total-size effect DEAD (same prefix N300/N8000 identical).
- Fresh-emission thresholds (single-match): new-min L3 (d 2..64; d>=256 L3
  inconclusive-RAW; d1024 L9 found); rep-min L2 (d1==recent only tested);
  L2-new never (8/8 LIT). Allowed-spec "never fresh <9" REFUTED as emission rule
  (it holds as GAIN rule only): fresh new L3-8 emitted routinely (token bytes
  `0xe1`..`0xe6`, full lengths, exact roundtrips).
- COMP-vs-RAW marginalia: same 300B island COMP at pos0/1000, RAW at pos2000/4000
  (N=8000); L9-first@5000 RAW vs L12 COMP; (16,48)@5000 RAW vs (12,40)@5000 COMP.
  Position/seed-sensitive block economics; mechanism open (short-match noise +
  budget splits suspected).

## Token-byte catalog (winners)

- Fresh new, lit0: `0x28`(m10) `0x2a`(m12) `0x2c`(m14) `0x2e`(m16) `0x32`(m20)
  `0x67/0x6b/0x71`(lit1) `0xe7`(m9,lit>0,escape) `0xea`(m12) `0xee`(m16) `0xf2`(m20).
- Fresh new short: `0xe1`(m3) `0xe2`(m4) `0xe3`(m5) `0xe4`(m6) `0xe5`(m7) `0xe6`(m8).
- Fresh rep (d==recent): `0xc0`(m2) `0xc1`(m3) `0x0f`(rep1,escape) `0x47/0x87`(rep0,escape).
- Dist syms observed: `0x01`(d2) `0x03`(d4) `0x07`(d8) `0x08`(d9s0) `0x09`(d10)
  `0x0b`(d12s0/d20s1) `0x0d`(d14) `0x0f`(d16s0/d24s1) `0x13`(d28) `0x17`(d32s0/d40s1)
  `0x1f`(d64) `0x3f`(d1024). Suffix values solved per cell (exact-reconstruction).
- Lane pads NOT always zero: `0x02`,`0x03` single-bit lanes with bit1 set
  (2 instances; allowed S5.6.b says zero).

## Method notes (reproduce)

- `cell_builder.py`: union-find equality planting, span-disjoint helpers-after-P
  (2x d8L16) force COMP, guards outside spans only.
- Freshness rule: P fresh iff no 9+ match in [P-80,P) covers P; clean window L<=d1.
- Winner ID: solver brute-forces suffix combos (cap 2^12), exact bytes vs input.
- `build_patch.py`: neutrality patches (sym + lane bit), harness decode check.
- Logs: `rawlog.txt rawlog2.txt`, `results2_*.json` (19 files), neutrality bins.

## Unresolved list

1. Finder mechanism: which candidates found (hash fns? slots? chain? probes?) —
   near-always-when-found vs far-when-unfound is behavioral; internals unobservable
   (Apple hash fn unknown, buckets unmeasurable black-box). Killed: single-slot-MRU,
   fixed ordinal, size effect. Open: exact discovery rule for Q1 skip (seed-sensitive).
2. First-match periodic picks (d12 of {4..20}, d40 of {8,32,40}, d32 of 5-way):
   described, not derived. Same finder opacity as (1).
3. Lazy take-vs-skip at identical relative bytes (Q1 188-take vs 1188-skip):
   same candidate/cost/context, different verdict; absolute-state input unknown.
4. Short-path max range: L3 found at d<=64; d=256/1024 L3 inconclusive (RAW-FB).
   Needs stronger-helper retest.
5. Rep slots 1-3 with L2: only rep0(d1) L2 tested (emitted). Others open.
6. Lane pad bit1=1 (2x): stale vs writer quirk; byte-identity hazard only.
7. Both-escape token field order (lit+match escape same token): no cell had one;
   order unpinned (single-escape cells insensitive).
8. COMP/RAW positional marginality (pos2000/4000 RAW): suspected short-noise +
   budget; not chased (outside AM3 scope).
9. Sibling CONSISTENCY heads: not read (no paths given; no search allowed).
   Zero sibling contact this probe.

## Verdict matrices (every cell)

Legend: `A`=ACCEPT(all)+RT-exact(all). `S`=START(d,via,token,len) fresh at P.
`C`=covered@Q(len,d,via). `L`=inside-literals. `R`=RAW-fallback block.
`FAIL`=no-such (none). ties9 in [brackets].

### (a) mandated sweep N=300 P=200

| cell | A/R | enc | ties9 | ninc | winner |
|---|---|---|---|---|---|
| a-d1-9-L03 | A | 295 | [] | 0 | S(d1,rep0,0xc1,L3,t1) |
| a-d1-9-L04 | A | 293 | [] | 0 | S(d1,rep0,0xc2,L4,t1) |
| a-d1-9-L05 | A | 291 | [] | 0 | S(d1,rep0,0xc3,L5,t1) |
| a-d1-9-L06 | A | 289 | [] | 0 | S(d1,rep0,0xc4,L6,t1) |
| a-d1-9-L07 | A | 286 | [] | 0 | S(d1,rep0,0x85,L7,t1) |
| a-d1-9-L08 | A | 283 | [] | 8 | C@192(L16,d1,rep0,0xc7) |
| a-d1-9-L09 | A | 282 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L17,d1,rep0,0xc7) |
| a-d1-9-L10 | A | 281 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L18,d1,rep0,0xc7) |
| a-d1-9-L11 | A | 280 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L19,d1,rep0,0xc7) |
| a-d1-9-L12 | A | 279 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L20,d1,rep0,0xc7) |
| a-d1-9-L13 | A | 278 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L21,d1,rep0,0xc7) |
| a-d1-9-L14 | A | 277 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L22,d1,rep0,0xc7) |
| a-d1-9-L15 | A | 276 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L23,d1,rep0,0xc7) |
| a-d1-9-L16 | A | 275 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L24,d1,rep0,0xc7) |
| a-d1-9-L17 | A | 274 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L25,d1,rep0,0xc7) |
| a-d1-9-L18 | A | 273 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L26,d1,rep0,0xc7) |
| a-d1-9-L19 | A | 272 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L27,d1,rep0,0xc7) |
| a-d1-9-L20 | A | 271 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L28,d1,rep0,0xc7) |
| a-d1-9-L21 | A | 270 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L29,d1,rep0,0xc7) |
| a-d1-9-L22 | A | 269 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L30,d1,rep0,0xc7) |
| a-d1-9-L23 | A | 268 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L31,d1,rep0,0xc7) |
| a-d1-9-L24 | A | 267 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L32,d1,rep0,0xc7) |
| a-d1-9-L25 | A | 266 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L33,d1,rep0,0xc7) |
| a-d1-9-L26 | A | 265 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L34,d1,rep0,0xc7) |
| a-d1-9-L27 | A | 264 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L35,d1,rep0,0xc7) |
| a-d1-9-L28 | A | 263 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L36,d1,rep0,0xc7) |
| a-d1-9-L29 | A | 262 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L37,d1,rep0,0xc7) |
| a-d1-9-L30 | A | 261 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L38,d1,rep0,0xc7) |
| a-d1-9-L31 | A | 260 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L39,d1,rep0,0xc7) |
| a-d1-9-L32 | A | 259 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | 8 | C@192(L40,d1,rep0,0xc7) |
| a-d2-10-L03 | A | 296 | [] | 0 | C@198(L3,d8,new,0xe1) |
| a-d2-10-L04 | A | 295 | [] | 0 | C@198(L4,d8,new,0xe2) |
| a-d2-10-L05 | A | 294 | [] | 0 | C@198(L5,d8,new,0xe3) |
| a-d2-10-L06 | A | 291 | [] | 0 | C@198(L6,d8,new,0xa4) |
| a-d2-10-L07 | A | 289 | [] | 0 | C@198(L7,d8,new,0x65) |
| a-d2-10-L08 | A | 283 | [] | 8 | C@192(L16,d2,new,0xee) |
| a-d2-10-L09 | A | 282 | [2, 4, 6, 8, 10] | 8 | C@192(L17,d2,new,0xef) |
| a-d2-10-L10 | A | 281 | [2, 4, 6, 8, 10] | 8 | C@192(L18,d2,new,0xf0) |
| a-d2-10-L11 | A | 280 | [2, 4, 6, 8, 10] | 8 | C@192(L19,d2,new,0xf1) |
| a-d2-10-L12 | A | 279 | [2, 4, 6, 8, 10] | 8 | C@192(L20,d2,new,0xf2) |
| a-d2-10-L13 | A | 278 | [2, 4, 6, 8, 10] | 8 | C@192(L21,d2,new,0xf3) |
| a-d2-10-L14 | A | 277 | [2, 4, 6, 8, 10] | 8 | C@192(L22,d2,new,0xf4) |
| a-d2-10-L15 | A | 276 | [2, 4, 6, 8, 10] | 8 | C@192(L23,d2,new,0xf5) |
| a-d2-10-L16 | A | 275 | [2, 4, 6, 8, 10] | 8 | C@192(L24,d2,new,0xf6) |
| a-d2-10-L17 | A | 274 | [2, 4, 6, 8, 10] | 8 | C@192(L25,d2,new,0xf7) |
| a-d2-10-L18 | A | 273 | [2, 4, 6, 8, 10] | 8 | C@192(L26,d2,new,0xf8) |
| a-d2-10-L19 | A | 272 | [2, 4, 6, 8, 10] | 8 | C@192(L27,d2,new,0xf9) |
| a-d2-10-L20 | A | 271 | [2, 4, 6, 8, 10] | 8 | C@192(L28,d2,new,0xfa) |
| a-d2-10-L21 | A | 270 | [2, 4, 6, 8, 10] | 8 | C@192(L29,d2,new,0xfb) |
| a-d2-10-L22 | A | 269 | [2, 4, 6, 8, 10] | 8 | C@192(L30,d2,new,0xfc) |
| a-d2-10-L23 | A | 268 | [2, 4, 6, 8, 10] | 8 | C@192(L31,d2,new,0xfd) |
| a-d2-10-L24 | A | 267 | [2, 4, 6, 8, 10] | 8 | C@192(L32,d2,new,0xfe) |
| a-d2-10-L25 | A | 267 | [2, 4, 6, 8, 10] | 8 | C@192(L33,d2,new,0xff) |
| a-d2-10-L26 | A | 266 | [2, 4, 6, 8, 10] | 8 | C@192(L34,d2,new,0xff) |
| a-d2-10-L27 | A | 265 | [2, 4, 6, 8, 10] | 8 | C@192(L35,d2,new,0xff) |
| a-d2-10-L28 | A | 264 | [2, 4, 6, 8, 10] | 8 | C@192(L36,d2,new,0xff) |
| a-d2-10-L29 | A | 263 | [2, 4, 6, 8, 10] | 8 | C@192(L37,d2,new,0xff) |
| a-d2-10-L30 | A | 262 | [2, 4, 6, 8, 10] | 8 | C@192(L38,d2,new,0xff) |
| a-d2-10-L31 | A | 261 | [2, 4, 6, 8, 10] | 8 | C@192(L39,d2,new,0xff) |
| a-d2-10-L32 | A | 260 | [2, 4, 6, 8, 10] | 8 | C@192(L40,d2,new,0xff) |
| a-d4-20-L03 | A | 300 | [] | 0 | S(d4,new,0x61,L3,t1) |
| a-d4-20-L04 | A | 298 | [] | 0 | S(d4,new,0x22,L4,t1) |
| a-d4-20-L05 | A | 298 | [] | 0 | C@196(L5,d16,new,0xe3) |
| a-d4-20-L06 | A | 297 | [] | 0 | C@196(L6,d16,new,0xe4) |
| a-d4-20-L07 | A | 294 | [] | 0 | C@196(L7,d16,new,0xe5) |
| a-d4-20-L08 | A | 292 | [] | 0 | C@196(L8,d16,new,0xe6) |
| a-d4-20-L09 | A | 290 | [4, 20] | 1 | C@196(L9,d16,new,0xe7) |
| a-d4-20-L10 | A | 288 | [4, 20] | 2 | C@196(L10,d16,new,0xe8) |
| a-d4-20-L11 | A | 287 | [4, 20] | 3 | C@197(L10,d16,new,0xe8) |
| a-d4-20-L12 | A | 284 | [4, 20] | 4 | C@196(L8,d12,new,0xe6) |
| a-d4-20-L13 | A | 282 | [4, 16, 20] | 4 | C@196(L9,d12,new,0xe7) |
| a-d4-20-L14 | A | 276 | [4, 16, 20] | 4 | S(d4,rep0,0x87,L14,t2) |
| a-d4-20-L15 | A | 273 | [4, 16, 20] | 4 | S(d4,rep0,0x47,L15,t2) |
| a-d4-20-L16 | A | 267 | [4, 8, 12, 16, 20] | 16 | C@184(L32,d4,new,0xfe) |
| a-d4-20-L17 | A | 267 | [4, 8, 12, 16, 20] | 16 | C@184(L33,d4,new,0xff) |
| a-d4-20-L18 | A | 266 | [4, 8, 12, 16, 20] | 16 | C@184(L34,d4,new,0xff) |
| a-d4-20-L19 | A | 265 | [4, 8, 12, 16, 20] | 16 | C@184(L35,d4,new,0xff) |
| a-d4-20-L20 | A | 264 | [4, 8, 12, 16, 20] | 16 | C@184(L36,d4,new,0xff) |
| a-d4-20-L21 | A | 263 | [4, 8, 12, 16, 20] | 16 | C@184(L37,d4,new,0xff) |
| a-d4-20-L22 | A | 262 | [4, 8, 12, 16, 20] | 16 | C@184(L38,d4,new,0xff) |
| a-d4-20-L23 | A | 261 | [4, 8, 12, 16, 20] | 16 | C@184(L39,d4,new,0xff) |
| a-d4-20-L24 | A | 260 | [4, 8, 12, 16, 20] | 16 | C@184(L40,d4,new,0xff) |
| a-d4-20-L25 | A | 259 | [4, 8, 12, 16, 20] | 16 | C@184(L41,d4,new,0xff) |
| a-d4-20-L26 | A | 258 | [4, 8, 12, 16, 20] | 16 | C@184(L42,d4,new,0xff) |
| a-d4-20-L27 | A | 257 | [4, 8, 12, 16, 20] | 16 | C@184(L43,d4,new,0xff) |
| a-d4-20-L28 | A | 256 | [4, 8, 12, 16, 20] | 16 | C@184(L44,d4,new,0xff) |
| a-d4-20-L29 | A | 255 | [4, 8, 12, 16, 20] | 16 | C@184(L45,d4,new,0xff) |
| a-d4-20-L30 | A | 254 | [4, 8, 12, 16, 20] | 16 | C@184(L46,d4,new,0xff) |
| a-d4-20-L31 | A | 253 | [4, 8, 12, 16, 20] | 16 | C@184(L47,d4,new,0xff) |
| a-d4-20-L32 | A | 252 | [4, 8, 12, 16, 20] | 16 | C@184(L48,d4,new,0xff) |
| a-d8-40-L03 | A | 301 | [] | 0 | S(d8,new,0xe1,L3,t1) |
| a-d8-40-L04 | A | 299 | [] | 0 | S(d8,new,0xe2,L4,t1) |
| a-d8-40-L05 | A | 297 | [] | 0 | S(d8,new,0xe3,L5,t1) |
| a-d8-40-L06 | A | 294 | [] | 0 | S(d8,new,0xa4,L6,t1) |
| a-d8-40-L07 | A | 292 | [] | 0 | S(d8,new,0x65,L7,t1) |
| a-d8-40-L08 | A | 290 | [] | 0 | S(d8,new,0x26,L8,t1) |
| a-d8-40-L09 | A | 290 | [8, 40] | 1 | C@192(L9,d32,new,0xe7) |
| a-d8-40-L10 | A | 289 | [8, 40] | 2 | C@192(L10,d32,new,0xe8) |
| a-d8-40-L11 | A | 286 | [8, 40] | 3 | C@192(L11,d32,new,0xe9) |
| a-d8-40-L12 | A | 284 | [8, 40] | 4 | C@192(L12,d32,new,0xea) |
| a-d8-40-L13 | A | 282 | [8, 40] | 5 | C@192(L13,d32,new,0xeb) |
| a-d8-40-L14 | A | 280 | [8, 40] | 6 | C@192(L14,d32,new,0xec) |
| a-d8-40-L15 | A | 279 | [8, 40] | 7 | C@193(L14,d32,new,0xec) |
| a-d8-40-L16 | A | 277 | [8, 40] | 8 | S(d8,rep1,0x0f,L16,t2) |
| a-d8-40-L17 | A | 275 | [8, 32, 40] | 8 | C@192(L9,d24,new,0xe7) |
| a-d8-40-L18 | A | 273 | [8, 32, 40] | 8 | C@192(L10,d24,new,0xe8) |
| a-d8-40-L19 | A | 271 | [8, 32, 40] | 8 | C@192(L11,d24,new,0xe9) |
| a-d8-40-L20 | A | 269 | [8, 32, 40] | 8 | C@192(L12,d24,new,0xea) |
| a-d8-40-L21 | A | 267 | [8, 32, 40] | 8 | C@192(L13,d24,new,0xeb) |
| a-d8-40-L22 | A | 265 | [8, 32, 40] | 8 | C@192(L14,d24,new,0xec) |
| a-d8-40-L23 | A | 264 | [8, 32, 40] | 8 | C@193(L14,d24,new,0xec) |
| a-d8-40-L24 | A | 261 | [8, 32, 40] | 8 | S(d8,rep1,0x0f,L24,t2) |
| a-d8-40-L25 | A | 259 | [8, 24, 32, 40] | 8 | C@192(L9,d16,new,0xe7) |
| a-d8-40-L26 | A | 258 | [8, 24, 32, 40] | 8 | C@194(L8,d16,new,0x26) |
| a-d8-40-L27 | A | 256 | [8, 24, 32, 40] | 8 | C@195(L8,d16,new,0x26) |
| a-d8-40-L28 | A | 254 | [8, 24, 32, 40] | 8 | C@196(L8,d16,new,0x26) |
| a-d8-40-L29 | A | 252 | [8, 24, 32, 40] | 8 | C@197(L8,d16,new,0x26) |
| a-d8-40-L30 | A | 244 | [8, 24, 32, 40] | 8 | S(d8,rep0,0x87,L30,t2) |
| a-d8-40-L31 | A | 241 | [8, 24, 32, 40] | 8 | S(d8,rep0,0x47,L31,t2) |
| a-d8-40-L32 | A | 236 | [8, 16, 24, 32, 40] | 32 | C@168(L64,d8,new,0xff) |

n=120.

### (b) tradeoff (periodic near) + clean tradeoffs + crossovers

| cell | A/R | enc | ties9 | ninc | winner |
|---|---|---|---|---|---|
| b-n4x20-f40x12 | A | 277 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n4x12-f40x20 | A | 279 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n4x16-f40x12 | A | 281 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n4x12-f40x16 | A | 283 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n4x20-f40x16 | A | 273 | [4, 36, 40] | 4 | C@196(L8,d28,new,0xe6) |
| b-n4x16-f40x20 | A | 276 | [4, 36, 40] | 4 | C@196(L8,d28,new,0xe6) |
| b-n4x24-f40x12 | A | 273 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n4x12-f40x24 | A | 275 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n4x24-f40x20 | A | 265 | [4, 32, 36, 40] | 4 | C@196(L8,d24,new,0xe6) |
| b-n4x20-f40x24 | A | 268 | [4, 32, 36, 40] | 4 | C@196(L8,d24,new,0xe6) |
| b-n4x10-f40x16 | A | 285 | [4, 40] | 2 | C@196(L10,d36,new,0xe8) |
| b-n4x16-f40x10 | A | 283 | [4, 40] | 2 | C@196(L10,d36,new,0xe8) |
| b-n4x9-f40x16 | A | 286 | [4, 40] | 1 | C@196(L9,d36,new,0xe7) |
| b-n4x16-f40x9 | A | 284 | [4, 40] | 1 | C@196(L9,d36,new,0xe7) |
| b-n4x9-f40x12 | A | 290 | [4, 40] | 1 | C@196(L9,d36,new,0xe7) |
| b-n4x12-f40x9 | A | 287 | [4, 40] | 1 | C@196(L9,d36,new,0xe7) |
| b-n4x28-f40x12 | A | 269 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n4x12-f40x28 | A | 271 | [4, 40] | 4 | C@196(L8,d32,new,0xe6) |
| b-n8x20-f40x12 | A | 277 | [8, 40] | 4 | C@192(L12,d32,new,0xea) |
| b-n8x12-f40x20 | A | 279 | [8, 40] | 4 | C@192(L12,d32,new,0xea) |
| b-n8x16-f40x16 | A | 277 | [8, 40] | 8 | S(d8,rep1,0x0f,L16,t2) |
| s2-trade-n16x16-f48x9 | A | 283 | [16, 48] | 0 | S(d16,new,0xee,L16,t1) |
| s2-trade-n16x9-f48x16 | A | 286 | [16, 48] | 0 | S(d16,new,0xe7,L9,t1) |
| s2-trade-n16x16-f48x12 | A | 280 | [16, 48] | 0 | S(d16,new,0xee,L16,t1) |
| s2-trade-n16x12-f48x16 | A | 283 | [16, 48] | 0 | S(d16,new,0xea,L12,t1) |
| s2-trade-n16x14-f48x10 | A | 284 | [16, 48] | 0 | S(d16,new,0xec,L14,t1) |
| s2-trade-n16x10-f48x14 | A | 287 | [16, 48] | 0 | S(d16,new,0xe8,L10,t1) |
| s2-trade-n16x16-f48x16 | A | 275 | [16, 48] | 0 | S(d16,new,0x2e,L16,t1) |
| s2-trade-n16x13-f48x11 | A | 284 | [16, 48] | 0 | S(d16,new,0xeb,L13,t1) |
| s2-trade-n20x20-f60x12 | A | 276 | [20, 60] | 0 | S(d20,new,0xf2,L20,t1) |
| s2-trade-n20x12-f60x20 | A | 279 | [20, 60] | 0 | S(d20,new,0xea,L12,t1) |
| s2-trade-n20x20-f60x16 | A | 272 | [20, 60] | 0 | S(d20,new,0xf2,L20,t1) |
| s2-trade-n20x16-f60x20 | A | 275 | [20, 60] | 0 | S(d20,new,0xee,L16,t1) |
| s3-cross-n16x9-f48x20 | A | 282 | [16, 48] | 0 | S(d16,new,0xe7,L9,t1) |
| s3-cross-n16x9-f48x24 | A | 278 | [16, 48] | 0 | S(d16,new,0xe7,L9,t1) |
| s3-cross-n16x9-f48x28 | A | 274 | [16, 48] | 0 | S(d16,new,0xe7,L9,t1) |
| s3-cross-n16x9-f48x32 | A | 270 | [16, 48] | 0 | S(d16,new,0xe7,L9,t1) |
| s3-cross-n16x12-f48x20 | A | 279 | [16, 48] | 0 | S(d16,new,0xea,L12,t1) |
| s3-cross-n16x12-f48x24 | A | 275 | [16, 48] | 0 | S(d16,new,0xea,L12,t1) |
| s3-cross-n16x12-f48x28 | A | 271 | [16, 48] | 0 | S(d16,new,0xea,L12,t1) |
| s3-cross-n16x12-f48x32 | A | 267 | [16, 48] | 0 | S(d16,new,0xea,L12,t1) |
| s3-cross-n20x12-f60x24 | A | 275 | [20, 60] | 0 | S(d20,new,0xea,L12,t1) |
| s3-cross-n20x12-f60x28 | A | 271 | [20, 60] | 0 | S(d20,new,0xea,L12,t1) |
| s3-cross-n20x12-f60x32 | A | 267 | [20, 60] | 0 | S(d20,new,0xea,L12,t1) |

n=21+12+11=44.

### (c) triple + (d) start/mid + aux clean + size/pos/seed/far/short/tri-clean

| cell | A/R | enc | ties9 | ninc | winner |
|---|---|---|---|---|---|
| c-4-20-40-L09 | A | 305 | [4, 20, 40] | 1 | C@216(L9,d16,new,0xe7) |
| c-4-20-40-L12 | A | 296 | [4, 20, 40] | 4 | C@216(L12,d16,rep1,0xcf) |
| c-4-20-40-L16 | A | 281 | [4, 8, 12, 16, 20, 36, 40] | 16 | C@208(L28,d4,rep1,0x0f) |
| c-4-20-40-L24 | A | 260 | [4, 8, 12, 16, 20, 24, 28, 32, 36, 40] | 36 | C@184(L60,d4,new,0xff) |
| c-4-20-40-L32 | A | 252 | [4, 8, 12, 16, 20, 24, 28, 32, 36, 40] | 36 | C@184(L68,d4,new,0xff) |
| c-2-10-30-L10 | A | 296 | [2, 4, 6, 8, 10, 30] | 8 | C@212(L18,d2,rep0,0xc7) |
| c-2-10-30-L20 | A | 272 | [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30] | 28 | C@192(L48,d2,new,0xff) |
| d-start-d4-20-L12-P21 | A | 284 | [4, 20] | 4 | C@17(L8,d12,new,0xe6) |
| d-midbig-d4-20-L12-P5000 | A | 8000 | [4, 20] | 4 | S(d20,new,0xea,L12,t0) |
| d-start-d4-20-L20-P21 | A | 264 | [4, 8, 12, 16, 20] | 16 | C@5(L36,d4,new,0xff) |
| d-midbig-d4-20-L20-P5000 | A | 7992 | [4, 8, 12, 16, 20] | 16 | S(d12,new,0xf2,L20,t0) |
| d-start-d8-40-L12-P41 | A | 284 | [8, 40] | 4 | C@33(L12,d32,new,0xea) |
| d-midbig-d8-40-L12-P5000 | A | 8000 | [8, 40] | 4 | S(d40,new,0xea,L12,t0) |
| d-start-d8-40-L20-P41 | A | 269 | [8, 32, 40] | 8 | C@33(L12,d24,new,0xea) |
| d-midbig-d8-40-L20-P5000 | A | 7992 | [8, 32, 40] | 8 | S(d40,new,0xf2,L20,t0) |
| x-clean-d9-40-L09 | A | 289 | [9, 40] | 0 | S(d9,new,0x27,L9,t1) |
| x-clean-d9-40-L12 | A | 286 | [9, 40] | 4 | C@191(L12,d31,new,0xea) |
| x-clean-d9-40-L16 | A | 279 | [9, 40] | 8 | C@192(L15,d31,new,0xed) |
| x-clean-d9-40-L20 | A | 270 | [9, 31, 40] | 9 | C@191(L11,d22,new,0xe9) |
| x-clean-d12-40-L09 | A | 290 | [12, 40] | 0 | S(d12,new,0xe7,L9,t1) |
| x-clean-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| x-clean-d12-40-L16 | A | 278 | [12, 40] | 8 | C@188(L16,d28,new,0xee) |
| x-clean-d12-40-L20 | A | 273 | [12, 40] | 12 | C@196(L12,d28,new,0x2a) |
| x-clean-d16-48-L09 | A | 290 | [16, 48] | 0 | S(d16,new,0xe7,L9,t1) |
| x-clean-d16-48-L12 | A | 284 | [16, 48] | 0 | S(d16,new,0xea,L12,t1) |
| x-clean-d16-48-L16 | A | 275 | [16, 48] | 0 | S(d16,new,0x2e,L16,t1) |
| x-clean-d16-48-L20 | A | 271 | [16, 48] | 12 | C@188(L16,d32,new,0x2e) |
| s2-clean-d10-40-L09 | A | 289 | [10, 40] | 0 | S(d10,new,0x67,L9,t1) |
| s2-clean-d10-40-L10 | A | 287 | [10, 40] | 0 | S(d10,new,0x28,L10,t1) |
| s2-clean-d10-40-L11 | A | 286 | [10, 40] | 3 | C@190(L11,d30,new,0xe9) |
| s2-clean-d10-40-L14 | A | 282 | [10, 40] | 6 | C@190(L14,d30,new,0xec) |
| s2-clean-d14-44-L09 | A | 290 | [14, 44] | 0 | S(d14,new,0xe7,L9,t1) |
| s2-clean-d14-44-L13 | A | 281 | [14, 44] | 0 | S(d14,new,0x6b,L13,t1) |
| s2-clean-d14-44-L14 | A | 279 | [14, 44] | 0 | S(d14,new,0x2c,L14,t1) |
| s2-clean-d14-44-L15 | A | 278 | [14, 44] | 7 | C@186(L15,d30,new,0xed) |
| s2-clean-d14-44-L18 | A | 274 | [14, 44] | 10 | C@186(L18,d30,new,0xf0) |
| s2-clean-d20-60-L09 | A | 290 | [20, 60] | 0 | S(d20,new,0xe7,L9,t1) |
| s2-clean-d20-60-L19 | A | 269 | [20, 60] | 0 | S(d20,new,0x71,L19,t1) |
| s2-clean-d20-60-L20 | A | 267 | [20, 60] | 0 | S(d20,new,0x32,L20,t1) |
| s2-clean-d20-60-L21 | A | 266 | [20, 60] | 13 | C@180(L21,d40,new,0xf3) |
| s2-startclean-d16-48-L12-P49 | A | 284 | [16, 48] | 0 | S(d16,new,0xea,L12,t1) |
| s2-startclean-d12-40-L12-P41 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s2-size-N8000-P200-d12-40-L12 | A | 7987 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s2-size-N8000-P200-d4-20-L12 | A | 7988 | [4, 20] | 4 | C@196(L8,d12,new,0xe6) |
| s3-fm5000-d4-20-L09 | A | 8006 | [4, 20] | 1 | R |
| s3-fm5000-d4-20-L12 | A | 8000 | [4, 20] | 4 | S(d20,new,0xea,L12,t0) |
| s3-fm5000-d4-20-L16 | A | 7996 | [4, 8, 12, 16, 20] | 16 | S(d12,new,0xee,L16,t0) |
| s3-fm5000-d4-20-L20 | A | 7992 | [4, 8, 12, 16, 20] | 16 | S(d12,new,0xf2,L20,t0) |
| s3-fm5000-d4-20-L24 | A | 7988 | [4, 8, 12, 16, 20] | 16 | S(d12,new,0xf6,L24,t0) |
| s3-fm5000-d4-20-L28 | A | 7984 | [4, 8, 12, 16, 20] | 16 | S(d12,new,0xfa,L28,t0) |
| s3-fm5000-d4-20-L32 | A | 7980 | [4, 8, 12, 16, 20] | 16 | S(d12,new,0xfe,L32,t0) |
| s3-fm5000-d8-40-L09 | A | 8006 | [8, 40] | 1 | R |
| s3-fm5000-d8-40-L12 | A | 8000 | [8, 40] | 4 | S(d40,new,0xea,L12,t0) |
| s3-fm5000-d8-40-L16 | A | 7996 | [8, 40] | 8 | S(d40,new,0xee,L16,t0) |
| s3-fm5000-d8-40-L20 | A | 7992 | [8, 32, 40] | 8 | S(d40,new,0xf2,L20,t0) |
| s3-fm5000-d8-40-L24 | A | 7988 | [8, 32, 40] | 8 | S(d40,new,0xf6,L24,t0) |
| s3-fm5000-d8-40-L28 | A | 7984 | [8, 24, 32, 40] | 8 | S(d40,new,0xfa,L28,t0) |
| s3-fm5000-d8-40-L32 | A | 7980 | [8, 16, 24, 32, 40] | 32 | S(d32,new,0xfe,L32,t0) |
| s3-pos0-d12-40-L12 | A | 7987 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s3-pos1000-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s3-pos2000-d12-40-L12 | A | 8006 | [12, 40] | 0 | R |
| s3-pos4000-d12-40-L12 | A | 8006 | [12, 40] | 0 | R |
| s3-pos0-d4-20-L12 | A | 7988 | [4, 20] | 4 | C@196(L8,d12,new,0xe6) |
| s3-pos1000-d4-20-L12 | A | 8000 | [4, 20] | 4 | S(d20,new,0xea,L12,t0) |
| s3-pos2000-d4-20-L12 | A | 8006 | [4, 20] | 4 | R |
| s3-pos4000-d4-20-L12 | A | 8006 | [4, 20] | 4 | R |
| s3-short-d02-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d03-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d03-L03 | A | 296 | [] | 0 | S(d3,new,0xe1,L3,t0) |
| s3-short-d04-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d04-L03 | A | 296 | [] | 0 | S(d4,new,0xe1,L3,t0) |
| s3-short-d04-L04 | A | 295 | [] | 0 | S(d4,new,0xe2,L4,t0) |
| s3-short-d05-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d05-L03 | A | 296 | [] | 0 | S(d5,new,0xe1,L3,t0) |
| s3-short-d05-L04 | A | 295 | [] | 0 | S(d5,new,0xe2,L4,t0) |
| s3-short-d05-L05 | A | 294 | [] | 0 | S(d5,new,0xe3,L5,t0) |
| s3-short-d06-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d06-L03 | A | 296 | [] | 0 | S(d6,new,0xe1,L3,t0) |
| s3-short-d06-L04 | A | 295 | [] | 0 | S(d6,new,0xe2,L4,t0) |
| s3-short-d06-L05 | A | 294 | [] | 0 | S(d6,new,0xe3,L5,t0) |
| s3-short-d06-L06 | A | 293 | [] | 0 | S(d6,new,0xe4,L6,t0) |
| s3-short-d07-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d07-L03 | A | 296 | [] | 0 | S(d7,new,0xe1,L3,t0) |
| s3-short-d07-L04 | A | 295 | [] | 0 | S(d7,new,0xe2,L4,t0) |
| s3-short-d07-L05 | A | 294 | [] | 0 | S(d7,new,0xe3,L5,t0) |
| s3-short-d07-L06 | A | 293 | [] | 0 | S(d7,new,0xe4,L6,t0) |
| s3-short-d07-L07 | A | 292 | [] | 0 | S(d7,new,0xe5,L7,t0) |
| s3-short-d08-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d08-L03 | A | 296 | [] | 0 | S(d8,new,0xe1,L3,t0) |
| s3-short-d08-L04 | A | 295 | [] | 0 | S(d8,new,0xe2,L4,t0) |
| s3-short-d08-L05 | A | 294 | [] | 0 | S(d8,new,0xe3,L5,t0) |
| s3-short-d08-L06 | A | 293 | [] | 0 | S(d8,new,0xe4,L6,t0) |
| s3-short-d08-L07 | A | 292 | [] | 0 | S(d8,new,0xe5,L7,t0) |
| s3-short-d08-L08 | A | 291 | [] | 0 | S(d8,new,0xe6,L8,t0) |
| s3-short-d12-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d12-L03 | A | 301 | [] | 0 | S(d12,new,0xe1,L3,t0) |
| s3-short-d12-L04 | A | 300 | [] | 0 | S(d12,new,0xe2,L4,t0) |
| s3-short-d12-L05 | A | 299 | [] | 0 | S(d12,new,0xe3,L5,t0) |
| s3-short-d12-L06 | A | 298 | [] | 0 | S(d12,new,0xe4,L6,t0) |
| s3-short-d12-L07 | A | 297 | [] | 0 | S(d12,new,0xe5,L7,t0) |
| s3-short-d12-L08 | A | 296 | [] | 0 | S(d12,new,0xe6,L8,t0) |
| s3-short-d12-L09 | A | 295 | [12] | 0 | S(d12,new,0xe7,L9,t0) |
| s3-short-d12-L10 | A | 294 | [12] | 0 | S(d12,new,0xe8,L10,t0) |
| s3-short-d12-L12 | A | 292 | [12] | 0 | S(d12,new,0xea,L12,t0) |
| s3-short-d12-L16 | A | 288 | [12] | 0 | S(d12,new,0xee,L16,t0) |
| s3-short-d16-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d16-L03 | A | 301 | [] | 0 | S(d16,new,0xe1,L3,t0) |
| s3-short-d16-L04 | A | 300 | [] | 0 | S(d16,new,0xe2,L4,t0) |
| s3-short-d16-L05 | A | 299 | [] | 0 | S(d16,new,0xe3,L5,t0) |
| s3-short-d16-L06 | A | 298 | [] | 0 | S(d16,new,0xe4,L6,t0) |
| s3-short-d16-L07 | A | 297 | [] | 0 | S(d16,new,0xe5,L7,t0) |
| s3-short-d16-L08 | A | 296 | [] | 0 | S(d16,new,0xe6,L8,t0) |
| s3-short-d16-L09 | A | 295 | [16] | 0 | S(d16,new,0xe7,L9,t0) |
| s3-short-d16-L10 | A | 294 | [16] | 0 | S(d16,new,0xe8,L10,t0) |
| s3-short-d16-L12 | A | 292 | [16] | 0 | S(d16,new,0xea,L12,t0) |
| s3-short-d16-L16 | A | 288 | [16] | 0 | S(d16,new,0xee,L16,t0) |
| s3-short-d24-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d24-L03 | A | 301 | [] | 0 | S(d24,new,0xe1,L3,t0) |
| s3-short-d24-L04 | A | 300 | [] | 0 | S(d24,new,0xe2,L4,t0) |
| s3-short-d24-L05 | A | 299 | [] | 0 | S(d24,new,0xe3,L5,t0) |
| s3-short-d24-L06 | A | 298 | [] | 0 | S(d24,new,0xe4,L6,t0) |
| s3-short-d24-L07 | A | 297 | [] | 0 | S(d24,new,0xe5,L7,t0) |
| s3-short-d24-L08 | A | 296 | [] | 0 | S(d24,new,0xe6,L8,t0) |
| s3-short-d24-L09 | A | 295 | [24] | 0 | S(d24,new,0xe7,L9,t0) |
| s3-short-d24-L10 | A | 294 | [24] | 0 | S(d24,new,0xe8,L10,t0) |
| s3-short-d24-L12 | A | 292 | [24] | 0 | S(d24,new,0xea,L12,t0) |
| s3-short-d24-L16 | A | 288 | [24] | 0 | S(d24,new,0xee,L16,t0) |
| s3-short-d32-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s3-short-d32-L03 | A | 301 | [] | 0 | S(d32,new,0xe1,L3,t0) |
| s3-short-d32-L04 | A | 300 | [] | 0 | S(d32,new,0xe2,L4,t0) |
| s3-short-d32-L05 | A | 299 | [] | 0 | S(d32,new,0xe3,L5,t0) |
| s3-short-d32-L06 | A | 298 | [] | 0 | S(d32,new,0xe4,L6,t0) |
| s3-short-d32-L07 | A | 297 | [] | 0 | S(d32,new,0xe5,L7,t0) |
| s3-short-d32-L08 | A | 296 | [] | 0 | S(d32,new,0xe6,L8,t0) |
| s3-short-d32-L09 | A | 295 | [32] | 0 | S(d32,new,0xe7,L9,t0) |
| s3-short-d32-L10 | A | 294 | [32] | 0 | S(d32,new,0xe8,L10,t0) |
| s3-short-d32-L12 | A | 292 | [32] | 0 | S(d32,new,0xea,L12,t0) |
| s3-short-d32-L16 | A | 288 | [32] | 0 | S(d32,new,0xee,L16,t0) |
| s4-seed300-1-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed300-2-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed300-3-d12-40-L12 | A | 278 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed300-4-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed300-5-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed300-6-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed300-7-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed300-8-d12-40-L12 | A | 283 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-seed1k-1-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s4-seed1k-2-d12-40-L12 | A | 7995 | [12, 40] | 0 | S(d12,new,0x2a,L12,t2) |
| s4-seed1k-3-d12-40-L12 | A | 7995 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s4-seed1k-4-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s4-seed1k-5-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s4-seed1k-6-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s4-seed1k-7-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s4-seed1k-8-d12-40-L12 | A | 7996 | [12, 40] | 0 | S(d12,new,0x2a,L12,t2) |
| s4-fpos200-d12-40-L12 | A | 7991 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-fpos400-d12-40-L12 | A | 8001 | [12, 40] | 0 | S(d12,new,0xea,L12,t0) |
| s4-fpos600-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d12,new,0xea,L12,t0) |
| s4-fpos800-d12-40-L12 | A | 7991 | [12, 40] | 0 | S(d12,new,0x2a,L12,t1) |
| s4-far-d64-L03 | A | 301 | [] | 0 | S(d64,new,0xe1,L3,t0) |
| s4-far-d64-L09 | A | 295 | [64] | 0 | S(d64,new,0xe7,L9,t0) |
| s4-far-d256-L03 | A | 1506 | [] | 0 | R |
| s4-far-d256-L09 | A | 1506 | [256] | 0 | R |
| s4-far-d1024-L03 | A | 1506 | [] | 0 | R |
| s4-far-d1024-L09 | A | 1499 | [1024] | 0 | S(d1024,new,0xe7,L9,t0) |
| s4-short-d01-L02 | A | 296 | [] | 0 | S(d1,rep0,0xc0,L2,t0) |
| s4-short-d01-L03 | A | 295 | [] | 0 | S(d1,rep0,0xc1,L3,t0) |
| s4-short-d01-L04 | A | 294 | [] | 0 | S(d1,rep0,0xc2,L4,t0) |
| s4-short-d01-L05 | A | 293 | [] | 0 | S(d1,rep0,0xc3,L5,t0) |
| s4-short-d02-L02 | A | 296 | [] | 0 | INSIDE-LIT |
| s4-short-d02-L03 | A | 296 | [] | 0 | S(d2,new,0xe1,L3,t0) |
| s4-short-d02-L04 | A | 295 | [] | 0 | S(d2,new,0xe2,L4,t0) |
| s4-short-d02-L05 | A | 294 | [] | 0 | S(d2,new,0xe3,L5,t0) |
| s4-clean5k-d12-40-L12 | A | 8000 | [12, 40] | 0 | S(d40,new,0xea,L12,t0) |
| s4-clean5k-d16-48-L12 | A | 8006 | [16, 48] | 0 | R |
| s4-triple-12-40-64-L09 | A | 285 | [12, 40, 64] | 0 | S(d12,new,0xe7,L9,t2) |
| s4-triple-12-40-64-L12 | A | 275 | [12, 40, 64] | 0 | S(d12,new,0x2a,L12,t2) |
| s4-triple-16-48-80-L12 | A | 275 | [16, 48, 80] | 0 | S(d16,new,0xea,L12,t2) |

n=7+8+12+13+2+2+14+8+72+16+4+6+8+2+3=177.

### Neutrality patches (e, 2nd half)

| patch | bytes changed | decode | content | verdict |
|---|---|---|---|---|
| A far-onto-near-win: dist1 sym `0x0b`->`0x17`, lane1 `0x02`->`0x01` | 2B | dec=300 | EXACT | decoder accepts far |
| A-ctrl d32: lane1 `0x00` | 2B | dec=300 | mismatch | ACCEPT, no checksum |
| A-ctrl d48: lane1 `0x02` | 1B(sym) | dec=300 | mismatch | ACCEPT, no checksum |
| B near-onto-far-win: dist0 sym `0x0b`->`0x03` (lanes stale-unread) | 1B | dec=8000 | EXACT | decoder accepts near |

Files: `neutrality_{a,b}_{input,orig,patched}.{bin,lzmesh}` (A patched = corrected `0x01`).
