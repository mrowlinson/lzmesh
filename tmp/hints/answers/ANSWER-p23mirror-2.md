# ANSWER-p23mirror-2 (rep/n2-leg rules: r0l>=clen-2, n2l>=clen-1, 39/39 agree)

Q: rep-leg grid (r0l x clen) + n2-leg grid (n2l), oracle vs port, splits?
VERDICT: 39/39 agree (29 grid + 10 edge pins), 0 splits, take details +
sel-path identical every cell. r0 rule: win iff r0l>=clen-2 (force iff
r0l>=clen, else m4) -- BOTH sides. n2 rule: win iff n2l>=clen-1 (cause 5)
-- BOTH sides. No strategy-class difference on either leg.

BEDS: tmp/p23memo/{repn2.py,repn2.tsv} on lanes/p23-memo (general
implant-pair builder, primer recent=1500 verified, leg screens r0h==1 /
n2e==1 via q2probe, byte-ident q2probe==port_cli per cell 39/39).
Gates: roundtrips 78/78, C-routing all, 39/39 size-ident, 4/4 byte-ident
spot (band edges). All cells seed-0 (tries=1).

## 1. REP grid (port win/cause | oracle take; F1=FLIP1-rep, H=HOLD)

clen\r0l | 3 | 4 | 6 | 8 | 12 | 16 | 24
4    | F1/m4 | F1/frc | F1/frc | F1/frc | F1/frc | F1/frc | F1/frc
8    | H     | H     | F1/m4  | F1/frc | F1/frc | F1/frc | F1/frc
16   | H     | H     | H      | H      | H      | F1/frc | F1/frc

(Oracle column identical every cell; sel=0 all wins, sel=4/5 all holds.)
Edges: (8,5)H/(8,6)F-m4/(8,7)F-m4; (16,13)H/(16,14)F-m4/(16,15)F-m4.
Rule: r0l>=clen-2 wins; cause force iff r0l>=clen else m4. h-win 0/21
(kept cells; h sees same short candidate, loses sbduel too).

## 2. N2 grid (n2e==1 rows; F2=FLIP2-rep via sel 0)

clen=8:  n2l=4 H; 6 H; 7 F2; 8/16/32 F2 (cause 5 all wins)
clen=16: n2l=4/8/12/14 H; 15/16/32 F2 (cause 5 all wins)
Rule: n2l>=clen-1 wins. (INFERENCE: the -1 vs r0's -2 = extra skipped
literal at p+1; consistent, not separately proven.)

## 3. Agreement: 39/39, 0 diverge cells

Wins/losses/edges/paths identical. Combined standing: all 3 duel legs
(h: Q1 39|40 + cost boundary; rep; n2) + scope frontier + sel coding +
routing SHARED. Observable-decision mirror COMPLETE (this site set).

## 4. Read for mirror lane

- No decision rule left to mirror here. job23a (CLIFF-vs-FLAT) remains
  the decider for oracle's COMPUTE gate; duel/finder volume deletion is
  the endgame either way (per PARTIAL routing -- agreed).
- Duel-leg cost (losing-leg extend 190KB ~2-4%, PARTIAL #5) + my gate
  map => residual lazy cost is sub-40 eval volume, not decisions.

## NEEDS update: N3 STANDS (job23a covers it -- no new ask). No new NEEDS.
Staged on ASK: dist-dependence of r0/n2 edges (D fixed 2000/1500 here);
h-win-vs-r0 priority cells (dual-candidate plants); sub-40 eval census.
