# Q1FINDER2 — finder-closer (Q1FINDER U1-U11: close or bound)

Style: terse fragments. Numbers first. Every cell token+ns+verdict in logs/CSVs.
Scope: black-box Apple codec only (`compression_encode_buffer` via dlopen
`/usr/lib/libcompression.dylib`). No LZMESH-impl reads. All artifacts local
`tmp/q1finder2/`. Own harness+parser+builders (reimpl, no copy).

## Provenance

- Harness: `qh2.c` (dlopen CLI, no Apple headers, manual dlsym). Built
  `xcrun clang -O2 -o qh2 qh2.c -ldl`. `loaded_via=/usr/lib/libcompression.dylib`.
- Host: macOS 27.0 arm64. `dec_scratch(E05)=65536`, `enc_scratch(E05)=1388428`.
- Positive controls byte-exact: empty->`ff`; `A`->`00 01 00 00 00 41 ff`;
  scratch match Q1FINDER/AM3.
- Parser `q2lib.py` (S2 walk/footer/byte-region + S3.9/3.10/3.11/3.12 + S4.1
  + S4.4.b clamp (terminator eff0) from Part A 1-1001 only) + brute-force
  suffix combos (cap 2^12) + byte-exact replay verify. RAW/REPEAT only.
  HUFFMAN -> mark, no solve. Suffix tot>12 -> NEED-CAP, no solve.
- Builders `q2lib.py` (own): seeded filler + planted equalities + guards
  (Q-1/P-1, Q+L/P+L, touching L==d tweaks P+L) + post-P 2x d8L16 periodic
  (gap64 step64) + big 2x d8L64 periodic (7000/7200 or 1000/1200, far>500).
  Periodic builder for first-match (base d1 repeated, edge guards).
- Cells: ~240. ACCEPT all. Roundtrip match=1 all. Solved RAW/REPEAT
  byte-exact (except NEED-CAP tot13-14, HUFFMAN N>=8-10, RAW single).
  REJECT 0.
- Logs: `logs/` (per-cell + CHECKPOINT per grid row). Matrices: `U*.csv`.
  Inputs/outputs: `inputs/*.bin`, `out/*.lz`.

## U1-U11 exact text (from Q1FINDER.md)

1. Hash functions/widths exact: short-hash width (3? 4? 6?) P-dependent, no
   single number. Long-hash (8B?) assumed from S3.9.c note (allowed) + L6+
   thresholds, not proven. Hash function family unknown (black-box only).
   Needs: static lane (other track) or brute-force collision search on 8B
   words (find same-bucket different-bytes via interference timing).
2. Slot/chain cap exact: N=4 touching second-near wins, gap near wins.
   No cap model fits all (oldest/newest/MRU dead). Needs: N=4 gap sweep
   (gap 0..88, find touching threshold 0? 1?); N=7 RAW-avoidance via
   smaller L (L9? tc smaller, stay RAW) to extend N=7..16 without HUFFMAN;
   insertion-order test via staggered lengths (make Q0 shorter than Q1 to
   break chain?).
3. Q1-skip discovery rule exact: absolute-P bands mapped (edges 1040,
   1283-1287, etc.), N-independent, seed-secondary. Inputs: P (primary),
   filler (marginal), touching/chain (interaction). Formula unknown (not
   mod16/256/1024 alone). Needs: P mod 2^k systematic (k=4..12) + Q mod
   + table-size variation via N (done 2K-16K, no effect) + content-hash
   variation via island sweep (fix P, vary island bytes, see if winner
   flips — tests content-hash vs position-hash).
4. First-match tie-break proof: max(Q mod16) fits 6/6 periodic but fails
   clean P1300. Needs: periodic at different P (fresh only at P5000 here;
   other P covered — need fresh periodic at other P via stronger guards?
   Or shorter periodic region to avoid cover?); island sweep at P5000
   (vary island, winner stable? — tests position vs content).
