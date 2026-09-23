# U34-Q36-LOG — lane-verdict relaunch: oracle-decode 20 clean + 20 smear-control

Lane: query-probe. Rig: tmp/queryprobe/oq.py FIXED (import-only, no new files).
Inputs read: oq.py full; U34-Q35-LOG.md full; TWIN-BLESSED-R2.md full;
MAILBOX.md tail (through L5230 = file end: #108 R147 latest row, R140 RECOUNT
open-legs 2→0, #107 latest refresh, G21-80/20). Q36-log-absent at start
(first Q36 writer storm-killed, no partial) → fresh write. No commits.

## §0 Verdict up front

BAND-CONFIRMED. Bar ≥18/20 BOTH arms:
- clean arm: 20/20 (tc7 + nff≤1 + gate + self-rt-ok; V2 60/60 EQ)
- smear control: 20/20 class (tc7 + nff≥2 + gate + self-rt-ok; V2 60/60 EQ)
- self 40/40 rt-ok; cross X00/X05/X09 120/120 EQ; 0 splits; 0 refuses.
Q28 standing carried (Q35 §4): CONFIRMED on 200-encode subset (200/200
rt-ok; 8 tc7 all nff≥2 reproduces Q28 pattern). Nothing in Q36 re-opens it.

Per-cell verdict def (oracle-only): PASS-clean = re-emit tc==7 AND nff≤1
AND single-COMP gate AND self rt-ok; PASS-smear = tc==7 AND nff≥2 AND gate
AND self rt-ok. V2 cross legs secondary (reported, all EQ).

## §1 Design

Recipe (RNG-verbatim Q34/Q28 S1, confirmed §1b): chunk E3 = D3-like
7×200+249×3 (n=2147), E5 = C2-like 7×200+249×5 (n=2645); multiset
list(range(7))×200 + lights×rep, shuffle random.Random(400000+f),
heavy=range(7) identity bytes; encode alg 0xE01 (self; cross X00/X05/X09).
Clean arm = Q35 §3 20 in-scope (E3-6825 dist excluded). Smear control =
20 sampled deterministic from Q35 §2 smear list, stratified 10 E3 + 10 E5
across nff 2..5: E3 6213/6228/6229/6263/6410/6443/6498/6533/6781/7037,
E5 6209/6216/6220/6221/6246/6253/6268/6276/6602/6356.

§1b recipe pins (before battery): variants A–D multiset order × alg
E01/E05 on E3-6206 + E5-6788. Winner A+E01 reproduces tc/bo/nff/dc/modes/
lc/litc/ib EXACT on all 8 pins incl 2 smear (E3-6213 nff3, E5-6209 nff4);
len(blob) wobbles ±1–2 vs Q35 len col on some (see §5 caveat; rule consumes
tc+nff only). Own runs deterministic across processes (6206 len 1593 ×3).

## §2 Clean arm 20/20 (len=Q36 len(blob); q=Q35 nff; X=X00/X05/X09)

E3 6206: len1593 tc7 bo27 nff1(q1) dc0 m2 lc11 litc2134 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6288: len1594 tc7 bo27 nff1(q1) dc0 m2 lc11 litc2134 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6299: len1587 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6347: len1592 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6496: len1587 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6500: len1591 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6577: len1587 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6598: len1587 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6748: len1586 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 6893: len1595 tc7 bo27 nff1(q1) dc0 m2 lc11 litc2134 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 7050: len1587 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 7119: len1587 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 7171: len1593 tc7 bo27 nff1(q1) dc0 m2 lc11 litc2134 gate1 rt1 X EQ/EQ/EQ PASS-clean
E3 7174: len1587 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 6288: len2159 tc7 bo27 nff1(q1) dc0 m2 lc11 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 6536: len2157 tc7 bo27 nff1(q1) dc0 m2 lc11 litc2631 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 6788: len2173 tc7 bo16 nff0(q0) dc0 m130 lc27 litc2631 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 6800: len2154 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 6964: len2153 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean
E5 7086: len2152 tc7 bo21 nff1(q1) dc0 m10 lc11 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-clean

Clean arm: 20/20 PASS-clean. E5-6788 nff=0 reproduces (strongest candidate).
All dc=0 (in-scope), all gate=1, all self rt-ok, V2 60/60 EQ.

## §3 Smear control 20/20 class

E3 6213: len1596 tc7 bo29 nff3(q3) dc0 m10 lc19 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6228: len1594 tc7 bo40 nff5(q5) dc0 m2 lc27 litc2136 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6229: len1595 tc7 bo34 nff4(q4) dc0 m10 lc27 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6263: len1592 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6410: len1593 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6443: len1592 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6498: len1594 tc7 bo34 nff3(q3) dc0 m10 lc27 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6533: len1593 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 6781: len1591 tc7 bo34 nff4(q4) dc0 m10 lc27 litc2135 gate1 rt1 X EQ/EQ/EQ PASS-smear
E3 7037: len1615 tc7 bo51 nff5(q5) dc1 m514 lc27 litc2136 gate1 rt1 X EQ/EQ/EQ PASS-smear/DIST
E5 6209: len2170 tc7 bo39 nff4(q4) dc0 m2 lc23 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6216: len2170 tc7 bo34 nff3(q3) dc0 m10 lc27 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6220: len2170 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6221: len2170 tc7 bo39 nff4(q4) dc0 m2 lc23 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6246: len2167 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6253: len2170 tc7 bo39 nff4(q4) dc0 m2 lc23 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6268: len2171 tc7 bo34 nff3(q3) dc0 m10 lc27 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6276: len2171 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6602: len2178 tc7 bo50 nff5(q5) dc0 m2 lc35 litc2632 gate1 rt1 X EQ/EQ/EQ PASS-smear
E5 6356: len2166 tc7 bo29 nff2(q2) dc0 m10 lc19 litc2633 gate1 rt1 X EQ/EQ/EQ PASS-smear

Smear control: 20/20 class-correct (nff exact 20/20, spread 2..5 both
chunks). All gate=1, all self rt-ok, V2 60/60 EQ. NOTE E3-7037: dc=1,
modes=514 — same scope-dist signature as E3-6825; class still smear-correct
but OUT of band scope (distc==0). In-scope smear subset 19/19. Verdict
holds under either counting (20/20 class, 19/19 in-scope).

## §4 Tally + verdict

Encodes 40 (E01) + self 40/40 rt-ok + cross 120/120 EQ (X00/X05/X09 legs,
0 refused, 0 DIFF, 0 splits — extends Q35 V2 no-split finding to the 40).
Bar ≥18/20 both arms: clean 20/20, smear 20/20 (19/19 in-scope). Verdict:
BAND-CONFIRMED. Q28 standing: CONFIRMED (carried, Q35 §4; untouched).

## §5 Caveats (verdict-immune)

(a) Q35 len-column wobble: Q36 len(blob) vs Q35 len col exact only 6/20
clean (6299/6347/6496/7171/7174/E5-6288/E5-6536 exact; rest ±1–2) while
EVERY categorical field (tc/bo/nff/dc/modes/lc/litc/ib) reproduces exactly
on all 40. Own runs deterministic across processes. Read: Q35 len col has
transcription slips (E3-6288 row duplicates E3-6206's row verbatim =
copy-slip signature). Rule consumes tc+nff only → verdict unaffected.
(b) Smear-pool dist audit still owed lane-side: control sampling hit 1 dist
(E3-7037) in 20 → Q35's 148 smear pool nominal count needs the same
dist-exclusion pass before G3 bar arithmetic (as Q35 §5 already flagged).
(c) Decoder grade on the 20 clean candidates still OWED (G2 close) —
unchanged; Q36 confirms framing-side only.

## §6 Gaps / next

- G2: decoder-lane grade of 20 clean candidates (filed §2 rows).
- G3: dist-exclusion pass over 148 smear pool (nominal counts) + bar.
- No re-probe owed: 40/40 class-exact, 160/160 decode legs green.
- Drivers: heredoc via sys.path import (no new files). Zero writes except
  this log. No LZMESH/ contact. No commits.
