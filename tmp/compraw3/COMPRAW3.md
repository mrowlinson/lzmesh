# COMPRAW3 — NON-MONOTONIC COMP/RAW flips: mechanism found (suffix-cost jitter)

Style: terse fragments. 299 unique cells, 0 match fail, 0 walk fail, 0 encode-zero, all single-block.
Harness: compraw3_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym 4 fns, NULL scratch, no link-time compression).
Dylib: /usr/lib/libcompression.dylib via dyld cache. Scratch e05: dec 65536, enc 1388428 every cell. e09 enc 8728460, dec 65536.
Input: TOTAL 8192B. Sea rand seed 0xC0FFEE (random.Random.getrandbits(8) per byte, verified head f5 95 9e 2c 04 1f a9 6d 30 4c c4).
Island: A-run replace at pos P, total stays 8192. Level default e05.
Verdict: single-block R=RAW (enc always 8198=n+6), C=COMP (enc 8178..8193). Audit 299: 92 R, 207 C.
Repro: P2000 e05 sizes 38R 39C 40C 41R 42C 46C 47R 48C. Shas match COMPRAW2 (38 11689d5630fcc4db, 39 104e8831f2ecf3f3, 40 9c0d918e2b8c0442, 41 50ea3bd9af820d0d, 47 ff263a6ec94ec8e6).

## (a) block-dump forensics P2000 e05 — no splits, tokens fixed, lens ±1

| sz | v | enc | fo | bo | flags | t | l | L | d | toks | lens_hex | m0 | l0 | sha8 | match |
|---:|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 38 | R | 8198 | — | — | — | — | — | — | — | — | — | — | — | 11689d5630fcc4db | 1 |
| 39 | C | 8193 | 8182 | 8182 | 0x0 | 2 | 11 | 8160 | 0 | c7 c0 | ff d3 07 00 00 17 ff 06 18 00 00 | 32 | 2006 | 104e8831f2ecf3f3 | 1 |
| 40 | C | 8192 | 8181 | 8181 | 0x0 | 2 | 11 | 8159 | 0 | c7 c0 | ff d3 07 00 00 18 ff 05 18 00 00 | 33 | 2006 | 9c0d918e2b8c0442 | 1 |
| 41 | R | 8198 | — | — | — | — | — | — | — | — | — | — | — | 50ea3bd9af820d0d | 1 |
| 42 | C | 8190 | 8179 | 8179 | 0x0 | 2 | 11 | 8157 | 0 | c7 c0 | ff d3 07 00 00 1a ff 03 18 00 00 | 35 | 2006 | 51b33882e4a7fc37 | 1 |
| 46 | C | 8186 | 8175 | 8175 | 0x0 | 2 | 11 | 8153 | 0 | c7 c0 | ff d3 07 00 00 1e ff ff 17 00 00 | 39 | 2006 | eab9b2f9a3ec3dcc | 1 |
| 47 | R | 8198 | — | — | — | — | — | — | — | — | — | — | — | ff263a6ec94ec8e6 | 1 |
| 48 | C | 8184 | 8173 | 8173 | 0x0 | 2 | 11 | 8151 | 0 | c7 c0 | ff d3 07 00 00 20 ff fd 17 00 00 | 41 | 2006 | cb2b1d873038f545 | 1 |

Heads: RAW `00 00 20 00 00 f5 95 9e 2c 04 1f a9 6d 30 4c c4`. COMP `01 00 20 00 00 <bo16> <fo16> f5 95 9e ...` bo=fo empty bitstream all 5 C.
Flip-pair diffs R|C: tag 00|01, ds same 8192, RAW verbatim 8192B+ff vs COMP 9 hdr + (L+13 byr) + 0 bs + 10 footer + ff. No split (1 blk both sides). COMP margin 5..14, RAW 0.
C|C smooth (39|40): lens idx5 23->24 (m0 32->33), idx7 6->5 (2nd lit 6153->6152), L -1, enc -1, fo -1. Lits first_diff=2007 (match start, left7). Same 42|43: idx5 26->27, idx7 3->2, first_diff 2007.
Rule: m0 = size-7, L = 8199-size, enc = 8232-size, l0 = 2006 (left7) for all P2000 C. Left = l0-(pos-1) = 7.

