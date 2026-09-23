# U34-Q27-LOG (probe hunter, DEF-2 falsification round 27)

Wall: read Q26-log + SPECFINAL-v3 + MAILBOX tail only; oq black-box
(docstring + signatures + trial runs, source never read); zero
port/evidence/main-LZMESH contact; writes q27/ + this file only; no commits.

## 0. Verdict up front

- Row (a) HOLDS: 630 fresh e01 encodes, 630/630 rt-ok, 513
  TRUE-parsed single-HUF dc0; emit path tc<=2 = 483/483 cells clean
  (473 listed-exact + 3391 unlisted-zero, 0 miss). Breaking vector: NONE.
- Adversarial classes x3 each: ODD (f0/f1/f2 u127n1771) PASS,
  BND lastL9 (f529/f2009/f2039/f2054 incl (9,7)+(9,4)+(9,5)+(9,6)
  exact + 7 unlisted-9 zeros) PASS, SAT (f50/f101/f6: 5/5/4 listed
  lanes, ceiling 5/8 over 483 emit cells, no 6+/8) PASS.
- Locus flat: (7,6)/(7,7) over 8 lanes (17-36/key/lane); (9,k)
  sparse (6 lanes) but exact; 6 fresh matched pairs (filed).
- lastL=10 STILL unobserved (0 lanes over 513; 0 over 2050
  combined Q25+Q26+Q27). (10,k) stays UNTESTED.
- Band/tension: 11 band cells all fit Q26 pool rule (cleans f657
  tc4nff1, f849 tc3nff1; tc>=8 19/19 smear). No tc5/7+nff1 cell
  observed — Q25-vs-Q26 tension neither confirmed nor resolved.
- Calibration: selftest T1/T2/T3 PASS (S3.3 dissection, h_skew250
  header, codec roundtrip); B-TAB reproduces on first sample;
  Kraft exact + k-gate exact all 513 cells; zero parse failures
  (117 exclusions scope-only: 50 multi-HUF, 67 dist).

## 1. Probe design

Fresh decoder decode27.py (own, from Q26-log S1 desc + SPECFINAL S3.3/
S3.5/S3.7/S3.8): COMP framing (tag+ds+bo+fo, blklen fo+10, END @fo+10),
index invert (7x ib-bit LSB-first fields, lane7 = remainder), lane0 65b
meta+bitmap, meta Kraft-32, used=8*popcount lengths round-robin i%8,
scatter ascending, main Kraft-1024, litc symbols round-robin from lane0,
shortest-first LSB->MSB match. Per lane: k=8L-C, lastL=last code
bit-length, P=LSB-first pad value. aux=block[9:bo], nff=ff-count.
Framing/footer via oq.parse_comp (black box) + own shape checks.

RNG verbatim (Q26 gap-6 fix): uniform = random.Random(300000+f),
byte=rng.randrange(u); skew = random.Random(400000+f) shuffle of
multiset (7 heavy + 37x10 light over u=44).

| Chunk | Texture | n |
|---|---|---|
| A (odd sizes) | U u127 n1771 f0-59, u129 n3999 f100-159, u43 n1777 f200-229, u45 n4001 f230-259 | 180 |
| B (boundary lastL) | U u224 n8000 f300-359, u192 n8000 f400-449, u224 n6000 f500-549 | 160 |
| C (saturation) | sk1 n1770 f600-679, U u96 n1770 f700-729, u112 n4000 f730-759 | 140 |
| D (odd skew) | sk1-odd n1771 f800-829 (6x200+1x201+37x10), n1779 f830-859 (6x200+1x209+37x10) | 60 |

Total 540 fresh e01 encodes planned (>=500 scale gate).

| E (lastL9 growers) | U u160 n1770 f2000-2029, u224 n4000 f2030-2059, u160 n4000 f2060-2089 | 90 |

Grand total 630 encodes (chunks A-E), all e01, all fresh seeds.

## 2. Sweep census

- 630/630 rt-ok (ret==n + byte-exact). 513 TRUE-parsed; 117
  scope-excluded (50 scope-multi, 67 scope-dist; zero shape/Kraft/
  k-gate/overread failures — decoder never failed in-scope).
- tc-hist: 1:444, 2:39, 3:8, 4:2, 7:1, 8:3, 9:1, 10:7, 12:1,
  13:1, 14:4, 17:1, 24:1.
