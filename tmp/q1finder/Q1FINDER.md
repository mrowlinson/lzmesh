# Q1FINDER — finder-mechanism reverser (AM3C U1)

Style: terse fragments. Numbers first. Every cell token+ns+verdict in logs/CSVs.
Scope: black-box Apple codec only (`compression_encode_buffer` via dlopen
`/usr/lib/libcompression.dylib`). No LZMESH-impl reads. All artifacts local
`tmp/q1finder/`.

## Provenance

- Harness: `qh.c` (dlopen CLI, no Apple headers, manual dlsym). Built
  `xcrun clang -O2 -o qh qh.c -ldl`. `loaded_via=/usr/lib/libcompression.dylib`.
- Host: macOS 27.0 arm64. `dec_scratch(E05)=65536`, `enc_scratch(E05)=1388428`.
- Positive controls byte-exact: empty->`ff`; `A`->`00 01 00 00 00 41 ff`
  (sha `12350ded0afb8066`, matches ENCPERF census); `enc_scratch`/`dec_scratch`
  match AM3/ENCPERF.
- Parser `parse.py` (S2 walk/footer/byte-region + S3.9/3.10/3.11/3.12 + S4.1
  from allowed Part A windows 1-1001 only) + brute-force suffix combos
  (cap 2^12) + byte-exact replay verify (lits + matches vs input).
  RAW/REPEAT tok/len/dsym only. HUFFMAN tok/len/dsym -> mark HUFFMAN, no solve.
- Builder `build.py` (own design): seeded filler + planted equalities + guards
  + post-P 2x d8L16 helpers + optional big L64 helpers. Clean window L<=d1
  disjoint; periodic builder for (e) with period-d1 islands.
- Cells: ~1200. ACCEPT all. Roundtrip all match=1. Solved all RAW
  (byte-exact verify). HUFFMAN only in C N>=8 (many tokens). RAW-fallback
  many (marginal economics, still ACCEPT+RT). REJECT 0.
- Logs: `logs/` (per-cell lines + CHECKPOINT per grid row). Matrices:
  `A*.csv` + `logs/*.log` (every cell enc/ns/verdict/ties/token).
  Inputs/outputs: `inputs/*.bin`, `out/*.lz`.

## Headline verdicts

- (a) Q1 take/skip reproduced solid. Canonical (12,40,12): P200/N300 take
  136/136 (0x2a t1); P1000/N8000 take 135/136 +1 cover; P5000/N8000 skip window
  P4994-5001 63/64 skip (0xea t0) + RAW/LIT outside, 0 take. P188 take vs
  P1188 skip reproduced 4/4 each (see f). Seed-insensitive for take/skip
  (8/8 per P); seed-sensitive only for RAW/LIT marginality (11/136 scattered).
  Pos ±8: take bands solid 17/17 rows; skip bands solid; edges sharp 1B.
- (b) Hash-width: single-candidate thresholds P-dependent, non-monotonic.
  P200/d8: L3 found (S 0xe1). P400: L4+ found, L3 LIT. P600: all LIT to L6.
  P800/1000: L6+ found (0xe4+), L3-5 LIT. P1500: all LIT. d12/64/256 at P1000:
  threshold K=6 (LIT<=5, S>=6, tokens 0xe4-0xea, ns 36-39us). d8 same K=6.
  2/3/4B prefix collisions: K<=5 LIT (unfound or uneconomical); K>=6 S.
  Emission vs discovery confounded by cost (L3-5 gain negative at far d).
  Short-hash exists (L3 found at P200) but range/P-limited. Width <=3 at P200,
  >=6 at P1000. No single width; state-dependent.
- (c) Slot-count: N colliding L12 at P1000 (d12+16i): N=2 S(d12 t1); N=3
  S(d12 t2); N=4/5/6 S(d28 t3/t4/t5) second-near wins, near unfound.
  N>=8 HUFFMAN (tc>10). Gap test (base100, gap88): N=4 S(d100) near wins.
  Touching (Q0+L==P) required for second-near effect. Chain-length + adjacency
  interaction, not simple cap. Oldest-3/newest-3/single-MRU all DEAD (predict
  wrong for N=5 or gap). Timing flat 39-41us N=2..6, no chain penalty.
- (d) Timing: no chain walk. C N=2..6 ns flat 39-41us (collisions 2x-3x, time
  +0-5%). D fixed-count forcing FAILED (8B collisions imply L8 emission,
  tokens differ: rand 7909B/36us vs collide8 1052B/40us N8000; rand
  63919B/105us vs collide8 8020B/141us N64K). ENCPERF crowd (more=faster)
  + C flat = single-probe/early-exit, cost=lookup count + lazy gating.
  E09/E05 not re-tested here (see ENCPERF 4.3x K1 vs 1.34x rand).
