# U34-Q34-LOG (query-probe hunter, Q34-RESMOKE)

Wall: read oq.py + Q29-log + R2 + MAILBOX tail only;
zero port/evidence/main-LZMESH contact; writes this
file only; no commits.

## 0. Smoke + rig record

- Rig path: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/oq.py
- argv: `python3 oq.py` (self-smoke) + `python3 -` heredoc
  drivers via importlib.spec_from_file_location (no new
  files; nothing written outside this log).
- cwd: /Users/mrowlinson/Projects/LZMESH-cleanroom
- Self-smoke: 0xE00 enc 518 ok 512 rt-ok; 0xE01 enc 285
  ok 512 rt-ok; 0xE05 enc 285 ok 512 rt-ok; 0xE09 enc
  285 ok 512 rt-ok. ALL 4 PASS. Q33 smoke-FAIL verdict
  SUPERSEDED (bad tool, not bad host). ORACLE ALIVE.
- Import smoke: encode/decode/verdict/parse_comp all
  present; E01 roundtrip rt-ok; encode output IS framed
  (tag 0x01, parse_comp dict, end_ok) — full in-wall
  re-emit, no sibling rig needed.

## 1. Reconstruction method

- RNG-verbatim Q29 S2: skew = random.Random(400000+f)
  shuffle of stated multiset (heavy 7 x hcount + light
  249 x lcount). Heavy-symbol IDENTITY out-of-wall
  (Q28 S2 unread) — resolved in-wall:
- Trial-cell pin (Q29 S7: f6000 D3-like, tc=13, ratio
  0.748): 6 heavy-set hypotheses (0-6, 1-7, 249-255,
  65-71, 248-254, 0-5+255) ALL give tc=13 len=1606
  ratio=0.7480 end_ok. EXACT match, identity-invariant.
- tc7-cell invariance: f6052 nff=3 under low/high/AG
  heavy sets (len 1594/1593/1593, +-1B only). Emission
  permutation-equivariant; classification robust to
  heavy-set guess. Chose heavy=range(7) for table.

## 2. Seven-cell classification (live oracle, E01 emit)

blobs TRUE-parsed single-COMP (dict + end_ok +
blklen==fo+10); dc=0 all 7 (scope-in on distc;
lit-HUF single-HUF needs decoder). nff = aux
ff-count, aux=blob[9:bo] per R2 operational def.
Pool rule: clean IFF nff<=1 else smear.

| f | chunk | n | len | tc | bo | auxlen | nff | pool | E01 | X00/X05/X09 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6052 | E3 | 2147 | 1594 | 7 | 29 | 20 | 3 | smear | ok/rt-ok | ok=EQ x3 |
| 6055 | E3 | 2147 | 1595 | 7 | 31 | 22 | 2 | smear | ok/rt-ok | ok=EQ x3 |
| 6058 | E3 | 2147 | 1590 | 7 | 25 | 16 | 2 | smear | ok/rt-ok | ok=EQ x3 |
| 6074 | E3 | 2147 | 1599 | 7 | 35 | 26 | 3 | smear | ok/rt-ok | ok=EQ x3 |
| 6108 | E5 | 2645 | 2167 | 7 | 35 | 26 | 3 | smear | ok/rt-ok | ok=EQ x3 |
| 6109 | E5 | 2645 | 2167 | 7 | 35 | 26 | 3 | smear | ok/rt-ok | ok=EQ x3 |
| 6118 | E5 | 2645 | 2161 | 7 | 30 | 21 | 2 | smear | ok/rt-ok | ok=EQ x3 |

Framing detail (decoder-lane handoff): modes 10/2/10/
2/2/2/2; lc 19/15/15/19/19/19/14; litc 2135/2134/
2135/2134/2632/2632/2633; dc 0 x7; m1=2 x7, m2=
1/0/1/0/0/0/0, m3=m4=0, hibits=0; ib 8/8/8/8/9/9/9.

Result: 7/7 tc7 CONFIRMED (framing reproduction of
Q29 harvest); nff distribution {2:3, 3:4}; pool rule
predicts SMEAR 7/7. tc7+nff1 cell still UNFILLED.
V1 self 7/7 rt-ok; V2 cross 21/21 ok=EQ (selector-
indifferent, no splits — extends Q29 V2 to tc7).

## 3. Twin P1/P2/P3 standing

- P1 (clean arm, tc3-7+nff<=1 -> clean): 0/7 cells in
  arm (all nff>=2). UNTESTED here, no falsifier.
  STANDS (as prior).
- P2 (smear arm, tc3-7+nff>=2 -> smear): 7 new tc7
  candidates filed, prediction SMEAR x7. Grade needs
  decoder lane (clean/smear verdict out-of-wall).
  PENDING, no divergence.
- P3 (nff discriminates, tc-split refuted): all tc7
  land nff>=2, consistent; no tc-split evidence.
  STANDS (as prior).
- Score: 3/3 prior standing held, 0 diverged, 0 new
  falsifiers. R2 G2 (tc7+nff1 unfilled) STAYS OPEN —
  this battery yields only nff>=2 at tc7. R2 G3 (289
  < 500 bar) untouched (framing-only, no pool adds).

## 4. Verdict up front

- Smoke: PASS 4/4. Oracle alive.
- Harvest reproduction: 7/7 tc7 confirmed via fixed
  oq re-emit (Q29 framing cells reproduced byte-
  level modulo +-1B heavy-identity equivariance).
- Pool-rule classification: 7/7 SMEAR-predicted
  (nff 2..3). Breaking vector NONE (no tc7+nff<=1
  smear-or-clean either way; no asymmetry: 7 self +
  21 cross all agree).
- Twin: reconfirm (no-diverge); G2 still owed.

## 5. Gaps / next-hunt input

1. tc7+nff1 lane-verdict OWED (decoder lane; this
   battery gives no nff<=1 candidate — texture hunt
   continues, or accept interpolation cover).
2. P2 grade on these 7 OWED (decoder clean/smear
   verdict per cell; framing + prediction filed S2).
3. lit-HUF single-HUF scope check OWED (decoder).
4. Band pool toward 500-scale OWED (lane work).
5. Heavy-symbol identity: converged in-wall via
   invariance + trial pin, but Q28 S2 direct read
   would hard-confirm (not needed for grades).

## 6. Files

- This log only (heredoc drivers, zero scratch
  files). No commits.
