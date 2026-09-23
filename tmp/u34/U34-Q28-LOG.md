# U34-Q28-LOG (probe hunter, DEF-2 gap-closure round 28)

Wall: read Q27-log + SPECFINAL-v4 + MAILBOX tail only; oq black-box
(docstrings + signatures + trial runs, source never read); zero
port/evidence/main-LZMESH contact; writes q28/ + this file only; no commits.

## 0. Verdict up front

- (10,k) gap: CLOSED (exact rule). 556 fresh emit-path (tc<=2)
  lastL=10 lanes, 0 violations: (10,4)->8 (68 lanes), (10,5)->8
  (73), (10,6)->40 (77), (10,7)->40 (57), (10,0/1/2/3)->0
  (281 lanes, k=0 vacuous). Matches the SPEC-UNTOUCHED candidates
  exactly. Locus flat (every key hits all 8 lanes) + 4 same-cell
  same-key pairs filed. x3 vectors per key filed (showcase).
- Band-PROBABLE tension: CLOSED (pool rule, Q26 side). 289 fresh
  band cells, zero exceptions: nff<=1 -> clean 48/48 (tc3/4:
  36/36, tc5/6: 12/12), nff>=2 -> smear 241/241 (tc3/4: 120/120,
  tc5-7: 121/121). The 12 tc5/6+nff1 cleans (7 textures, 7 with
  zero (10,k) lanes so verdict is candidate-independent) directly
  contradict Q25's 24+ tc>=5+nff<=1 smears 12-0. Tension RESOLVED.
- Row (a) HOLDS: 481 fresh emit cells x 8 = 3848 lane trials, 0
  violations (557 listed-exact + 3291 unlisted-zero, (10,k) incl).
- Row (b) HOLDS: tc>=8 162/162 smear, 0 clean.
- Residual micro-gap: tc7+nff1 still unobserved (0 lanes; all 37
  fresh tc7 cells nff>=2). Band rule covers it by interpolation
  (tc5+tc6 clean both sides of the nff cut); flag, do not gate.

## 1. Probe design

Fresh decoder decode28.py (own, from Q27-log S1 desc + SPECFINAL
S3.3/S3.5/S3.7/S3.8): COMP framing (tag+ds+bo+fo, blklen fo+10, END
@fo+10), index invert (7x ib-bit LSB-first, lane7 = remainder),
lane0 65b meta+bitmap, meta Kraft-32 (degenerate single -> two
1-bit codes), used=8*popcount round-robin i%8, scatter ascending,
main Kraft-1024, litc symbols round-robin (used%8==0 so restart ==
continue), shortest-first LSB->MSB match. Per lane: k=8L-C,
lastL, P=LSB-first remaining-bits value. Framing/footer via
oq.parse_comp + own shape checks (ib/idx cross-checked).

RNG verbatim method, new multisets: uniform = random.Random(
300000+f), byte = rng.randrange(u); skew = random.Random(
400000+f) shuffle of stated (heavy x count + light x count).

| Chunk | Texture | n | f-range | N |
|---|---|---|---|---|
| A1 | sk256 7x200+249x10 | 3890 | 3000-3019 | 20 |
| A2 | sk256-rare 7x200+249x2 | 1898 | 3100-3119 | 20 |
| A3 | U u256 n8000 (ALL RAW) | 8000 | 3200-3219 | 20 |
| A4 | U u256 n12000 (ALL RAW) | 12000 | 3300-3319 | 20 |
| A5 | U u224 n12000 | 12000 | 3350-3369 | 20 |
| A6 | sk256-mid 7x400+249x10 | 5290 | 3400-3419 | 20 |
| C1-C4 | sk256 7x200+249xL, L=4/5/6/8 | 2396/2645/2894/3392 | 3500-3659 | 160 |
| D1 | spread 20x70+236x2 | 1872 | 3700-3739+3900-4059 | 200 |
| D2 | spread 14x100+242x2 | 1884 | 3740-3779+4060-4219 | 200 |
| D3 | 7x200+249x3 | 2147 | 3780-3819+4220-4339 | 160 |
| D4 | spread 20x70+236x3 | 2108 | 3820-3859 | 40 |
| B1 | sk1 n1770 | 1770 | 4400-4599 | 200 |
| B2 | sk1-odd n1779 | 1779 | 4600-4799 | 200 |
| B3 | sk1-heavy 7x300+37x10 | 2470 | 4800-4899 | 100 |
| B4 | U u96 n1770 | 1770 | 4900-4999 | 100 |
| B5 | sk1-odd n1771 | 1771 | 5000-5099 | 100 |

