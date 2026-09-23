# U34-Q35-LOG (query-probe hunter, Q35-TC7HUNT)

Wall: read oq.py + Q34-log + Q28-log + R2 + MAILBOX
tail only; zero port/evidence/main-LZMESH contact;
writes this file only; no commits.

## 0. Verdict up front

- HUNT: tc7+nff<=1 FOUND — 21 cells (20 nff=1 +
  1 nff=0), first hit on encode #7 (E3 f6206).
  Decisive cell FILLED. 1 of 21 (E3 f6825, dc=1)
  is scope-dist; 20 in-scope clean candidates.
- Pool rule on 169 fresh tc7: 21 clean-predicted,
  148 smear-predicted. Zero asymmetry: 169 self
  rt-ok + 507 cross legs all ok=EQ.
- RE-VERIFY: Q28 CONFIRMED on 200-encode subset —
  200/200 rt-ok with fixed oq (Q28 claimed
  1580/1580; no refutation). Subset tc7 8/8
  nff>=2 reproduces Q28's own-seed pattern.
- Twin: G2 (tc7+nff1 unfilled) now FILLABLE —
  20 in-scope candidates filed for decoder grade;
  P1 clean-arm TESTABLE at tc7 for the first time.

## 1. Method + rig

- Rig: tmp/queryprobe/oq.py FIXED (scratch alloc).
  Smoke 4/4 PASS: E00 enc 518, E01/E05/E09 enc
  285, all ok + rt-ok. Matches Q34 smoke exactly.
- RNG-verbatim Q34/Q28 S1: skew =
  random.Random(400000+f) shuffle of stated
  multiset; uniform = random.Random(300000+f),
  byte = rng.randrange(u). Heavy identity
  heavy=range(k) per Q34 invariance (emission
  permutation-equivariant; classification robust).
- Textures: E3 = D3-like 7x200+249x3 (n=2147);
  E5 = C2-like 7x200+249x5 (n=2645). Fresh seeds
  f6200-7199 both chunks, 2000 encodes cap, cap
  reached exactly (1000 E3 + 1000 E5).
- Drivers: heredoc via importlib (no new files).
  nff = aux ff-count, aux=blob[9:bo] (R2 op def).
  Single-COMP gate: dict + end_ok + blklen==fo+10.
  Pool rule: clean IFF nff<=1 else smear.

## 2. Hunt census (2000 encodes, 0 nonrt)

- Parsed tc-hist: 1:109, 2:141, 3:165, 4:150,
  5:189, 6:175, 7:169, 8:169, 9:155, 10:106,
  11:113, 12:99, 13:80, 14:60, 15:46, 16:33,
  17:18, 18:12, 19:4, 20:2, 21:1, 22:1, 23:1,
  24:1, 26:1 (2099 parsed rows incl multi? no —
  single-COMP gate only; dist NOT excluded here).
- tc7: 169 cells. nff-hist: 0:1, 1:20, 2:57,
  3:63, 4:25, 5:3. Clean rate at tc7 = 21/169
  (12.4%).
