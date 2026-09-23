# GAP07B34 PREDICTIONS DECK — committed BEFORE probes run
Style: terse fragments. Depth max. Checkpoint often.
Committed: 2026-09-16 pre-probe. Path: tmp/gap07b34/PREDICTIONS.md
Wall: cleanroom-re. Inputs: KICKOFF + 03 + 02§S1-S5 (L1-1001) + 10§10.2 + GAPTABLE.md only.
Tools: own dlopen /usr/lib/libcompression.dylib + own block parser (S2.8). No other reads.

## Operational defs (ours, self-consistent; upstream CRs unread)
- gen(P,TOTAL,seed,prefix=0): base=P bytes LCG(seed); tail=repeat(base) to TOTAL-prefix;
  head=rand(prefix,LCG(seed^0x9e37)); input=head+tail. P=0 → pure rand(TOTAL,seed).
- LCG: x=(1103515245*x+12345)&0x7fffffff; byte=(x>>16)&0xff. seed0 base[0..]=deterministic.
- E05 default selector 0xE05 unless noted. E00=0xE00.
- enc=encode len; nB=block count (excl END); B1=block0 decoded_size; eB1=block0 enc len;
  modes=footer flags unpack; tok/lit/len/dist counts block0; take=tok/B1;
  m(P)=enc(P,TOTAL=65536,seed0,E05)/65536; C(P)=enc(P,TOTAL=32768,seed,E05);
  MOK=decode len==TOTAL && memcmp==0.
- Parser: S2.8 walk; reject tag 0x02-0xFE; C1-C7 checks; footer u16le×5.
- Transcripts: waves/B3.log, waves/B4.log; per-cell bytes in CSV.

## Global preds (all cells)
- G1: MOK pass every cell. Decode len==TOTAL exactly.
- G2: END 0xFF final byte, walk exact, sum decoded_size==TOTAL.
- G3: No tag 0x02-0xFE emitted. No reserved flags[15:12] set.
- G4: E05 determinism: re-encode same input → identical bytes (spot-check 10 cells).

## B3: lattice-origin + m(P) map — 48 cells
### B3a P-dense × TOTAL=65536 × seed0 (P=1..32) — 32 cells B3-001..032
- Pred m(P): P1-8: enc 40..400, nB 1..2, B1 32768..65536, take<0.002, modes lit REPEAT/HUFFMAN.
- P9-16: enc 300..900, nB 2, B1 22000..48000, take 0.002..0.01.
- P17-32: enc 600..1800, nB 2..3, B1 15000..35000, take 0.005..0.02.
- Lattice-origin pred: B1(P) monotone decreasing in P for P=1..32 (larger P → shorter B1).
- Per-cell enc pred (seed0,TOTAL=65536,E05):
  P1:60 P2:80 P3:110 P4:130 P5:160 P6:190 P7:220 P8:260 P9:320 P10:360 P11:400 P12:440
  P13:480 P14:520 P15:560 P16:600 P17:680 P18:740 P19:800 P20:860 P21:920 P22:980
  P23:1040 P24:1100 P25:1160 P26:1220 P27:1280 P28:1340 P29:1400 P30:1460 P31:1520 P32:1580
  Tolerance ±60% (order-of-magnitude deck; fit after).
- nB pred: P1-8:1; P9-24:2; P25-32:2. B1 pred: P1:65536 P2:65536 P4:65536 P8:48000 P16:32000 P32:22000 (±40%).

### B3b P-sparse large × TOTAL=65536 seed0 — 8 cells B3-033..040
- B3-033 P64: enc 2200 nB2 B1 22000 take 0.02
- B3-034 P256: enc 4500 nB2 B1 18000 take 0.04
- B3-035 P1024: enc 9000 nB3 B1 14000 take 0.06
- B3-036 P2048: enc 14000 nB3 B1 12000 take 0.08
- B3-037 P2958 GLITCH: enc 16000±8000 nB3 B1 9500..22000; pred: NO anomaly vs interp P2048-P4096 (±30%); if glitch exists → enc spike >2× interp OR B1 dip <8000. Record verdict.
- B3-038 P4096: enc 19000 nB3 B1 11000
- B3-039 P5000-m: enc 21000 nB3-4 B1 9500..14000; m=0.32±0.12
- B3-040 P8192: enc 26000 nB4 B1 9500 take 0.10
- Tol ±50%. MOK all.