Total 1580 fresh e01 encodes, all fresh seeds (f3000+).

Texture-design findings: uniform u256 (A3/A4) is TIER-2-vetoed to
RAW 40/40 (incompressible, no COMP — useless for hunter). A2 x2
lights make len-10 codes but tc 11-20 (mostly multi/dist). C1-C4
(x4-x8) parse clean but maxlen caps at 9. D-series spread-heavy
(20/14 distinct heavies diluting coincidental matches while 236+
x2/x3 lights force len-10 codes) hits the sweet spot: D1 40/40
parsed, 35/40 with lastL10 lanes, nearly all tc<=2.

## 2. Sweep census

- 1580/1580 rt-ok. 932 TRUE-parsed; 648 scope-excluded (357
  scope-dist, 251 scope-multi, 40 not-single-comp = A3/A4 RAW);
  zero shape/Kraft/k-gate failures (decoder never failed in-scope).
- tc-hist: 1:318, 2:163, 3:106, 4:50, 5:56, 6:40, 7:37, 8:42,
  9:25, 10:34, 11:9, 12:12, 13:8, 14:11, 15:6, 16:1, 17:2, 18:2,
  19:5, 20:1, 21:3, 22:1.
- Emit (tc<=2): 481 cells, 3848 lanes, 0 miss. (7/9,k): 282
  listed-exact + 3010 unlisted-zero. (10,k): 275 listed-exact +
  281 unlisted-zero. k-range: max 7 everywhere (k>7: 0 lanes
  over all 932 parsed cells).
- Band tc3..7: 289 cells (see S4). tc>=8: 162 cells, 162/162
  smear, 0 clean.
- (10,k) locus (emit, listed keys, lanes 0..7):
  (10,4): 4 9 8 9 11 10 9 8 (68)
  (10,5): 9 12 9 12 4 7 11 9 (73)
  (10,6): 7 12 10 11 12 8 6 11 (77)
  (10,7): 3 4 9 7 12 8 5 9 (57)

## 3. Gap 1 — (10,k): CLOSED (exact rule)

Rule (extends B-TAB): on the emit path (tc<=2, distc==0, lit-HUF
single-HUF), (10,4)->8, (10,5)->8, (10,6)->40, (10,7)->40, and
(10,0/1/2/3)->0 with k in 0..7 and all other pad bits zero.

Evidence: 556/556 emit lanes exact (per-key counts in S0; P-value
sets singleton per key: {0},{0},{0},{0},{8},{8},{40},{40}).
x3 vectors per key filed in showcase28.txt (distinct cells).
Locus flat + 4 same-cell same-key pairs (e.g. D-cell dual
(10,7)->40 lanes same P). Independent band-path confirmation:
band nff<=1 cells carrying (10,k) lanes (D3 f3803/f3811, D2
f4153/f4174/f4177) conform to the same values; band nff>=2
cells smear them (e.g. (10,7)->100/65/64, (10,6)->42,
(10,4)->3/4) — same physics as (7/9,k).

Fail-closed clause for (10,k) is now discharged: the rule is
exact, not UNTESTED. Recommend promoting (10,4/5)->8,
(10,6/7)->40 to SELECT row-(a) alongside B-TAB.

## 4. Gap 2 — band tension: CLOSED (pool rule, Q26 side)

Pool rule tc<=2-or-(3..7-and-nff<=1) over 289 fresh band cells:

| class | n | clean | smear |
|---|---|---|---|
| tc3/4 + nff<=1 | 36 | 36 | 0 |
| tc5-7 + nff<=1 | 12 | 12 | 0 |
| tc3/4 + nff>=2 | 120 | 0 | 120 |
| tc5-7 + nff>=2 | 121 | 0 | 121 |

Crux cells (tc5/6+nff1 CLEAN, x12): A6 f3409 (tc5), C2 f3570
(tc5), D3 f3811 (tc5), D2 f4177 (tc5), B2 f4633 (tc5), B2 f4742
(tc5), B5 f5084 (tc5), D3 f3803 (tc6), D2 f4153 (tc6), D2 f4174
(tc6), B1 f4517 (tc6), B2 f4629 (tc6) — 7 texture-chunks, 7 with
no (10,k) lane (verdict independent of the Gap-1 rule). x3
vectors per class filed with full 8-lane tables.

Q25's 24+ tc>=5+nff<=1 smears are contradicted 12-0 on fresh
cells across 7 textures; Q26's 3 tc5/7+nff1 cleans confirmed and
extended to 15. The tc-split alternate (tc>=5 always smears) is
REFUTED: nff is the discriminator, tc only bounds the band.
TENSION-FLAG in v4 S5.6 can be lifted; band stays PROBABLE (not
SELECT) per the standing instruction, but the Q25-vs-Q26 dispute
is settled for the apply lane: no tc-split recheck needed.

Residual: tc7+nff1 unobserved (37 fresh tc7 cells all nff>=2).
Covered by interpolation; flag only.

## 5. Falsification record

- Counterexample hunt: 3848 emit lane trials, 0 row-(a)
  violations. Textures: spread-heavy skew (D), mid skew (A/C),
  classic skew (B), uniform u96-u224 (A5/B4). Verdict: HOLDS.
- Row (b): 162/162 tc>=8 smear; band nff>=2 241/241 smear.
  No listed-emission clean above tc6; no clean above tc4 except
  the 12 band-rule cleans. Verdict: HOLDS.
- Breaking vector: NONE (either gap closed FOR the rule).

## 6. Calibration

- Selftest T1/T2/T3 PASS (S3.3 ib5 dissection, h_skew250 header,
  codec roundtrip).
- 12/12 Q27 vectors reproduced lane-exact (f0-f2/f50/f101/f235/
  f529/f2009/f2039/f2054/f657/f849): tc, nff, modes, lane
  indices, P values all match.
- Note: Q27-log E-ODD prose "(7,7)->96 x4, (7,6)->32 x1" over
  "f0/f1/f2" matches f0/f1/f3 exactly (f2 has zero listed lanes;
  f3 adds the 4th (7,7)->96). Read as f0/f1/f3; Q27 verdict
  unaffected (all lanes clean under either reading).

## 7. Gaps / next-hunt input

1. tc7+nff1: 0 observed (combined Q25-Q28). Only unfilled cell
   of the band matrix. Needs a texture biasing tc=7 with small
   aux; low priority (interpolation covers).
2. Saturation ceiling: max listed-lanes/cell unrecomputed for
   Q28 pool (D-cells run 5-6 listed routinely — 6+/8 may now be
   observed; apply lane can census band28.json/showcase if
   needed). Not a row-(a) threat either way.
3. Scope: multi-HUF (251) + dist (357) excluded throughout
   (chained-substream extension owed, not hunter math).
4. A3/A4 note: uniform u256 -> RAW 40/40; drop u>=256 uniform
   from future hunter textures.

## 8. Files

q28/: decode28.py (decoder + selftest), calib28.py, sweep28.py
(chunks A/C/D/B), sweep28-*.jsonl + probe28.jsonl (1580 rows),
pick28.py, show28.py, showcase28.txt (24 L10 vectors + 12 band
vectors + 4 locus pairs, full tables), band28.json (289 band
cells) + this log. Totals: 1580 encodes, 1580/1580 rt-ok, 932
TRUE-parsed, Kraft exact all, k-gate exact all 7456 lanes, 0
decode failures.