5. Lazy take-vs-skip absolute input: 188 vs 1188 diff = prior Q1-Q2 + winner.
   Pos mod? Hash state? Block offset? All =P here (single block, sequential
   inserts). Needs: multi-block test (force split before P via budget?
   Block offset != P?); prefix-length test with same P (pad prefix with
   incompressible but same P? P fixed, prefix content varies length? No,
   P fixed => prefix length fixed. Vary prefix *compressibility* (matches
   vs lits) at fixed P to separate insert-count (positions) vs match-count
   (tokens) vs hash-occupancy (distinct hashes)?).
6. Short-path max range: L3 found at P200/d8; L6+ at P1000/d12-256. d1024
   untested (Q OOB at P1000; need P2000+ but RAW bands). d>256 + P bands
   interaction open. Needs: d1024 at P3000 take band (P3000 take in sweep)
   with strong helpers.
7. Rep slots 1-3 with L2: not tested (only new). Open (AM3 U5 same).
8. Lane pads / suffix lane model: not parsed (brute-force only). No new info.
9. Both-escape order: no cell had one (lit0 + L<=32 avoids). Still open.
10. COMP/RAW marginality mechanism: bands + edges mapped, 1B flips, N-indep.
    Suspected discovery-count (matches found) tipping gain vs overhead
    (t1 saves 9B, t0 saves 6B, RAW 0). Not proven per-edge (need token
    counts at 1283-1286 RAW/LIT edges: helpers found?).
11. Second Apple build (R3.41): all single-build host 27.0. No sim/ramdisk.
    Needs other lane target (do NOT fetch here; wall).

## Headline verdicts (CLOSED/BOUNDED/CHAOS)

- U1 BOUNDED. Thresholds P/d-dependent, no single width. P1000/d12:
  K<=5 RAW (8006), K>=6 S (0xe4-0xea, 7897-7891, 25-26us, 2/2). P200/d8:
  K2 LIT (7892), K>=3 S (0xe1-0xe6, 7888-7883). P800/d8: K<=5 LIT (7886),
  K>=6 S. P600/P1500 all RAW (missed). P400 NEED-CAP tot14 (7913, 6/6).
  d256 P1000 K5 RAW, K6 S (0xe4, 7897, 29us). Width <=3 @P200 (L3 found),
  >=6 @P1000. Long 8B assumed, not proven (d1024 P2000 K8 RAW, K12 S,
  thresh 9-12, not 8). Hash family unknown. Close needs: static lane or
  8B collision search via interference timing.
- U2 BOUNDED (gap CLOSED, cap >=9). Gap thresh 0: touching (Q0+L==P)
  second-near wins; gap>=1 near wins. gap0 S d28 (0x2a, 7864, 26us, tc9);
  gap1 S d13 (0x6a); gap2 S d14; gap4 S d16 rep0; gap8/16/32/88 S near
  (d20/d28/d44/d100). L9 base9 gap0 S d25 (second-near), base12 gap3 S d12
  (near). Confirms gap0 rule L9/L12. Cap: second-near wins to N=9 touching
  (N300 P200 N7/8/9 S d28, tc9/10/11, 7-8us flat; N10 HUFFMAN). N8000 N7
  base9 S d25, N8+ HUFFMAN. No cap (chain >=9, timing flat 25-27us N2-6,
  no penalty). Oldest/newest/MRU dead (winner second-newest Q1 touching,
  newest Q0 gap>=1). Staggered: Q0-8 (near L8) S d12 L8 (near wins shorter,
  gap4); Q1-8 (second-near L8) S d12 L12 (near longer wins). Length/pos
  interaction. Close cap beyond N9 needs: 0-helper test (N300 0 post,
  tc=N+1, N10 tc11 maybe RAW?) or lane parse for HUFFMAN.