- Every tc7 (chunk, f, nff):
  E3: 6206:1 6213:3 6228:5 6229:4 6252:3 6253:3
  6262:3 6263:2 6264:4 6268:4 6288:1 6299:1
  6347:1 6410:2 6414:3 6436:2 6443:2 6445:3
  6462:3 6469:3 6476:2 6488:3 6496:1 6498:3
  6500:1 6533:2 6540:2 6546:2 6549:3 6566:2
  6576:3 6577:1 6582:2 6591:2 6593:3 6598:1
  6601:2 6610:3 6620:2 6654:2 6660:2 6683:3
  6689:3 6708:3 6735:3 6742:2 6748:1 6781:4
  6782:2 6796:3 6825:1 6837:2 6838:4 6867:2
  6875:2 6880:2 6893:1 6894:2 6897:3 6904:3
  6926:3 6932:2 6953:3 6957:2 6960:4 6984:2
  6991:2 7008:3 7031:2 7035:3 7036:3 7037:5
  7040:2 7050:1 7053:3 7086:2 7087:3 7119:1
  7151:3 7153:2 7171:1 7174:1 7184:2 (82 cells)
  E5: 6209:4 6216:3 6220:2 6221:4 6229:3 6238:4
  6246:2 6253:4 6268:3 6276:2 6280:3 6285:3
  6288:1 6322:3 6327:2 6332:3 6333:4 6356:2
  6367:3 6375:3 6377:2 6379:4 6431:4 6445:2
  6446:2 6447:2 6459:4 6462:2 6472:2 6481:3
  6517:2 6524:4 6535:2 6536:1 6537:4 6538:3
  6542:2 6551:2 6561:3 6574:3 6582:2 6602:5
  6627:3 6635:3 6638:3 6643:3 6669:4 6673:3
  6686:3 6705:3 6728:2 6739:3 6749:3 6765:3
  6773:4 6788:0 6799:3 6800:1 6826:3 6835:3
  6874:3 6888:3 6893:2 6903:3 6918:3 6949:2
  6951:4 6964:1 6976:3 7011:4 7023:2 7030:2
  7048:4 7066:2 7071:2 7076:4 7079:2 7086:1
  7097:2 7127:2 7128:3 7141:3 7145:3 7157:4
  7161:4 7173:4 (87 cells)

## 3. Clean candidates (tc7+nff<=1, 21 cells)

Framing (chunk f len bo auxlen nff dc modes lc
litc ib m1 m2), all TRUE single-COMP:

| f | len | bo | aux | nff | dc | modes | lc | litc | ib |
|---|---|---|---|---|---|---|---|---|---|
| E3 6206 | 1592 | 27 | 18 | 1 | 0 | 2 | 11 | 2134 | 8 |
| E3 6288 | 1592 | 27 | 18 | 1 | 0 | 2 | 11 | 2134 | 8 |
| E3 6299 | 1587 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E3 6347 | 1592 | 27 | 18 | 1 | 0 | 2 | 11 | 2133 | 8 |
| E3 6496 | 1587 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E3 6500 | 1592 | 26 | 17 | 1 | 0 | 2 | 10 | 2135 | 8 |
| E3 6577 | 1588 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E3 6598 | 1586 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E3 6748 | 1585 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E3 6825 | 1591 | 28 | 19 | 1 | 1 | 514 | 11 | 2131 | 8 |
| E3 6893 | 1594 | 27 | 18 | 1 | 0 | 2 | 11 | 2134 | 8 |
| E3 7050 | 1586 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E3 7119 | 1586 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E3 7171 | 1593 | 27 | 18 | 1 | 0 | 2 | 11 | 2133 | 8 |
| E3 7174 | 1587 | 21 | 12 | 1 | 0 | 10 | 11 | 2135 | 8 |
| E5 6288 | 2159 | 27 | 18 | 1 | 0 | 2 | 11 | 2632 | 9 |
| E5 6536 | 2157 | 27 | 18 | 1 | 0 | 2 | 11 | 2631 | 9 |
| E5 6788 | 2174 | 16 | 7 | 0 | 0 | 130 | 27 | 2631 | 9 |
| E5 6800 | 2153 | 21 | 12 | 1 | 0 | 10 | 11 | 2633 | 9 |
| E5 6964 | 2152 | 21 | 12 | 1 | 0 | 10 | 11 | 2633 | 9 |
| E5 7086 | 2151 | 21 | 12 | 1 | 0 | 10 | 11 | 2633 | 9 |

- m1=2 x21, m2 in {0,1}, m3=m4=0, hibits=0
  (E3-6825: m2=0, hibits=0x200? modes 514 =
  0x202, m1=2 — flag for decoder lane).
- E3-6825 dc=1: SCOPE-DIST, out of band scope
  (distc==0 required). Filed but excluded.
- E5-6788 nff=0 (modes 130, lc 27): strongest
  clean candidate (zero-fill aux).
- Pool verdicts: 20 in-scope -> CLEAN-predicted;
  E3-6825 filed-dist; other 148 tc7 -> SMEAR.
