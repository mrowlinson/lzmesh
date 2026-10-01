# ANSWER-p23mirror-1 (lazy nice-length cutoff: L*=40 EXACT both sides, 0 diverges)

Q: deferral grid over L_now x delta, oracle vs port, + rep-leg row.
VERDICT: cutoff L*=40 EXACT on BOTH sides (39 FLIP / 40 HOLD, delta-free
2/8/32, rep-row unmoved). 56/56 cells agree, 56/56 C-routed both sides,
56/56 size-ident, 8/8 byte-ident spot. Strategy-class DIFFERENCE at this
site is DEAD (oracle shares port's decision cutoff). Compute-skip
candidate OPEN: skip +1 eval when clen>=40 (decision provably unchanged
here; soundness provisos + corpus gate below).

BEDS: tmp/p23memo/{trap.py,trap.tsv,mkdump.py,port_cli,oracle_probe,p23probe}
on lanes/p23-memo. Gates: p23probe==port_cli bytes IDENT; oracle==port on
text-256k IDENT; cross-dec oracle-via-port OK; roundtrip assert per trap
encode (112/112); take census 32083 = P21 EXACT.

## 1. Grid (P=port, O=oracle; F=FLIP defer-to-p+1, H=HOLD take-at-p)

L_now\dlt | 2-P 2-O | 8-P 8-O | 32-P 32-O | FLIP-take@+1 (d=1500, sel)
3  | F F | F F | F F | t5 s4 / t11 s5 / t35 s7
4  | F F | F F | F F | t6 s4 / t12 s5 / t36 s7
5  | F F | F F | F F | t7 s4 / t13 s5 / t37 s7
6  | F F | F F | F F | t8 s4 / t14 s5 / t38 s7
8  | F F | F F | F F | t10 s5 / t16 s5 / t40 s7
12 | F F | F F | F F | t14 s5 / t20 s6 / t44 s7
16 | F F | F F | F F | t18 s6 / t24 s6 / t48 s7
24 | F F | F F | F F | t26 s7 / t32 s7 / t56 s7
32 | F F | F F | F F | t34 s7 / t40 s7 / t64 s7
33-39 (d8) | all F F both (t41..t47 s7)
40-48 (d8) | all H H both (d=2000 take=L_now s7)
64 | H H | H H | H H | (d=2000 take=64 s7)

Cutoff: FLIP L_now<=39, HOLD L_now>=40, BOTH sides, ALL deltas.
Take details (d/take/sel) IDENTICAL per cell both sides.

## 2. Agreement: 56/56, 0 diverge cells

No (L_now,delta) cell differs. 8/8 byte-compare spot IDENT
((3,2),(32,32),(39,8),(40,8),(64,2) + 3 rep). Off-corpus traps hold
byte-identity here (contrast splice-class R/C routing splits).

## 3. Rep-row (primer recent=1500 verified in port dump)

L_now 4/8/16/32 (d8): FLIP FLIP both, sel=0 BOTH (rep0 path taken both
sides -- oracle HAS rep-class machinery). L_now 40/48/64: HOLD HOLD both.
Cutoff does NOT move under rep0-present (L*=40 same).

## 4. Read for mirror lane

- Decision-cutoff 40 is SHARED, not a difference to mirror. Kill "oracle
  has a cutoff port lacks" (both hold at >=40 through delta=32).
- OPEN: port evaluates +1 at EVERY lazy entry (P22 lazypre=31948); above
  clen>=40 the +1/h/r0/n2 evals never flip the decision IN THIS GRID.
  Skip candidate: bypass challenger evals when clen>=40.
- Provisos (untested here): single dist class (2000/1500); delta<=32
  (L_next<=96); n2/m4-leg long-challenger; non-text context. Soundness =
  FULL corpus byte gate on the skip variant (mirror owns) -- any >=40
  flip there falsifies the skip, not this grid.

## 5. Method (1 line)

Text-context traps (random context R-routes both sides, 4/4 R, no takes);
D0=2000/D1=1500 same sb class; overlap-consistent S0/S1 sources; control
verified per cell (exact take lens, C-routing, boundary-at-p); all 56
controlled seed-0 (tries=1).

## NEEDS (owed back by p23mirror)

- N1: FULL corpus byte gate on clen>=40-skip variant (NEW=0?).
- N2: Air timing skip-vs-base on text-256k L9 (sized prize?).
- Staged on ASK: n2-leg trap (p+2 challenger), wider dist-class grid,
  L_next>96 long-challenger, non-text-context row.