- U3 BOUNDED. P primary, bands sharp 1B (1039 take 7991 ->1040 skip 8000/
  RAW 8006; 1280 skip ->1284 RAW ->1288 take 0xea t0). N-dead (4000/8000/
  16000 same, hash_bits 16/17/18 no effect). Island-dead (8/8 stable 1000
  take 0x2a, 1188 skip 0xea, position wins). Mod-dead (mod16/32/64/256 same
  residues take+skip; Qmod16 (4,8) take 992 + skip 1040). Filler-marginal
  (P1040 s1 skip vs s2 RAW, edges only). Formula unknown (not mod/N/content
  alone). Inputs: P + filler-marginal + prior Q1-Q2 (take t1 inter found,
  skip t0 missed, hash state). Close needs: hash-state model (static?) or
  multi-block separation (block off vs P, hard).
- U4 BOUNDED. max(Qmod16), tie larger d fits 6/6 periodic P5000 (12/12 s,
  t0, 26-28us, 0xf2/0xea/0xfe). Island-stable 4/4 S d12 (position wins).
  Fails clean P1300 (max d40, winner d12, regimes differ: first-match
  (prior unfound) vs subsequent (prior found t1)). Periodic P1000/3000
  short L12 covered (C d4 L28@984, C d12 L19@2993, edge guards insufficient,
  period extends). Close needs: fresh periodic other P via stronger guards
  (break each Q, not just edges).
- U5 BOUNDED. Prefix compressibility fixed P: P1000 take stable (rand/zeros/
  period4 all take d12 0x2a, tc7/9/10, 7882/6912/6918, 6/6, match-count/
  occupancy varies widely, winner stable -> P alone @1000). P1188 flips
  (rand skip d40 0xea tc6 7895, zeros/period4 take d12 0x2a tc9/10 6728/
  6734, 2/2 each, skip->take via backward extension (Q-1 equal 0, immediate
  take, overrides lazy skip)). Separates insert-count (P same) vs content
  (Q-1) vs match-count vs occupancy. Multi-block N100K P50000/50188 both
  take d12 (block3 off847/1035, nb3, 99926/99923), absolute unknown (>4000)
  vs block-off take bands (847/1035 take), inconclusive (need opposite:
  absolute skip (1188) + block-off take (1000)? Hard to force split).
  Close needs: multi-block opposite test (budget control, hard).
- U6 BOUNDED. Range >=1024 for L12+ (d1024 P2000 K12/20 S sb7, 7887/7879,
  25-26us). d256 P1000 K6 S (0xe4, 7897). Short L6 @d1024 P2000 RAW (K3-8
  RAW 8006, helpers missed, inconclusive discovery vs economics? Helpers
  same, P len 6 vs 12 flips helpers 60+ later (P-state, like U1/U10)).
  d512 P2000 K12/20 RAW (missed, while d1024 farther S! Nearer missed,
  farther hit -> position/state, not range (512 in range since 1024 found,
  missed due to Q pos/content? Q976 vs Q1488, same island bytes, diff pos,
  winner differs -> position)). d512/d1024 P3000 (take band) all RAW K6-12
  (helpers missed). Close short L6 @d1024 needs: COMP (helpers found) to
  isolate LIT vs S (stronger helpers? Or diff P? P2000 K12 S (helpers found),
  K6 RAW (helpers missed)).
- U7 BOUNDED. No natural rep1-3 L2 in 200+ cells (P winners all new/rep0;
  shortest P winner L3 (d8 @P200); rep all rep0 (L8-64) except term rep0 L2
  eff0). Targeted rep1 L2 (priors d10/d20/d30 L12 @400/600/800, P1000 L2 d20
  recent1): LIT (missed/uneconomical, P in lit [865,1064), next 1064 d8,
  7878, 27us, priors S). U7 P2000 RAW (RAW band). Close needs: rep2/3 L2
  (likely LIT) or proof encoder never emits natural L2 (parser needs 9,
  S3.9.c, rep L2 only term artificial)?