## (b) margin curve 36..50 P2000 — holes do NOT track margin

e05: (margin = 8198-enc)

| sz | v | enc | margin | L | sha8 |
|---:|---|---|---|---|---|
| 36 | R | 8198 | +0 | — | 4c411a6fa6ba9784 |
| 37 | R | 8198 | +0 | — | 31467bd74f788ae6 |
| 38 | R | 8198 | +0 | — | 11689d5630fcc4db |
| 39 | C | 8193 | +5 | 8160 | 104e8831f2ecf3f3 |
| 40 | C | 8192 | +6 | 8159 | 9c0d918e2b8c0442 |
| 41 | R | 8198 | +0 | (8158) | 50ea3bd9af820d0d |
| 42 | C | 8190 | +8 | 8157 | 51b33882e4a7fc37 |
| 43 | C | 8189 | +9 | 8156 | cd68d7b2464d1366 |
| 44 | C | 8188 | +10 | 8155 | d68160fb3c7fce7d |
| 45 | C | 8187 | +11 | 8154 | 1af5f1718730847b |
| 46 | C | 8186 | +12 | 8153 | eab9b2f9a3ec3dcc |
| 47 | R | 8198 | +0 | (8152) | ff263a6ec94ec8e6 |
| 48 | C | 8184 | +14 | 8151 | cb2b1d873038f545 |
| 49 | C | 8183 | +15 | 8150 | e175efd25d41128c |
| 50 | C | 8182 | +16 | 8149 | b5474a4f7a0f023f |

e01 36..50 P2000 (contrast, monotonic): 36R 37R 38R, 39C8193(+5) 40C8192 41C8191(+7,sha10bad5d369117c48) 42C8190 43C8189 44C8188 45C8187 46C8186 47C8185(+13,sha285268b22f982182) 48C8184 49C8183 50C8182. Same L/enc as e05 where both C. No holes.
ASCII margin (e05, R=0, C=margin; predicted holes in parens):
36 0 R | 37 0 R | 38 0 R | 39 5 C | 40 6 C | 41 (7) R HOLE | 42 8 C | 43 9 C | 44 10 C | 45 11 C | 46 12 C | 47 (13) R HOLE | 48 14 C | 49 15 C | 50 16 C
COMP margin = size-34. Zero-cross extrapolated size34. Actual first C at 39 (jump 0->5). No 8194..8197 kept anywhere (299 cells). Smallest kept enc 8193.
Verdict: flips do NOT track margin. Holes predicted +7/+13 (comfortably positive) yet R. Threshold 38|39 shared e01/e05 (cost gate). Holes 41/47 e05-only (parser failure, e01 keeps same input).

## (c) alignment P2000±8 (1992..2008) e05 — flips MOVE with pos, not size-rule

Matrix enc (R=RAW 8198):

| pos\sz | 38 | 39 | 40 | 41 | 42 | 46 | 47 | 48 |
|---|---|---|---|---|---|---|---|---|
| 1992 | R | 8193 | 8192 | 8191 | 8190 | 8186 | 8185 | 8184 |
| 1993 | 8193 | 8192 | 8191 | 8190 | R | 8185 | 8184 | 8192 |
| 1994 | 8192 | 8191 | 8190 | R | 8188 | 8184 | 8192 | 8182 |
| 1995 | 8191 | 8190 | R | 8188 | 8187 | 8192 | 8182 | 8181 |
| 1996 | 8190 | R | 8188 | 8187 | 8186 | 8182 | 8181 | 8180 |
| 1997 | R | 8188 | 8187 | 8186 | 8185 | 8181 | 8180 | 8179 |
| 1998 | 8188 | 8187 | 8186 | 8185 | 8184 | 8180 | 8179 | 8178 |
| 1999 | R | R | 8193 | 8192 | R | 8187 | 8186 | R |
| 2000 | R | 8193 | 8192 | R | 8190 | 8186 | R | 8184 |
| 2001 | 8193 | 8192 | R | 8190 | 8189 | R | 8184 | 8183 |
| 2002 | 8192 | R | 8190 | 8189 | 8188 | 8184 | 8183 | 8182 |
| 2003 | R | 8190 | 8189 | 8188 | 8187 | 8183 | 8182 | 8181 |
| 2004 | 8190 | 8189 | 8188 | 8187 | 8186 | 8182 | 8181 | 8180 |
| 2005 | 8189 | 8188 | 8187 | 8186 | R | 8181 | 8180 | 8188 |
| 2006 | 8188 | 8187 | 8186 | R | 8184 | 8180 | 8188 | 8178 |
| 2007 | R | R | R | 8192 | 8191 | R | 8186 | 8185 |
| 2008 | R | R | 8192 | 8191 | 8190 | 8186 | 8185 | 8184 |