- V2 cross: 21/21 self rt-ok + X00/X05/X09 all
  ok=EQ (84/84 legs). Full 169-cell V2: 169
  self rt-ok + 507 cross all ok=EQ, 0 splits.

## 4. Re-verify (Q28 subset, 200 encodes, fixed oq)

- Design (Q28 S1 verbatim): A5 U-u224 n12000
  f3350-69 (20); B4 U-u96 n1770 f4900-19 (20);
  D1 spread 20x70+236x2 f3700-39 (40); D2
  spread 14x100+242x2 f3740-79 (40); D3
  7x200+249x3 f3780-19 (40); C1 7x200+249x4
  f3500-19 (20); C2 7x200+249x5 f3540-59 (20).
- Result: 200/200 rt-ok. Q28's 1580/1580 claim
  CONFIRMED on subset — no refutation; fixed-oq
  re-emit agrees with Q28 encode claims.
- Subset tc-hist: 1:75, 2:35, 3:23, 4:13, 5:9,
  6:6, 7:8, 8:4, 9:3, 10:5, 11:3, 12:5, 13:2,
  14:4, 15:3, 16:2 (shape matches Q28 S2:
  tc1-heavy, long tail, k-gate untested here).
- Subset band: tc3 nff<=1:5 nff>=2:18; tc4 2/11;
  tc5 3/6; tc6 1/5; tc7 0/8. Subset tc7 8/8
  nff>=2 REPRODUCES Q28's own-seed pattern
  (their 37/37 nff>=2) — hunt hits at FRESH
  seeds do not contradict Q28's seeds.
- Caveat: single-COMP gate only; dist/multi
  scope exclusion NOT applied (Q28 TRUE-parsed
  932/1580 not directly comparable). rt-ok leg
  is scope-independent — CONFIRM stands.
- Caveat 2: skew heavy identity assumed
  range(k) (Q34 invariance covers framing class;
  roundtrip leg identity-independent).

## 5. Twin P1/P2/P3 standing

- P1 (clean arm tc3-7+nff<=1 -> clean): 20 new
  in-scope tc7 candidates filed, prediction
  CLEAN x20 (+1 nff=0 E5-6788). FIRST tc7
  P1-testable set. Grade needs decoder lane.
  PENDING, no divergence.
- P2 (smear arm -> smear): 148 new tc7
  candidates, prediction SMEAR x148. PENDING.
- P3 (nff discriminates): tc7 nff spans 0..5
  with both arms populated (21 vs 148) —
  discriminator has variance at tc7; tc-split
  alternate (tc>=5 always smears) FACES 20
  live falsifier-candidates. STANDS (as prior),
  grade pending.
- R2 G2 (tc7+nff1 unfilled): FILLED framing-side
  (21 cells, 20 in-scope + 1 nff=0). Closes when
  decoder grades >=1 clean. R2 G3 (289 < 500):
  +228 fresh band cells filed toward bar (169
  hunt tc7 + 59 reverify band tc3-7; pool total
  now 289+228=517 nominal, subject to scope
  audit — hunt cells need dist exclusion pass).

## 6. Gaps / next-hunt input

1. Decoder grade OWED on 20 clean candidates
   (E5-6788 nff=0 first — strongest; then any
   2-3 nff=1 across E3/E5). Decides G2 close.
2. P2 grade OWED on 148 smear tc7 (sample grade
   suffices; full grade is lane work).
3. lit-HUF single-HUF scope check OWED per clean
   candidate (decoder; dc=0 verified here).
4. E3-6825 (dc=1, modes 0x202): dist-scope
   filing only; no band claim.
5. Q28 full-battery numbers (1580/1580 rt-ok,
   932 parsed, tc-hist, band 289) corroborated
   on 200-subset for rt-ok + shape; full 1580
   re-emit is lane work if demanded.
6. Heavy-identity direct read (Q28 S2) still
   un-done; invariance + trial pin (Q34) + this
   round's reproduction carry it.

## 7. Files

- This log only (heredoc drivers, zero scratch
  files). No commits.