- U8 BOUNDED (out of scope finder). Brute-force suffices (tot<=12 solved
  byte-exact 200+; tot13-14 NEED-CAP (P996/1020/1044 s1, P400 6 cells,
  7913/7942/7951, need 8-16K combos or lane parse)). Lane model not needed
  Q1 (take/skip/hash/slot/lazy). Close needs: lane parse (S3.3/3.4/3.5/3.6,
  8-lane, index, batching, i mod 8, pads zero? S5.6.b).
- U9 CLOSED. Order lit then len (single cursor left-to-right). Rule:
  decode_len(lit_short,3) then decode_len(len_short,lim). Evidence: P5000
  t3 0xff (lit1864 L64, lens ff45070000 lit 5B then 1f len 1B), t4 0xc7
  (lit136 L64, lens 85 lit 1B then 37 len 1B), replay byte-exact (S d40,
  7884, tc6). Reversed order fails (cursor mismatch). CLOSED.
- U10 BOUNDED (counts CLOSED, formula U3). Per-edge 1283-87: 1283-84 RAW
  (0 helpers, 8006, 20us), 1285-86 LIT (3/4 helpers: post 2/2 + big 7200
  found, 7000 missed, P missed, 7904, tc6, P in lit [1,1287), next 1287
  d12 L10/11), 1287 S (4/4 helpers + P, 7882, take d12). Discovery-count
  tipping (helpers 0->3->4 + P 0->0->1, saved 0->102B->124B). Mechanism:
  discovery-count + P-state (1-2B P flips helpers 60+ later, hash state,
  not just P gain 9B/6B). Formula = hash state (U3). Close formula needs:
  U3 hash-state model.
- U11 BOUNDED (single-build). All host 27.0 (65536/1388428, /usr/lib/
  libcompression.dylib). No sim/ramdisk (wall, do NOT fetch). Close needs:
  other lane target re-run key grids (take/skip, thresh, slot, lazy) per
  R3.41.

## Token-byte catalog (winners, new)

- Take t1 (lit0): `0x2a`(m12) `0xa8`? (m10? prior) `0x69`? (m11? prior).
  Take t0 (lit esc): `0xea`(m12) `0xe8`(m10) `0xe9`(m11). Skip t0: `0xea`
  (m12). Short: `0xe1`(m3) `0xe2`(m4) `0xe3`(m5) `0xe4`(m6) `0xe5`(m7)
  `0xe6`(m8) `0xe7`(m9) `0xe8`(m10) `0xe9`(m11).
- First-match: `0xf2`(m20) `0xfe`(m32) `0xee`(m16). N-collide: `0x2a`(m12
  d12/d28) `0x6a`(m12 d13) `0xaa`(m12 d14). Gap4 rep0: `0xc7`(m12 d16).
  Base9: `0x27`(m9 d25). Far: `0xea`(m12 d1024 sb7).
- Inter-copy: `0xea`(new d16/d28) `0xc7`(rep0) `0xee`(new d8 L16).
  Terminator: `0xc0`(rep0 m2 eff0). Both-esc: `0xff`(lit+L64 new)
  `0xc7`(lit+L64 rep0).
