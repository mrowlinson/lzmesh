# U34-Q26-LOG (probe hunter, DEF-2 spec-patch round 26)

Wall: read Q25-log + SPECFINAL-v3 + MAILBOX tail only; oq black-box
(docstring + signatures + trial runs, source never read); zero
port/evidence/main-LZMESH contact; writes q26/ + this file only; no commits.

## 0. Verdict up front

- Q25 final row VERIFIED on 990 fresh encodes (own seeds, independent
  streams): emit path tc<=2 = 750/750 clean (524 listed B-exact +
  5476 unlisted zero, 0 miss); locus flat over 8 lanes (57-77/pos) +
  3 NEW matched pairs; lastL9 row complete x3+ per key (incl (9,7)x4);
  smear path reconfirmed with 4 fresh B-mimicry cases.
- NEW FINDING (band extension): 3 clean cells at tc5/7, ALL nff==1
  (f419, f729 tc5; f702 tc7). Q26 pool rule: clean iff tc<=2 OR
  (3<=tc<=7 AND nff<=1) — 786/786 exact. tc>=8 smears 14/14 incl
  nff<=1 x5.
- TENSION vs Q25: Q25 reports 24+ tc>=5+nff<=1 SMEARS; Q26 has 3
  tc5/7+nff1 CLEANS. Conflict iff any of Q25's 24+ sit at tc5-7.
  Conservative SELECT stays tc<=2; band text carried PROBABLE.
  Apply lane must recheck tc distribution of Q25's 24+.
- lastL=10 lane-last STILL unobserved (0 lanes over 786; 0 over 1537
  combined Q25+Q26). (10,k) stays UNTESTED.
- DEF-2 complete patch-proposal text filed below (selectable (a) +
  refuted (b) + locus + transition + shapes). Proposal only, no spec edit.
- Calibration caveat: Q25 exact seeds NOT replayed (seeding unspecified
  in Q25 log; 4 seed conventions + 400-seed scan failed anchors). Decoder
  validated structurally instead: k==(-C)&7 all 6288 lanes, Kraft exact
  all 786 cells both levels, B-TAB values reproduce exactly. Verification
  is independent-conformation, not bitwise replay.

## 1. Probe design

Fresh decoder decode26.py (own, from Q25-log S1 desc + SPECFINAL S3.3/
S3.5/S3.7/S3.8): COMP framing (tag+ds+bo+fo, blklen fo+10, END @fo+10),
index invert (7x ib-bit LSB-first fields, lane7 = remainder), lane0 65b
meta+bitmap, meta Kraft-32, used=8*popcount lengths round-robin i%8,
scatter ascending, main Kraft-1024, litc symbols round-robin from lane0,
shortest-first LSB->MSB match. Per lane: k=8L-C, lastL=last code
bit-length, P=LSB-first pad value. aux=block[9:bo], nff=ff-count
(aux guess VALIDATED: reproduces Q25 tc3/4+nff sub-rule, see S5).

| Batch | Texture | n |
|---|---|---|
| sweep26 | U u128 n1770 f0-59, u160/192/224 n1770 f100-229, u192/224 n4000 f230-269, u32/48/64 n1770 f300-379, sk1 f400-479 | 390 |
| sweep26b | U u192/224 n6000 f500-569, u224 n8000 f570-589, u32/48 n1770 f600-669, sk1 f700-739 | 200 |
| sweep26c | U u160 n6000 f800-829, u192 n8000 f830-849, u224 n4000 f850-879, u224 n8000 f880-899 | 100 |
| sweep26d | U u224 n4000/1770 f900-949/1000-1024, u192 n4000 f950-999, u160 n4000 f1025-1049 | 150 |
| sweep26e | U u224 n4000 f1050-1199 | 150 |

Total 990 oracle e01 encodes, 990/990 rt-ok, 786 TRUE-parsed single-HUF
dc0 (204 excluded: 105 RAW-tag multi/shape, 99 multi-HUF — same scope as
Q25). Own seeds: Random(100000+f) uniform, Random(200000+f) sk1 shuffle
(7x200 heavy + 37x10 light over u=44); sk1 sums 1770.

## 2. Sweep census

- tc=1: 709 cells ALL clean; tc=2: 41 cells ALL clean (pooled emit
  750/750 clean, 524 listed-exact + 5476 unlisted-zero, 0 miss).