### B3c TOTAL × seed matrix (P fixed) — 4 cells B3-041..044
- B3-041 P8 TOTAL16384 seed0: enc 120 nB1 B1 16384
- B3-042 P8 TOTAL16384 seed1: enc 120±40 nB1 (seed-invariant ±35% for periodic-compressible)
- B3-043 P64 TOTAL131072 seed0: enc 4400 nB3-5
- B3-044 P64 TOTAL131072 seed2: enc=±20% of 043 (seed weak effect)

### B3d TOTAL-32K/64K extension + replay-overrun guard — 4 cells B3-045..048
- B3-045 P64 TOTAL32704: enc ~1100 nB1-2
- B3-046 P64 TOTAL32768: enc ~1120 nB1-2; pred: no step at 32K (Δ<10% vs 045/047)
- B3-047 P64 TOTAL32832: enc ~1140
- B3-048 P64 TOTAL65536 vs 65600: second TOTAL=65600 enc +0..40B linear; replay-overrun guard: decode dst=TOTAL exactly → MOK; dst=TOTAL-1 → ret=TOTAL-1 prefix-correct (S4.5); dst=TOTAL+64 → ret=TOTAL, bytes beyond untouched.
- Pred: smooth linear, no 32K/64K step. 64K±64 Δenc<2%.

## m(P) formula pred (fit after B3)
- Pred form: m(P)=a+b*log2(P+1)+c*P/65536, a≈0.001,b≈0.008,c≈0.35 for seed0 TOTAL64K E05.
- Alt if linear: m(P)=0.002+0.000038*P (P≤8192). Decide by R²; report both.
- Lattice-origin pred: B1(P)≈min(65536, K/(1+q*P)), K≈65536,q≈0.0006. Origin (P→0) → single-block full-TOTAL.

## B4: prefix(P)/C(P) + edges — 48 cells
### B4a prefix(P) dense P=64 TOTAL=65536 seed0 — 12 cells B4-001..012
- prefix L in [0,8,16,24,32,40,41,42,48,64,128,256]
- Pred: enc(L)=enc(0)+L*0.95±0.15 (incompressible head adds ~1B/B until head forces extra block).
- enc(0)=2200 (from B3-033). enc(8)=2208 enc(16)=2215 enc(24)=2223 enc(32)=2230 enc(40)=2238
  enc(41)=2239 enc(42)=2240 enc(48)=2246 enc(64)=2261 enc(128)=2322 enc(256)=2444. Tol ±400.
- B1 pred: flat 22000±4000 for L≤256 (head small vs budget). nB=2.
- boundary-41 pred: NO discontinuity at 41 (Δ41-40 and 42-41 both <30B, <2%).

### B4b C(P)-seeds — 8 cells B4-013..020
- (P,seed): (8,1)(8,2)(64,1)(64,2)(512,1)(512,3)(2048,1)(2048,4) TOTAL=32768 E05.
- Pred C(P): P8: 140±60; P64: 1150±350; P512: 2800±800; P2048: 7500±2000.
- Seed spread pred: max-min per P <25% (take-rate seed-invariant; base randomness washes).

### B4c onset P0..10 TOTAL=16384 seed0 — 11 cells B4-021..031
- P0(rand): enc≈16384+6 RAW single-block (incompressible → fallback single raw). nB=1(raw). Pred raw.
- P1: enc 50 nB1 COMP. P2:70 P3:95 P4:110 P5:135 P6:155 P7:175 P8:200 P9:260 P10:300. All COMP nB1.
- Onset pred: sharp RAW→COMP between P0 and P1; P1..10 monotone increasing enc; no step at min-match 9 in enc (S3.9.b/c: decoder min2, encoder min9 affects take not enc-step; take dips at P≥9 <15%).

### B4d boundary-41 scope — 5 cells B4-032..036
- B4-032: TOTAL=41 P4 seed0: pred single raw (41B too small? or COMP? S2.9: no fixed; C6: footer+10<41 → COMP possible if enc<41. 'A'-like periodic P4 41B → COMP enc ~20 nB1). Pred COMP enc 18..30.
- B4-033: TOTAL=41 P0(rand): pred RAW (incompressible tiny → raw 47B).
- B4-034: prefix=41 P64 TOTAL=4096: pred enc≈B4 baseline scaled +41; no special.
- B4-035: P41 TOTAL=16384: enc≈900±400 (interp P32-P64); no 41-anomaly.
- B4-036: P64 TOTAL=41*256=10496: pred smooth; S-mod-10 cross-check (10496 mod10=6).