- (e) First-match picks re-derived exact (seed-insensitive 2/2, t0, ns 39-42us):
  d12-of-{4,8,12,16,20} L20 (0xf2); d40-of-{8,40} L12 (0xea); d40-of-{8,32,40}
  L20/12/20 (0xf2, longest wins); d32-of-5way L32 (0xfe); d20-of-{4,20} L12
  (0xea); d12-of-5way L16 (0xee). All L equal except L20 case (d32 L12
  shorter, loses). Rule: longest wins; tie-break max(Q mod 16), tie larger d.
  Fits 6/6 periodic. Fails clean P1300 take (max d40, winner d12) — first-match
  vs subsequent regimes differ. Min-dist/min-pos/min-cost all DEAD (predict
  d4/d8/d8, observe d12/d32/d40).
- (f) Absolute-state diff (188-take vs 1188-skip): same relative (d12/40 L12,
  ties [12,40], fresh, island same seed), different absolute P.
  P188: S(d12,0x2a,t1) tc5 (t0=Q1-Q2 d28 L12 found). P1188: S(d40,0xea,t0)
  tc4 (Q1-Q2 unfound). Diff: prior Q1-Q2 discovery + contest winner + t0/t1 +
  enc 7987 vs 8000 (9B vs 6B saved). N-independent (2000/4000/8000/16000
  identical verdicts/tokens at 1039/1040/1282/1287). Edges sharp 1B: take
  1020-1039 -> skip 1040; skip 1280-1282 -> RAW 1283-1285 -> LIT 1286 ->
  take 1287+. Bands 100-4000: take 100-1020, skip 1060-1260, take 1300-1780,
  skip 1860-2020, RAW 2060-2300, skip 2340-2540, RAW 2580-2820, mixed
  2860-3060, RAW 3100-3300, mixed 3340-3580, RAW 3620+. Widths 160-480,
  spacing ~240-280, no mod 256/512/1024 period. Pos mod16: P188 mod12 take,
  P1188 mod4 skip, P1040 mod0 skip, P1300 mod4 take — mod16 alone DEAD
  (same mod4 take and skip). Hash-chain state (prior inserts P) + block
  offset (=P, single block) both =P, inseparable here. Filler-seed secondary
  (marginal only).

## Token-byte catalog (winners)

- Clean take t1 (lit0): `0x2a`(m12) `0xa8`(m10) `0x69`(m11). Take t0 (lit escape):
  `0xea`(m12) `0xe8`(m10). Skip t0: `0xea`(m12) `0xf2`(m20) `0xfe`(m32).
  Short: `0xe1`(m3) `0xe2`(m4) `0xe3`(m5) `0xe4`(m6) `0xe5`(m7) `0xe6`(m8).
- Inter-copy: `0xea`(new d16/d28) `0xc7`(rep0 d16/d8, escape) `0xee`(new d8 L16).
  Terminator: `0xc0`(rep0 m2, eff0 at block end).
- Dist syms: `0x0b`(d12 s1) `0x13`(d28? s2) `0x17`(d40 s2) `0x07`(d8 s0)
  `0x0f`(d16 s1). Suffix solved via byte-exact (no lane parse).
- Modes: all solved cells flags `0x0000` (all RAW). HUFFMAN only C N>=8
  (tc 10+, lits Huffman? Actually tok Huffman -> unsolved).

## Method notes (reproduce)

- `run_cell.py`: build_contest(N,P,d1,d2,L,seed) + qh encode + walk/footer/
  byte-region + suffix brute-force + replay + byte-verify + classify(P).
  Freshness via [P-80,P) scan; ties9 via lmax per d.
- `run_grid.py`: P0±8 x 8 seeds, CHECKPOINT per P to `logs/*.checkpoint.jsonl`
  + `.csv` matrix. Trials 7 (ns min/med).
- Guards: Q-1!=P-1, Q+L!=P+L (touching L==d handled: tweak P+L not island).
  Helpers: post-P 2x d8L16 (gap64, step64; N300 fits 1) + optional big L64
  at 2000/2200 or 3000/3200 or 7000/7200 to force COMP.
- Partial builder (b): far full L12 at Q2/P, near K at Q1 + guard at Q1+K.
  Single builder (b3): one candidate d/K + guards + helpers.
  N-builder (c): dists base+16i, all L12, guards each.
  Periodic builder (e): base d1 bytes repeated to L, plant Q1/Q2/P + edge
  guards breaking period.
- Timing: qh min/med/mean/max over trials (1 warmup + N timed, CLOCK_MONOTONIC).
  Box shared, small-input ns stable ±10% (36-42us N8000, 18-21us N300).
  Large (64K) noisier (±30%, see D med vs min).