- tc=3: 11 cells — 2 clean (both nff1), 9 smear (all nff>=2).
- tc=4: 4 cells — 1 clean (nff1), 3 smear (all nff>=2).
- tc=5: 2 clean (both nff1). tc=7: 1 clean (nff1) + 1 smear (nff3).
- tc>=8: 14 cells — 14/14 smear (nff0 x1, nff1 x4, nff>=2 x9).
- Gate clean-iff-tc<=2-or-(3<=tc<=7-and-nff<=1): 786/786 exact.
- Smear values Q26: {1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,22,23,24,
  27,32,37,40,47,62,64,65,67,96,112,124} (new: 2,6,9,10,14,18,22,23,
  37,47,62,64,67,112,124). B-mimicry 32/96 on UNLISTED lanes x4
  (f642, f707, f712, f724).
- PAD1 probe: P-odd lanes 0/6000 on emit path; 71 P-odd lanes in smear
  cells. P-bit0==0 holds emit-only. Universal reading REFUTED under
  P-bit0 interpretation (Q25 smear odds agree); aux-bit0 interpretation
  refuted on-path (c1 bytes in clean aux). PAD1 definition GAP for
  apply lane (see S7).

## 3. Edge verdicts (x3 vectors each, full tables q26/showcase26.txt)

E1 locus matched pairs (same key, different lanes, same P) — PASS:
 V26-LPAIR77 (7,7)->96 lane0 f15 vs lane1 f32 (U-u128n1770);
 V26-LPAIR76 (7,6)->32 lane0 f5 vs lane1 f14; V26-LPAIR94 (9,4)->8
 lane0 f1087 (U-u224n4000) vs lane3 f139 (U-u160n1770).

E2 lastL9 row emits exact — PASS, x3+ per key, all tc1 clean:
 (9,4)->8: f139, f246, f1087 (+f163, f1072); (9,5)->8: f115, f258,
 f1077 (+f1150); (9,6)->8: f160, f876, f1118 (+f1181, f1194);
 (9,7)->72: f564 (U-u224n6000 l1), f1073, f1092 (+f1158).
 Unlisted (9,0/1/2/3)->0 x8 (3/1/2/2).

E3 tc=2 boundary clean — PASS: V26-T2 f33 (nff1), f54 (nff2), f125
 (nff2); all-listed-exact + unlisted-zero. nff-irrelevance at tc2
 reconfirmed (all 41 tc2 clean: nff1 x18, nff2 x22, nff3 x1). No tok-RAW (m2=0)
 tc2 in Q26 pool (Q25 had 4; not re-probed — gap noted).

E4 smear path tc>=8 — PASS: V26-SMEAR f436 (tc11 nff1), f472 (tc10
 nff1), f443 (tc12 nff2); unlisted-nz 2-5 lanes/cell. nff1 does NOT
 save tc>=8 (4/4 smear).

E5a tc3/4 clean (nff1) — PASS: V26-T34C f303 (tc4 m2=0!), f354 (tc3),
 f379 (tc3 m2=0). Sub-rule tc3/4+nff1->clean now 5/5 positives
 (Q25 2 + Q26 3), negatives 24/24 (Q25 11 + Q26 13 incl nff3 x3).

E5b tc3/4 smear (nff>=2) — PASS: V26-T34S f308, f312, f605.

E5c tc5/7 clean (nff1) NEW — 3 vectors: f419 (tc5 sk1), f729 (tc5
 sk1), f702 (tc7 sk1). ALL clean-by-zero (no listed lanes; all
 unlisted P=0). No listed-emission clean observed above tc4 —
 flagged in patch text. TENSION vs Q25 24+ (see S0).

E6 lastL=10 hunt — 0 lanes over 786 trueparsed (all textures incl
 u224n8000). Combined Q25+Q26: 0 over 1537. (10,k) UNTESTED holds.

## 4. DEF-2 spec-patch text (PROPOSAL, not spec edit)

Scope: dc==0 lit-HUF-only single-COMP blocks (multi-HUF out of scope;
decoder extension owed). Per-lane measurands: L = lane byte length
(S3.3 index); C = bits consumed (lane0: 65 header bits + codes, else
codes); k = 8L-C pad bits (assert k==(-C)&7); lastL = bit-length of
last Huffman code read in lane; P = LSB-first value of k pad bits.
B-TAB: (7,6)->32, (7,7)->96, (9,4)->8, (9,5)->8, (9,6)->8, (9,7)->72.
tc = footer tok_count; aux = block[9:bo]; nff = aux ff-count.