R positions: S38 1992,1997,1999,2000,2003,2007,2008. S39 1996,1999,2002,2007,2008. S40 1995,2001,2007. S41 1994,2000,2006 (period6). S42 1993,1999,2005 (period6). S46 2001,2007. S47 2000 only. S48 1999 only.
Mod stats: R at all mod8 (0:6/24,1:3/16,2:2/16,3:2/16,4:1/16,5:2/16,6:1/16,7:8/16) and all mod16. No alignment rule.
Enc jitter same size: S47 8179..8192 (13B), S48 8178..8192 (14B), S38 8188..8193 (5B+). Left 1..8.
Detail 15 key cells (e05):

| S | P | v | enc | L | t | l0 | m0 | left | toks/lens | sha8 |
|---|---|---|---|---|---|---|---|---|---|---|
| 47 | 2000 | R | 8198 | — | — | — | — | — | — | ff263a6ec94ec8e6 |
| 47 | 1998 | C | 8179 | 8146 | 2 | 1998 | 46 | 1 | c7 c0 / ff cb 07..25 ff 00 18.. | 0afc26295182817b |
| 47 | 1994 | C | 8192 | 8147 | 3 | 1998 | 42+3 | 1 | c7 e1 c0 / 16B, d1, bs5 62 01 00 00 08 | 5b85358452262f90 |
| 47 | 1992 | C | 8185 | 8152 | 2 | 1998 | 40 | 7?* | c7 c0 / ff cb 07..1f ff 06 18.. | bbb4a9539fdfca29 |
| 41 | 2000 | R | 8198 | — | — | — | — | — | — | 50ea3bd9af820d0d |
| 41 | 1999 | C | 8192 | 8159 | 2 | 2006 | 33 | 8 | c7 c0 | 6bc0f0d652ba094c |
| 41 | 1994 | R | 8198 | — | — | — | — | — | — | ce8948cd67cafaa4 |
| 38 | 2000 | R | 8198 | — | — | — | — | — | — | 11689d5630fcc4db |
| 38 | 1998 | C | 8188 | 8155 | 2 | 1998 | 37 | 1 | c7 c0 | 4621c38cdc80a49b |
| 38 | 1993 | C | 8193 | 8160 | 2 | 1998 | 32 | 6 | c7 c0 | 9c95c8c5265bcd65 |
| 48 | 1999 | R | 8198 | — | — | — | — | — | — | 0e92862e5dce0f1d |
| 48 | 1998 | C | 8178 | 8145 | 2 | 1998 | 47 | 1 | c7 c0 | bfbfe6902fd8475d |
| 48 | 2000 | C | 8184 | 8151 | 2 | 2006 | 41 | 7 | c7 c0 | cb2b1d873038f545 |
| 42 | 1999 | R | 8198 | — | — | — | — | — | — | 6d6b212962fa360e |
| 42 | 2000 | C | 8190 | 8157 | 2 | 2006 | 35 | 7 | c7 c0 | 51b33882e4a7fc37 |

*P1992 l0=1998 left=7 (1998-(1992-1)=7). P1998 left=1 (1998-1997). P1999 S41 left=8.

## (d) sea-seed test — flips NOT stable, verdict tracks SUFFIX (far window 2657..2673)

3 seeds x 39/41/47 @P2000, e05+e01, all C left7 (holes GONE):

