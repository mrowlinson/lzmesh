# ANSWER-u-pins-1 (M0, 2026-09-26). UNDER-store DEAD: 72 stored BOTH sides; div = parse-choice. Onset n=183 exact. s11 unique 1/19 at first-div; rule general.

BASE: lanes/lane-4 @ 40b0eb8f (build 0 warn). WALL: oracle_probe + port_cli + takedec_m1 + input bytes. ZERO port/src. BEDS: tmp/m0/m0_pins1{a,b,c,d,e,f}.py + m0_common.py.

## 1. oracle behavior: REP take-m stored both sides (Q1)

- REPRO: o42 sha 495406396a848ac9 / p39 sha 3e1c15b136e6c5b3. t2=(72,2,100,1,REP) both. t3: o=(174,0,58,102,NEW) src72 / p=(174,2,56,1,REP) src175. lcp(72,174)=58, lcp(175,176)=56 exact.
- KO-72 (d72 5b->a4): oracle FALLS TO EXACT PORT SHAPE (o_len 42->39, takes 5/5 identical incl t3/t4). single-candidate fallback confirmed.
- KPself-keep72 (d73=d175=a4: lcp72=58, lcpself=0): PORT TAKES 72 TOO — both (174,0,58,102,NEW) src72. finder-offered, parse-lost.
- LADDER j=176..230 (KO@d[j]: lcp72=j-174, lcpself=j-176, pre-174 takes intact 3/3 all rungs): 13/13 AGREE. j176 (lcp72=2): both skip (min-len 3). j177..230 (lcp72 3..56): both TAKE 72 run0 d102 NEW. base (58/56) the SOLE div.
- T-evict DEAD: port reads 72 under K0 key at 13/13 rungs with pre-174 stores byte-identical to base → 72 IS in port's slot in base; port CHOOSES lits. T-duel/parse-choice LIVES: close call (0,58,102) vs (2lits+56,d1).
- 5b census: whole input has exactly TWO 0x5b: [72,174]. no head-evictor exists. slot2948 priors=1 (72 unique) → NOT a Q7-shadow cell at all.
- VERDICT: UNDER-store hypothesis DEAD. s11 needs NO store fix. re-route: duel/parse-price mechanism (DUEL-lane domain), not a take-m-store lever.

## 2. boundary: onset n=183 EXACT (Q2)

- n<=182 IDENT (ot174=(174,8,2,1) tail stub at 182). n=183 DIV, ot174=(174,0,9,102,NEW) src72. lane's (180,190] → 183.
- mid-input len threshold is 3 (ladder j177: oracle takes len3). onset-183 = TAIL effect (needs 9B to end), not a general gate.
- run ends: d[232]=0xce kills both (72-run [174,232), self [176,232); d[231]=00, d[130]=00).

## 3. transplant/sibling (Q3)

- transplant MOOT: no store gap on either side (both store 72; KP + ladder prove).
- sibling census (first-div oracle-NEW-read-of-REP-take-m): s11 UNIQUE 1/19 (only cell; others: 3 NEW-M + 13 NON-M + 3 takes-same).
- full-take scan (all 53 e09 vecs, coverage-limited): REP-M reads COMMON (1000s; sparse cells 100s each). rule rows for port-agree regions: s06 (212,209,3,3), s07-n4095 (1687,1583,3,112), s11-n4097 (298,96,3,229). rule general, port agrees elsewhere → no fix anywhere.

<<ANSWER-U-PINS-1-M0-PARSECHOICE>>