## Unresolved list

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

## Verdict matrices (summary; full per-cell in logs/CSVs)

Legend: take=S(d12), skip=S(d40), cover=C@, lit=LIT, raw=INSIDE-RAW.
ns=min. enc=out bytes. ties9 in brackets.

### (a) A1 N300 P200±8 (136 cells, all take)

- P192-208 x s1-8: 136/136 S(d12,new,0x2a,L12,t1). enc 294-296 (P shifts
  lit/run lengths ±2B). ns 18-21us. ties [12,40] all. fresh all.
  Full: `A1-N300-P200.csv` + `logs/A1-N300-P200.log` (17 CHECKPOINTs).

### (a) A2 N8000 P1000±8 (136 cells, 135 take +1 cover)

- P992-1008 x s1-8: 135 S(d12,0x2a,t1) enc 7991 ns 35-40us; 1 C@985(L13,d28)
  (P997 s1, guard accident L13 cover). 0 skip. Full: `A2*.csv/log`.

### (a) A3 N8000 P5000±8 (136 cells, 0 take, 63 skip, 65 raw, 8 lit)

- P4992: 8 raw (8006). P4993: 8 lit(t0) (8001). P4994-5001: 63 skip
  (0xea t0, 8000) +1 raw (P4995 s6). P5002-5008: 56 raw (8006).
  ns 36-40us. ties [12,40] all. Full: `A3*.csv/log`.

### (a) A4 N8000 P188±8 (136 cells, 135 take +1 cover)

- 135 S(d12,0x2a,t1) enc 7987 ns 35-38us; 1 C@176(L13,d28) (guard accident).
  Full: `A4*.csv/log`.

### (a) A5 N8000 P1188±8 (136 cells, 125 skip +11 raw, 0 take)

- P1180-1196: skip 6-8 per P (0xea t0, 8000, ns 36-38us) + raw 0-2 per P
  scattered (seed-marginal). Full: `A5*.csv/log`.

### (a) SWEEP-P N8000 P200-6000 step200 +188/1188 (132 cells, 4 seeds each)

- Take: 188,200,400,600(t0),1000,1400,1600,1800,3000. Skip: 1188,1200,2000,
  2400,5000. Mixed: 800 (3 take +1 raw). Lit: 3600. Raw: 2200,2600,2800,
  3200,3400,3800-4800,5200-6000. All 4/4 per P except 800. Full:
  `logs/SWEEP-P.log`.

### (b) B N300 P200 K=2..12 (44 cells, RAW vs COMP confounded)

- K2-9: 32/32 raw (306). K10: 4 S(d12,0xa8,L10,t1) (300). K11: 4 S(d12,0x69)
  (298). K12: 4 S(d12,0x2a) (296). ns 18-20us. Helpers weak (1x L16).
  Full: `logs/B-hashwidth.log` (11 CHECKPOINTs).

### (b) B2 N8000 P1000 +big helpers K=2..12 (44 cells, COMP all)

- K2-5: 16 S(d40,0xea,t0) (7884). K6-9: 16 S(d40,0xea,t1) (7882-7879,
  t0=Q1-Q2 short L6-9). K10: 4 S(d12,0xa8,t1) (7879). K11: 4 S(d12,0x69)
  (7877). K12: 4 S(d12,0x2a) (7875). ns 37-47us (1 outlier 92us K9 s2).
  Full: `logs/B2-hashwidth.log`.

### (b) B3 single-candidate d12/64/256 K2-12 P1000 (60 cells) + d4/8 (20) + Pdep (28)

- d12/64/256: K2-5 lit(t0) (7909); K6-9 S(0xe4-0xe7,t0) (7888); K10/12
  S(0xe8/0xea) (7884). ns 36-39us. d1024 OOB (need P>1024).
- d8: K2-5 lit, K6 S (same K=6). d4: K2-6 lit (lmax capped 4 for K5-6 due
  to overlap? d4 L5-6 with L>d? Plant OOB? Actually lmax 4, guards limit?
  Periodic overlap, not clean — ignore d4 K5-6).
- Pdep d8: P200 K3-6 S; P400 K3 lit, K4-6 S; P600 all lit; P800 K6 S;
  P1000 K6 S; P1500 all lit; P2000 raw (helper-count artifact).
  Full: `logs/B3-single.log`, `B3-smallD.log`, `B3-Pdep.log`.

### (c) C N-colliding P1000 (16 cells + gap 4)

- N2 S(d12 t1, 7875). N3 S(d12 t2, 7866). N4 S(d28 t3, 7857). N5 S(d28 t4,
  7848). N6 S(d28 t5, 7839). N8/12/16 HUFFMAN (7824/7779/7746). ns 39-41us
  flat (N2-6). Gap base100 N3/N4 both S(d100) near wins. Full:
  `logs/C-slotcount.log`.