| seed | sz | e05 | e01 |
|---|---|---|---|
| 0x1 | 39 | C8193 L8160 m32 sha5bee5873f1384a8d | C8193 same sha |
| 0x1 | 41 | C8191 L8158 m34 sha22f6d8527a5164de | C8191 same |
| 0x1 | 47 | C8185 L8152 m40 sha03490d6fbb351d9b | C8185 same |
| 0x12345678 | 39 | C8193 sha d7d099489b066286 | C8193 same |
| 0x12345678 | 41 | C8191 sha 4d4c15db1c2e819d | C8191 same |
| 0x12345678 | 47 | C8185 sha ba48be70b148b4a4 | C8185 same |
| 0xdeadbeef | 39 | C8193 sha 40521ef7fa35c57e | C8193 same |
| 0xdeadbeef | 41 | C8191 sha ec772d621bf0bdd6 | C8191 same |
| 0xdeadbeef | 47 | C8185 sha e190728de0cb0528 | C8185 same |

e05==e01 byte-identical all 9 (shas equal). No splits. Holes sea-specific.
Prefix/suffix isolation @P2000 e05 (orig 0xC0FFEE, alt 0x1):

| sz | orig/orig | orig/alt | alt/orig | alt/alt |
|---|---|---|---|---|
| 41 | R8198 | C8191 | R8198 | C8191 |
| 47 | R8198 | C8185 | R8198 | C8185 |
| 38 | R | R | R | R (threshold, both R) |
| 39 | C8193 | C8193 | C8193 | C8193 (clean, all C) |

Verdict tracks SUFFIX, not prefix. Orig suffix => R, alt suffix => C.
Suffix-prefix bisect S41/S47 (K alt bytes after island, rest orig): K 0,1,2,4,8,16,32,64,128,256,512 all R. K 1024,2048,4096,6144 all C (8191/8185). Poison NOT in first 512 after island.
Window bisect S41: W512-640 C, W640-768 R, W768-896 R, W896-1024 R. 512-640 split: 512-544 R, 544-576 R, 576-608 R, 608-640 C (abs 2649-2681). 8B split: 2649-2657 R, 2657-2665 C8191, 2665-2673 C8191, 2673-2681 R. Critical 2657..2673 (16B, either half flips).
Orig 2649..2681: 6a 8f 4b 28 e4 bf 4d d1 f8 31 49 83 5d 2b d0 45 c3 66 c7 e0 25 56 41 60 49 b1 40 2a 27 13 e6 99. Alt: ac 89 8b 12 ed 3d d9 61 23 49 33 a9 b8 fc 65 5b bf d6 2d 39 4c b5 24 59 7d 89 4a 16 83 d3 4c 35.
No 8-mer repeats in 2041..3100 anywhere in 8192 (0 positions). No 4-mer repeats for 2657..2671 (all n=1). No dist1 runs 2600..2700 except 2684 len2 (outside poison). Poison has NO exact-repeat match. Mechanism: suffix tokenization jitter (t3 overhead vs t2) pushes total over gate; exact hash-state trigger unresolved (see Unresolved 1).
Sea 1990..2060 has no 0x41. Island-edge mixed 8-mers (1993..1999 + A head) have 0 sea-hits. Backward extension never fires at flips.

## (e) rule statement + port-harness implication

Size-thresholds? NO. Holes move with pos (S41 R at 1994/2000/2006, C at 14/17 other pos; S47 R only at 2000/17). Different sea => no holes at same sizes. Size alone predicts nothing.
Modular (mod 8/16)? NO. R at all mod8 and mod16 values. Period ~6 seen for S41/S42 in 17-pos window (1994,2000,2006 / 1993,1999,2005) but S38 R spacings 5,2,1,3,4,1 — not modular, content-driven.
Cost-model noise? YES. Per-block COMP-vs-RAW gate (observed keep iff enc<=8193, margin>=5; no 8194..8197 kept in 299 cells) + parser jitter straddles gate. Two jitter sources: (1) island-run left 1..8 (±6B L/enc, match-finder hash-state, e01 shows same); (2) suffix 2nd-match overhead (t3+l16+d1+5B bitstream, net +7B seen at S47 P1994, can push over gate). Suffix far bytes (600+ after island, e.g. 2657..2673) flip verdict via (2). L5/L9-lazy-specific: e01 monotonic (single flip 38|39), e05/e09 identical (e09==e05 shas at 39/41/47) with holes. e09 enc_scratch 8728460 vs e05 1388428, same output.
Verdict: parse-local + suffix-dependent cost jitter, NOT size-rule, NOT alignment-rule.
Port-harness implication: MUST reproduce flips byte-exact for byte-identity (project standard S5.1/S5.2: heuristics + tie-breaks are contract; 38/38 byte-identical demonstrated). Either verdict acceptable for CORRECTNESS only (all 299 decode match=1, both R and C round-trip). Harness MUST gate encoder on byte-compare vs Apple, never round-trip alone (S5.2.b: divergent parse still decodes, invisible without byte-compare). Decoder needs no change (both forms valid, walk+replay per spec).

