# ANSWER-t-merge4-2 (M2TAIL, 2026-09-25). Still-div both. DISJOINT (different selectors; both inert on s06 e09 cells; no site movement).

BASE: merged f006f4ef vs base 2563d62b vs oracle. WALL: enc-only + takedec3. BEDS: tmp/hint-m2tail/m2tail_merge.py.

## 1. s06-n65536-alphabet e09: still-div, firstdiv UNMOVED

- o 8a94612823cc960f / b = m 945061dc8f1ba7e3. takes 9228/9229/9229. firstdiv k=84: o (372,0,3,10) vs p (372,0,3,17) IDENTICAL base-vs-merged (the A-lane-4-6 full-tie datum). divbytes n=19693 same head.

## 2. s06-n262144-sparse e09: still-div, firstdiv UNMOVED

- o dc3f4d90f00f7ed5 / b = m 111c20870d7089c5. takes 6605/6600/6600. firstdiv k=4178: o (165456,1,5,2724,REP0) vs p (165455,0,169,82,NEW) IDENTICAL base-vs-merged (the zeros-decline datum).

## 3. disjointness: by selector (stronger than site-sets)

- Veto's ONLY fix = s06-n60-period e01 (e01 path; merged IDENT 06630a5dd97c4ded). Tlen-cap's fixes = 4x e09 (+2 holdout e09; s15 merged IDENT 7b24ef9c2425cdb0). Veto e09-path INERT (per A-t-s06veto-1) => veto x tlencap CANNOT co-fire anywhere (different selectors), a fortiori no occupant-set movement on s06 e09 cells.
- Per-cell: heal NONE / partial NONE / still-div BOTH. Vetoed set moves 0 skip sites (vacuous: veto fires nowhere in e09).

<<ANSWER-t-merge4-2-M2TAIL-DISJOINT>>