### (d) D timing rand vs collide8 (12 cells)

- N8000: rand 7909B 36-37us (3/3); collide8 1052B 40us (3/3, +11%, tokens
  differ 2 vs ~888, Huffman). N64K: rand 63919B 105-107us; collide8 8020B
  141us (+34%). Means noisy (box load, max 168-805us). Fixed-count FAILED
  (see headline). Full: `logs/D-timing.log`.

### (e) E periodic P5000 (12 cells) + Ep P1000-6000 (12)

- E: (4,20,20)->d12 (0xf2, 7876); (8,40,12)->d40 (0xea, 7884);
  (8,40,20)->d40 (0xf2, 7876, d32 L12 loses); (8,40,32)->d32 (0xfe, 7868);
  (4,20,12)->d20 (0xea, 7884); (4,20,16)->d12 (0xee, 7884). All t0, ns
  39-42us, 2/2 seeds, ties as listed.
- Ep: P1000/2000/3000/4000 covered (C d4/d8/d12/d16); P5000 fresh (above);
  P6000 LIT or covered. First-match only at P5000 (prior unfound).
  Full: `logs/E-firstmatch.log`.

### (f) F bands/edges/N-dependence (26+42+98+16 cells)

- Bands 1000-1500 step20: take 1000-1020, skip 1040-1280, take 1300-1500.
- Edges 1B: 1020-1039 take t1 -> 1040 skip t0; 1280-1282 skip -> 1283-1285
  raw -> 1286 lit -> 1287+ take t0.
- N 2K/4K/8K/16K at 1039/1040/1282/1287: identical verdicts/tokens (size DEAD).
- Fullbands 100-4000 step40: take 100-1020, skip 1060-1260, take 1300-1780,
  raw/skip/mixed/RAW bands to 4000 (see log). Full: `logs/F-*.log`.

## Evidence lines (selected, all values)

- A1-P200-s1: enc296 ns19000 verdict S(d12,new,0x2a,L12,t1) ties[12,40]
  (representative 136/136 take; full CSV).
- A3-P5000-s1: enc8000 ns37000 verdict S(d40,new,0xea,L12,t0) ties[12,40]
  (representative 63 skip; full CSV).
- SWEEP-P188-s1: enc7987 verdict S(d12,0x2a,t1). SWEEP-P1188-s1: enc8000
  verdict S(d40,0xea,t0). Same seed1, same island seed, N8000.
- B2-K9-s1: enc7879 ns39000 verdict S(d40,0xea,L12,t1) l1=9 l2=12.
  B2-K10-s1: enc7879 verdict S(d12,0xa8,L10,t1). Threshold K10 (near wins).
- B3-d12-K5-s1: enc7909 verdict LIT(t0). B3-d12-K6-s1: enc7888 verdict
  S(d12,0xe4,L6,t0). Threshold K6.
- B3P-P200-K3: enc7887 verdict S(d8,0xe1,L3,t0). B3P-P400-K3: lit. P-dependent.
- C-N3-s1: enc7866 verdict S(d12,t2). C-N4-s1: enc7857 verdict S(d28,t3).
  N=4 flips to second-near (touching). Gap base100 N4: S(d100) near wins.
- D-N8000-rand-s1: enc7909 min36000 med37000. D-N8000-collide8-s1: enc1052
  min40000 med42000. Tokens differ, no chain inference (see unresolved).
- E-d4-20-L20-s1: enc7876 ns39000 verdict S(d12,0xf2,L20,t0) ties[4,8,12,16,20]
  L all 20. E-d8-40-L32-s1: enc7868 verdict S(d32,0xfe,L32,t0) ties5 L all 32.
- F-PE1039: enc7991 verdict S(d12,t1). F-PE1040: enc8000 verdict S(d40,t0).
  1B edge. N2K-16K identical.

## Files

- `qh.c`, `qh`, `parse.py`, `build.py`, `run_cell.py`, `run_grid.py`,
  `sweep_P.py`, `run_b.py`, `run_b2.py`, `run_b3.py`, `run_c.py`, `run_d.py`,
  `run_e.py`.
- `A1-N300-P200.csv`, `A2-N8000-P1000.csv`, `A3-N8000-P5000.csv`,
  `A4-N8000-P188.csv`, `A5-N8000-P1188.csv`.
- `logs/`: A1/A2/A3/A4/A5 (.log + .checkpoint.jsonl), B/B2/B3/B3s/B3P,
  C, D, E, F-bands/F-edges/F-fullbands, SWEEP-P.
- `inputs/*.bin` (all inputs), `out/*.lz` (all outputs).