## e09 + determinism

e09==e05: S39 8193 sha104e8831f2ecf3f3 both, S41 R sha50ea3bd9af820d0d both, S47 R shaff263a6ec94ec8e6 both. Det x3: S41 {50ea3bd9af820d0d} OK, S39 {104e8831f2ecf3f3} OK.

## Artifacts

compraw3_enc.c, compraw3_enc, c3lib.py, run_a_forensics.py, run_b_margin.py, run_b_e01.py, run_c_align.py, run_c_detail.py, run_e01_pos.py, run_d_seed.py, run_ps.py, run_sb.py, run_sb2.py, run_sb3.py, run_sb4.py, sea_dump.py, find_repeats.py, find_repeats_full.py, find_9mer.py, find_4mer.py, mod_stats.py, run_e09.py, diff_neighbors.py, audit_all.py, sea_check.py, COMPRAW3.md (this file), dumps/ (8 block dumps a_P2000_S38..S48), logs/ (299 .bin + 299 .lz + 20 .log + audit.log).
Counts: a 8, b 15, b_e01 15, c 136, c_detail 15, e01_pos 10, d 18, ps 16, sb 30, sb2 7, sb3 4, sb4 4, e09/det 12, diff 14 (re-encodes, deterministic shas match) = 299 unique .bin/.lz pairs. Audit: walkfail 0, multi 0, matchfail 0, enczero 0.

## Unresolved

1. Exact hash-state trigger for poison 2657..2673 (no 8-mer/4-mer repeats, no runs — how do 8B flip verdict? hash-bucket collision with len<8 false match? lazy p+1/p+2 on later pos affected via table occupancy? needs hash dump or token trace).
2. Gate exact form (enc<=8193 / margin>=5 observed, but is it total<=n+1? per-block fo+10+1<=n+6? or gap (no attempt lands 8194..8197)? No 8194..8197 kept in 299 cells, but unproven as rule).
3. RAW attempt size unobservable (encoder discards; inferred >=8194 from gate, not measured; S41 predicted 8191 e01-kept vs e05-discarded => e05 attempt >=8194, delta >=3B poison cost).
4. T3 2nd-match trigger (which sea feature at P1994 S47 causes t3 l16 d1 mlen3? no 8-mer repeat found in 2041..3100 — same mystery as 1).
5. Left 1..8 distribution (e01==e05 => match finder, not lazy; but which bucket/state bit decides 1 vs 7 vs 8? needs hash-table instrumentation, identifiers unknown).
T3 case S47 P1994: extra new-dist match mlen3 (tok1 e1, lit1401) costs net +7B vs t2 baseline (enc 8192 vs 8185), still C. Proves suffix 2nd matches exist and HURT.
e01 same pos (match-finder, not lazy): S38 P1998 C8188 left1, S47 P1998 C8179 left1, S48 P1998 C8178 left1, S47 P2000 C8185 left7, S41 P1999 C8192 left8, S41 P2000 C8191 left7, S42 P1999 C8191 left8. Identical left to e05 where both C. e01/e05 SPLITS (same input, e01 C e05 R): S47 P2000 (e01 8185), S41 P2000 (e01 8191), S42 P1999 (e01 8191). e05 lazy takes worse tokenization than e01 fast path.