- Emit (tc<=2): 483 cells, 473 listed-exact, 3391 unlisted-zero,
  0 miss. tc2: 39/39 clean (nff1 x8, nff2 x31 —
  nff-irrelevance at tc2 reconfirmed). tok-RAW (m2=0) tc2:
  f235 (U-u45n4001, nff2) all-unlisted-zero CLEAN — Q26 gap-3
  closed (Q25's 4 now +1 independent).
- Band tc3..7 (11 cells): cleans f657 (tc4 nff1 sk1), f849 (tc3
  nff1 sk1-odd); smears 9/9 all nff>=2 (incl f850 tc7 nff4).
  Pool rule tc<=2-or-(3..7-and-nff<=1): 513/513 exact.
- tc>=8: 19 cells, 19/19 smear (0 clean).
- Locus emit-path per-key lane hist (lanes 0..7):
  (7,6): 30 24 32 36 23 22 28 29 (224 total)
  (7,7): 27 36 34 25 29 31 29 32 (243 total)
  (9,4): 0 0 0 0 0 0 1 2 (3 lanes: f2039l7, f2043l6, f2054l7)
  (9,5): 0 0 0 0 0 1 0 0 (f2009l5)
  (9,6): 0 0 0 1 0 0 0 0 (f2054l3)
  (9,7): 0 0 0 0 0 0 0 1 (f529l7)
  Unlisted-9 zeros: (9,0)x1 (9,1)x2 (9,2)x3 (9,3)x1.
- Saturation: listed-count hist over 483 emit cells:
  0:214, 1:137, 2:76, 3:42, 4:12, 5:2, 6+:0. No 8/8 (or 7/8,
  6/8) cell; ceiling 5/8 (f50, f101). Consistent with ~12%
  per-lane listed rate (473/3864): E[#5/8] ~0.5, observed 2.
- lastL=10: 0 lanes over 513 (all textures incl u224n8000 x60).

## 3. Edge verdicts (x3 vectors each, full tables q27/showcase27.txt)

E-ODD odd sizes — PASS: V27-ODD f0/f1/f2 (U-u127n1771, odd u +
odd n, tc1): listed lanes exact ((7,7)->96 x4, (7,6)->32 x1),
all unlisted zero incl k=0 vacuous lanes.

E-BND boundary lastL — PASS: V27-BND97 f529 (U-u224n6000, (9,7)
->72 lane7); V27-BND95 f2009 (U-u160n1770, (9,5)->8 lane5);
V27-BND94-U93 f2039 (U-u224n4000, (9,4)->8 lane7 + unlisted
(9,3)->0 lane2); V27-BND94-96 f2054 (U-u224n4000, (9,6)->8
lane3 + (9,4)->8 lane7 + (7,6)->32 lane6). 11 lastL9 emit
cells total, every listed exact, every unlisted zero.

E-SAT lane saturation — PASS (ceiling noted): V27-SAT f50
(U-u127n1771, 5 listed), f101 (U-u129n3999, 5 listed), f6
(U-u127n1771, 4 listed). All listed exact, all unlisted zero.
No 6+/8 cell in pool — saturation beyond 5/8 unprobed, not
refuted (rate argument above; NOT a row-(a) threat).

E-LPAIR locus matched pairs — PASS (6 fresh): (7,7) lane5 f0
vs lane6 f0 / lane6 f1 / lane2 f3 / lane0 f4 / lane1 f4 /
lane3 f5 (same-key cross-lane, same P=96).

E-LAST10 lastL=10 hunt — 0 lanes (see S0). UNTESTED holds.

## 4. Falsification record

- Counterexample hunt: 483 emit cells x 8 lanes = 3864 lane
  trials, 0 row-(a) violations. Adversarial axes (odd-u, odd-n,
  odd-both, big-u big-n, skew, skew-odd, lastL9 growers) all
  conform. Verdict: HOLDS, breaking vector NONE.
- Scale stress: 630 fresh encodes (>=500 gate EXCEEDED by 26%).
- Q25-vs-Q26 tc5-7 tension: Q27 adds no tc5/7+nff1 cell either
  way (band cells: tc3 x8, tc4 x2, tc7nff4 x1). Tension STANDS
  unresolved; apply lane still must recheck Q25's 24+ tc split.

## 5. Gaps / next-hunt input

1. (9,k) locus sparse in Q27 (6 lanes over 4 keys) — per-key
   flatness for lastL9 rests on Q25+Q26 pools, not Q27 alone.
   Grower texture u224n4000 confirmed best (4/6 lanes); next
   round: 2-3x more u224n4000/u160n4000 seeds for (9,7)x3+.
2. Saturation ceiling 5/8: 6+/8 cells need ~5-10x pool or a
   texture biasing (lastL,k) into B-TAB (mechanism unknown;
   do NOT shape-gate on P — pads are packer residue).
3. (10,k) untested 0/2050 combined. Recommend accept UNTESTED.
4. tok-RAW (m2=0) tc2: CLOSED by f235 (clean, +1 to Q25's 4;
   single vector — 2 more would firm it, low priority).
5. Multi-HUF dc0 (50) + dist cells (67) excluded throughout
   (chained-substream extension owed, not hunter math).

## 6. Files

q27/: decode27.py (decoder + T1/T2/T3 selftest), sweep27.py
(chunks A-E), sweep27-A/B/C/D/E.jsonl (630 rows), pick27.py,
showcase27.txt (ODD x3, BND97, SAT x3, pairs, BND x3) + log.
Totals: 630 encodes, 630/630 rt-ok, 513 TRUE-parsed, Kraft
exact all, k-gate exact all 4104 lanes, 0 decode failures.