Row (a) [SELECT — few-token emit gate]: "On the few-token path
(tc<=2) with distc==0 and lit-HUF single-HUF, a lane whose (lastL,k)
is in B-TAB MUST emit P==B-TAB(lastL,k) exactly, and a lane whose
(lastL,k) is outside B-TAB MUST emit P==0. Lane index carries no
information."
Evidence: Q25 689/689 + 4759/4759 over 681 cells + Q24 30/30 +
178/178 + Q23 8/8 + Q26 524/524 + 5476/5476 over 750 cells, 0 miss
pooled. Kraft exact both levels every cell; k-gate exact every lane.

Row (b) [REJECT as universal — distc==0 gate]: "distc==0 alone MUST
NOT imply B-TAB emission. At tc>=8, listed (lastL,k) lanes decline
or smear and unlisted lanes carry nonzero residue (1-6 lanes/cell),
including coincidental B-mimics (P=32/96 on unlisted lanes: Q25 x2,
Q26 x4); tc=3..7 is a mixed transition band (see below)."
Refutation: Q26 27 smear cells + Q25 70 tc>=3 cells + Q23/Q24 17/18
non-emit (sole emitter = unrecorded tc=2, EXPLAINED per Q25).

Transition band [PROBABLE — extended Q26]: "At 3<=tc<=7, nff<=1 ->
clean (8 positives: Q25 2 + Q26 6), nff>=2 -> smear (24 negatives:
Q25 11 + Q26 13)." TENSION: Q25's 24+ tc>=5+nff<=1 smears conflict
with Q26's 3 tc5/7+nff1 cleans if any of the 24+ sit at tc5-7.
Apply lane MUST recheck that distribution before SELECT broadens
past tc<=2. NOTE: no listed-emission clean observed above tc4 (all
6 Q26 band-cleans are clean-by-zero).

Locus rule [SELECT]: "Pad emission is a pure function of (lastL,k) +
path gate; lane index plays no role." Evidence: Q25 692 listed lanes
flat over 8 positions + 3 matched pairs; Q26 524 listed lanes flat
(0:68 1:68 2:77 3:61 4:57 5:70 6:61 7:62) + 3 new matched pairs.

Shapes filed (Q26 30 vectors, q26/showcase26.txt): V26-LPAIR77/76/94,
V26-94/95/96/97 (x3 each), V26-T2, V26-SMEAR, V26-T34C, V26-T34S,
V26-T57C (x3 each). Q25's 14 vectors cited by ID, not reproduced.

(10,k) [UNTESTED — implementer instruction]: lastL=10 lane-last never
observed (0 lanes over 1537 cells Q25+Q26). DEF-2 MUST NOT claim
(10,k); decoder MUST fail closed / carry no expectation there.
Smear mechanism OPEN (packer-side; S5.5 rollback-residue candidate).

## 5. Gaps / next-hunt input

1. Q25-vs-Q26 tc5-7 tension (TOP): recheck tc distribution of Q25's
   24+ nff<=1 smears. Decides band text (tc3/4 vs tc3..7).
2. (10,k) still untested (0/1537). Hunt: larger n / late-long-code
   alphabets; or accept UNTESTED in DEF-2 (recommended).
3. tok-RAW (m2=0) tc2 not re-probed (Q25's 4 stand alone).
4. PAD1 definition: P-bit0 holds emit-only (6000/6000), fails
   off-path; universal reading refuted; needs normative pin.
5. Multi-HUF dc=0 cells excluded throughout (99 Q26; chained-
   substream decode extension owed, not hunter math).
6. Q25 seed replay impossible from log (seeding unspecified) —
   future rounds: record RNG stream verbatim in log S1.

## 6. Files

q26/: decode26.py cal26.py scan26.py sweep26.py sweep26b.py sweep26c.py
sweep26d.py sweep26e.json sweep26.json sweep26b.json sweep26c.json
sweep26d.json pick26.py showcase26.txt (S3 tables) + this log.
Totals: 990 encodes, 990/990 rt-ok, 786 TRUE-parsed, Kraft exact all,
k-gate exact all 6288 lanes, 0 decode failures, lastL10 0 lanes.
Note: sweep26d.py generated via sed from sweep26c.py (u-mix slip:
75 RAW-tag excludes, harmless).
