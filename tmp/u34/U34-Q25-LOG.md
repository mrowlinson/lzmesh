# U34-Q25-LOG (probe hunter, DEF-2 finalization round 25)

Wall: read Q24-log + SPECFINAL-v3 (S5.6/RULE-PADHI/R-058 context) + MAILBOX
tail only; oq black-box (docstring + signatures + trial runs, source never
read); zero port/evidence/main-LZMESH contact; writes q25/ + this file only;
no commits.

## 0. Verdict up front

- LOCUS RULE PINNED: listed-lane position on the emit path is
  wherever (lastL,k) lands — all 8 lanes hit (0:90 1:68 2:76 3:96 4:92
  5:80 6:101 7:89 over 692 listed lanes). Same (lastL,k) -> same P at
  lane0 AND lane1 (x3 matched pairs filed: V-L0a/b/c x V-L1a/b/c).
- lastL=9 CHARACTERIZED: (9,*) row complete on emit path — (9,4)->8 x3,
  (9,5)->8 x1, (9,6)->8 x2, (9,7)->72 x4 ALL exact; unlisted
  (9,0/1/2/3)->0 x18. First (9,5),(9,6),(9,7) hits (Q24 had only (9,4)).
- GATE REFINEMENT (round's bombshell): emit path is tc<=2, NOT tc==1.
  681/681 tc<=2 cells fully clean (689 listed B-exact + 4759 unlisted
  zero, 0 miss, tok-RAW and tok-REPEAT alike). Smear starts tc>=3:
  tc>=5 57/57 smear; tc3/4 transition band 11/13 smear, 2/13 clean
  (both single-escape nff=1; nested sub-rule 13/13, small-n flagged).
  Q24 "tc==1" guard too narrow; Q23/Q24 sole-emitter residue consistent
  with unrecorded tc=2.
- lastL=10 lane-last STILL unobserved (0 lanes over 9+ maxl-10 cells;
  Q24 phenomenon holds, strengthened).
- DEF-2 final-row text filed below (selectable (a) tc<=2 gate + refuted
  (b) + 14 numbered showcase shapes/vectors).

## 1. Probe design

| Batch | Texture | n |
|---|---|---|
| sweep25 | uniform u=96/128 n=1770 f0-49, u=160/192 n=1770 f0-39, u=160/192/224 n=4000 f40-59, sk1 20:1 f500-619 | 320 |
| sweep25b | u=224 n=4000 f60-99, u=192/224 n=6000 f100-119, sk1 f620-699 | 160 |
| sweep25c | u=128/160/192/224 n=6000 f200-239, u=96/128/160 n=8000 f200-229, sk1 f700-759 | 310 |
| sweep25d | sk1 f760-899, u=96/128 n=10000 f300-319 | 180 |
| sweep25e | u=32/48/64 n=1770 f400-439 | 120 |

Total 1090 oracle e01 encodes, 1088/1088 rt-ok scored (25c 308/310).
Generators (own): uniform randrange(u) seeded per (u,n,f); sk1 =
7x200 heavy + 37x10 light over u=44, shuffled per seed (sums 1770).
Decode pool: dc==0 single-HUF (lit-HUF only) = 751 cells, 751/751
TRUE-parsed (fresh implementation: index invert, lane0 65b meta+bitmap,
meta Kraft-32, used lengths round-robin, scatter ascending, main
Kraft-1024, litc round-robin from lane0, shortest-first LSB->MSB match).
Kraft exact every cell both levels; k==8L-C==(-C)&7 asserted all lanes.

## 2. Sweep census

- tc=1: 628 cells, ALL clean. 655 listed B-exact, 4369 unlisted zero.
- tc=2: 53 cells, ALL clean (incl 4 tok-RAW m2=0). 34 listed B-exact,
  390 unlisted zero. tc=2 is L00-identical in pads.
- tc=3: 10 cells — 1 clean (f401, nff=1), 9 smear.
- tc=4: 3 cells — 1 clean (f425, nff=1), 2 smear.
- tc>=5: 57 cells — 57/57 smear (even nff=0/1: 13+ cells).
- tc>=3 listed lanes: 3 total, ALL non-emit small (f504 (7,6)->4,
  f630 (7,6)->1, f858 (7,7)->1).
- PAD1: 0 violations anywhere (dc=0 -> pad bit0 all 0).

## 3. Locus rule (GOAL 1)

Listed-lane counts by position over 692 listed lanes:
lane0:90 lane1:68 lane2:76 lane3:96 lane4:92 lane5:80 lane6:101 lane7:89.
No positional preference (chi-by-eye flat; min 68 max 101). RULE: pad
emission is a pure function of (lastL,k) + path gate; lane index plays
no role. Matched pairs (same key, lane0 vs lane1, same P):

| Key | Lane0 vector | Lane1 vector | P |
|---|---|---|---|
| (7,6)->32 | V-L0a U-u128n1770-f14 l0 | V-L1a U-u128n1770-f1 l1 | 32/32 |
| (7,7)->96 | V-L0b U-u128n1770-f2 l0 | V-L1b U-u128n1770-f9 l1 | 96/96 |
| (9,4)->8 / (9,7)->72 | V-L0c U-u192n1770-f11 l0 (9,4) | V-L1c U-u224n4000-f56 l1 (9,7) | 8 / 72 |

(V-L0a is itself a dual: l0 (7,6)->32 AND l1 (7,7)->96 same cell.)
Full per-lane tables for all six in q25/showcase25.txt.

## 4. lastL=9 characterization (GOAL 2)

28 lastL=9 lanes over emit path + smear pool; every listed (9,k) sits on
tc<=2 and emits exactly; every unlisted (9,k) on tc<=2 is zero:

| Key | n | P | Class |
|---|---|---|---|
| (9,4) | 3 | 8,8,8 | listed FIRST-recurrence x2 beyond Q24 |
| (9,5) | 1 | 8 | listed FIRST |
| (9,6) | 2 | 8,8 | listed FIRST |
| (9,7) | 4 | 72 x4 | listed FIRST |
| (9,0/1/2/3) | 5/5/5/3 | all 0 | unlisted |

Showcase: V-9a U-u192n1770-f2 (split cell: l3 (9,7)->72 + l5 (9,1)->0);
V-9b U-u160n1770-f37 (l7 (9,5)->8); V-9c U-u192n4000-f54 (l6 (9,6)->8).
lastL=10: 0 lanes anywhere (9 maxl-10 cells; maxl-10 cells end 7/8/9).

## 5. tc-gate discovery (row (a)/(b) boundary)

- Emit path = tc<=2 (681/681 clean, 689+4759, 0 miss). tok mode
  irrelevant (m2=0 clean at tc<=2: f722, f420, f417 + L00 mass).
- Smear path = tc>=5 (57/57 smear; unlisted nz 1-6 lanes/cell).
- Transition tc3/4: 2/13 clean, both single-len-escape (aux nff=1):
  V-T3c f401 (tc3, aux c05694fff2050000), V-T4c f425 (tc4, aux
  c09ac3d0ffaa040000). Nested sub-rule "tc3/4 + nff==1 -> clean" 13/13
  (small-n: only 2 positive samples; firming owed).
- Pure aux-ff-count rule REFUTED as universal (45 anomalies: 21 tc2
  nff=2 clean + 24+ tc>=5 nff<=1 smear). tc is the gate; nff only
  sub-discriminates inside tc3/4.
- Smear values new: {2,4,5,6,7,8,11,12,15,16,17,20,24,27,29,32,35,38,39,
  40,48,56,60,62,64,65,66,96} on unlisted lanes (extends Q24 {1,3,16,65}
  family; note coincidental B-values 32/96 appear as smear on UNLISTED
  lanes — e.g. f638 P=32, f659 P=96 — so smear can mimic B off-path).
- Key vectors: V-T2 U-u128n1770-f37 (tc2, 4x (7,7)->96 + unlisted zero);
  V-T3s f400 (tc3 smear, unlisted 1,3); V-T5 S-sk1f630 (tc15, listed
  (7,6)->1 + unlisted smear 4,6,35).

## 6. DEF-2 final-row text (GOAL 3; hunter draft, DEFS owned by apply lane)

DEF-2 row (a) [SELECT — few-token emit gate]: "On the few-token path
(tc<=2) with distc==0 and lit-HUF single-HUF, a lane whose (lastL,k) is
in B-TAB MUST emit P==B-TAB(lastL,k) exactly, and a lane whose (lastL,k)
is outside B-TAB MUST emit P==0. Lane index carries no information."
Evidence: Q25 689/689 + 4759/4759 over 681 cells + Q24 30/30 + 178/178
+ Q23 8/8. Covers (7,6),(7,7),(9,4),(9,5),(9,6),(9,7); locus all lanes.

DEF-2 row (b) [REJECT as universal — distc==0 gate]: "distc==0 alone
MUST NOT imply B-TAB emission. At tc>=5 (57/57 smear), listed (lastL,k)
lanes decline or smear (P small, e.g. (7,6)->{4,1}, (7,7)->{1}) and
unlisted lanes carry nonzero residue (1-6 lanes/cell, values incl
coincidental 32/96); tc3/4 is a mixed transition band (11/13 smear)."
Refutation: Q25 70 tc>=3 cells + Q23/Q24 17/18 non-emit (their sole
emitter consistent with unrecorded tc=2 — residue EXPLAINED, not open).

Selectable language: SELECT row (a) with path guard tc<=2 (widens Q24
tc==1); REJECT row (b) universal; carry tc3/4+nff sub-rule as
PROBABLE-small-n (13/13, 2 positives); carry (10,k) as UNTESTED
(lastL-10 never observed as lane-last).

Shapes filed (14 vectors, full tables in q25/showcase25.txt): V-L0a/b/c,
V-L1a/b/c, V-9a/b/c, V-T2, V-T3s, V-T3c, V-T4c, V-T5.

## 7. Gaps / next-hunt input

1. (10,4/5/6/7) STILL untested on emit path (lastL-10 lane-last never
   observed; 9 maxl-10 cells end 7/8/9). Hunt: larger n / alphabets
   pushing late long codes; or accept UNTESTED in DEF-2.
2. tc3/4+nff sub-rule: 2 positives only. Hunt: more tc3/4 dc0 (u32
   texture yields them ~25%; need nff=1 positives + nff>=2 negatives).
3. Smear mechanism still open (packer-side; S5.5 rollback-residue
   candidate). Q25 adds: smear onset tc>=3, coincidental B-mimicry.
4. Multi-HUF (tok-HUF) dc=0 cells excluded throughout (lane C needs
   chained-substream decode — decoder extension, not hunter math).

## 8. Files

q25/: sweep25.py sweep25b.py census25.py census25b.py census25c.py
sweep25.json sweep25b.json sweep25c.json sweep25d.json sweep25e.json
census25.json census25b.json decode25.py showcase25.txt (this log's
section-3/4/5 tables) + U34-Q25-LOG.md (this file).
Totals: 1090 encodes, 751 cells TRUE-parsed, Kraft exact all, 0 decode
failures, PAD1 0 violations.