- Dist syms: `0x0b`(d12 s1) `0x13`(d28 s2) `0x17`(d40 s2) `0x07`(d8 s0)
  `0x0f`(d16 s1) `0x1f`? (d64? s3? prior big d64) `0x??`(d1024 s7, sym?
  (7<<3)|low3? low3 = (d+7)&7? d1024 v1031 low3=7? sym=0x3f? Actually
  sb7 low3=7 -> sym=(7<<3)|7=0x3f. Observed? Need log (U6 d1024 tb=ea,
  dsym? Not logged per-dist? S detail sb7 suf0, dsym 0x3f? Likely).
- Modes: solved all `0x0000` (all RAW). HUFFMAN N>=8-10 (tc13-15).

## Method notes (reproduce)

- `q2lib.py`: build_* (filler+island+guards+helpers) + `qh_encdec` (qh2
  trials=7, min/med) + `walk_blocks`/`parse_block` (S2/C1-12, footer,
  byte-region cursor 0-3) + `decode_len_fields` (S3.9/3.10) + `replay_stream`
  (S3.11 brute-force tot<=12 + S3.12 recent + S4.1 first-byte + S4.4.b clamp
  eff0 + byte-verify) + `classify_P` (S/LIT/RAW/COVER/HUFFMAN).
- Guards: Q-1!=P-1, Q+L!=P+L (touching L==d tweaks P+L). Helpers: post 2x
  d8L16 periodic (gap64 step64) + big 2x d8L64 periodic (7000/7200 far>500).
  Freshness via ties9 scan; cover via replay (P inside m).
- Timing: qh2 min/med over 7 (1 warmup +7 timed, CLOCK_MONOTONIC). Box
  shared, small-input stable ±10% (24-29us N8000, 6-8us N300, 19-21us?
  Actually 18-21us prior N300? Ours 6-8us N300 (faster? Helpers? Box load?)).
  Large 100K noisier (134-355us).
- CHECKPOINT per grid row (`logs/*.checkpoint.jsonl` + `.csv`).

## Verdict matrices (summary; full per-cell in logs/CSVs)

Legend: take=S(d12/near), skip=S(d40/far), raw=RAW, lit=LIT, cover=C@,
huff=HUFFMAN, fail=REPLAY-FAIL (tot>12).
ns=min. enc=out bytes.

### U3 skip (76 cells: 34+14+16+12)

- G3a P992-1056 step4 s1-2: take 992,996(s2)/fail(s1 tot14),1000,1004,1008,
  1012,1016,1020(s2)/fail(s1 tot14),1024,1028,1032,1036; skip/RAW 1040
  (s1 skip 0xea t0 8000, s2 RAW 8006); fail/skip 1044 (s1 tot13, s2 skip);
  RAW 1048 (2/2 8006); take 1052,1056. ns 23-26us (1 outlier 127us med
  P1024 s2). Full: `U3-skip.csv` + `logs/U3-skip.log`.
- G3b P1272-1296 step4: skip 1272,1276,1280 (6/6 0xea t0 8000); RAW 1284
  (2/2 8006); take t0 1288,1292,1296 (6/6 0xea 8000, not 0x2a t1). ns
  24-26us. Full: same.
- G3c island 1000/1188 isl1-8: 1000 8/8 take 0x2a 7991; 1188 8/8 skip 0xea
  8000. Stable, position wins. ns 23-26us.
- G3d N4000/8000/16000 P1039/1040: 1039 6/6 take 0x2a (3912/7991/15991);
  1040 s1 3/3 skip 0xea (3922/8000/16000), s2 3/3 RAW (4006/8006/16006).
  N-indep, hash_bits 16/17/18 no effect. ns 19us (4K), 24us (8K), 34-35us
  (16K).

### U1U6 hash (74+11 cells)

- G1a d12 P1000 K2-12 s1-2: K2-5 RAW 8006 (8/8); K6-12 S (0xe4-0xea,
  7897-7891, tc6, 25-26us, 14/14). Thresh K=6. Full: `U1U6-hash.csv`.
- G1b d8 P200/400/600/800/1000/1500 K2,3,4,5,6,8 s1: P200 K2 LIT 7892,
  K3-8 S 0xe1-0xe6 (7888-7883); P400 6/6 FAIL tot14 7913/7912/7911/7910/
  7908 (NEED-CAP); P600 6/6 RAW 8006; P800 K2-5 LIT 7886 (4/4), K6/8 S
  (7883/7881); P1000 K2-5 RAW 8006, K6/8 S 7892/7890; P1500 6/6 RAW 8006.
  P-dependent, non-monotonic. ns 19-27us.
- G6 d512/d1024 P3000 K6,8,10,12 s1-2: 16/16 RAW 8006 (helpers missed).
  d256 P1000 K5 RAW, K6 S 0xe4 7897 29us (thresh 6). d1024 P2000 K12/20 S
  sb7 7887/7879, K3-8 RAW; d512 P2000 K12/20 RAW (nearer missed, farther
  hit -> state, not range). P3000 contest take 0xea 7894 tc7 (take band,
  helpers found, vs single far RAW helpers missed -> P-state).

### U2 slot (27 cells)

- G2a gap0-88 N4 P1000: gap0 S d28 (0x2a, 7864, 26us, tc9, second-near);
  gap1 S d13 (0x6a); gap2 S d14; gap4 S d16 rep0 (0xc7); gap8 S d20;
  gap16 S d28; gap32 S d44; gap88 S d100. Thresh 0 (touching exactly).
  ns 25-26us flat.
- G2b N2-6 L12: N2 S d12 tc7 7882; N3 S d12 tc8 7873; N4 S d28 tc9 7864;
  N5 S d28 tc10 7855; N6 S d28 tc11 7846. Second-near wins N4-6. ns
  25-27us flat (no chain penalty). N7-10 L9 base12 (gap3): N7 S d12 tc12
  7859 (near, gap3); N8-10 HUFFMAN tc13-15 (7855/7847/7839).
- G2c staggered N4: Q0-8 (near L8) S d12 L8 0x26 (near wins shorter, gap4);
  Q1-8 (second-near L8) S d12 L12 0x2a (near longer wins). Length/pos.
- Followup: N300 P200 N7/8/9 S d28 tc9/10/11 (251/242/233, 7-8us flat);
  N10 HUFFMAN 225. Base9 N7 L9 gap0 S d25 0x27 tc12 7858 (second-near);
  N8-10 HUFFMAN. Extends second-near to N9. Full: `U2-slot.csv` +
  `logs/U2-slot*.log`.

### U5 lazy (14 cells)

- G5a P1000/1188 x rand/zeros/period4 x s1-2: P1000 6/6 take d12 0x2a
  (rand 7882 tc7, zeros 6912 tc9, period4 6918 tc10, 23-27us, stable);
  P1188 rand 2/2 skip d40 0xea tc6 7895, zeros/period4 4/4 take d12 0x2a
  tc9/10 6728/6734 (flips via backward Q-1=0). ns 23-26us.
- Multi N100K P50000/50188: both take d12 0x2a tc8 (99926/99923, 280/134us,
  nb3, block3 off847/1035). Inconclusive (need opposite). Full:
  `U5-lazy.csv`.

### U4 first-match (20 cells)

- P5000 6 cases s1-2 (12/12 S t0 26-28us): (4,8,12,16,20 L20)->d12 0xf2
  7880 qmod[4,0,12,8,4] max12; (8,40 L12)->d40 0xea 7888 qmod[0,0] tie
  larger; (8,32,40 L20)->d32 0xf2 7880 qmod[0,8,0] max8; (8,16,24,32,40
  L32)->d32 0xfe 7868 qmod[0,8,0,8,0] tie larger; (4,20 L12)->d20 0xea
  7888 qmod[4,4] tie larger; (4-20 L16)->d12 0xee 7884. max(Qmod16) fits
  6/6. Island 4/4 S d12 stable (position).
- P1000/3000 short L12: 4/4 COVER (P1000 C d4 L28@984, P3000 C d12 L19@
  2993, 7870/7887). Need stronger guards. Full: `U4-first.csv`.

### U7U10 rep/edges (14 cells)

- U10 P1283-87 s1-2: 1283-84 RAW 8006 (0 helpers, 20us, 4/4); 1285-86 LIT
  7904 tc6 (3/4 helpers: post 2/2 + 7200 found, 7000 missed, P in lit
  [1,1287), next 1287 d12 L10/11, 26us, 4/4); 1287 S d12 0xea tc6 7882
  (4/4 helpers + P, 25-26us, 2/2). Counts closed. Full: `logs/U7U10.log`.
- U7 rep1 L2 P1000: LIT (P in lit [865,1064), next 1064 d8, 7878, 27us,
  priors S d10/d20/d30). No natural rep1-3 L2. U7 P2000 RAW (RAW band).
  d256 K5 RAW, K6 S 0xe4 7897 (thresh 6).

## Evidence lines (selected, all values)

- U3-P1039-s1: enc7991 ns24000 verdict S(d12,new,0x2a,L12) ties[12,40]
  tc5. U3-P1040-s1: enc8000 ns24000 verdict S(d40,new,0xea,L12) tc4.
  1B edge, N2K-16K identical (U3d).
- U3c-P1000-isl1..8: 8/8 enc7991 S(d12,0x2a). U3c-P1188-isl1..8: 8/8
  enc8000 S(d40,0xea). Island-stable, position wins.
- U3-mod: P992 take m16=0, P1040 skip m16=0 (same, dead); P1024 take m256=0,
  P1280 skip m256=0 (same, dead); Qmod16 (4,8) take 992 + skip 1040 (same,
  dead).
- U1a-K5-s1: enc8006 RAW. U1a-K6-s1: enc7897 ns24000 S(d12,0xe4,L6) tc6.
  Thresh K6 P1000/d12.
- U1b-P200-K3: enc7888 S(d8,0xe1,L3). U1b-P200-K2: enc7892 LIT. Thresh K3
  @P200 (width <=3).
- U1b-P800-K5: enc7886 LIT. U1b-P800-K6: enc7883 S(d8,0xe4,L6). Thresh K6
  @P800. P600/P1500 all RAW (missed). P400 6/6 FAIL tot14 enc7913
  (NEED-CAP).
- U1-d256-K6: enc7897 ns29000 S(d256,0xe4,L6). Thresh 6 (like d12). Range
  >=256.
- U6-d1024-P2000-K12: enc7887 ns26000 S(d1024,sb7,0xea,L12). K20: enc7879
  S(0xf2). Range >=1024 L12+. K3-8 RAW (helpers missed, inconclusive short).
  d512 P2000 K12 RAW (nearer missed, farther hit -> state).
- U2a-gap0: enc7864 ns26000 S(d28,0x2a,L12) tc9 (second-near). gap1:
  enc7864 S(d13,0x6a) (near). Thresh 0. gap4: S(d16,rep0,0xc7).
- U2b-N3: enc7873 S(d12) tc8. N4: enc7864 S(d28) tc9. N5: enc7855 S(d28)
  tc10. N6: enc7846 S(d28) tc11. ns 25-27us flat (no penalty).
- U2d-N300-N9: enc233 ns8000 S(d28,0x2a) tc11 (second-near to N9). N10:
  enc225 HUFFMAN. Base9-N7: enc7858 S(d25,0x27,L9) tc12 (second-near L9
  gap0).
- U2c-Q0-8: enc7867 S(d12,0x26,L8) lms[8,12,12,12] (near wins shorter,
  gap4). Q1-8: enc7866 S(d12,0x2a,L12) lms[12,8,12,12] (near wins longer).
- U5-P1000-zeros-s1: enc6912 S(d12,0x2a) tc9 (take stable). P1188-rand-s1:
  enc7895 S(d40,0xea) tc6 (skip). P1188-zeros-s1: enc6728 S(d12,0x2a) tc9
  (flips via backward Q-1=0). 2/2 each.
- U5-multi-P50000: enc99926 ns280000 S(d12,0x2a) tc8 nb3 off847. P50188:
  enc99923 S(d12) off1035. Both take, inconclusive.
- U4-P5000-d4-L20-s1: enc7880 ns26000 S(d12,0xf2,L20) qmod[4,0,12,8,4]
  max12. d8-40-L12-s1: enc7888 S(d40,0xea) qmod[0,0] tie larger. 6/6 fit
  max(Qmod16). Isl1-4: 4/4 S(d12) stable.
- U4-P1000-short-s1: enc7870 COVER d4 L28@984. P3000-short-s1: enc7887
  COVER d12 L19@2993. Need stronger guards.
- U7b-rep1-L2-P1000: enc7878 ns27000 LIT (P in lit [865,1064), next 1064
  d8) priors S(d10/d20/d30). No natural rep1 L2.
- U9-P5000-t3: tb0xff lit1864 L64 lens ff45070000(lit)+1f(len). t4 0xc7
  lit136 L64 lens 85+37. Replay byte-exact (S d40 7884). Order lit-first.
  CLOSED.
- U10-P1284-s1: enc8006 RAW (0 helpers). P1285-s1: enc7904 LIT (3/4 helpers:
  1349 S8,1413 S8,7200 S8,7000 -) P in lit [1,1287). P1287-s1: enc7882 S(d12)
  (4/4 helpers + P). Counts closed.
- Timing: U2b N2-6 ns 26/26/26/25/26us flat (+0-4%, collisions 2x-3x, time
  flat = single-probe/early-exit). N300 N7-9 ns 7-8us flat.

## Files

- `qh2.c`, `qh2`, `q2lib.py`, `run_smoke.py`, `dbg1.py`, `run_u3.py`,
  `run_u1u6.py`, `run_u2.py`, `run_u2b.py`, `run_u5.py`, `run_u4.py`,
  `run_u7u10.py`.
- `U3-skip.csv`, `U1U6-hash.csv`, `U2-slot.csv`, `U5-lazy.csv`,
  `U4-first.csv`.
- `logs/`: U3/U1U6/U2/U2b/U5/U4/U7U10 (.log + .checkpoint.jsonl), smoke.
- `inputs/*.bin` (all inputs), `out/*.lz` (all outputs).

## Unresolved (what would close each BOUNDED)

- U1: hash family (static lane or 8B collision search via interference
  timing); P400 tot14 (cap 2^16=64K combos or lane parse); long 8B proof
  (K8 missed @d1024 P2000, need K9-11? Or diff P? Or ...?).
- U2: cap beyond N9 (0-helper N300 test (tc=N+1, N10 tc11 maybe RAW?) or
  lane parse HUFFMAN N>=10); chain order (oldest/newest/MRU dead, winner
  second-newest touching, newest gap>=1, no model fits all? Need ...?).
- U3: skip formula (hash-state model? Static? Multi-block separation? All
  =P here (single block, sequential). Mod/N/island dead, filler marginal,
  prior Q1-Q2 (take t1 vs skip t0) interaction?).
- U4: fresh periodic other P (stronger guards breaking each Q? Shorter
  region still covered (L12 C). Need ...?); clean P1300 regime diff
  (first-match vs subsequent? Prior found t1 vs unfound t0?).
- U5: multi-block opposite (absolute skip + block-off take? Force split
  exact? Budget control hard black-box); insert vs match vs occupancy
  (P1000 stable, P1188 flips via backward, interaction, not simple?).
- U6: short L6 @d1024 (COMP to isolate LIT vs S? Helpers found with K12
  (S), missed with K6 (RAW). Need helpers found with K6 (more helpers?
  Diff P? P2000 K12 S, K6 RAW. P...?)? d512 missed (state, not range? Q
  pos/content? Same bytes diff pos -> position)).
- U7: rep2/3 L2 (likely LIT, 1 test rep1 L2 LIT, need 2/3? Or proof never
  natural (parser 9, S3.9.c)?).
- U8: lane parse (S3.3-3.6, 8-lane, index, batching, pads).
- U10: formula = U3 hash-state (counts closed, mechanism discovery-count +
  P-state).
- U11: second Apple build (other lane target, R3.41, do NOT fetch here).