### B4e S-mod-10 full map — 10 cells B4-037..046? fold to 6 + take-rate 4
- Actually 6 cells B4-037..042: TOTAL=64000+m m=0..5 + 8000+m m=6..9 split:
- B4-037 TOTAL64000 P64: enc E0 baseline
- B4-038 TOTAL64001: E0+0..2B
- B4-039 TOTAL64002: E0+0..3B
- B4-040 TOTAL8006 P64: F baseline+6
- B4-041 TOTAL8007: +0..2B vs 8006
- B4-042 TOTAL8009: +0..4B vs 8006
- Pred: flat mod (slope 0.02..0.06 B/B for compressible P64; Δ per +1B TOTAL <3B). No mod-10 pattern (ANOVA flat).

### B4f take-rate — 4 cells B4-043..046 (reuse B3a byte counts + dedicated)
- B4-043 P8 TOTAL64K: take 0.0005..0.003
- B4-044 P64 TOTAL64K: take 0.008..0.035
- B4-045 P1024 TOTAL64K: take 0.03..0.09
- B4-046 P0 TOTAL16K (RAW): take N/A (raw block, no tokens). If COMP attempted then rejected → raw.
- Pred: take monotone ↑ with P.

### B4g E00-COMP threshold — 6 cells B4-047..052
- E00 (level0 literals-only) on 'A'×n + P8-periodic:
- B4-047 n=10 'A': pred RAW (overhead 6 → 16B raw; COMP min ~19B? → raw wins)
- B4-048 n=22 'A': pred COMP (KICKOFF thresh n≥22 COMP at E05; E00 REPEAT-lit still pays → COMP enc ~19..22)
- B4-049 n=64 'A' E00: COMP enc ~20..24
- B4-050 n=64 P8 E00: COMP enc ~40..80 (HUFFMAN/REPEAT lits, no matches; still <64)
- B4-051 n=64 P0 E00: RAW (random lits Huffman ≥8×count → RAW fallback per S5.5-test4; whole-input raw 70B)
- B4-052 n=1024 P64 E00 vs E05: E00 enc 400..900; E05 enc 150..350; ratio E00/E05 2..4×.
- Pred thresh: E00 'A'×n flips RAW→COMP at n=12..22.

### B4h P7000-pre17 growth — 3 cells B4-053..055 (count toward 80+; total now 96)
- P7000 TOTAL32768 seed0 prefix 0/8/17:
- B4-053 pre0: enc 10500±3000 nB3-4
- B4-054 pre8: +8±10B vs 053
- B4-055 pre17: +17±15B vs 053 (linear, no pre17 kink)

### B4i P+prefix-ln7 — 3 cells B4-056..058
- (P=7,prefix=7,TOTAL=16384)(P=14,prefix=7)(P=28,prefix=7) seed0:
- B4-056: enc 200±120
- B4-057: enc 320±150
- B4-058: enc 560±250
- Pred: enc ↑ with P, prefix7 adds 7±8B vs prefix0 analogs.

## Cell count
- B3: 32+8+4+4=48. B4: 12+8+11+5+6+4+6+3+3=58. Total 106 ≥80. Waves: B3 then B4.
- Every cell: E05 unless noted; decode+MOK; block walk; transcript line.

## Fit commitments
- Fit m(P) on B3a+B3b (TOTAL64K seed0): report a,b,c + R² + residuals + glitch verdict P2958.
- Fit prefix(L) on B4a: enc(L)=enc0+k*L; report k±CI + 41-discontinuity test.
- Fit C(P) seed spread: per-P mean±range.
- Take-rate vs P: log-lin fit.
- E00 thresh: exact n* via bisection 10..22 if deck bracketing holds, else extend.

## Falsification rules
- m(P) monotone-violating (>2 inversions) → lattice-origin pred fails; report, keep data.
- Any MOK fail → STOP wave, record bytes, continue after triage (decoder bug vs harness bug).
- 41-discontinuity (|Δ|>100B at 40→41→42 isolated) → boundary-41 real; expand ±10 sweep.
- S-mod-10 pattern (range>15B across mods at fixed magnitude) → real; expand full 0..9×3 mags.
- P2958 |resid|>2×RMSE → glitch CONFIRMED; expand P±64 dense ×3 TOTALs.
