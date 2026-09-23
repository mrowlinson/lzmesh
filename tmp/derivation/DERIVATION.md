# DERIVATION.md — port behavior → SPECFINAL-v2 clause → CR finding

Date: 2026-09-17. Stage-6 derivation lane. Wall kept: read SPECFINAL-v2
(full, S1-S7 + App A-E) + AMENDLOG (37 rulings) + FINDINGS CR-001..CR-308
read window + portrepo DECISIONS.md + portrepo README.md + codeaudit
AUDIT.md. No impldec/implenc .c contact. No port-source contact beyond
portrepo docs. No commits.

Refresh 2026-09-17 (prior edit): folded DECISIONS M5-M14 (u6b/u6h/u10/u11
landings + M1-revert round4), APPENDIX-F-ADJUD (R-E-B1/R-E-B8/R-D-B7),
COMP-VERIFY-R2, PERFMUST, refreshed OPEN-FIXES (13 closed + 3 ruled),
VERDICT-DRAFT. Refresh log: REFRESH-NOTES.md.
Refresh 2026-09-17 round3: folded DECISIONS M15 (u6i MTF +
u6j D-B7 + u14 E-B4) + M16 (u12 SHAPE-P + u6l ZA-fetch), FUZZDEC-R3
(FAIL-narrow, MTF proven, EXP-CAP persists), PERFMUST-R2 (post-M15:
(a) 90/288 unchanged, (b) 288/288 PASS), triage refresh2 (4 closed +
EXP-CAP/REV-LENIENT new, 14 open), DIFF61 (5/5 confirmed R3),
VERDICT-DRAFT refresh2 (~70%, decoder ~92%). No new .c contact.
Refresh log: REFRESH2-NOTES.md.
Refresh 2026-09-17 round4 (this edit): folded DECISIONS M17 (dec-u6k
EXP/REV + port_cli EXP-CAP caller fix, u16 M12 REFUSED) + M18 (enc-u16
M12 multi-block + enc-u15 SHAPE-P-LONG, M12-negative reproduced) + M19
(enc-u17 M12 later-block fix, 3-leg POSITIVE) + M20 (port_cli CLI-cap
fix for R4 TRUNC/REV-1024, repro-proven), FUZZDEC-R4 (FAIL-regression:
exp-5 gone, valid-ZA gone, 8/16 REV closed, TRUNC-1024 + REV-1968 new),
COMP-VERIFY-R4 (M18: 130 COMP, 128/130 self, 32/32 EXP ident) +
COMP-VERIFY-R5 (M19: M12 closed, 130/130 self, 175/179 both legs),
triage refresh4 (7 closed + 2 P0 new, 15 open) + CLAIMS-AUDIT (26/18/7,
CONTRA-open 2->0), VERDICT-DRAFT refresh3 (~76%, decoder ~96%; predates
R4/M19/M20). No new .c contact. Refresh log: REFRESH3-NOTES.md.
Refresh 2026-09-17 round5 (this edit): folded DECISIONS M21 (enc-u18
SHAPE-P-SUF + dec-u6p wrap-split, unit 474/0) + FUZZDEC-R5 second-hand
(TRUNC 2698->0, REV 1976->8, ZA 417 set-identical, added 0) +
FUZZDEC-R6 (null-delta: 425 identical REV8+ZA417, wrap falsified) +
COMP-VERIFY-R6 (179 zero-drift + SUF 144/144 + wrap SPLIT
lit-PASS/match-DIVERGE) + PERFMUST-R3 (post-M21: (a) 90/288 unchanged
0/288 bytes, (b)/(c) 288/288, A5 62/576, zeros-enc 2x, M12 window +
62880 tension) + DIVERGENCE-R4 (M16 battery: 20607 ENC-only, decode-0,
adv-0, E1/E2a/E2b) + PARITY-BRIDGE (0/288 gate proof + u19/u20
steering, S5-pinned) + u19 SHAPE-R headers (k-run rep-chain lane-side,
unmerged) + VERDICT-DRAFT refresh4 (~82%, decoder ~98%, 9/21 held,
predates M21/R6). No new .c contact. Refresh log: REFRESH4-NOTES.md.
Refresh 2026-09-17 round6 (this edit): folded DECISIONS M22 (enc-u19
SHAPE-R k-run rep-chain + enc-u20 E2a budget-split, unit 569/4 stale-m12
oracle-refuted) + M23 (dec-u6r #53 match-wrap FAIL, unit 636/6 = 4 stale
+ 2 BY-DESIGN, T6 7/7), COMP-VERIFY-R7 (M22: SHAPE-R 42/42 COMP ident
POSITIVE + E2a SPLIT-POSITIVE sched/o53/B1 exact TAIL13 falsified + 179
+4 ident 166 + shapesuf row-identical + HEAD-vs-freeze 179 ident, wrap
NOT rerun), APPENDIX-G-EDGE (R-C11-CLOSE caller-cap PROBABLE + cap-stop
PROVEN, R-R15-EDGE IMPL-DEVIATION tolerated + preempt PROBABLE, R-Q13-CELL
Q13 STANDS + dual-fault battery, C-NEW1 carve-out OPEN, C-NEW2 WATCH),
triage refresh6 (6 closed + match-FAIL TOP, 18 open 0 P0) + CLAIMS-R2
(35/17/9, #48 resolved, #56/#57 lane-side), VERDICT-DRAFT refresh5
(~84%, decoder ~97% w/ match caveat, 9/21 held; predates M22/M23/R7).
No new .c contact. Refresh log: REFRESH5-NOTES.md.
Refresh 2026-09-17 round7 (this edit): folded DECISIONS M24 (dec-u6q
P1-mech: e00 5B-overlong u<=254 C16-FAIL + ZA [9,bo)-slack tolerance,
unit 649/5 = 5 m22-e2a sliver pins BY DESIGN, old m12/wrap sets FIXED
lane-side) + M25 (enc-u21 SHAPE-R12 lead-r0-{1,2} + interior
singletons, unit 691/0 GREEN first since M20, T5 21/21 + T6 LIT2
6/6), FUZZDEC-R8 (M24 DUT: 425->423, 2 ZA slack closes PROVEN
narrowly, REV-8 overlong-FALSIFIED, added 0, 0 crash/nondet) +
COMP-VERIFY-R8 second-hand via triage9 (M24 DUT: E2a 29->34 TRUE
CEILING hit + sliver-8 8/8 ident + e00/ZA spots 37/37 + 246/246 +
triple row-identical) + COMP-VERIFY-R9 (M25 DUT: SHAPE-R12 21/21
flips POSITIVE + U21-LIT2 6/6 CONFIRMED + 14/14 rerun files
row-identical zero drift, unit 691/0 re-verified) + triage refresh9
(7 closed incl u21-PROVEN/E2a-PROVEN/u6q-SPLIT/pins-FIXED, 17 open 0
P0 2 P1, u6t 4th-mech hunt TOP, #53 tension STANDS, 7-vs-8
reconciled) + VERDICT-DRAFT refresh7 (~89%, decoder ~98%, encoder
~78%, 8/21 held; predates M25/R8-fuzz/R9). No new .c contact.
Refresh log: REFRESH6-NOTES.md.
Refresh 2026-09-17 round8 (this edit): folded DECISIONS M26 (enc-u23
SHAPE-R12B G==2-gap + lead-[1,1] via non-first lit3, 8 surgical
edits, u24-nonfinal excluded, u6t/u6u zero-code no-dec-merge, unit
721/3 = 3 m25-veto pins BY DESIGN) + COMP-VERIFY-R10 (M26 DUT:
SHAPE-R12B 21/21 flips POSITIVE + lit3 15/15 VERIFIED + LEAD11
6/6 + g2b reverse CONFIRMED + 16/16 rerun files row-identical
zero drift, unit 761/3) + DIVERGENCE-R5 (M22 DUT: ENC 20607->
18768 = E1 18189 + E2b 459 + E2c 120 NEW + E2a 0 CLOSED,
decode-0 holds, Adv-4 s313-maxlen REGRESSION pending-reprobe,
COMP 38.7%) + triage refresh10 (6 closes incl R5-folded/R9-leg/
E2a-DOUBLE/CLAIMS-R3, 19 open 0 P0 3 P1, E2b/E2c/s313 new,
TOKREPEAT refined, R10-bundle rollover, #53/#58 STANDS) +
CLAIMS-R3 (40/17/11: #56/#57a/#59/#61/#63 PROVEN, #57 split,
#58/#62 LANE-ONLY, #60 CONTRA[open]) + VERDICT-DRAFT refresh8
(~91%, decoder ~98%, encoder ~81%, 9/21 held; predates M26/R10).
u24 implement-only nonfinal (TOKREPEAT next); u26 ABSENT in all
allowed reads (no-show, not a lane). No new .c contact.
Refresh log: REFRESH7-NOTES.md.
Refresh 2026-09-17 round9 (this edit): folded DECISIONS M27 (enc-u24
U21-TOKREPEAT all-equal->REPEAT 6 hunks + enc-u26 E2c S5.4
take-gate r_last<10 veto 2 hunks, racer 09:20->09:31 sweep
caught by unit + reverted + re-applied verbatim, final enc
cmp-identical 3407 lines, dec untouched, u25 reads-only,
u6t/u6u zero-code no-dec-merge, unit 760/4 = 4 m22-shaper
E2c pins BY DESIGN, m25-shaper12 15/0 + veto 18/0 re-pinned
green mid-round) + M28 ABSENT (file ends M27; u25 E2b-term
merge-pending second-hand via triage11) + COMP-VERIFY-R11
(M27 DUT: TOKREPEAT 21/21 ident POSITIVE + E-long
unprompted generalization + E2c witnesses 21/21 + sweep
173/173 ident+legs VETOEXACT + bandext 82 flips mapped +
179 ROW-IDENTICAL + 16/18 files row-identical, unit 760/4)
+ BAT-R5 carried (folded round8, M22 ceilings doubly stale)
+ triage refresh11 (8 closes incl M26/M27 merges + u24/u26
PROVEN + R11-leg + m25 re-green, u25 LANDED, 18 open 3 P1
lane-less, E2b->E1 moves + g2b + u25 merge-watch + m22
pins new, #53/#58 STANDS) + CLAIMS-R3 held (40/17/11/7,
#62 -> compverify-closed direct) + VERDICT-DRAFT refresh9
(~92%, decoder ~98%, encoder ~84%, 8/21 held, G2 pins;
predates R11). No new .c contact.
Refresh log: REFRESH8-NOTES.md.
Refresh 2026-09-17 round10 (this edit): folded DECISIONS M28
(u25 E2b-term REFUSED on T5 111/9, oracle-32B T5b pin,
revert 3407/127544 M27-green, 810/0) + M29 (enc-u28 E2b
rework to 32B 5 hunks, u27 racer excluded, 3826 lines, dec
untouched, unit 807/3 = 3 F5 pins BY DESIGN, T5 145/145) +
COMP-VERIFY-R13 (M29 DUT: E2b CLOSED 21-cell 3 flips + 32B
pin 11/11 x3 + sweep 5/5 + R-sweeps 13/14 + E2c 3 + bandext
40 -> kept 64/64 + 179 ROW-IDENTICAL + 20/24 row-identical,
unit 807/3) + COMP-R12 second-hand via triage12
(M28-refused DUT=M27: 24/24 row-identical, revert 21/0-flip,
OPIN 11/11, sweep 5/5, 810/0) + triage refresh12 (4 closes
+ u28 LANDED + u27 PROGRESSED + u6v ABSENT, 18 open 3 P1
lane-less third round, n39-pins + u28-merge-watch + 35B-ban
+ R12-bundle, #53/#58 STANDS) + CLAIMS-R3 held (40/17/11/7)
+ VERDICT-DRAFT refresh10 (~93%, decoder ~98%, encoder ~85%,
8/21 held, G2 pins; predates M28/M29/R12/R13) + u27
SHAPE-R12CD headers (wiring hunks1-3, hunk4 owed, unmerged).
No new .c contact.
Refresh log: REFRESH9-NOTES.md.

Read notes:
- CR-900+ Evidence ids cited below come from SPECFINAL-v2's own Evidence
  lines (verified against spec text); FINDINGS tail past CR-308 unread in
  this lane. Chain for 900+ = spec-cited, not independently re-read.
- tmp/fullbattery/DIVERGENCE.md + round2/DIVERGENCE-R2.md ABSENT (read
  attempted, no such file). Divergence leg of task (1) unmapped at base; round5 maps BAT-R4
  (round4/DIVERGENCE-R4.md, M16 DUT); round8 maps BAT-R5
  (round5/DIVERGENCE-R5.md, M22 DUT) — base DIVERGENCE.md + R2 still
  absent (not re-attempted), checklist gates on battery instead.
- Appendices = SPECFINAL-v2 inline App A (PORT-MUSTS), B (PERF), C
  (API-SAFETY), D (CONST-TABLE), E (UNRESOLVED) + Appendix F adjudication
  (APPENDIX-F-ADJUD.md, read this refresh). No separate appendix files
  named in spec beyond these; none read beyond v2+F.
- Portrepo has README.md (skeleton) + DECISIONS.md; no LICENSE/NOTICE
  present (D10 OPEN, expected).
- Post-refresh evidence shorthand: M9/M10 = round-3 (dec-u6b + u11, unit
  115/0/5, smoke PASS 1232/0); M11 = round-3b (dec-D-B3 + u10 L0, unit
  116/0/4, smoke PASS); M12 = L0-62881 finding; M13 = round-3c dec-Huffman
  u6h (unit 116/0/4, smoke PASS, 8/8 oracle probes); M14 = round-4
  M1-revert per R-E-B1 (unit 127/0/4, smoke PASS 1232/0); R2 =
  COMP-VERIFY-R2 (pre-M13 binary: port COMP 64, self 64/64, ident 97/101);
  PERFMUST = perf lane (MUST a 90/288, b 105/288 STALE pre-M13, c 288/288
  both, xAP 288/288).
- Round3 shorthand: M15 = round-5 (dec-u6i MTF dedup + dec-u6j D-B7 ceiling
  + enc-u14 E-B4 signed no-op; unit 127/0/4, smoke PASS, MTF V1/V2
  forges byte-exact); M16 = round-5b (enc-u12 SHAPE-P periodic 2..8
  non-run no-H COMP + dec-u6l ZA-fetch fo==bo-iff-no-H leniency; unit
  127/0/4, smoke PASS, altAB35 25B + period7-n100 31B byte-identical
  both legs); R3 = FUZZDEC-R3 on M15 binary (107520 mutants + 2240
  valid, DIFF valid 61->0 + mut 620->5 expansion-5 byte-identical, ZA
  131+1475 + REV 16 set-identical, 0 crash); PERFMUST-R2 = post-M15
  re-measure (a FAIL 90/288 unchanged, b PASS 288/288 +183, c 288/288
  both, 0 NONDET, xAP 288/288, A1 PASS, A2 PASS* 1 skewed, A5 WARN).
- Round4 shorthand: M17 = round-6 (dec-u6k 3 EXP guards + REV-C21
  loop-top + port_cli cap min(walk,env); unit 318/0, smoke PASS, P0
  proof 1536B port==oracle ident; u16 M12 REFUSED on refutation);
  M18 = round-7 (enc-u16 M12 multi-block 53B + enc-u15 SHAPE-P-LONG;
  unit 318/0, smoke PASS; 53B live but roundtrip NOT, u15 45 diffs
  ALL RAW->COMP zero reverse); M19 = round-8 (enc-u17 later extra=
  ds-3 OptA, first frozen; unit 377/0 incl L0cap XFAIL->PASS, smoke
  PASS, 3-leg POSITIVE, M12 CLOSED roundtrip); M20 = round-9
  (port_cli cap = env-when-set else walk; unit 377/0, smoke PASS;
  R4R1/R4R2 identical, R4R3/R4R4 both-refused, expansion holds
  three-way); R4 = FUZZDEC-R4 on M17 binary (107520 mutants + 2240
  valid, exp-5 GONE 5/5, valid-ZA GONE 131/131, REV 8/16 closed,
  TRUNC-1024 2698 + REV-1968 new, 0 crash/nondet); COMP-R4 =
  M18-final (179 cells, port COMP 130, self 128/130, ident 162/179,
  32/32 EXP ident, 1 mutant edge); COMP-R5 = M19 (179 verbatim,
  self 130/130, both legs 175/179, M12 pair flipped, N35 holds,
  EXP byte-identical to R4).
- Round5 shorthand: M21 = round-9 (enc-u18 SHAPE-P-SUF p9..32 + suffix
  lanes + dec-u6p D-B2 wrap-split; unit 474/0, smoke PASS, 72/72 COMP
  self+oracle-accepts, 71/72 ident p31/e01 take-point, boundaries
  lane-exact, u6o never landed); R5 = FUZZDEC-R5 on M20 second-hand
  via triage5/verdict4 (107520 mutants + 2240 valid, TRUNC 2698->0,
  REV 1976->8 e00 carried, ZA 417 set-identical, added 0, 0 crash);
  R6 = FUZZDEC-R6 on M21 (107520 + 2240, 425 identical REV8+ZA417,
  valid 2240/2240 agree, 0 crash/nondet, wrap null-delta);
  COMP-R6 = M21 (179 zero-drift 130/130 self 175/175 162 ident +
  shapesuf 175 cells 144/144 COMP self+accepts 143/144 ident + wrap
  13 lit 2/2 agree match 0/7 diverge clamp 3/3); PERF-R3 = post-M21
  (288 cells (a) 90/288 unchanged 0/288 bytes (b)/(c) 288/288 xAP
  288/288 A1 PASS A2 PASS 0 skewed A5 WARN 62/576 + extra 37 parity
  16/37 xAP 35/37 xPA 37/37 M12 window + 62880 tension); BAT-R4 =
  DIVERGENCE-R4 M16 (59752 cells, ENC_DIFF 20607 only E1 20372+E2a
  234+E2b 1, decode 0, adv 180/180, COMP-match 9825/30432,
  cache-audited); PB = PARITY-BRIDGE (0/288 gate proof + gap map +
  u19/u20 gates S5-pinned, no new rules); u19 = SHAPE-R headers
  (k-run rep-chain k>=2 r>=3 L1/5/9 fires-last, compile PASS,
  unmerged).
- Round6 shorthand: M22 = round-10 (enc-u19 SHAPE-R k-run rep-chain
  k>=2 r>=3 L1/5/9 fires-last + enc-u20 E2a budget-split sched
  [16385,32768,r2] + TEST2/TAIL13; unit 569/4 = 4 stale m19-m12 pins
  asserting oracle-REFUTED 27/53B, smoke PASS; T5 SHAPE-R 52/52 incl
  n24 12+12 25B byte-ident + 8x4 G8-superset emission; T6 o53 EXACT +
  o79 IDENT 62880/62881/65535 U20-B1 CONFIRMED + TAIL13 sliver policy
  delta legal both legs; u6q reads-only no merge); M23 = round-11
  (dec-u6r #53 match_len wrapped||mc+2-overflow FAIL arm, 2 hunks + 1
  comment; unit 636/6 = 4 stale m12 + 2 BY-DESIGN P2/P4 flips,
  smoke PASS; T6 7/7 ALL-PASS transient, row-level owed to COMP);
  COMP-R7 = M22 frozen (179 +4 ident 162->166 E2a-only, self 130/130,
  both 175/175 + SHAPE-R 124 cells 42/42 COMP ident 2 fams 7 patterns
  3 sels + E2a 36 cells 29/36 ident sched/o53/B1 exact TAIL13
  FALSIFIED 8-cell slivers r1/r2 9..12 + shapesuf 175 row-identical
  R6 + HEAD-vs-freeze 179 ident u6r zero valid-shape effect, wrap NOT
  rerun dec-owned, unit 638/4 full-count, 0 nondet/crash); APP-G =
  APPENDIX-G-EDGE (R-C11-CLOSE caller-cap PROBABLE + cap-stop PROVEN,
  R-R15-EDGE cap512 IMPL-DEVIATION tolerated + preempt PROBABLE +
  discr cell, R-Q13-CELL Q13 STANDS + dual-fault battery, C-NEW1
  carve-out OPEN rec FAIL-both, C-NEW2 M12-tension WATCH, drafts
  D-G1..D-G4); CLM-R2 = CLAIMS-R2 (PROVEN 35 / LANE-ONLY 17 / CONTRA
  9: 6 resolved 3 open #39/#17b/#53; #48 resolved; #50/#51/#52/#54
  new PROVEN; #56 u19 + #57 u20 LANE-ONLY pre-merge; u20 WILL flip
  62880 expectation).
- Round7 shorthand: M24 = round-12 (dec-u6q P1-mech 2 surgical hunks:
  e00 5B-overlong u<=254 C16-FAIL + ZA [9,bo)-slack tolerance, 1
  port-newer comment residual kept; enc-u22 E2a-remainder 11 edits:
  SPLITMIN 9/RAWMAX 12 + sched floors + u22_tail_raw + RAW-tail
  branches, post-diff EMPTY; unit 649/5 = 5 m22-e2a sliver pins BY
  DESIGN, old m19-m12 9/0 + m21-wrap 8/0 FIXED lane-side, smoke PASS;
  proofs u6q 5/5 + u22 9/9 transient); M25 = round-13 (enc-u21
  SHAPE-R12 lead-r0-{1,2} + isolated interior singletons, 8 hunks,
  3007 lines cmp-identical, zero merge edits, no dec merge; unit
  691/0 GREEN first since M20; T5 21/21 flips sizes lane-EXACT
  self+oracle-accepts+p_dec_o, ident 9/21, 12/21 lead1 TOKREPEAT
  style; T6 U21-LIT2 CONFIRMED 6/6 accepts+ident); R7 = FUZZDEC-R7
  second-hand via triage9 (M23 DUT, 425->425 identical set, wrap
  FULLY excluded, #53 fuzz leg 0 flips, 0 crash/nondet); R8 =
  FUZZDEC-R8 on M24 (107520 + 2240, 425->423: 2 ZA slack closes
  byte-exact both-ok, REV-8 overlong-FALSIFIED, added 0, valid
  2240/2240 agree, 0 crash/nondet, R8R1==R7R1 R8R2==R7R2);
  COMP-R8 = M24 second-hand via triage9/verdict7 (E2a 29->34 TRUE
  CEILING hit + sliver-8 8/8 ident + e00/ZA spots 37/37 + 246/246 +
  179 + SHAPE-R + SHAPE-P-SUF row-identical, unit 649/5 confirms,
  7-vs-8 reconciled 5+2/5+3); COMP-R9 = M25 frozen (SHAPE-R12 40
  cells: 21/21 COMP flips legs 21/21 + U21-LIT2 6/6 CONFIRMED +
  vetoes 6/6 RAW + extras 6/6 + size pins 18/21; 179 + SHAPE-R 124
  + SHAPE-P-SUF 175 + E2a 36 + sliver-8 + e00/ZA 283 + EXP + M12
  ALL row-identical zero drift; unit 691/0 re-verified, 0
  nondet/crash).
- Round8 shorthand: M26 = round-14 (enc-u23 SHAPE-R12B G==2-gap
  [r2]/[r1,r1] via non-first lit3+extra0 + adjacent lead shorts
  L1/5/9, disjoint u19/u21, 8 surgical edits no-wholesale,
  post-diff == 6 u24-nonfinal edits only, port enc 3007->3369,
  u24 implement-only EXCLUDED, u6t/u6u FINAL zero-code no-dec-
  merge; unit 721/3 = 3 m25-shaper12-veto BY DESIGN, smoke PASS;
  T5 21/21 flips sizes lane-EXACT self+accepts+p_dec_o ident
  18/21, T6 g2b reverse S5.9.a); COMP-R10 = M26 frozen (SHAPE-
  R12B 45 cells: merge-7x3 21/21 COMP pins 21/21 legs 21/21
  ident 18/21 + LIT3 15/15 accepts 12/15 ident VERIFIED + LEAD11
  6/6 ident + g2b x3 reverse CONFIRMED + vetoes 7/7 RAW + extras
  6/6 + freeze 4/4; 179 + 40 + 124 + 175 + 36 + 8 + 283 + EXP +
  M12 ALL row-identical 16/16 zero drift; unit 761/3 = 721+16+
  24, 0 crash/nondet); BAT-R5 = DIVERGENCE-R5 M22 (59752 cells,
  ENC 18768 = E1 18189 + E2b 459 + E2c 120 + E2a 0, decode-0
  holds, adv-4 s313-maxlen REGRESSION pending-reprobe, COMP
  38.7%, cache-audited); CLM-R3 = CLAIMS-R3 (PROVEN 40 /
  LANE-ONLY 17 / CONTRA 11 [7 res, 4 open #39/#17b/#53/#60] /
  no-claim 7: +#56/#57a/#59/#61/#63 PROVEN, #57 split, #58/#62
  LANE-ONLY, #60 CONTRA[open]; refresh9 audit 7-correct + 2
  STALE u23/COMP-R9 folded here); u24 = TOKREPEAT-next
  implement-only (6 edits, no compile/probe/verdict); u26 =
  ABSENT all allowed reads (no-show, not a lane).
- Round9 shorthand: M27 = round-15 (enc-u24 U21-TOKREPEAT
S5.5 all-equal->REPEAT incl tc==1 6 hunks mtok/tokb/tok_eq
region + enc-u26 E2c S5.4 take-gate r_last<10 veto 2 hunks;
racer 09:20 M26+u24 -> 09:31 +u26 unflushed swept by cp,
caught by unit m22 42/0->38/4, E2c hunks reverted +
re-greened + re-applied verbatim; final enc cmp-identical
3407 lines, dec untouched, zero logic edits; build
zero-warning; unit direct 760/4 = 4 m22-shaper E2c pins BY
DESIGN, m25-shaper12 15/0 + veto 18/0 re-pinned green
mid-round; selftest OK; smoke PASS; T5a 21/21 ident was
9/21 flips 12/12 EXACT frozen 9/9 modes 0x48/0x08 siblings
frozen; T5b 18/18 pins+legs ident 15/18 F5 x3 E2b->E1
move; T6 TOKREPEAT-CLOSED/E2c-LIVE at merge; u25
reads-only; u6t/u6u zero-code); M28 = ABSENT (DECISIONS
ends M27; u25 E2b-term VERDICT merge-pending second-hand
via triage11: S5.4 9B-blocked skip + S5.3.a terminator,
n39 35B pin, REMOVES u26 veto -> M28 E2c re-proof owed);
COMP-R11 = M27 frozen 1712c060 (TOKREPEAT 40 cells: merge-7
21/21 ident pins 21/21 modes 12/12 legs 21/21 END-exact +
flips 12/12 sizedelta [0] + frozen 9/9 + e00 7/7 + vetoes
6/6 + extras 6/6 E-long generalization ident 25B + E2c
witnesses 21/21 pins flips 18/21 F6-kept legs 21/21
identmatch 21/21 + sweep 2132 316->143 flips 173/173
ident+legs VETOEXACT band n24..32 rlastmax 9 kept-10 +
bandext 116 flips 82 = 39 ident + 43 moves kept 24/24
legs 82/82 + knife-edge 9/10 on 2248 cells 0 violations
+ 179 ROW-IDENTICAL ident 166 + 16/18 files row-identical
movers = TOKREPEAT rows only + R12B/SHAPE-R/SUF/E2a/
sliver8/e00ZA/EXP/M12 row-identical + unit 760/4 = T4
EXACT, 0 crash/nondet); TRI-11 = triage refresh11 (8
closes + u25 LANDED + hunt lane-less + R11 drift-confined;
18 open 3 P1; E2b->E1 moves + g2b + u25 merge-watch + m22
pins new; #53/#58 STANDS; COMP-R10 not folded there —
direct here round8); CLM-R3 held (40/17/11/7, #62 ->
compverify-closed direct, u23/u24/u26 postdate R3);
VERD-9 = verdict refresh9 (~92% dec ~98% enc ~84%, 8/21
held, G2 pins; folds M26/M27 merge-proofs + R10 + APIFUZZ-R4
+ triage10; predates R11/M28/R9/R6/PERF-R4).
- Round10 shorthand: M28 = round-16 (u25 E2b SHAPE-R-TERM
REFUSED on T5 refutation 111/9: merged wholesale 3834 lines
zero merge edits -> n39 x3 COMP35 lane-layout-EXACT but
SELF-refused x3 + ORACLE-REFUSED x3 + NONIDENT x3 (oracle
32B COMP, u25 "35B pin" wrong) + sweep n19/27 agree,
n39/107/307 refused both sides, oracle 3B tighter; E2c legs
+ freeze HELD; U25-OVH + U25-LENORD REFUTED S5.9.a; T5b
oracle-32B pin tag01 ds39 bo21 fo21 lit R=8 zero-overhang
tok07C0 len ONE 0x04 modes0 tokc2 lenc2 litc8 distc0 + END
full hex; T4 merged gates green-but-blind 789/0 no
9B-blocked pin test-lane gap; REVERTED exact 4-hunk reverse
+ u26 veto restore final 3407/127544 = M27 size behavior
21/21; T6 re-gate build zero-warning + unit 810/0 27 bin
(m27-e2c-veto 21/0 landed mid-round) + selftest OK + smoke
PASS + revert-check 21/21; dec untouched); M29 = round-17
(enc-u28 E2b-term rework to oracle-32B: lit ZERO overhang
litc=j+R + tok 0xC0 kept + len ONE term extra R-3, 5 hunks
fwd/want/emit/364-line section; u27 racer 10:19:13+ landed
after 10:19:09 cp, residual EXACTLY u27 code, selective
state u28-verbatim u27-excluded per M26 precedent, u27 NOT
final; dec untouched lane == port + 1 comment; build
zero-warning; unit direct 807/3 = 3 m27-e2c-veto F5-E2bE1
n39 pins BY DESIGN asserting M27-true 45/RAW or 35/COMP vs
32B-COMP fix, test-lane-owned; selftest OK; smoke PASS; T5
145/145 ALL-PASS x3 runs A pin-family ident + B n39 ABC
32B layout EXACT + C sweep n19/27 agree n39/107 32B
n307 36B IDENT + D E2c coherence + E freeze; T6 E2b
CLOSED oracle-identical roundtrip, U25-OVH/LENORD closed
per M28 pin; final enc 3826 lines zero merge edits);
COMP-R13 = M29 frozen 36ab84f4 (E2b 36 cells: merge-7x3
21/21 EXACTLY 3 flips F5-n39 RAW45->COMP32 flipmatch
21/21 prebytes 18/18 non-F5 pins 21/21 legs 21/21 ident
21/21 + PIN P32-n39 x3 oracle 11/11 AND port 11/11 AND
full-hex ident all 3 sels + SWEEP e05 n19/27/39/107/307
post RAW25/RAW33/COMP32/COMP32/COMP36 = oracle EXACT ident
5/5 + RSWEEP (32,3,R) 6/7 ident R9 trailing-12 fail-safe
U25-HUF litc13>10 legs exact + R2 (32,R) 7/7 ident legs
7/7 term R-3 generalizes; E2b-TERM CLOSED n39-class
oracle-identical; 179 ROW-IDENTICAL ident 166 self
130/130 legs 175/175 + E2c witnesses diffrows EXACTLY 3
F5-e2bmove -> COMP32 oracle-ident + sweep 2132 UNTOUCHED
VETOEXACT 173/173 + bandext 116 diffrows EXACTLY 40
flip->kept-COMP oracle-identical flips 82->42 ident 39/42
kept 64/64 + keptlegs 64/64 + 3 ODDFLIP HUF-boundary
fail-safe UNCHANGED + 20/24 row-identical 4 improved 0
regress + TOKREPEAT/R/R12/R12B/SUF/E2a/sliver8/e00ZA
row-identical + unit 807/3 = T4 EXACT, 0 crash/nondet);
COMP-R12 second-hand via triage12 (M28-refused DUT=M27
POST cmp-IDENTICAL R11 frozen: revert 21 cells 0 flips
prebytes 21/21 pins+legs 21/21 identmatch 21/21 F5 x3
move carried + OPIN O32 11/11 + full-hex GENERALIZES +
sweep 5/5 = merge record exact + 24/24 files row-identical
179 ident 166 self 130/130 legs 175/175 + unit 810/0 =
M28 T6 EXACT, 0 crash/nondet; M27 CONFIRMED again,
DUT=M27 baseline frozen for u28 re-proof); TRI-12 =
triage refresh12 (4 closes + u28 LANDED + u27 PROGRESSED +
u6v ABSENT lane-less third round + drift-confined 24/24;
18 open 3 P1; n39-pins + u28-merge-watch + u27-wiring +
35B-ban + R12-bundle new; #53/#58 STANDS; COMP-R10 not
folded there — direct here round8); CLM-R3 held
(40/17/11/7, u28/u27 postdate R3, no R4 auditor); VERD-10
= verdict refresh10 (~93% dec ~98% enc ~85%, 8/21 held, G2
pins; folds M27 + R11 + R5 re-read + triage11; predates
M28/M29/R12/R13/R9/R6/PERF-R4); u27 = SHAPE-R12CD headers
(U23-R12C interior G>=3 + U23-R12D lead L>=3 one mechanism
lit esc3 + 255-chain rest; Tasks 1+2a+2b flushed reads +
shape plan + hunks1-3 decls/want/seam, terminator
untouched u28-owned; hunk4 OWED compile pending VERDICT
owed unmerged; U27-REM9 native last-long r<10->0 inside
layout; disjoint by feat >=1 wide gap; real-decoder plan
mandatory).

Base verdicts inherited (not re-derived here):
- AUDIT.md: NOT CLEAN. 7 MAJOR + 9 MINOR + 5 INFO. Fail-closed throughout:
  gaps reject (ret 0), never corrupt. Memory safety CLEAN both lanes.
  Root cause: lanes built vs v1; v2 closed many gaps as PROVEN but code
  only partly re-driven (Q2/Q17/Q18/Q26/Q28/Q33/Q34/Q35 reflected;
  Q1/Q3/Q4/Q5/Q6/Q7 NOT implemented). Round3: triage refresh2 closes
  DEC-MTF + E-B4 + D-B7-IMPL (lane-landed) + M1-REVERT (merged M14);
  M15 merges MTF/D-B7/E-B4 (gates green, V1/V2 byte-exact); M16 merges
  SHAPE-P + ZA-fetch (gates green, altAB/period7 byte-identical);
  R3 proves MTF (61->0 valid, 615/615 mut gone) and files EXP-CAP P0 +
  REV-LENIENT P1 as new. Round4: triage refresh4 closes M12-roundtrip
  + u15-merged + EXP-decoder/caller + REV-non-e00-8 + ZA-valid-131
  (PROVEN except u15 MERGED+oracle-accepts; audit CONTRA-open 2->0);
  M17 merges EXP/REV (P0 proof 1536B ident) but introduces TRUNC-1024
  + REV-1968 P0 regressions (R4 FAIL-regression); M18 merges u16
  (refuted, M12-negative) + u15 (45 RAW->COMP); M19 merges u17 (M12
  3-leg POSITIVE, 377/0); M20 CLI-cap fix repro-proven (R4R1-R4R4),
  R5 sweep owed; R4 proves exp-5 gone + valid-ZA gone + 8/16 REV;
  COMP-R5 proves 130/130 self + 175/179 both legs; 10 open groups
  stay (see §F). Round5: triage refresh5 closes TRUNC/REV-1968/M20/C11 PROVEN + files
E1/E2a/E2b + u6p/u18 pending (18 open 0 P0); M21 merges u18 (SUF
proofs) + u6p (lit-PASS/match-DIVERGE per COMP-R6, null-delta R6);
R5 proves TRUNC gone + REV-1968 gone + 425 carried; R6 proves
null-delta (REV-8 wrap falsified, ZA stable); COMP-R6 proves 179
zero-drift + 144/144 SUF + match-FAIL owed; PERF-R3 proves (a)
unchanged + (b)/(c) hold + zeros-enc 2x + M12 window + 62880
tension; BAT-R4 proves decode-0/adv-0 + quantifies E1/E2; PB proves
0/288 gate + u19/u20 steering; u19 lane-side unmerged. Round6: triage
refresh6 closes M21-merge/u18/lit-FAIL/R6/COMP-R6/PERF-R3 legs
(PROVEN except M21-merge MERGED; C11 holds) + files match-FAIL TOP +
S4.4 carve-out + u19 in-progress (18 open 0 P0, u20-absent STALE per
CLM-R2/M22); M22 merges u19 (SHAPE-R proofs) + u20 (o53/B1 exact,
TAIL13 slivers legal); M23 merges u6r (match-FAIL 7/7, row-level
owed); COMP-R7 proves SHAPE-R 42/42 ident + E2a SPLIT-POSITIVE +
179 +4 ident + u6r zero valid-shape effect (wrap NOT rerun);
APP-G rules C11/R-R15/Q13 (caller-cap + preempt PROBABLE, cap-stop
PROVEN, Q13 STANDS + battery) + flags C-NEW1 OPEN (rec FAIL-both =
now LANDED) + C-NEW2 WATCH; CLM-R2 grades 35/17/9 (#48 resolved,
#50/#51/#52/#54 PROVEN, #56/#57 MERGED this round, #39/#17b/#53
open). Re-audit still pending (G19). Round7: triage
refresh9 closes M25-merge/u21-PROVEN/FUZZDEC-R8/COMP-R8 legs/
E2a-remainder/u6q-SPLIT/m22-e2a-pins-FIXED (PROVEN except M25-merge
MERGED + u6q SPLIT; C11 holds) + files u6t-4th-mech-hunt TOP +
E2a-ceiling-note + U21-TOKREPEAT + u23 no-show (17 open 0 P0 2 P1,
R9-bundle rollover); M24 merges u6q (P1-mech proofs 5/5) + u22
(sliver proofs 9/9, old pin sets FIXED lane-side); M25 merges u21
(SHAPE-R12 21/21, LIT2 6/6, unit 691/0 GREEN); R8 proves 2 ZA slack
closes + REV-8 overlong-falsified + added-0; COMP-R8 second-hand
proves E2a 34/36 ceiling + sliver-8 8/8 + spots green; COMP-R9 proves
SHAPE-R12 21/21 + LIT2 6/6 + zero drift (14/14 rerun files
row-identical); #53 forged-vector tension STANDS (R8+R9 no wrap
rerun, credit M23 T6 only). Round8: triage
refresh10 closes R5-leg/R9-leg/M25-census/u21-PROVEN/E2a-DOUBLE/
CLAIMS-R3 (PROVEN except legs FOLDED/ran; C11 holds) + files
E2b-459/E2c-120/Adv-s313-pending/TOKREPEAT-refined/R10-bundle
(19 open 0 P0 3 P1, #53/#58 STANDS); M26 merges u23 (R12B proofs
21/21, lit3 verified, 721/3 pins BY DESIGN); COMP-R10 proves
R12B 21/21 + lit3 15/15 + LEAD11 6/6 + zero drift (16/16 rerun
files row-identical); BAT-R5 proves E1-1839/E2a-0/decode-0 +
Adv-4 pending; CLM-R3 grades 40/17/11 (#60 new open); #53/#58
tension STANDS (R10 no wrap rerun, credit M23 T6 only). Round9:
triage refresh11 closes M26-merge/u23-merge-PROVEN/M27-merge/
u24-compverify-PROVEN/u26-LIVE-proven/TOKREPEAT-row/R11-leg/
m25-pins-FIXED (PROVEN except merges MERGED + legs ran/FOLDED;
C11 holds) + files E2b->E1-moves/g2b/u25-merge-watch/m22-pins/
R11-bundle + u25 LANDED E2b-term VERDICT merge-pending (18
open 3 P1 lane-less, #53/#58 STANDS); M27 merges u24 (T5a
21/21 ident) + u26 (T5b 18/18 pins+legs, 760/4 pins BY
DESIGN, m25 re-pinned green); M28 ABSENT (u25 pending);
COMP-R11 proves TOKREPEAT 21/21 + E-long generalization +
E2c 173/173 VETOEXACT + bandext 82 mapped + 16/18
row-identical; BAT-R5 carried (M22 ceilings doubly stale);
CLM-R3 held 40/17/11 (#62 -> closed direct); #53/#58 tension
STANDS (R11 no wrap rerun, credit M23 T6 only). Round10:
triage refresh12 closes M28-refusal/u25-REFUTED/R12-leg/
m22-pins-FIXED (REFUSED/REFUTED/ran/FIXED; C11 holds) + u28
LANDED (E2b 32B VERDICT 78/78 real-decode, merge-pending
M29) + u27 PROGRESSED (R12CD wiring hunks1-3, hunk4 owed)
+ u6v ABSENT (hunt lane-less third round) + files n39-pins/
u28-merge-watch/u27-wiring/35B-ban/R12-bundle (18 open 3 P1,
#53/#58 STANDS); M28 REFUSES u25 (T5 111/9, oracle-32B pin,
revert M27-green, 810/0 GREEN); M29 merges u28 (T5 145/145,
807/3 pins BY DESIGN, u27 racer excluded); COMP-R12
second-hand proves revert 21/0-flip + OPIN 11/11 + 24/24
row-identical + 810/0; COMP-R13 proves E2b CLOSED 21-cell
3 flips + 32B pin 11/11 x3 + sweep 5/5 + R-sweeps 13/14 +
E2c 3 + bandext 40 + kept-legs 64/64 + 20/24 row-identical;
BAT-R5 carried (M22 ceilings triply stale); CLM-R3 held
40/17/11 (u28/u27 postdate R3); #53/#58 tension STANDS (R13
no wrap rerun, credit M23 T6 only).
- DECISIONS.md MERGE-M1..M21: merge gates green 2026-09-17 throughout
  (make all zero warnings; make unit exit 0; make selftest OK). M3 smoke
  (77 seeds) showed raw-only buckets ENC_DIFF 231 + DEC_ZERO_ASYM 231;
  M10/M11/M13-M21 smoke = PASS (1232 cells, 0 fail, empty
  buckets). MERGE-M1 CONFLICT CLOSED by M14: dual full+bare REVERTED
  per R-E-B1 SPEC-WINS; lzmesh.h + port_cli + unit re-pinned
  full-form-only (D5 superseded, O4 resolved), unit 127/0/4, smoke
  PASS. M15 adds MTF dedup + D-B7 ceiling + E-B4 signed (V1/V2 forges
  byte-exact). M16 adds SHAPE-P periodic COMP + ZA-fetch leniency
  (altAB35 25B + period7-n100 31B byte-identical both legs; one-sided
  115/12/4 window closed in-round). M17 merges dec-u6k EXP/REV +
  port_cli min-cap (P0 proof 1536B ident; unit 318/0, smoke PASS;
  u16 M12 REFUSED on refutation). M18 merges u16 53B + u15 LONG
  (unit 318/0, smoke PASS; M12-negative reproduced, u15 45 flips).
  M19 merges u17 later-block fix (unit 377/0, smoke PASS, 3-leg
  POSITIVE, M12 CLOSED roundtrip; u6m dec NO-OP). M20 CLI-cap fix
  env-when-set (port_cli only; unit 377/0, smoke PASS; R4R1-R4R4
  repro-proven, expansion holds). M21 merges u18 SHAPE-P-SUF + u6p
wrap-split (unit 474/0, smoke PASS, zero merge edits). Both trees
byte-identical to lanes
  post-M21 (M17-M19 + M21 zero merge edits; M20 merge-side 1-line
caller fix; M21 unit 474/0, smoke PASS, SUF 72/72 self+accepts 71/72
ident p31/e01 take-point, boundaries lane-exact, wrap-split D-B2-only
+26, u6o never landed). M22 merges u19 SHAPE-R + u20 E2a-split
(selective-then-wholesale, cmp-identical, zero merge edits; build
zero-warning; unit 569/4 = 4 stale m19-m12 pins asserting
oracle-REFUTED 27/53B test-lane-owned; selftest OK; smoke PASS;
T5 52/52 SHAPE-R incl n24 12+12 25B byte-ident + 8x4 G8-superset;
T6 o53 EXACT + o79 IDENT U20-B1 CONFIRMED + TAIL13 slivers legal;
u6q reads-only). M23 merges u6r match-FAIL (wholesale + 1 comment;
build zero-warning; unit 636/6 = 4 stale m12 + 2 BY-DESIGN P2/P4
flips test-lane-owned; selftest OK; smoke PASS; T6 7/7 ALL-PASS
transient). M24 merges u6q P1-mech (2 surgical hunks, 1 port-newer
comment residual kept, code identical) + u22 E2a-remainder (11 edits,
post-diff EMPTY); build zero-warning; unit 649/5 = 5 m22-e2a sliver
pins flipped to NEW R7-oracle shapes BY DESIGN (test-lane-owned);
old m19-m12 9/0 + m21-wrap 8/0 FIXED lane-side; selftest OK; smoke
PASS; proofs u6q 5/5 + u22 9/9 transient. M25 merges u21 SHAPE-R12
(wholesale 3007 lines, delta exactly 8 u21 hunks, zero merge edits,
no dec merge — u6s planning-only, u6q already M24); build
zero-warning; unit 691/0 GREEN (first 0-FAIL since M20; M24's 5 pins
fixed test-lane-side incl new m24-e2a-tail 18/0 + m24-u6q-dec 19/0,
byte-freeze holds, 654+37=691 exact); selftest OK; smoke PASS; T5
21/21 SHAPE-R12 flips sizes lane-EXACT + T6 LIT2 6/6 CONFIRMED.
Merge gates green incl unit (G2 re-greened). M26 merges u23
SHAPE-R12B (8 surgical edits, no wholesale, u24-nonfinal
excluded, u6t/u6u zero-code no-dec-merge; build zero-warning;
unit 721/3 = 3 m25-shaper12-veto adjacent-shorts BY DESIGN
asserting oracle-REFUTED u21-veto bytes, test-lane-owned;
selftest OK; smoke PASS; T5 21/21 flips sizes lane-EXACT
self+accepts+p_dec_o, ident 18/21, lit3 oracle-verified, T6
g2b reverse style-delta S5.9.a). Merge gates green except unit
(G2 re-reds on pins). M27 merges u24 TOKREPEAT (6 hunks
mtok/tokb/tok_eq, T5a 21/21 ident was 9/21 flips 12/12
EXACT frozen 9/9 modes 0x48/0x08 siblings frozen) + u26 E2c
veto (2 hunks r_last<10, T5b 18/18 pins+legs ident 15/18
F5 x3 E2b->E1 move); racer 09:20->09:31 sweep caught by
unit + reverted + re-applied verbatim, final enc
cmp-identical 3407 lines, dec untouched, u25 reads-only,
u6t/u6u zero-code; build zero-warning; unit direct 760/4
= 4 m22-shaper E2c pins BY DESIGN asserting oracle-REFUTED
u19-COMP bytes, test-lane-owned; m25-shaper12 15/0 + veto
18/0 re-pinned green mid-round (post-u24/post-u23 pins,
independent corroboration); selftest OK; smoke PASS.
Merge gates green except unit (G2 stays RED on pins).
M28 REFUSED u25 (merged 3834 lines zero edits -> T5 111/9
refutation: n39 COMP35 SELF+ORACLE-refused + NONIDENT vs
oracle 32B; E2c legs + freeze HELD; U25-OVH/LENORD REFUTED;
T5b oracle-32B pin full hex; T4 green-but-blind 789/0;
REVERTED 3407/127544 M27-green; T6 re-gate build
zero-warning + unit 810/0 GREEN 27 bin + selftest OK +
smoke PASS + revert-check 21/21; dec untouched). M29 merges
u28 (5 hunks lit-zero-overhang + tok-C0 + len-R-3, u27 racer
excluded per M26 precedent, 3826 lines verbatim, dec
untouched; build zero-warning; unit direct 807/3 = 3
m27-e2c-veto F5 pins BY DESIGN asserting 45/RAW or 35/COMP
vs 32B-COMP fix, test-lane-owned; selftest OK; smoke PASS;
T5 145/145 ALL-PASS x3 runs pin-ident + n39-layout + sweep
+ E2c + freeze; T6 E2b CLOSED oracle-identical). Merge
gates green except unit (G2 GREEN at M28/R12 810/0, back RED
on pins at M29/R13 807/3).
- VERDICT-DRAFT refresh3 (read this round): NO-GO publish / NO-GO general
  byte-identity; ~76% to publishable (decoder ~96%, encoder ~60%,
  verification ~60%, publish ~32%); 9/21 gates GREEN held. Predates R4
  (P0 fix-proven/R4-owed, EXP-5/REV-16/ZA-count expected — R4 now
  answers: exp-5 gone, 8/16 REV, valid-ZA gone, TRUNC/REV-1968 new),
  M19 (M12-negative then, now CLOSED roundtrip) and M20 (CLI-cap fix);
  COMP-R3 era (R4/R5 supersede: 130/130 self, 175/179 both legs).
VERDICT-DRAFT refresh4 (read this round): NO-GO publish / NO-GO
general byte-identity; ~82% to publishable (decoder ~98%, encoder
~65%, verification ~72%, publish ~35%); 9/21 gates GREEN held. Folds
BAT-R4 decode-0/adv-0 + R5 TRUNC/REV-1968 PROVEN-closed + M19/M20 +
triage refresh5 (18 open 0 P0) + u6p/u18 lane-complete pending.
Predates M21 (absent, not skipped), R6, COMP-R6 direct, PERF-R3,
fullbattery-R5 — round5 supersedes on those (M21 merged, R6
null-delta, COMP-R6 SPLIT, PERF-R3 current, SUF 144/144).
VERDICT-DRAFT refresh5 (read this round): NO-GO publish / NO-GO
general byte-identity; ~84% to publishable (decoder ~97% w/ fresh
match-divergence caveat, encoder ~70%, verification ~78%, publish
~36%); 9/21 gates GREEN held. Folds M21/R6/COMP-R6-direct/PERF-R3/
triage-refresh6/PARITY-BRIDGE/u19-u20-headers (u20 EXISTS, NO M22
at read). Predates M22/M23 (absent, not skipped), COMP-R7,
APPENDIX-G, CLM-R2 — round6 supersedes on those (u19/u20/u6r
merged, SHAPE-R 42/42 ident, E2a SPLIT-POSITIVE, match-FAIL
landed 7/7 row-level owed, C11/R-R15/Q13 ruled, G2 RED-by-pins).
VERDICT-DRAFT refresh7 (read this round): NO-GO publish / NO-GO
general byte-identity; ~89% to publishable (decoder ~98%, encoder
~78%, verification ~85%, publish ~40%); 8/21 gates GREEN held (G2
stays RED on NEW 649/5 pin-churn, zero code risk). Folds M24
(u6q-merged + u22-PROVEN 34/36 ceiling + 8/8 class + 7-vs-8
reconciled) + COMP-R8-direct (E2a +5 only, zero drift elsewhere, 283
spots green) + triage-refresh8 + u21-wiring (hunks1-3, hunk4 owed,
NOT merged). Predates M25 (absent, not skipped), FUZZDEC-R8 (absent
— frozen-pool flips undecided there), COMP-R9, triage9 — round7
supersedes on those (u21 merged+proven 21/21 + LIT2 6/6, R8 425->423
2 slack closes + overlong-falsified, R9 zero drift, G2 re-greened
691/0).
VERDICT-DRAFT refresh8 (read this round): NO-GO publish / NO-GO
general byte-identity; ~91% to publishable (decoder ~98%, encoder
~81%, verification ~87%, publish ~42%); 9/21 gates GREEN held (G2
GREEN 691/0, R9 re-confirms). Folds M25 + FUZZDEC-R8-direct +
COMP-R9-direct + BAT-R5 (M22: 18768 = E1 18189 + E2b 459 + E2c
120 + E2a 0, decode-0, Adv-4 pending) + triage-refresh10 +
CLAIMS-R3 + u6t-FINAL-negative + SQ-u6t-1/2 (headers-only) +
u23-VERDICT-live merge-pending (headers-only). Predates M26
(absent, not skipped), COMP-R10 — round8 supersedes on those
(u23 merged+proven 21/21 + lit3 15/15 + LEAD11 6/6, R10 zero
drift, G2 re-reds 761/3 on pins).
VERDICT-DRAFT refresh9 (read this round): NO-GO publish / NO-GO
general byte-identity; ~92% to publishable (decoder ~98%, encoder
~84%, verification ~89%, publish ~44%); 8/21 gates GREEN held (G2
RED-ON-PINS 760/4, M26 veto pins re-greened mid-M27). Folds M26/M27
merge-proofs + COMP-R10-direct + APIFUZZ-R4 (GREEN contract,
API-axis not perf/fuzz) + triage-refresh10 + MAILBOX-10 + CLAIMS-R3
held. Predates COMP-R11 (absent ENOENT there, not skipped), M28,
FUZZDEC-R9, fullbattery-R6, PERFMUST-R4 — round9 supersedes on R11
(TOKREPEAT compverify-PROVEN 21/21 + E2c 173/173 + 16/18
row-identical, M27 CONFIRMED) + triage11 (u25 LANDED, hunt
lane-less, E2b->E1 moves, m22 pins).
VERDICT-DRAFT refresh10 (read this round): NO-GO publish / NO-GO
general byte-identity; ~93% to publishable (decoder ~98%, encoder
~85%, verification ~90%, publish ~46%); 8/21 gates GREEN held (G2
RED-ON-PINS 760/4). Folds M27 merge-proofs + COMP-R11-direct +
R5 re-read direct (18,768 triply stale) + triage-refresh11 +
MAILBOX-11 + CLAIMS-R3 held + u25-VERDICT lane-side (now
REFUTED). Predates M28 (absent ENOENT there, not skipped),
M29, COMP-R12, COMP-R13, FUZZDEC-R9, fullbattery-R6,
PERFMUST-R4 — round10 supersedes on M28 (u25 REFUSED 111/9 +
oracle-32B pin + revert 810/0) + M29 (u28 merged 145/145 +
807/3) + R12 second-hand (revert 21/0-flip + OPIN 11/11 +
24/24 row-identical, M27 CONFIRMED again) + R13 (E2b CLOSED
21-cell 3 flips + 32B pin + sweep + R-sweeps + bandext 40 +
kept-legs 64/64 + 20/24 row-identical, M29 CONFIRMED) +
triage12 (u28 LANDED, u27 wiring, u6v ABSENT lane-less third
round, n39-pins, 35B-ban, m22 FIXED).

Status tags: PASS = audit-passed or merge-green; MISSING = audit MAJOR;
PARTIAL = part-passed; OPEN = spec/interim open held correctly; BLOCKED =
cannot verify until a MISSING lands.

## A. Decoder behaviors

| Port behavior | v2 clause | CR (per spec Evidence) | Status |
|---|---|---|---|
| Buffer API only, no streaming/lane code | S1.1, P-D1 | CR-1028/1029/1032/1040-1044 | PASS |
| Selector set {E00,E01,E05,E09}, mask 0x223, pre-S0 reject | S1.2 | CR-992/1030/1031/1022/1143/1178/964/1010/1012/130 | PASS (invalid→0/0 pre-S0) |
| Full-form entry + bare interior dispatch | S1.3 [Q20] | CR-1030/1033/022/964/040/1010/1012/1013 | PASS: R-E-B1 SPEC-WINS (PROVEN, F-ADJUD §1); M14 reverted M1 dual-accept, header+CLI+unit re-pinned full-only, unit 127/0/4, smoke PASS; CLI probe bare/wide/neg exit 10 |
| Selector-blind decode, no sniff | S1.4, P-D2 | CR-993/1030/1032/1152/1291 | PASS |
| Scratch table (dec 65536; enc 323468/1372044/1388428/8728460) | S1.5 | CR-1031/1206/1208/1212/1306/1332/1338 | PASS |
| NULL scratch == explicit; determinism | S1.6 | CR-1031/1086/1206/1212/1231 | PASS |
| API edges (enc0=ff, dec0=0, enc1 7B, trunc 0, tiny prefix, NULL rules) | S1.7 | CR-1031/1042/1074/1206/1209/1212/1143 | PASS |
| Sizer framing-only + END-exact + bit31 gate | S1.8 [Q9/Q10] | CR-1044/1327/1329/1146/076/077/078/042/053/125 | PASS |
| Tags 00/01/FF, else 0-only | S2.1 | CR-1092/1152/1209/1291 | PASS |
| RAW shape (memmove min(ds,rem), ds0 reject, recents carry) | S2.2 | CR-1096/1100/1102/1208/1209 | PASS |
| COMP header (tag+ds@1+bo@5+fo@7, len fo+10; C2/C4/C5/C6; D>fo→COMP) | S2.3 [Q1] | CR-965/969/1010/1013/1096/1102/042/053/102/125/585 | PASS |
| C6/C7 strict; sizer-END-exact vs decoder-ignore-trailing | S2.4 [Q8] | CR-1096/1098/1102/1253/1291/053/092-095/125/127 | PASS |
| Footer 5×u16 + Q2 modes pack; C8-C12 count gates | S2.5 [Q2/Q12] | CR-1019/1290/1332/1334/050/073/332/052/042 | PASS: D-B4 CLOSED M9 (counts_ok live; R2/PERFMUST zero over-accept) |
| count0 → RAW (HUFFMAN/REPEAT+0 reject) | S2.6 | CR-1091/1093/1094/1254/1262 | PASS general rule; OPEN R-010 (gate len0) |
| Degenerates (empty→ff, A→7B, min2-ACCEPT) | S2.7 | CR-1031/1084/1098/1143/1145 | PARTIAL: framing vectors PASS; min2-ACCEPT CLOSED-PROVEN (BAT-R4 adv 180/180: 27B->16MiB exact like Apple, S2.7 satisfied; fetch M9/M13, MTF/SHAPE-P/ZA M15/M16, EXP/REV M17, M12-roundtrip M19, SUF/wrap M21 all landed) + fresh-22 CLOSED (BAT-R4 probe.log byte-identical all selectors); remaining unproven: pads/wrap-pair/K28/C14-vs-C16 (G6) |
| Container walk (sum ds, END-exact, 0 trailing, +2 clamp) | S2.8 | CR-920/972/1064/1090/1102/1128/1165 | PASS |
| Four substreams + fetch order | S3.1 | CR-1019/1256/1290/1332/1334 | PASS shape; fetch-order CONFIRMED (M7 U9-R1, M10 both-legs ident, R2 64/64, M16 altAB/period7 both legs, COMP-R5 130/130 self + 175/179 both legs, COMP-R6 179 zero-drift + shapesuf 144/144 self-exact, COMP-R7 179 +4 ident E2a-only + shapesuf row-identical + HEAD-vs-freeze 179 ident (u6r zero valid-shape effect) + COMP-R8 second-hand 179 + SHAPE-R + SHAPE-P-SUF row-identical + COMP-R9 179 + 124 + 175 + 36 + sliver-8 + e00/ZA 283 + EXP + M12 ALL row-identical zero drift (u21/u22 move no valid-shape cell outside new corpora) + COMP-R10 179 + 40 + 124 + 175 + 36 + sliver-8 + e00/ZA 283 + EXP + M12 ALL row-identical zero drift (u23 moves no valid-shape cell outside new corpus; R12-40 rerun = u19/u21/u23 disjointness on merged bytes) + COMP-R11 179 ROW-IDENTICAL ident 166 self 130/130 legs 175/175 + 16/18 files row-identical (movers = exactly the TOKREPEAT rows: SHAPE-R12 rerun 12 LEAD1 + E-long -> ident, 24 R10 HEX lines deleted; R12B/SHAPE-R/SUF/E2a/sliver8/e00ZA/EXP/M12 ALL row-identical; R12B rerun = u23 disjoint from u19/u21 fixes) + COMP-R12 second-hand via triage12 (M28-refused DUT=M27 POST cmp-IDENTICAL R11 frozen: 24/24 files row-identical, M27 CONFIRMED again) + COMP-R13 179 ROW-IDENTICAL ident 166 self 130/130 legs 175/175 + 20/24 files row-identical (4 diffs = E2c-witness 3 + bandext 40, ALL improvements to oracle-identical with exact legs, 0 regress; R12B/SHAPE-R/SUF/E2a/sliver8/e00ZA/TOKREPEAT/EXP/M12 ALL row-identical; E2b moves no valid-shape cell outside E2b corpus)) |
| Modes RAW/REPEAT/HUFFMAN dispatch; 3-7 reject | S3.2 | CR-1090/1093/1192/1256/1291/1332 | PASS dispatch + all paths live (RAW/REPEAT M9, Huffman M13; 8/8 oracle probes) |
| Lane framing + index-at-END | S3.3 [Q3] | CR-1090/1093/1094/1134/1186/1190/1291/069/070/100/101 | PASS: D-B1 CLOSED (u6b RAW/REPEAT fetch M9 + u6h Huffman-in-fetch-order M13; R2 95/101, M13 8/8) + u6l ZA-fetch leniency M16 (fo==bo iff no-Huffman, unused-nonempty parse+ignore, FETCH2 superseded, dist_n removed; altAB35 + period7-n100 both legs byte-exact; R4: valid-ZA 131/131 GONE (CLOSED-PROVEN), mut-ZA 1475->417 strict subset stays P1 (R4R6); R5 holds 417 set-identical (R5R2==R4R6 second-hand); R6 null-delta 417 set-identical R4->R5->R6 (wrap untouched, non-wrap mechanism); COMP-R6 match-saturate DIVERGES 0/7 (lane P2/P4 flip prediction FALSIFIED); M23 u6r match-FAIL LANDED (T6 7/7 ALL-PASS, 2 stale accept-pins flip BY DESIGN); COMP-R7 did NOT rerun wrap (dec-owned, L-site 27B->79B layout change, lane update first); HEAD-vs-freeze 179 ident certifies u6r zero valid-shape effect; row-level PROVEN owed (decode round; R7 second-hand: #53 fuzz leg 0 flips as predicted, wrap family FULLY excluded M21+M23, COMP-R8/R9/R10/R11 also no wrap rerun — tension STANDS #53/#58, credit M23 T6 only); u6q ZA-slack LANDED M24 (off>br_len slack-ACCEPT + reverted-copy discriminator P3 0->20 ZA; R8 PROVES 2/417 slack closes byte-exact both-ok (s06-n64-alphabet e09 bit3 + s10-n63-sparse e01 bit1), arm live per M24 T6 P3, remainder 415 NON-SLACK e00 288/e01 49/e05 44/e09 34; COMP-R8 spots second-hand 37/37 valid-shape no-op + 246/246 mutant differential agree; COMP-R9/R10/R11 e00/ZA 283 reruns row-identical, decode frozen, no dec merge M27); 4th-mech hunt: u6t FINAL NEGATIVE second-hand via verdict8/M26 (no v2 mechanism, SQ-u6t-1 e00-gate + SQ-u6t-2 ZA-unused-skip filed, zero code) owns the spec-side, hunt now LANE-LESS (u6t/u6u zero-code Finals per M27 T1 via triage11; u6v ABSENT ENOENT per triage12, third round, no dec merge M26/M27/M28/M29), FUZZDEC-R9 decides post-spec-answer; COMP-R12 second-hand 24/24 row-identical + COMP-R13 e00/ZA 283 row-identical re-frozen, decode frozen, no dec merge M29; COMP-R12/R13 also no wrap rerun — tension STANDS #53/#58, credit M23 T6 only) |
| Bit-reader equality + 8B overread | S3.4 | CR-1091/1093/1094/1255 | PASS: u6h peek-pad + strict consume (M13 probes green) |
| Batch 40 symbols / 16 suffix, all-lanes refill | S3.5 | CR-947/1090/1093/1256/1262 | PASS: landed with fetch (M9/M13; skew probes incl 850-tok/788-dist refill) |
| Header chain order + suffix onset d>=9 | S3.6 | CR-1090/1093/1141/1256 | PASS: D-B3 CLOSED (u6b suffix M9/M11 + u6h suffix-continued M13; B4/B5b probes) |
| Huffman tables (maxlen 10/5, package-merge, Kraft, table-index) | S3.7 | CR-1057/1058/1060/1062/1090/1253/1256/1262 | PASS: u6h canonical-ascending rbit table-index, Kraft==1024 both levels (25/25 probe + M13 8/8) |
| Two-level headers (11×3b meta + 32b bitmap + lengths) | S3.8 [Q4] | CR-1058/1060/1090/1093/1253/073/074/020/021 | PASS: u6h meta cap 5 + bitmap gate + round-robin used/count (B7 h_skew250 grounded) |
| Token grammar (rep0-2 emit, rep3 accept-32, sel5/6/7 new-len, mc0 accept) | S3.9 [Q16/Q17] | CR-959-963/1107/1113/1228/1230/064/145/063 | PASS parse, now unmasked (R2 64/64 ident + M13 Huffman probes exercise grammar) |
| Length codec (esc 3/7/31, 255→u32, ml=mc+2) | S3.10 [Q5/Q6] | CR-982/1096/1138/1141/1307/066/064/102/103/063 | PASS: D-B2 CLOSED M9 (R2 64/64 roundtrip; PERFMUST 288/288 self) |
| Distance codec (sym=(sb<<3)\|low3, lane i%8, sb0 advance) | S3.11 [Q7/Q32] | CR-947/953/1090/1130/1134/1220/1290/158/156/157/074/109 | PASS: D-B3 CLOSED M11 (dist_resolve sb/low3/suffix i%8); OPEN R-011 corners stay gated |
| Recents init {1,1,1,1} + carry + RAW save/restore | S3.12 | CR-1099/1102/1289/1332/1334 | PASS: DEC-MTF CLOSED (R-E-B8 DEDUP PROBABLE-strong, F-ADJUD §2; u6i fix merged M15: rep k==0 no-op / move-front r[k+1..3] untouched, sel<=3?rep:push, push new-dist-only; M15 V1 rep1->rep2 41B byte39=C + V2 rep0->rep3 43B byte41=E on port_cli, holds M16; R3 PROVES 61/61 valid->equal + 615/615 mut gone, DIFF61 5/5, zero new classes). N35 pins hold COMP-R4/R5/R6/R7/R8-second-hand/R9/R10/R11/R12-second-hand/R13 verbatim, rep-bearing oracle shapes all decode PASS. Minor open: new-dist == existing slot (gate per-cell) |
| Canonical vectors (16M-run, fresh-22, E00-flip) | S3.13 | CR-1067/1084/1088/1139/1144/1198/1238 | PARTIAL: run-shape + skew/fib/text (M10/M11 sweeps, M13 8/8) + periodic (M16 altAB35/period7-n100 both legs) + LONG (COMP-R4/R5/R6 AABA/AAAB/AABABA 8/8 self-exact + oracle-accepts) + SUF (COMP-R6 144/144 self+accepts 143/144 ident, p31/e01 style only) COMP probes byte-exact; PERFMUST-R3 (b) 288/288 all fams current (R2 STALE retired); COMP-R6 179 zero-drift 130/130 self + 175/175 both legs + shapesuf 144/144 COMP self+accepts 143/144 ident, R5/R6 2240/2240 valid agree; BAT-R4 adv 180/180 (min2-ACCEPT 27B->16MiB + S4.6 flips exact, S2.7/S3.13/S4.6 satisfied) + fresh-22 byte-identical + DEC_A 59752 agree; COMP-R7 SHAPE-R 42/42 COMP ident (2 fams 7 patterns 3 sels, headers equal, k2-12+12-e05 25B lane-pin EXACT, TIER gates align on RAW-agree cells, e00/k>10/vetoes agree-RAW ident per lane) + E2a 29/36 ident (sched/o53/B1 exact, 8 sliver cells legal) + 179 166 ident +4 E2a + shapesuf row-identical + COMP-R8 second-hand (E2a 29->34 TRUE CEILING HIT, sliver-8 8/8 ident incl 3 out-of-corpus, e00/ZA spots 37/37 + 246/246, triple row-identical) + COMP-R9 SHAPE-R12 21/21 COMP flips legs-exact ident 9/21 (lead2 3/3 + LIT2 6/6 ident CONFIRMED, lead1-family 12 style deltas TOKREPEAT G8-class REFINED R9§2/R10 (9x 1B-shorter + 3x lead1solo modes-only 0x40-vs-0x48), vetoes 6/6 RAW, extras 6/6) + COMP-R10 SHAPE-R12B 21/21 COMP legs-exact ident 18/21 (LIT3 15/15 accepts VERIFIED, LEAD11 6/6 ident, g2b x3 reverse delta S5.9.a, vetoes 7/7 RAW, extras 6/6) + 179/40/124/175/36/sliver-8/283/EXP/M12 ALL row-identical zero drift (16/16) + COMP-R11 TOKREPEAT 21/21 COMP ident (pins 21/21 incl corrected singleton3 32 + modes 12/12 + legs 21/21 + END-exact, flips 12/12 sizedelta [0], frozen 9/9, zero non-ident COMP cells; e00 7/7 + vetoes 6/6 RAW + extras 6/6 with E-long UNPROMPTED generalization ident 25B) + E2c witnesses 21/21 pins + sweep 173/173 ident+legs VETOEXACT + bandext 82 mapped (39 ident thru n37 + 43 F5-class moves, legs 82/82, knife-edge 9/10 on 2248 cells 0 violations) + 179 ROW-IDENTICAL + 16/18 files row-identical (movers = TOKREPEAT rows only) + BAT-R5 59752 decode-0 + COMP 38.7% (E2b/E2c classified, Adv-4 pending; M22 ceilings triply stale; battery baseline must re-freeze per R13: E2b/bandext ident counts moved) + COMP-R12 second-hand (M28-refused DUT=M27: 24/24 row-identical, revert 21/0-flip, OPIN 11/11 GENERALIZES, sweep 5/5, M27 CONFIRMED again) + COMP-R13 E2b-TERM CLOSED (merge-7x3 21/21 EXACTLY 3 flips F5-n39 RAW45->COMP32 ident 21/21 + PIN P32-n39 x3 oracle 11/11 AND port 11/11 AND full-hex ident all sels + SWEEP 5/5 oracle-EXACT + RSWEEP (32,3,R) 6/7 ident R9 U25-HUF fail-safe + R2 (32,R) 7/7 ident term R-3 generalizes + E2c witnesses 3 -> COMP32 oracle-ident + sweep 2132 UNTOUCHED VETOEXACT 173/173 + bandext 40 flip->kept-COMP oracle-identical flips 82->42 kept 64/64 + keptlegs 64/64 + 3 ODDFLIP HUF-boundary fail-safe UNCHANGED + 179 ROW-IDENTICAL + 20/24 row-identical 4 improved 0 regress); R8 2240/2240 valid agree; remaining unproven: pads/wrap-pair/K28/C14-vs-C16 + k>10/e00-Huffman + U23-TOKREPEAT-watch (U21 CLOSED compverify-grade) + g2b-reverse + U25-HUF litc>10 (RSWEEP-R9 + 3 ODDFLIP) + j==0 blocked-first + U23-R12C/D (u27 wiring IN-PROGRESS hunks1-3, hunk4 owed) + trailing shorts + U10-CNT n>65535 (E2b-TERM CLOSED compverify-grade, E2b->E1-moves now identities per R13, U25-OVH/LENORD REFUTED-CLOSED; G6) |
| First byte + lit-first + S4.1.b litc==0 | S4.1 [Q18] | CR-906/928/1096/1102/1291/075/080 | PASS: D-B5 CLOSED M9 (pre-emit live; R2 64/64 ident + PERFMUST xAP 288/288 confirm accounting; M7/M10 U7-LIT0 litc==1 token field 0) |
| Window ≥16M + scratch layout + ceilings | S4.2 | CR-1097/1102/1150/1151/1155/1257/1287/1294 | PASS: R-D-B7 T-PIN (T=tok_count, sum 2576+32+round32, PROVEN id+sum, F-ADJUD §3; C-ADJ1 resolved, C-ADJ4 non-conflict) + D-B7-IMPL CLOSED (u6j scratch_ok merged M15: 0-if-0-else-round32 + 2576 SIGNED b.gt, per-block header-pre-replay gate after counts_ok + REPEAT-lit; T62912 65520A / T62913 65552R base 2608, R62880A/R62881R base 2640, small-count no-regress, multiblock >64K preserved; R3 zero observable decode change over 109760 pairs). Final-binary T/R re-proof rides G5/G6 (positive boundary probe still owed, audit #14). M12 L0-62881 CLOSED as roundtrip (u17 later extra=ds-3 OptA merged M19: 3-leg POSITIVE self+oracle-dec-port+port-dec-oracle all rc=0 exact, leg4 62880 frozen, blk1 ff cd7a extra 31437=ds-3; unit L0cap 62881+62882 XFAIL->PASS; COMP-R5 independent confirm, run62881/65535 flipped; u6m NO-OP decoder-correct; audit #39/#48 resolved). M12 split-schedule ident CLOSED for L0 runs (u20 merged M22: 62880/62881/65535 79B 3-blk byte-identical, o53 53B ident, U20-B1 middle ds 32768 exact; COMP-R7 independent + 179 +4 ident E2a flips; CLM-R2 #57 SPLIT-POSITIVE; m19-m12 4 stale pins FIXED lane-side at M24 (9/0), m22-e2a 5 pins FIXED at M25 (unit 691/0, G2 green)); C-NEW2 WATCH (APP-G: 62879/80 CLI-vs-inprocess tension carried, window <=80, M12 closure holds either way) — port no longer emits single-27B at 62879/62880 (now 79B ident) so tension MOOT there, re-probe owed on new schedule (16393 single / sliver windows, G6); sliver windows r1/r2 9..12 CLOSED-PROVEN (u22 merged M24: TEST2-only absorb tail<=8 + RAW tiny-tail 9..12; COMP-R8 second-hand 5/5 in-corpus + 3/3 out-of-corpus byte-identical, 34/36 ceiling HIT, 7-vs-8 reconciled 5+2/5+3; COMP-R9 e2a + sliver-8 reruns row-identical; m22-e2a pins FIXED, G2 green); remainder >=65536 RAW fallback (U10-CNT, 2 cells frozen by design); COMP-R9/R10/R11/R12-second-hand/R13 m12proof identical + e2a 36 + sliver-8 reruns row-identical (R13: 34 ceiling + 8/8 ident, TAIL12 hex pin unchanged); BAT-R5 battery axis E2a 234->0 by u20 alone (M22 DUT; E2a DOUBLE-CLOSED w/ corpus 34/36, triply stale); C-NEW2 WATCH carries (re-probe vs 3-block frames still owed); U-G1-maxlen11 held |
| Check order C13-C21 (E1-model, C15→C18, C16-before-copy) | S4.3 [Q13/Q14/Q15] | CR-949-953/1090/1096/1102/1256/1288/1291/076/077/078 | PASS order; REV-C21 loop-top wblk==ds FAIL merged M17 (u6k): R4 closes 8 non-e00 REV -> both-refused (CLOSED-PROVEN); REV-1968 CLOSED-PROVEN (M20+R5 second-hand: 1968 ex-both-refused 231 full-accept + 1736 plen-1024 + 1 raw-1 -> both-refused, both-refused +1968 exact); e00 8 carried P1 chain R4R5->R5R1->R6R1->R7R1->R8R1 byte-stable; R6 FALSIFIES wrap hypothesis for REV-8 (still REV post-u6p: non-wrap non-cap mechanism, REV-C21 gap stands); R7 second-hand FULLY EXCLUDES wrap family (M21+M23, 425->425 identical); R8 FALSIFIES 5B-overlong hypothesis for carried REV-8 (still REV post-u6q overlong-FAIL arm, R8-port == R7-port behavior; exclusion chain now cap + wrap-lit/decode_len + wrap-match + overlong-5B ALL silent — u6q overlong arm live per M24 T6 P1 but SILENT on this family, 0 flips either way); u6q LANDED M24 (merge-proof 5/5 + reverted-copy discriminator P1 20->0 REV); 4th mechanism second-hand via verdict8/M26: u6t FINAL NEGATIVE (no v2 mech, SQ-u6t-1 e00-gate filed, zero code; FUZZDEC-R9 decides post-spec-answer); COMP-R6 lit-FAIL CONFIRMED live+oracle-aligned (L1/L2 e00 2/2 agree-refuse, pre-fix accept gone — direction correct, R6 class unaffected: no wrap-adjacent mutant in family); M23 u6r match-FAIL LANDED (T6 7/7 ALL-PASS, row-level owed; R11/R12-second-hand/R13 also no wrap rerun — tension STANDS #53/#58, u6v ABSENT third round); u6u FINAL zero-code second-hand via M26 (R5-Class-A closed by landed u6r arm, discriminator proven — s313 re-probe still decides, pending neither way); APP-G R-R15-EDGE (ds-only cap512 port-stricter = IMPL-DEVIATION fail-closed TOLERATED interim; normative cap-prefix per D-G2 preempt PROBABLE; discriminating cell prescribed cap-ladder + full-cap control, gate on cell never order asserts, over-accept forbidden); R-116 battery DESIGNED (R-Q13-CELL: Q13 interim STANDS, dual-fault design, wrap-adjacent excluded until C-NEW1); MINOR D-B6 (lit pre-reject vs zero-fill, ret-0-identical) |
| Copy/clamp/overlap (forward d<len, term-clamp, no speculative bytes) | S4.4 | CR-1096/1099/1100/1102/1208/1239/1277 | PARTIAL: base PASS (forward d<len, term-clamp, no speculative bytes); OPEN R-014 held; EXP-CAP CLOSED-PROVEN (u6k 3 guards merged M17: lit wblk>ds FAIL, lit+match cap-stop, match take overflow-safe; R4 exp-5 GONE 5/5; COMP-R4/R5/R6 32/32 legit ident, no over-emit); TRUNC-1024 CLOSED-PROVEN (M20+R5 second-hand: 2698->0 all both-ok-equal, both-ok +2698 exact; R6 confirms TRUNC stays GONE, DIFF 0 over 109760 pairs); u6r match-FAIL CLOSED-MERGED (M23: wrapped||mc+2-overflow FAIL arm like lit; T6 7/7 ALL-PASS transient incl P2/P4 refuse + P2b/P6 accept-pins; 2 stale accept-pins flip BY DESIGN (FIXED lane-side at M24, m21-wrap 8/0); CLM-R2 #53 fix-landed; row-level PROVEN owed: COMP wrap-rerun dec-owned (COMP-R8/R9/R10/R11/R12-second-hand/R13 also NOT rerun — tension STANDS #53/#58, credit M23 T6 7/7 only; R7 second-hand #53 fuzz leg CLOSED 0 flips as predicted; R8 added-0 + R10/R12-second-hand/R13 zero-drift confirm no wrap-class regress); clamp controls M5/M6 both-accept exact = term-clamp live both sides, M7 both-refuse C21; BAT-R5 Adv-4 s313-maxlen mc+2-wrap over-accept pending-reprobe (M22 DUT predates u6r; u6u discriminator second-hand supports close, re-probe decides); C-NEW1 (APP-G: S4.4 carve-out OPEN, no normative ruling; interim rec FAIL-both = now LANDED both paths; docket needed w/ COMP-R6 vectors as CR battery; R-116 cells exclude wrap-adjacent until ruled); stays PARTIAL until row-level + carve-out ruled; MINOR D-B10 perf-only (single vs dual-path) |
| 0-only errors + cap-prefix + cap-stop order | S4.5 | CR-1031/1096/1098/1102/1146/1209/1212 | PARTIAL: error/0-only/cap-prefix shape PASS; EXP-CAP CLOSED-PROVEN (M17 P0 proof: walk-sized 1526727168B R3 number reproduced, DECODE_SIZE=1536 -> 1536B rc=0 both cmp-clean, ds=511 ident, ds=513 both refuse; R4 exp-5 gone, R5/R6 hold (DIFF 0); M20 holds three-way incl no-env walk full-exact); TRUNC/REV-1024 CLOSED-PROVEN (M20 S6.5-mandated env-when-set, 0->1024 no-env-only + R5 second-hand: TRUNC 2698->0, REV-1968->refused, added 0; R6 confirms TRUNC stays GONE, expansion GONE, DIFF 0; repro chain R4R1/R4R2 identical + R4R3/R4R4 both-refused, R4R5/R4R6->R5R1/R5R2->R6R1/R6R2 byte-stable non-cap P1; R7 second-hand standstill + R8 holds (TRUNC GONE, expansion GONE, DIFF 0, valid 2240/2240, added 0) + R10/R11/R12-second-hand/R13 e00/ZA 283 row-identical (decode frozen, no dec merge M26/M27/M28/M29, u6v ABSENT); u6q overlong arm SILENT on carried rows (exclusion chain +1, no cap-path movement)); APP-G R-C11-CLOSE BINDS (caller-cap rule NEW PROBABLE D-G1: env-when-set else walk-exact, never small default — M20 fix now SPEC; decoder cap-stop-first REAFFIRMED PROVEN; regression gate R4R1/R4R2/R4R3 pinned for cap-path edits) + R-R15-EDGE (cap-stop PREEMPTS end-check refusal PROBABLE interim D-G2: cap<ds -> return cap + prefix, skip C17..C21); u6r match-FAIL CLOSED-MERGED carried (row-level + C-NEW1 carve-out owed) |
| Silent-corrupt data flips; pads ignored | S4.6 | CR-1126/1146/1209 | PASS by construction |
| No ZLIB/identify sniff; foreign→0 | S4.7 | CR-1032/1044/1146/1327 | PASS |
| END-return + ignore trailing + loop order | S4.8 | CR-1098/1102/1209/1255/1261 | PASS |
| Lane wrap-concat + sb0 advance | S6.1 | CR-1130/1134 | PASS: suffix-continued wrap-concat probes pass (u6h B5b 17-suffix; M13) |
| sb24-28 boundaries + k28 edge | S6.2 | CR-1131/1134 | PARTIAL: suffix pass landed (M11/M13); k28 edge vector unproven (G6; R6 lane note: wrap coverage needs forged sb29+/k28/MAX-edge vectors, not mutant sweep; APP-G R-Q13-CELL: wrap-adjacent shapes excluded from R-116 cells until C-NEW1 ruled) |
| sb29+ u32 wrap formula | S6.3 | CR-1132/1133/1134 | PASS (W29s0l7/L29max classes OK) + wrap-refuse note (COMP-R6: Apple = u32-wrap then C21 refuse on lengths too — S6.3 blesses wrap only for distance but lengths wrap the same; absence of clause is not wide arithmetic; M23 u6r match-FAIL LANDED like lit path, row-level owed) + C-NEW1 (APP-G: carve-out OPEN, no normative ruling; interim rec FAIL-both now LANDED; docket needs COMP-R6 vectors as CR battery) |
| U-sb3 aligned + even-d + sb0-aligned-RAW | S6.4 | CR-1130/1133/1134 | PASS shape via landed suffix/dist (M11/M13 probes); R-011 unaligned corners stay gated |
| MAX guard (per-block C3 + entry gate, no total cap) | S6.5 [Q22/Q23] | CR-1144/1188/1189/1190/1291 | PASS: M20 CLI-cap fix is S6.5-mandated (forged sizes -> {0,min(cap,true)} with oracle cap; env-when-set, 0->1024 no-env-only; R4R1-R4R4 repro-proven) + APP-G R-C11-CLOSE BINDS caller-cap rule as SPEC (D-G1 PROBABLE: env-when-set else walk-exact, never small default; R5 2698->0 positive proof; decode-side only per CR-1209 A2-27; consistent w/ S6.5 entry gate — gate governs caps >=0x80000000) |
| ib 1..23 range-only | S7.1 | CR-1186/1189/1190 | PARTIAL: predicates (R-018 held) + Q3 index-at-END live (M11 lanes_parse); full vector proof pending (G6) |
| Reserved modes 3-7 reject; footer hi-bits ignored | S7.2 | CR-1208/1209/1211/1212/1291 | PASS; OPEN R-119 held |

## B. Encoder behaviors

| Port behavior | v2 clause | CR (per spec Evidence) | Status |
|---|---|---|---|
| Determinism (same input+level → identical bytes) | S5.1 | CR-1031/1086/1158/1206 | PASS: R2 re-encode ident (0 nondet); PERFMUST + PERFMUST-R2 0 NONDET over 288×2×2 each; R3 0 NONDET over ~223k execs; R4 0 NONDET over ~238k execs; R5 0 NONDET over ~239k second-hand; R6 0 NONDET over ~221k; COMP-R4/R5/R6 0 nondet (R6: 179+175+13); COMP-R7 0 nondet (179+175+124+36); R7 second-hand 0 nondet (~221k) + R8 0 crash/timeout/nondet (~221k); COMP-R8 second-hand 0 crash/nondet + COMP-R9 0 nondet/crash (179+175+124+36+8+283+40) + COMP-R10 0 nondet/crash (179+40+124+175+36+8+283+45) + BAT-R5 0 NONDET/CRASH/TIMEOUT (59752); PERF-R3 0 NONDET (288x2x2 + 37 extra, now M21-DUT stalest-7 — 7 merges behind M29); M24/M25 suites all green (m24-e2a-tail 18/0 + m24-u6q-dec 19/0 + m23-match-wrap 12/0 + m22-e2a 27/0 + m22-shaper 42/0, unit 691/0) + M26 suites green-except-pins (m26-shaper12b 16/0 + m26-shaper12b-veto 24/0, unit 761/3) + COMP-R11 0 nondet/crash (179+40+45+124+175+36+8+283+40+21+2132+116) + M27 suites green-except-pins (m25-shaper12 15/0 + veto 18/0 re-greened mid-round, unit 760/4) + COMP-R12 second-hand 0 crash/nondet (24/24) + M28 suites GREEN (810/0 incl m27-e2c-veto 21/0 + m27-tokrepeat 25/0, m22 42/0 re-greened) + COMP-R13 0 nondet/crash (179+40+45+124+175+36+8+283+40+21+2132+116+36+7+64) + M29 suites green-except-pins (26/27 green, unit 807/3; PERF-R3 now stalest-7) |
| Byte-compare conformance per cell | S5.2 | CR-1064/1066/1067/1069 | Harness rule; run-shape + periodic + LONG + SUF + SHAPE-R + E2a-sched COMP now byte-ident-or-accepted (COMP-R7 179 ident 166 +4 E2a flips all True + shaper 42/42 ident + e2a 29/36 ident + shapesuf row-identical R6 + COMP-R8 second-hand (E2a 34/36 ceiling + sliver-8 8/8 + spots 37/37 + 246/246) + COMP-R9 SHAPE-R12 21/21 COMP legs-exact ident 9/21 (LIT2 6/6 ident CONFIRMED, TOKREPEAT 12 style G8-class) + 14/14 rerun files row-identical zero drift + COMP-R10 SHAPE-R12B 21/21 legs-exact ident 18/21 (LIT3 15/15 VERIFIED, LEAD11 6/6, g2b reverse S5.9.a) + 16/16 zero drift + COMP-R11 TOKREPEAT 21/21 ident (pins 21/21 + modes 12/12 + legs 21/21 + E-long generalization) + E2c 173/173 ident+legs VETOEXACT + bandext 82 mapped + 179 ROW-IDENTICAL + 16/18 files row-identical + COMP-R12 second-hand (24/24 row-identical, revert 21/0-flip, OPIN 11/11, M27 CONFIRMED again) + COMP-R13 E2b-TERM CLOSED (21-cell 3 flips + 32B pin 11/11 x3 + sweep 5/5 + R-sweeps 13/14 + E2c 3 + bandext 40 -> kept 64/64 + keptlegs 64/64 + 179 ROW-IDENTICAL + 20/24 row-identical 4 improved 0 regress) + BAT-R5 18768 classified (E1 18189 + E2b 459 + E2c 120 + E2a 0, decode-0, COMP 38.7%; M22 ceilings triply stale, baseline must re-freeze: E2b/bandext ident moved); PERFMUST-R3 (a) 90/288 still M21-DUT stalest-7 — u19/u20/u22/u21/u23/u24/u26/u28 effect unmeasured, PERF-R4 owed); residual = E-B2 seq/text + E1-remainder (large-k Huffman + general/mixed/text + U23-R12C/D now u27-wiring IN-PROGRESS hunks1-3 hunk4 owed + trailing shorts + g2b-reverse + E1 growth from g2b only) + E2b-HUF litc>10 (RSWEEP-R9 + 3 ODDFLIP fail-safe, U25-HUF OPEN) + j==0 blocked-first + U10-CNT n>65535 + U15-G4LONG 1B + p31/e01 take-point + U18-PMAX/PADHI + U23-TOKREPEAT-watch + legal-RAW (E2a DOUBLE-CLOSED, E2c-veto LIVE+proven, TOKREPEAT-U21 CLOSED, E2b-TERM CLOSED compverify-grade, E2b->E1-moves now identities, U25-OVH/LENORD REFUTED-CLOSED, M12 split-schedule ident CLOSED, 7-vs-8 reconciled, R12B-adjacent CLOSED, G8-superset-8x4 now veto-gated) |
| Block loop: TIER-1 D>fo + TIER-2 outpos<=n; terminator rep0 len-2 | S5.3 [Q37] | CR-964-969/979/982/986/1010/1011/1013/1099/1102/1112 | PARTIAL: E-B2-runs CLOSED (u9/u11 L1/L5/L9 + u10 L0; R2 64/64 ident, M10/M11 sweeps byte-exact both legs) + SHAPE-P periodic CLOSED (u12 merged M16: p-periodic 2..8 non-run single-token new-dist no-H COMP at L1/L5/L9, want_comp !is_run arm, 3-way seam; altAB35 25B + period7-n100 31B byte-identical both legs; run/L0/boundary untouched); SHAPE-P-LONG CLOSED-MERGED+oracle-accepts (u15 merged M18: G4-relaxed long ml>38 where u12==0, reuses u12_emit, u12-first-then-u15 arm; 210-sweep 45 diffs ALL RAW->COMP zero reverse; COMP-R4/R5/R6 8/8 flips self-exact + oracle-accepts: AABA100 28v29, g4neg 32v33, AAAB/AABABA 28v26/30v28; U15-G4LONG 1-2B style delta open, G8 ident); M12 multi-block: u16 53B emission live-but-refuted (M17 4-leg + M18 reproduction, self+oracle fail-closed; E1 37/37 VOID precedent) -> u17 later-block fix merged M19 (extra=ds-3 OptA, first frozen; 3-leg POSITIVE; M12 CLOSED roundtrip, split-schedule ident open G8); SHAPE-P-SUF CLOSED-MERGED+oracle-accepts (u18 merged M21: p-periodic 9..32 non-run single-token new-dist + suffix lanes COMP at L1/L5/L9, want u12->u15->u18, seam (u12||u15)?u12_emit:u18_emit; M21 72/72 COMP self+accepts 71/72 ident p31/e01 take-point style delta both-decode-exact, boundaries lane-exact; COMP-R6 independent 144/144 COMP self+accepts 143/144 ident 2 fams + boundaries + len-esc lc2/lc6 + harmonic guard p<=8 frozen; U18-PMAX p33+ + U18-PADHI + p31e01 L1-arbitration open); E-B2 seq/text still MISSING (scheduler+R-100+R-002+Huffman packer; COMP-R4/R5/R6/R7 residual seq/text unchanged since R1; BAT-R4 quantifies E1 20372 + E2a 234 + E2b 1 M16-stale-high, fullbattery-R5 re-census owed); SHAPE-R CLOSED-MERGED+PROVEN-ident (u19 merged M22: k-run rep-chain k>=2 r>=3 L1/5/9 fires-last, want u12->u15->u18->u19, TIER measure-then-gate; M22 T5 52/52 incl n24 12+12 25B byte-ident + extras 27B/26B + 8x4 G8-superset emission port-COMP-vs-oracle-RAW38 both-legs-exact; COMP-R7 42/42 COMP ident 2 fams 7 patterns 3 sels, headers equal bo==fo no-suffix, k2-12+12-e05 25B lane-pin EXACT = Apple bytes, RAW-agree TIER gates align, e00-exclusion/k>10/vetoes agree-RAW ident per lane; E1 k-run class CLOSED; CLM-R2 #56 PROVEN-ident); SHAPE-R12 CLOSED-MERGED+PROVEN (u21 merged M25: lead-short r0 in {1,2} + isolated interior singletons L1/5/9, disjoint from u19 (u19==1/u21==0 + u19==0/u21==1), want u19->u21, seam u19-check+u21-else; lane VERDICT 83/83 + byte-freeze u9-u20/u22; M25 T5 21/21 (7 cells x e01/e05/e09 pre-RAW n+6 -> post COMP sizes lane-EXACT, SELF + ORACLE-ACCEPTS + p_dec_o, e00 RAW 7/7, u19/run frozen, determinism 5/5) ident 9/21 (lead2 3/3 + litsingle 3/3 + 3singleton 3/3) + style 12/21 lead1-family TOKREPEAT (oracle tok-REPEAT 0x48 1B-shorter vs port tok-RAW 0x40, S5.5 all-equal->REPEAT delta G8-class, both legs exact -> CLOSED by u24 M27 + COMP-R11 21/21, see TOKREPEAT-U21 below); U21-LIT2 CONFIRMED (M25 T6 6/6 accepts + 6/6 ident; COMP-R9 independent 6/6 + 6/6 — 1-step extrapolation Apple-verified, no REFUTED record); COMP-R9 40 cells: 21/21 COMP legs 21/21 + vetoes 6/6 RAW (trailing-short/interior-r2/adjacent/TIER-1-n13/TIER-2-n24/lit-HUF hold) + extras 6/6 + size pins 18/21 (3 singleton3 layout-guess, both sides 32B ident); U19-R12 runs<3 PARTIAL-CLOSED by u21 (U21-R12B: interior r2 / adjacent / trailing shorts open, u23 MERGED M26, see R12B); SHAPE-R12B CLOSED-MERGED+PROVEN (u23 merged M26: G==2-gap interior [r2]/[r1,r1] via non-first lit3+extra0 + adjacent lead shorts L1/5/9, disjoint u19/u21, 8 surgical edits no-wholesale, u24-nonfinal excluded; M26 T5 21/21 flips sizes lane-EXACT self+accepts+p_dec_o, ident 18/21, e00 RAW 7/7, freeze holds; COMP-R10 45 cells: 21/21 COMP pins 21/21 legs 21/21 + LIT3 15/15 accepts 12/15 ident VERIFIED (risk closed) + LEAD11 6/6 ident (3 veto pins oracle-REFUTED) + g2b x3 reverse delta S5.9.a CONFIRMED + vetoes 7/7 RAW + extras 6/6 + freeze 4/4; U21-R12B adjacent-shorts CLOSED, interior/trailing split to U23-R12C/D; U23-TOKREPEAT unobserved in corpus (watch); g2b reverse = scheduler/take-point question enc-lane); U19-REP1/L9S + e00-Huffman-lit + k>10-Huffman + g2b-reverse open); TOKREPEAT-U21 CLOSED-MERGED+PROVEN (u24 merged M27: S5.5 all-equal->REPEAT incl tc==1, 6 hunks mtok/tokb/tok_eq region; M27 T5a 21/21 ident was 9/21, flips 12/12 EXACT lead1 26->25 + solo modes-only 24 + len 27->26 + esc 31->30, frozen 9/9, e00 RAW 7/7, modes pins lead1/solo 0x48 + len/esc 0x08 tok-lane-REPEAT, siblings run22/u19n24/u23g2a FROZEN; COMP-R11 independent 21/21 ident + pins 21/21 incl corrected singleton3 32 + modes 12/12 + legs 21/21 + END-exact + vetoes 6/6 RAW + extras 6/6 with E-long UNPROMPTED generalization ident 25B beyond the 7 merge layouts, zero non-ident COMP cells; CLM-R3 #62 -> compverify-closed direct); E2c-veto LIVE-MERGED+PROVEN (u26 merged M27: S5.4 last-take gate r_last<10 -> fail-safe RAW, 2 hunks; M27 T5b 18/18 lane pins at oracle sizes F1 n29 RAW35 + F2 4x8 RAW38 + F3 n24 RAW30 + F4 n33 RAW39 + F6 n33 KEPT COMP27 + F5 n39 RAW45, legs 18/18, ident 15/18 with F5 x3 = lane-predicted E2b->E1 class move count-neutral legs-exact; COMP-R11 independent witnesses 21/21 pins flips 18/21 F6-kept-by-design legs 21/21 identmatch 21/21 + sweep 2132 316->143 flips 173/173 ident+legs = lane EXACT VETOEXACT 173/173 band n24..32 rlastmax 9 kept min-rlast 10 + bandext 116 flips 82 = 39 ident thru n37 + 43 F5-class moves on long-first-run k=2 a>=24 / k=3 a>=18 + kept 24/24 legs 82/82 + knife-edge rlast 9/10 on 2248 cells 0 violations; 4x8-superset now veto-gated oracle-RAW38 confirmed; battery 120-cell ident count owed R6); u25 E2b-term REFUTED-CLOSED (M28: merged 3834 lines -> T5 111/9 n39 COMP35 SELF+ORACLE-refused + NONIDENT vs oracle 32B; U25-OVH + U25-LENORD REFUTED S5.9.a; T5b oracle-32B pin full hex; REVERTED 3407/127544 M27-green; 35B bytes untestable post-revert, legs rest on merge-T5 record + R12 OPIN; 35B-ban: never cite 35B as oracle size); E2b-TERM CLOSED-MERGED+PROVEN (u28 merged M29: S5.4 9B-blocked skip + S5.3.a terminator lit ZERO overhang litc=j+R + tok 0xC0 + len ONE R-3, 5 hunks, u27 racer excluded; lane VERDICT 78/78 via REAL decoder incl pin-32B byte-identical x3 + R-sweep 7 + sweep sizes + freeze; M29 T5 145/145 ALL-PASS x3 runs pin-ident + n39-layout 32B EXACT + sweep + E2c + freeze; COMP-R13 independent 21-cell EXACTLY 3 flips + 32B pin 11/11 x3 full-hex ident all sels + SWEEP 5/5 + RSWEEP 6/7 + R2 7/7 term R-3 generalizes + E2c 3 + bandext 40 -> kept 64/64 + keptlegs 64/64, E2b-459 resolved; gaps U25-HUF litc>10 + j==0 blocked-first + R-3-5B-unreachable); u27 SHAPE-R12CD wiring IN-PROGRESS headers-only (R12C interior G>=3 + R12D lead L>=3 one mechanism lit esc3 + 255-chain rest; hunks1-3 landed, hunk4 OWED, compile pending, VERDICT owed, unmerged; U27-REM9 native; disjoint by feat >=1 wide gap; terminator untouched u28-owned); OPEN R-100 fo model |
| Budget machine (B0/B1/computed/B2 clamp, stop, spend, TEST2, tail, caps, precheck) | S5.4 [Q30] | CR-977/979/982-990/1014-1019/1118-1120/1122/1156/1183/1184 | Helpers PASS, now WIRED for L0-run class: E2a SPLIT-POSITIVE (u20 merged M22: sched [16385,32768,r2] + TEST2/TAIL13; o53 EXACT n=22027 [16385,5642]; 2-block onset 16398 49B ident; 16400/32768/32780/49153/49154 ident; 3-block 49166/49170 75B + 62880/62881/65535 79B ALL ident, middle ds 32768 = Apple bytes — U20-B1 CONFIRMED; CLM-R2 #57 SPLIT-POSITIVE); U20-TAIL13 FALSIFIED (oracle has NO tail minimum beyond TEST2 — tail 9..12 splits w/ RAW tiny-tail 16394..16397 41/42/43/44B + 49162..49165 67/68/69/70B; port absorbs tail<13; divergence windows r1/r2 9..12 = 8 L0-run cells, port frames legal self+accepts; fix = absorb tail<=8 only + RAW tiny-tail enc-lane owned; boundaries r1=8/r2=8/r2=1 agree ident; L1/5/9 no-split guards 6/6); E2a-remainder CLOSED-MERGED+PROVEN (u22 merged M24: 11 edits SPLITMIN 9/RAWMAX 12 + sched floors + u22_tail_raw + RAW-tail branches, post-diff EMPTY; lane VERDICT 1787/1787 + C11 clean; M24 proof 9/9 slivers (16394-16397 41/42/43/44B 2-block + 49162-49165 67/68/69/70B 3-block + 16393 27B freeze, roundtrip-ok) transient; COMP-R8 second-hand: E2a 29->34 EXACTLY 5 sliver rows flip at R7-oracle sizes, other 31 frozen, 34/34 self + ORACLE-ACCEPTS + p_dec_o 36/36 + sliver-8 forensics 8/8 ident/self/o_dec_p/p_dec_o/END-exact incl 3 out-of-corpus (ds chains exact, tail-12 hex tag00 exact) + TRUE CEILING 34/36 HIT (2 U10-CNT cells 65536/100000 port-RAW vs oracle-COMP 79B by design, frozen; u22 "7 flips" text miscounts 5+2, code exactly right) + 7-vs-8 RECONCILED (corpus 5 slivers + 2 U10-CNT, full class 5 in + 3 out); COMP-R9/R10 e2a 36 + sliver-8 reruns row-identical; m22-e2a pins FIXED, G2 green at M25); BAT-R5 battery axis E2a 234->0 by u20 alone (M22 DUT; E2a DOUBLE-CLOSED w/ corpus 34/36); E2c-take-gate LIVE-MERGED+PROVEN (u26 merged M27: last-take gate r_last<10 -> fail-safe RAW, 2 hunks; M27 T5b 18/18 pins at oracle sizes + COMP-R11 witnesses 21/21 + sweep 173/173 VETOEXACT + bandext 82 mapped + knife-edge 9/10 on 2248 cells 0 violations, kept-COMP min-rlast 10; F6-kept proves last-run gating not min-run; battery 120-cell ident count owed R6); u25 REMOVED broad veto (REFUTED at M28, E2c legs HELD under merged code — veto-removal safe); u28 KEEPS veto-removal direction (E2c via HUF/TIER: n29 HUF veto -> RAW35, F6 COMP27 kept) + E2c re-proof DONE at M29/R13 (M29 T5-D E2c coherence x3 + R13 sweep 2132 UNTOUCHED VETOEXACT 173/173 + bandext kept 64/64 + keptlegs 64/64; E2c veto fully live); OPEN CAPS/R-057 + U10-CNT n>65535 (tail-sliver shape CLOSED) |
| Mode tests + speculative rollback with residue pads | S5.5 | CR-1059/1062/1104/1141/1183/1258/1262 | Helpers merge-ready; PB S5.5 pin HOLDS post-u19 (SHAPE-R small-k converts 42/42 ident, large-k/k>10 stay RAW correct fail-safe; TIER measure-then-gate PROVEN by RAW-agree alignment; n24 TIER-2 equality KEPT); U21-TOKREPEAT CLOSED-MERGED+PROVEN (u24 merged M27: S5.5 all-equal->REPEAT incl tc==1; M27 T5a 21/21 ident was 9/21 flips 12/12 EXACT; COMP-R11 21/21 ident + pins 21/21 + modes 12/12 + E-long generalization + zero non-ident COMP cells; R9-refined 9x-1B + 3x-modes-only deltas eliminated, port now emits R9-pinned oracle recoding byte-exact; #62 -> compverify-closed direct); U23-TOKREPEAT WATCH (u23 same tok-RAW pattern, unobserved: zero COMP/COMP non-ident cells in R12B corpus per COMP-R11 §6, carried R13 §5, sibling-owned; TOKREPEAT 40 rerun ROW-IDENTICAL R13); OPEN R-081 (test4 edge 11..50) |
| Lane padding RULE-PAD1 + RULE-PADHI | S5.6 | CR-1114/1124-1128/1195/1258 | PAD1 + B-TAB helpers ready; u18 suffix lanes live (1 lane byte, index 4B ib=1, fo=bo+5, COMP-R6 144/144, COMP-R7 row-identical); U18-PADHI open; sliver RAW tiny-tail shape CLOSED (u22 merged M24: tail-12 hex tag00 exact per COMP-R8 second-hand, COMP-R9 rerun row-identical); U21-LIT2 non-first lit2 CONFIRMED (M25 T6 + COMP-R9 6/6 accepts + 6/6 ident — Apple-verified, out of open); U23-LIT3 non-first lit3+extra0 VERIFIED (M26 T5 + COMP-R10 15/15 accepts 12/15 ident — Apple-verified, risk closed, out of open); OPEN U3/GATE (L00-path gate) |
| L0/L1/L5/L9 parse rows + VIS/step + floors + hb formula + LE load | S5.7 [Q25/Q28/Q34] | CR-924-934/993-997/1004-1008/1022-1024/1027/1047/1214-1218/1316/1321/896-900/148 | PARTIAL: u10 L0 run COMP live (tok 0xC0, M11 sweep 9/9 byte-ident) + u16 L0 multi-block (LITMAX 62880, fires only n>62880) merged M18 but refuted (53B fail-closed both sides) -> u17 later-block fix merged M19: M12 CLOSED as roundtrip (3-leg POSITIVE, unit L0cap flips, COMP-R5 run62881/65535 flipped; U10-CNT 65535 CONTRA resolved, audit #39/#48); PERFMUST-R3 L0 sweep now STALE (M21 DUT, superseded by u20 schedule); u20 OWNS L0-split (S5.7c no finding, PB budget-region, seam untouched): 16393 single / 16398 2-blk onset / 49166 3-blk / o53 + o79 IDENT U20-B1 exact (M22 T6 + COMP-R7); 62880 bytes flipped single->3blk per CLM-R2 expectation (E2a fix not regress); m19-m12 pins stale test-lane G2; byte-ident CLAIMED L0 runs <=65535 except >=65536 RAW fallback (U10-CNT 2 cells, CLM-R3 #39 open, carried by design, frozen; sliver windows CLOSED via u22 — COMP-R8 second-hand 8/8 ident + 34/36 ceiling, COMP-R9/R10 reruns row-identical; BAT-R5 battery axis E2a 234->0 by u20 alone, M22 DUT); 62880 tension MOOT at 62879/80 (now 79B ident), re-probe owed on new schedule; L0-periodic p9 e00 oracle-COMP vs port-RAW open Huffman gap (legal RAW; COMP-R9 lead1esc-e00 87B oracle-COMP vs port-RAW, port decodes PASS; COMP-R10 g2esc-e00 same class); L0 excluded from u12/u15/u18/u19/u21/u23 by design (holds — M25/M26/M27 e00 7/7 RAW + COMP-R9/R10/R11 e00 7/7 RAW); u25 n39 35B REFUTED (M28, 35B-ban); u28 E2b-term n39-class CLOSED-MERGED+PROVEN (M29 145/145 + R13 21-cell 3 flips + pin 11/11 x3 + sweep 5/5 + R-sweeps 13/14, byte-identical; U25-HUF litc>10 + j==0 remain, S5.7/S5.8 arbitration CLOSED for n39-class); u27 R12CD wiring excludes L0 (levels 1/5/9, L0 out, headers-only); OPEN R-024 + U-X3/U1; entry full-only per M14 |
| Lazy chooser + finder (3rep+3hash, backext, long>39, cost, +1/+2, ties) | S5.8 [Q26/Q27/Q31/Q33/Q35/Q36] | CR-929-934/1023/1027/1075-1082/1112-1116/1228/1231/1279-1285/1307/1308 | Helpers ready; MAJOR-blocked R-002 (F5 trigger) for byte-identity (u12/u15/u18/u19/u21/u23 assume F5 none, gap carried + inherited post-merge; u22 split-only, u24 tok-only, u26 veto-only, u28 term-only, no finder assumption; u27 inherits F5-none per plan headers-only); Q26 h1-guess held (U12-HB + U18-PMAX/PADHI/HUF + p31e01 take-point (L1 arbitration) + U19-REP1/L9S/R12 + U23-TOKREPEAT-watch (U21 CLOSED) + U23-R12C/D now u27-wiring IN-PROGRESS (hunks1-3, hunk4 owed, headers-only) + U27-REM9-native (last-long r<10->0 inside layout) + g2b-reverse-take + E2b-HUF (U25-HUF litc>10 term open + j==0 blocked-first, U25-OVH/LENORD REFUTED-CLOSED M28) + E2c-live (floor CLOSED + veto-removal re-proof DONE M29/R13, battery count owed) + rem<9-analogs u21/u23 (sibling-owned) + u27-disjointness (feat >=1 wide gap, headers-only), collision cell unrun; U21-R12B-adjacent CLOSED via u23, TAIL13-sliver order CLOSED via u22, G8-superset-8x4 now veto-gated, E2b-TERM CLOSED via u28, E2b->E1-moves now identities per R13); U15-G4LONG long-vs-+1rep0 order sub-gap (Q36); E-B4 CLOSED (u14 signed l5_skip merged M15, 4/4 probe incl divergent (4,-2,10)->1, run-path byte-frozen zero callers, no-change confirmed, u14 hunk intact M16/M18; Q33 raw-signed stands, short-rule byte-ident cells owed once seq/text COMP emits — no separate gate); E-B5 DOC-CLOSED interim (Q36 open) |
| Non-parity posture (one parse, label, no ident gate) | S5.9 | CR-1049/1067/1069/1181 | Current posture conformant; PB steering VINDICATED (u19 opened NEW texture rep-chain per PB — E1 k-run closed 42/42 ident, not p/G4 extension; u20 budget region per PB — E2a DOUBLE-CLOSED via u22 (corpus 34/36) + BAT-R5 (battery 0); u21 opened short-bearing k-run per steer (SHAPE-R12 21/21, LIT2 CONFIRMED); u23 opened G==2-gap k-run per steer (SHAPE-R12B 21/21, LIT3 VERIFIED); u24 closed tok-mode per steer (TOKREPEAT 21/21 + E-long generalization); u26 gated take-floor per steer (E2c 173/173 VETOEXACT); u28 closed term-packing per steer (E2b 21-cell 3 flips + bandext 40 -> kept-COMP ident, F5-moves now identities); u25 REFUTED per S5.9.a merge-decides (hand-replay no substitute, real decoders decide); oracle at merge decided ident S5.9.a); G8-superset 8x4 emission now VETO-GATED (u26 merged M27: oracle-RAW38 confirmed by COMP-R11 sweep 173/173, E2c-floor CLOSED, out of open) + g2b reverse (port COMP 29B vs oracle RAW 35B, both legs exact, M26-T6 + COMP-R10/R11/R13 carried TAGDELTA) + E2b->E1-moves now IDENTITIES (F5 x3 + 40 bandext CLOSED via u28/R13, oracle-agrees byte-exact; 3 ODDFLIP HUF-boundary fail-safe remain, legs exact) = S5.9.a one-valid-parse posture; BAT-R5 E2c-120 quantifies the superset class at battery scale (M22 ceilings triply stale, baseline must re-freeze per R13, R6 re-census owed); INFO E-B11 (S5.9.b label content unstated, coordinator-owned) |
| L9 horizon plateau/decay/floor; E01 window wider than E05 | S6.6 | CR-1187/1189/1190/1218 | Encoder-side; U19-L9S short divergence noted post-merge (still valid COMP, PB S5.9.a; COMP-R7 L9 cells ident incl plateau); COMP-R9 L9 cells ident (SHAPE-R12 x e09 all legs PASS) + COMP-R10 R12B x e09 all legs PASS + COMP-R11 TOKREPEAT/E2c x e09 all legs PASS + COMP-R13 E2b x e01/e05/e09 all legs PASS (32B pin full-hex ident all 3 sels, terminator selector-independent here); OPEN GAP09-U1/U5/U6 (gate byte-ident on plateau only) |
| maxDistance graduated filter (5B/3B takes, strict <) | S6.7 | CR-929/934/1307/1331/1338 | Helper ready (6 use sites per CONST#10) |
| Encoder floors (E05 fresh≥3/rep≥2; E01 (3,7]; E00 never) | S7.3 | CR-1071-1075/1113/1114/1184/1228/1230 | Floors nominal; run emission live all levels (R2 16 COMP/sel) + periodic emission live L1/L5/L9 (M16 SHAPE-P) + LONG live where u12==0 (M18 u15, AABA-class COMP) + SUF live L1/L5/L9 (M21 u18, COMP-R6 144/144, COMP-R7 row-identical) + SHAPE-R live L1/L5/L9 (M22 u19, COMP-R7 42/42 ident) + E2a-split live e00 (M22 u20 + M24 u22, budget schedule + RAW tiny-tail, COMP-R8 second-hand 34/36 ceiling) + SHAPE-R12 live L1/L5/L9 (M25 u21, COMP-R9 21/21 COMP legs-exact ident 9/21) + SHAPE-R12B live L1/L5/L9 (M26 u23, COMP-R10 21/21 legs-exact ident 18/21) + TOKREPEAT live (M27 u24, COMP-R11 21/21 ident) + E2c-veto live (M27 u26, COMP-R11 173/173 + bandext 82, R13 re-proof DONE) + E2b-term live (M29 u28, COMP-R13 21-cell 3 flips + pin 11/11 x3 + sweep 5/5 + R-sweeps 13/14 + bandext 40 -> kept 64/64); still RAW: L0-periodic + seq/text + E1 large-k + k>10 + e00 k-run (Huffman-lit gap) + U23-R12C/D now u27-wiring IN-PROGRESS (hunks1-3, hunk4 owed, headers-only) + trailing shorts + U23-TOKREPEAT-watch + E2b-HUF litc>10 (RSWEEP-R9 + 3 ODDFLIP) + j==0 blocked-first + edge-noise + mixed/text general (E2b-TERM CLOSED, moves now identities; BAT-R5 M22-measured triply stale: E1 18189 + E2b 459 + E2c 120, baseline must re-freeze); OPEN U6/R-121 |
| Scope 27-only; single-host27 provisional until R-130 | S7.4 | CR-1039/1271/1275/1283/1318/1336/1338 | Process rule; OPEN R-130 XBLD5 breadth |

Encoder MINORs not in table rows: E-B3 token() lit&7→&3 CLOSED
(re-verified: R2 64/64 + PERFMUST xAP 288/288 + COMP-R4/R5/R6/R7/R8-second-hand/R9/R10/R11/R12-second-hand/R13 175/175 + M25-unit 691/0 + M26-unit 761/3 + M27-unit 760/4 + M28-unit 810/0 + M29-unit 807/3 green-except-pins, zero regress; C3 grep-at-merge still advised); E-B7
comp_gates_ok +C3 CLOSED (gates green M10-M29, unit 807/3 pins-only, 810/0 GREEN at M28/R12; boundary proof owed,
audit #35); E-B4 L5 short clamp CLOSED (u14 signed, merged M15, 4/4
probe, run-path frozen, no-change confirmed, hunk intact M29 (u28-region only at M29); Apple-proof owed, C6);
E-B6 meta-degenerate shape OPEN-latent (enc helper latent, dec
G-u6h-DUP live; needs dummy-index battery gate + Huffman-emit
end-to-end cell with oracle cross-decode, audit #28/#34; U18-PADHI + p31e01 + U21-LIT2-live + U23-LIT3-live shapes join the watch; sliver-tail CLOSED via u22).

## C. API-safety + harness behaviors (App C / P-H)

| Behavior | v2 clause | CR | Status |
|---|---|---|---|
| NULL-gate M1: ports fail closed (ret 0), never crash; harness expects 0 | App C [Q11] | CR-1206/1209/1212/128/129 | PASS |
| ret0-dst = garbage (M4/M5/M6 speculative + prefixes + partials) | App C | CR-1208/1210/1212 | Documented posture |
| Scratch exact-or-larger; harness fails undersize (M3) | App C | CR-1208/1212 | Harness rule |
| Footer hi-bits ignored; reserved modes reject (M7) | App C | — (S7.2 CRs) | PASS |
| Never alias encode src/dst (M8); decode overlap check-ret | App C | CR-1209/1212 | Documented posture |
| Threads safe + deterministic (M9, static-const only) | App C | — | PASS |
| M2 residue: no past-ret asserts (determinism + cap-shape only) | App C [Q24] | CR-132 | PASS posture |
| Harness P-H1..H5 (byte-compare, MOK+walk+det, killers, leg flags, BLOCKER asserts) | App A | CR-1069/923/997/1212/969/1094/1128/1134/1198/1218/1277/1311 | Battery vendored per D7; smoke PASS M10/M11/M13-M29 (1232/0); unit 318/0 M17/M18, 377/0 M19/M20, 474/0 M21 (10 baselines M20-identical freeze holds), 569/4 M22 set-e-truncated (full 638/4), 636/6 M23 full-642, 649/5 M24 full-654 (5 m22-e2a sliver BY-DESIGN; old m12/wrap sets FIXED), 691/0 M25 GREEN first since M20 (21 binaries incl m24-e2a-tail 18/0 + m24-u6q-dec 19/0 + m23-match-wrap 12/0 + roundtrip 127/0; COMP-R9 re-verifies 691/0 on frozen M25) + 721/3 M26 (3 m25-shaper12-veto BY-DESIGN; full 761/3 w/ m26-shaper12b 16/0 + m26-shaper12b-veto 24/0; G2 RED-by-pins) + 760/4 M27 direct = R11 re-verified EXACT (4 m22-shaper E2c BY-DESIGN; m25-shaper12 15/0 + veto 18/0 re-pinned green mid-round; G2 RED-by-pins) + 810/0 M28 T6 = R12 second-hand EXACT (m22 42/0 FIXED + m27-e2c-veto 21/0 + m27-tokrepeat 25/0; G2 GREEN second 0-FAIL after M25) + 807/3 M29 direct = R13 re-verified EXACT (3 m27-e2c-veto F5-E2bE1 n39 BY-DESIGN asserting 45/RAW or 35/COMP vs 32B-COMP fix, 26/27 bins identical; G2 RED-by-pins); COMP-R6 179 zero-drift (self 130/130, both 175/175, ident 162) + shapesuf 175 cells (144/144 COMP self+accepts 143/144 ident) + wrap 13 (lit 2/2 agree, match 0/7 diverge, clamp 3/3), 0 nondet/crash; COMP-R7 M22 DUT 179 +4 ident 166 E2a-only (self 130/130, both 175/175) + shaper 124 (42/42 COMP ident) + e2a 36 (29/36 ident, slivers legal) + shapesuf 175 row-identical + HEAD-vs-freeze 179 ident, wrap NOT rerun, 0 nondet/crash; COMP-R8 M24 DUT second-hand (E2a 29->34 ceiling HIT + sliver-8 8/8 ident + e00/ZA spots 37/37 + 246/246 + triple row-identical, 0 crash/nondet, wrap NOT rerun); COMP-R9 M25 DUT SHAPE-R12 40 cells (21/21 COMP flips legs-exact ident 9/21 + LIT2 6/6 CONFIRMED + vetoes 6/6 + extras 6/6) + 179/124/175/36/sliver-8/283/EXP/M12 ALL row-identical zero drift, 0 nondet/crash, wrap NOT rerun + COMP-R10 M26 DUT SHAPE-R12B 45 cells (21/21 COMP pins 21/21 legs 21/21 ident 18/21 + LIT3 15/15 VERIFIED + LEAD11 6/6 + g2b reverse + vetoes 7/7 + extras 6/6 + freeze 4/4) + 179/40/124/175/36/sliver-8/283/EXP/M12 ALL row-identical zero drift 16/16, 0 nondet/crash, wrap NOT rerun (#53/#58 STANDS) + COMP-R11 M27 DUT TOKREPEAT 40 cells (21/21 ident + pins 21/21 + modes 12/12 + legs 21/21 + E-long generalization) + E2c 21 witnesses + 2132 sweep (173/173 ident+legs VETOEXACT) + 116 bandext (82 mapped) + 179 ROW-IDENTICAL + 16/18 files row-identical movers = TOKREPEAT rows only, 0 nondet/crash, wrap NOT rerun (#53/#58 STANDS) + COMP-R12 M28-refused DUT=M27 second-hand (POST cmp-IDENTICAL R11 frozen: revert 21 cells 0 flips + OPIN 11/11 GENERALIZES + sweep 5/5 + 24/24 files row-identical, unit 810/0, 0 crash/nondet, wrap NOT rerun) + COMP-R13 M29 DUT E2b 36 cells (21/21 EXACTLY 3 flips + pin 11/11 x3 + sweep 5/5 + RSWEEP 6/7 + R2 7/7) + E2c 3 + bandext 40 -> kept 64/64 + keptlegs 64/64 + 179 ROW-IDENTICAL + 20/24 row-identical 4 improved 0 regress + TOKREPEAT/R/R12/R12B/SUF/E2a/sliver8/e00ZA row-identical, unit 807/3, 0 nondet/crash, wrap NOT rerun (#53/#58 STANDS third round, u6v ABSENT); PERFMUST-R3 (b) 288/288 + (c) 288/288 + xAP 288/288 now M21-DUT stalest-7 by M29 + extra 35/37 xAP 37/37 xPA; killers PARTIAL (min2-ACCEPT CLOSED BAT-R4 27B->16MiB + fresh-22 CLOSED + run/Huffman/periodic/LONG/SUF/SHAPE-R/SHAPE-R12/R12B/E2a-sched/E2a-sliver/TOKREPEAT/E2c probes green; M12 split-schedule ident closed; Adv-s313-4 pending-reprobe (BAT-R5 M22, M23-likely-closed, u6u discriminator second-hand, u6v ABSENT third round); pads/wrap-pair/K28/C14-vs-C16 unproven); FUZZDEC-R4 done on M17 (FAIL-regression) + R5 second-hand (M20: TRUNC 2698->0, REV 1976->8, ZA 417 set-identical, added 0) + R6 done on M21 (PASS-WITH-KNOWN-REMAINDER null-delta: 425 identical REV8+ZA417, valid 2240/2240 agree, 0 crash/nondet, R6R1==R5R1 R6R2==R5R2) + R7 second-hand (M23: 425->425 identical, wrap FULLY excluded, #53 fuzz leg 0 flips) + R8 done on M24 (PASS-WITH-KNOWN-REMAINDER 2-row delta: 425->423, 2 ZA slack closes byte-exact both-ok, REV-8 overlong-FALSIFIED, added 0, valid 2240/2240 agree, 0 crash/nondet, R8R1==R7R1 R8R2==R7R2); BAT-R4 done on M16 (59752 cells, ENC_DIFF 20607 only, decode 0, adv 180/180, COMP-match 9825/30432, cache-audited); FUZZPERF stale; BAT-R5 folded (M22: 59752 cells, ENC 18768 = E1 18189 + E2b 459 + E2c 120 + E2a 0, decode-0 holds, adv-4 s313 pending, COMP 38.7%, cache-audited; triply stale for u21/u22/u23/u24/u26/u28, baseline must re-freeze per R13) + FUZZDEC-R9 post-next-dec-merge + COMP wrap-rerun (decode round) + fullbattery-R6 post-M29 + PERF-R4 + u27 merge/COMP-R14 pending (G16; R5 folded, R10/R11/R12-second-hand/R13 done). DUT notes: R4 DUT M17 dec+cli; R5 DUT M20 dec+cli second-hand (says nothing about u18/u6p); R6 DUT M21 dec+cli (enc immaterial, no wrap-adjacent mutant); R7 DUT M23 dec second-hand (says nothing about u6q/u22); R8 DUT M24 dec+cli (enc-u22 immaterial, no 5B-overlong mutant in family); COMP-R6 DUT M21 (u18 lift in additive corpus by design); COMP-R7 DUT M22 enc (u19/u20 material, dec == M21; frozen dc32d2bb; HEAD-vs-freeze = M23 dec zero valid-shape effect); COMP-R8 DUT M24 second-hand (u22/u6q material, frozen beef761f); COMP-R9 DUT M25 enc (u21 material, dec == M24; frozen 64325ad9); COMP-R10 DUT M26 enc (u23 material, dec == M24; frozen 5187e592); COMP-R11 DUT M27 enc (u24/u26 material, dec == M24; frozen 1712c060; PRE=R10-frozen for E2c flips); COMP-R12 DUT M27 second-hand (M28-refused, POST cmp-IDENTICAL R11 frozen); COMP-R13 DUT M29 enc (u28 material, dec == M24; frozen 36ab84f4; PRE=R12-frozen for E2b flips); BAT-R5 DUT M22 (pre-u22/u6q/u21/u23/u24/u26/u28/u6r-close; E2a-0 is u20-only verdict; counts triply stale, baseline must re-freeze); BAT-R4 DUT M16 stalest; PERF-R3 DUT M21 now stalest-7 |

## D. Perf MUSTs (App B, PM-D1..D13 per CR-1240)

PERFMUST R1 measured (pre-M13 DUT, M1 Max, 288 cells/side): byte MUST (a)
FAIL 90/288 (random 48 + zeros 42; 6 zeros misses = L0 ≥64K raw-fallback
vs Apple multi-block); (b) FAIL 105/288 STALE pre-M13; (c) PASS both
self-roundtrips 288/288 (fuzzperf §5 run-path bug FIXED); determinism
PASS 0 NONDET; xAP 288/288; A1-ENC-NOINV PASS (72 pairs); A2 PASS*
(noise tails); A5-RATIO WARN (49/576 below 0.5x, all zeros run-path);
PM-D1..D13 STATIC (code-inspection rules, not timing-verifiable).
PERFMUST-R2 re-measured (post-M15 DUT, full-form selectors, M1 Max, 288
cells/side): (a) FAIL 90/288 UNCHANGED by-fam (SHAPE-P unmerged at M15
close, as predicted; 6 zeros L0-cutoff misses persist); (b) PASS
288/288 (+183, ALL fams 48/48 — Huffman M13 + MTF M15); (c) PASS both
288/288; determinism PASS 0 NONDET; xAP 288/288; A1 PASS (1/55/16 +1B
census identical); A2 PASS* (1 skewed set ≠ R1's 2 — inter-window
noise, quiet-rig rerun still advised); A5 WARN 49/576 (same count);
port level-blind enc 66/72 groups unchanged; R1 transient dips (64K-L9
text-dec both-sides + text-64K-L5 port-enc) GONE (confirmed noise).
Bench scope still OPEN (O5). Round5: PERFMUST-R3 measured (post-M21 DUT, M1 Max, 288 cells/side +
37 extra): (a) FAIL 90/288 UNCHANGED by-fam (port bytes 0/288 changed,
Apple 0/288 — PB gate proof: zeros run-arm, random RAW, text/runs/
mixed/edge exact-period reject, L0 level-excluded); (b) PASS 288/288;
(c) PASS both 288/288; 0 NONDET; xAP 288/288; A1 PASS (1/55/16 +1B
identical 3rd census); A2 PASS 0 skewed (was 1, noise, quiet-rig still
advised); A5 WARN 62/576 (+13 enc-side, runs-1K 0.21-0.28x new
sub-0.5 class port-RAW vs Apple-COMP); level-blind 66/72 unchanged.
Extra 37: parity 16/37, xAP 35/37, xPA 37/37 (u18 14/15 p31e01 delta,
u15/u12 pins hold, M12 window + 62880 tension). R2 STALE retired; R3
current at round5. Round6: R3 now STALE by M22/M23 (M21 DUT, no
PERF-R4 in lane); (a) u19/u20 effect unmeasured (SHAPE-R needs k-run
reps, E2a needs L0 n>16393 — matrix coverage unknown, R4 decides);
zeros-enc 0.49 overhead may grow w/ u19/u20 shape analysis
(lane-owned watch); M12-window extra cells superseded by u20
schedule (53B->79B flips expected at 62880/62881/65535); R4 owed
post-u19/u20/u6r. Round7: R3 now STALER by M24/M25 (M21 DUT, 4
merges behind, no PERF-R4 in lane); (a) u19/u20/u22/u21 effect
unmeasured (SHAPE-R12 needs short-bearing k-run inputs, u22 needs
sliver windows — matrix coverage unknown, R4 decides); zeros-enc
0.49 overhead may grow w/ u19/u20/u22/u21 shape analysis
(lane-owned watch); M12-window extra cells superseded by u20/u22
schedule (sliver splits now byte-identical per COMP-R8 second-hand);
R4 owed post-u19/u20/u6r/u22/u6q/u21. Round8: R3 now STALEST
by M26 (M21 DUT, 5 merges behind, no PERF-R4 in lane); (a)
u19/u20/u22/u21/u23 effect unmeasured (R12B needs G==2-gap k-run
inputs — matrix coverage unknown, R4 decides); zeros-enc 0.49
overhead may grow w/ u19/u20/u22/u21/u23 shape analysis
(lane-owned watch); R4 owed post-u19/u20/u6r/u22/u6q/u21/u23.
Round9: R3 now STALEST-6 by M27 (M21 DUT, 6 merges behind, no
PERF-R4 in lane); (a) u19/u20/u22/u21/u23/u24/u26 effect
unmeasured (TOKREPEAT needs lead1 k-run inputs, E2c needs
rlast<10 shapes — matrix coverage unknown, R4 decides);
zeros-enc 0.49 overhead may grow w/ u19/u20/u22/u21/u23/u24/
u26 shape analysis (lane-owned watch); R4 owed post-u19/u20/
u6r/u22/u6q/u21/u23/u24/u26.
Round10: R3 now STALEST-7 by M29 (M21 DUT, 7 merges behind,
no PERF-R4 in lane); (a) u19/u20/u22/u21/u23/u24/u26/u28
effect unmeasured (E2b-term needs n39-class inputs — matrix
coverage unknown, R4 decides); zeros-enc 0.49 overhead may
grow w/ u19/u20/u22/u21/u23/u24/u26/u28 shape analysis
(lane-owned watch); R4 owed post-u19/u20/u6r/u22/u6q/u21/
u23/u24/u26/u28.
Per-must state:
- PM-D1 table-index ≤1ns/sym: IMPLEMENTED (u6h M13); timing unmeasured.
- PM-D2 batched refill: IMPLEMENTED (fetch chain M9/M13); timing unmeasured.
- PM-D3 dual-path copy (wide d≥len, bytewise only overlap): single
  bytewise loop today (D-B10, output-identical, perf-only, held).
- PM-D4 d==1 MAY memset: not implemented; Apple bytewise baseline
  ~4-5.2GB/s (CR-1239 G3).
- PM-D5 raw = memcpy; PM-D6 REPEAT = fill: PASS shape (S2.2/S3.2
  memcpy/memset paths exist) but §3.1 still suspects bytewise fill:
  zeros-run decode still 3-35x+ slower (L1/L5/L9 @256K R3: 315/279/279
  vs Apple ~5GB/s same 27B streams, join 1.05 flat; worst tail IMPROVED
  0.008->0.021 — bytewise fill persists); zeros-run enc ~2x slower
  SYSTEMATIC (join med 0.49 over 42 identical-27B cells, Apple 0.98 =
  not noise; worst 0.11; u12/u15/u18 shape-analysis overhead,
  lane-owned; bytes unchanged 27B accepted).
- PM-D7 sequential blocks; PM-D8 scratch reused; PM-D9 suffix separate
  pass; PM-D10 token loop ≤6ns; PM-D11 64-bit LSB window; PM-D12 hot-path
  checks only; PM-D13 no level input to decoder: PM-D13 PASS by
  construction; PM-D7/D8/D9 shape-landed with fetch, rest unmeasured.
- Encode perf (ENCPERF2 CR-1045..1049: E09/E05 trat, +70µs fixed,
  T-cliffs, level-inversion normal): port enc measured but pre-parity —
  raw-ENC ratios still VACUOUS ((a) unchanged 90/288, INFO only, no ratio
  MUST committable); raw dec still ~15-30% slower on identical raw blobs (random fam
  0.59-0.93x, one 0.297 tail s76-256K-L5 same transient class; fixed
  framing overhead);
  MUST-NOT-assert E09≤E05 bytes recorded for harness (A1 PASS x3
  supports); Apple L9==L5 identical streams 53/72 groups (3rd identical census R1+R2+R3). R3 L0 throughput: port enc 27B-path ~2300-3000 beats Apple ~1900, 53B-path ~1300-1500, RAW ~1400-1460 slower; dec 27B/53B ~20x gap, RAW dec port ≈ Apple (memcpy).

## E. Const-table derivation (App D #1..30)

Values implemented in lane helpers (audit §3 PASS): hash C1/C2/C3 +
h1/h2/h3 + hb formula (#1-6); budgets/caps/precheck/39/level entries/
tables-reserve (#19-21, #24-25); MAX guards (#22); Huffman helper addrs
informational (#28). Scratch sizes (#12-18 sizes) implemented exact
(PERFMUST confirms port matches Apple: 323468/1372044/1388428/8728460,
dec 65536).
Rep tables + maxDistance (#7-11) + code addrs (#12-18, #23, #26-27, #29-30):
27.0 sim file addrs are provenance evidence only — port MUST NOT bake
absolute PCs/slides (P-H4). CONST#23 conflict RESOLVED by M14:
bare values below strip point (interior) vs Q20 full-form entry
(boundary) = the R-E-B1 layer rule (C-ADJ2); both trees full-only at
entry post-revert.

## F. Coverage + gaps

- v2 clauses with port behavior mapped: all S1-S7 + App A-D (S2.9/S6.6/
  S6.7/S7.3 encoder-side rows included; no clause skipped) + App F
  rulings R-E-B1 (S1.3), R-E-B8 (S3.12), R-D-B7 (S4.2) with replacement
  drafts D1/D2/D3 (coordinator applies to v2.md; C-ADJ1 erratum resolved
  via D2, C-ADJ2 layer rule, C-ADJ4 non-conflict) + M20 S6.5 cap rule
  (forged sizes -> {0,min(cap,true)} with oracle cap, S6.5 row) + M21
  S5.3 SUF + S5.4c E2a + S5.6 suffix + S6.3 wrap-refuse note + PB S5
  cross-check (TIER/modes/parse/floors/F5/H1 labeled, no new rules) +
  APP-G R-C11-CLOSE (S4.5/S6.5 caller-cap PROBABLE + cap-stop PROVEN)
  + R-R15-EDGE (S4.3/S4.5/S4.8 cap-stop-preempts PROBABLE +
  IMPL-DEVIATION tolerated) + R-Q13-CELL (S4.3 Q13 STANDS + dual-fault
  battery) w/ drafts D-G1..D-G4 (coordinator applies) + M22 S5.3
  SHAPE-R + S5.4 E2a-sched + S5.7 L0-split-ident + M23 S4.4 match-FAIL
  + CLM-R2 grades (35/17/9) + M24 S3.3 ZA-slack + S4.3 overlong-exclusion
  + S5.4 E2a-remainder + S5.6 RAW-tiny-tail + M25 S5.3 SHAPE-R12 +
  S5.5 TOKREPEAT + S5.6 LIT2 + FUZZDEC-R8 2-row delta + COMP-R8
  second-hand (E2a ceiling + sliver-8 + spots) + COMP-R9 (SHAPE-R12
  + zero drift) + triage refresh9 + verdict refresh7 + M26 S5.3
  SHAPE-R12B + S5.5 TOKREPEAT-refined + S5.6 LIT3 + COMP-R10 (R12B
  + zero drift) + BAT-R5 (E1/E2b/E2c/E2a-0/decode-0/Adv-4) +
  triage refresh10 + CLM-R3 + verdict refresh8 + M27 S5.3
  TOKREPEAT-U21 + S5.4 E2c-take-gate + S5.5 TOKREPEAT-CLOSED
  + COMP-R11 (TOKREPEAT 21/21 + E2c 173/173 + bandext 82 +
  16/18 zero drift) + triage refresh11 + CLM-R3-held +
  verdict refresh9 (M28 ABSENT, u25 second-hand pending) +
  M28 u25-REFUSED + T5b-32B-pin + M29 S5.3 E2b-TERM + S5.4
  E2c-re-proof + COMP-R13 (E2b 21-cell 3 flips + pin 11/11
  x3 + sweep 5/5 + R-sweeps 13/14 + E2c 3 + bandext 40 +
  keptlegs 64/64 + 20/24 zero drift) + COMP-R12 second-hand
  (revert 21/0-flip + OPIN 11/11 + 24/24) + triage refresh12
  + CLM-R3-held + verdict refresh10 + u27 R12CD-wiring
  headers (hunks1-3, hunk4 owed).
- v2 OPENs respected (interim implemented, conformance gated, no
  over-claim): R-010 (S2.6), R-011 (S3.11), R-014 (S4.4), R-015/R-016
  (S4.3/4.5: ds-only cap512 = IMPL-DEVIATION tolerated interim per
  R-R15-EDGE, normative cap-prefix + discr cell), R-116 (S4.3: battery
  DESIGNED per R-Q13-CELL, still OPEN; wrap-adjacent excluded),
  R-018 (S3.3/3.4), R-119 (S7.2), U-G1-maxlen11 (S4.2), R-100 (S5.3),
  CAPS/R-057 (S5.4), R-081 (S5.5), U3 (S5.6), R-024/U-X3/U1 (S5.7), R-002
  + Q26-guess (S5.8), R-130 (S7.4), Q11/Q24 harness ratifications +
  F-minor open (new-dist == existing slot, S3.12) + U15-G4LONG
  (S5.3/S5.8, oracle-accepts, ident open) + U18-PMAX/PADHI/p31e01
  (S5.3/S5.6/S5.8, oracle-accepts, ident open) + U19-R12/REP1/L9S
  (S5.8, merged, sub-gaps open; R12 PARTIAL-CLOSED by u21 -> U21-R12B:
  interior r2 / adjacent / trailing shorts, u23 MERGED M26 ->
  U23-R12C/D: interior G>=3 / lead L>=3 / trailing shorts, u27
  wiring IN-PROGRESS headers-only (hunks1-3, hunk4 owed,
  U27-REM9 native, disjoint feat >=1 wide gap)) +
  U23-TOKREPEAT-watch (unobserved in R12B corpus
  per R11 §6 + R13 §5 carried, sibling-owned; U21 CLOSED
  compverify-grade) +
  g2b-reverse-take (S5.7/S5.8, enc follow-up, R11/R13-carried) +
  E2b-HUF (U25-HUF litc>10 term open: RSWEEP-R9 trailing-12 +
  3 bandext ODDFLIP fail-safe RAW, legs exact; j==0
  blocked-first fallback; BAT-R5 M22-measured triply stale,
  baseline must re-freeze; E2b-TERM CLOSED compverify-grade,
  U25-OVH/LENORD REFUTED-CLOSED M28, 35B-ban) + E2c-LIVE
  (veto merged+proven R11 + re-proof DONE M29/R13, battery
  120-cell count owed R6) + E2a-DOUBLE-CLOSED
  (battery 0 by u20 + corpus 34/36 ceiling by u22, U10-CNT 2
  carried by design) + rem<9-analogs u21/u23 (sibling-owned) +
  C-NEW1 carve-out (S4.4/S6.3, spec-side OPEN, interim FAIL-both
  LANDED) + C-NEW2 tension (S4.2/S5.7 WATCH, re-probe on new
  schedule) + R-026 long-take (S5.8, u15/u19/u21 inherited).
  (TAIL13-sliver shape CLOSED via u22; U21-LIT2 CONFIRMED +
  U23-LIT3 VERIFIED out; R12B-adjacent CLOSED via u23;
  TOKREPEAT-U21 CLOSED via u24 + E2c-floor CLOSED via u26 +
  G8-superset-8x4 veto-gated + E2b-TERM CLOSED via u28 +
  E2b->E1-moves now identities per R13 + U25-OVH/LENORD
  REFUTED-CLOSED out.)
- Gaps CLOSED prior refresh (carried): D-B1 (u6b RAW/REPEAT M9 + u6h
  Huffman M13), D-B2 (u6b M9), D-B3 (u6b M9/M11 + u6h M13), D-B4 (M9),
  D-B5 (M9), E-B1 (ruled SPEC-WINS + M14 revert), E-B2-runs (u9/u11 +
  u10 M9/M11), E-B3 (re-verified), E-B7.
- Gaps CLOSED round3 (carried): DEC-MTF (u6i dedup merged M15 + R3 PROVEN:
  61/61 valid->equal, 615/615 mut gone, DIFF61 5/5, zero new classes;
  V1/V2 forges byte-exact M15, holds M16); E-B4 (u14 signed merged M15,
  4/4 probe, run-path frozen, no-change confirmed); D-B7-IMPL (u6j
  scratch_ok merged M15, T/R math exact, zero regress over 109760
  pairs); SHAPE-P periodic (u12 merged M16: altAB35 25B + period7-n100
  31B byte-identical both legs); ZA-fetch (u6l merged M16: fo==bo iff
  no-H, FETCH2 superseded; fuzz-rerun closure count pending);
  PORT-DEC matrix (PERFMUST-R2 (b) 288/288 PASS, was 105/288 STALE);
  DIFF61 prediction (5/5 confirmed R3); R2 2-cell Huffman residual
  (altAB/period7 shapes closed by M16 both-legs proofs). Evidence: R3
  (107520 mutants + 2240 valid, 5 repros, 0 crash/timeout/nondet),
  PERFMUST-R2 (xAP 288/288 + self 288/288 both), smoke PASS 1232/0
  (M15/M16). Valid-stream silent corruption GONE (0 valid DIFF);
  refusals clean exit-10; mutant expansion-5 remains (P0, not silent).
- Gaps CLOSED round4 (carried): EXP-CAP decoder+caller CLOSED-PROVEN (u6k
  guards + port_cli cap merged M17, P0 proof 1536B ident; R4 exp-5
  GONE 5/5; COMP-R4/R5 32/32 legit cap cells ident, no over-emit);
  REV-non-e00-8 CLOSED-PROVEN (u6k C21 merged M17; R4 8 -> both-refused);
  ZA-valid-131 CLOSED-PROVEN (u6l M16; R4 all 131 GONE); u15
  SHAPE-P-LONG CLOSED-MERGED+oracle-accepts (M18; 45 diffs ALL RAW->COMP,
  COMP-R4/R5 8/8 self-exact + oracle-accepts; 1B delta open); M12
  roundtrip CLOSED-PROVEN (u17 OptA merged M19; 3-leg POSITIVE + unit
  L0cap flips + COMP-R5 independent; audit #39/#48 resolved); R4 proof
  bundle ran (rolls to R5). M20 TRUNC/REV-1024 repro-fixed (R4R1-R4R4)
  pending R5 sweep (not yet PROVEN). Evidence: R4 (107520 mutants +
  2240 valid, 6 repros, 0 crash/timeout/nondet), COMP-R4/R5 (179 cells,
  130/130 self, 175/179 both legs), smoke PASS 1232/0 (M17-M20), unit
  377/0 (M19/M20). Valid-stream agreement 2240/2240; refusals clean
  exit-10; TRUNC rows are exact prefixes, not garbage.
- Gaps CLOSED this round5: TRUNC-1024 CLOSED-PROVEN (M20+R5 second-hand
  2698->0 all both-ok-equal; R6 confirms GONE); REV-1968-new
  CLOSED-PROVEN (M20+R5 1968->both-refused, both-refused +1968 exact);
  C11 CLOSED (R5 added 0 rows); SHAPE-P-SUF CLOSED-MERGED+oracle-accepts
  (M21; 144/144 COMP self+accepts 143/144 ident, p31e01 style open);
  min2-ACCEPT CLOSED-PROVEN (BAT-R4 adv 27B->16MiB exact) + fresh-22
  CLOSED (BAT-R4 probe.log byte-identical); u6p lit-FAIL
  CLOSED-MERGED+oracle-aligned (COMP-R6 2/2 agree-refuse, direction
  correct); R5+R6 proof legs ran (R6 null-delta, wrap falsified for R6
  class, repro chain R4->R5->R6 byte-stable); BAT-R4 leg ran (decode-0/
  adv-0 + E1/E2 quantified); PERF-R3 leg ran (current, PB gate proof).
  u6p-match OPEN-DIVERGENT (0/7, match-FAIL owed, not closed).
  Evidence: R5 second-hand (107520+2240, added 0), R6 (107520+2240,
  425 identical, 0 crash/nondet), COMP-R6 (179 zero-drift + 175 + 13),
  PERF-R3 (288 + 37), BAT-R4 (59752 cache-audited), smoke PASS 1232/0
  M21, unit 474/0 M21. Valid-stream agreement 2240/2240 (R5+R6) +
  59752/59752 (BAT-R4); refusals clean exit-10.
- Gaps CLOSED this round6: SHAPE-R CLOSED-MERGED+PROVEN-ident (M22 +
  M22-T5 52/52 + COMP-R7 42/42 COMP ident 2 fams 7 patterns 3 sels,
  lane-pin EXACT; E1 k-run class CLOSED; CLM-R2 #56 PROVEN-ident);
  E2a-sched CLOSED-MERGED+SPLIT-POSITIVE (M22 + T6 o53/B1 exact +
  COMP-R7 29/36 ident; U20-TAIL13 FALSIFIED w/ 8-cell sliver
  follow-up; CLM-R2 #57 SPLIT-POSITIVE); M12 split-schedule ident
  CLOSED for L0 runs (79B 3-blk ident, B1 exact; was roundtrip-only);
  u6r match-FAIL CLOSED-MERGED (M23 T6 7/7 ALL-PASS; CLM-R2 #53
  fix-landed; row-level owed); C11 PROMOTED to SPEC (APP-G
  R-C11-CLOSE binds caller-cap PROBABLE D-G1 + decoder PROVEN);
  R-R15-EDGE RULED (IMPL-DEVIATION tolerated + normative prefix D-G2
  + discr cell); R-116 battery DESIGNED (R-Q13-CELL, Q13 STANDS);
  CLM-R2 #48 resolved + #50/#51/#52/#54 PROVEN carried; triage
  refresh6 closes carried (M21-merge/u18/lit-FAIL/R6/COMP-R6/PERF-R3
  legs + C11-holds).
  Evidence: COMP-R7 (M22: 179 +4 ident + 124 shaper + 36 e2a + 175
  shapesuf rerun + 179 HEAD-vs-freeze, 0 crash/nondet), M22 T5 52/52
  + T6 o53/o79/B1, M23 T6 7/7 transient, APP-G (3 rulings + 2 flags +
  D-G1..D-G4), CLM-R2 (35/17/9), smoke PASS 1232/0 M22/M23, unit
  569/4 M22 + 636/6 M23 (stale/BY-DESIGN FAILs).
- Gaps CLOSED this round7: SHAPE-R12 CLOSED-MERGED+PROVEN (M25 +
  M25-T5 21/21 flips sizes lane-EXACT + COMP-R9 21/21 legs-exact +
  vetoes/extras, U21-LIT2 CONFIRMED 6/6 accepts + 6/6 ident M25-T6 +
  COMP-R9 independent; U19-R12 PARTIAL-CLOSED); E2a-remainder
  CLOSED-MERGED+PROVEN (M24 + M24-proof 9/9 + COMP-R8 second-hand
  29->34 ceiling HIT + sliver-8 8/8 incl 3 out-of-corpus +
  7-vs-8 reconciled 5+2/5+3; E2a CLOSED-except-U10-CNT); u6q
  P1-mech SPLIT-VERDICT (M24 + R8: slack arm PROVEN narrowly 2/417
  byte-exact both-ok, overlong arm SILENT/falsified on carried REV-8,
  valid-shape no-op 37/37 + 246/246 second-hand); #53 fuzz leg
  CLOSED (R7 second-hand 0 flips as predicted); test-pins ALL FIXED
  (m19-m12 9/0 + m21-wrap 8/0 at M24, m22-e2a splits at M25, unit
  691/0 GREEN, G2 re-greened); triage refresh9 closes carried
  (M25-merge/u21/R8-leg/COMP-R8-leg/E2a/pins + C11-holds).
  Evidence: M24 (u6q 5/5 + u22 9/9 transient), M25 (T5 21/21 + T6
  6/6 transient), R8 (107520+2240, 425->423, added 0, 0
  crash/nondet), COMP-R8 second-hand (E2a +5, sliver-8 8/8, spots,
  triple row-identical), COMP-R9 (M25: 40 shaper12 + 179 + 124 +
  175 + 36 + 8 + 283 + EXP + M12, 14/14 rerun files row-identical,
  0 crash/nondet), smoke PASS 1232/0 M24/M25, unit 649/5 M24 +
  691/0 M25.
- Gaps CLOSED this round8: SHAPE-R12B CLOSED-MERGED+PROVEN (M26 +
  M26-T5 21/21 flips sizes lane-EXACT + COMP-R10 21/21 legs-exact
  + LIT3 15/15 accepts VERIFIED + LEAD11 6/6 ident + g2b reverse
  CONFIRMED S5.9.a + vetoes/extras/freeze; U21-R12B adjacent-
  shorts CLOSED, interior/trailing split to U23-R12C/D);
  E2a DOUBLE-CLOSED (BAT-R5 battery 234->0 by u20 alone + corpus
  34/36 ceiling by u22, only U10-CNT 2 carried); TOKREPEAT
  REFINED (COMP-R9§2/R10: 9x 1B-shorter + 3x lead1solo modes-only,
  #62 LANE-ONLY); u21 compverify-PROVEN carried (COMP-R9 leg
  folded via triage10); triage refresh10 closes carried
  (R5-folded/R9-leg/M25-census/E2a-DOUBLE/CLAIMS-R3 + C11-holds);
  CLM-R3 carried (+5 PROVEN #56/#57a/#59/#61/#63, #57 split,
  #58/#62 LANE-ONLY, #60 CONTRA[open]).
  Evidence: M26 (T5 21/21 + T6 g2b transient), COMP-R10 (M26: 45
  shaper12b + 179 + 40 + 124 + 175 + 36 + 8 + 283 + EXP + M12,
  16/16 rerun files row-identical, 0 crash/nondet), BAT-R5 (M22:
  59752 cache-audited, ENC 18768 classified, decode-0, adv-4),
  smoke PASS 1232/0 M26, unit 721/3 M26 + 761/3 R10 (pins BY
  DESIGN).
- Gaps CLOSED this round9: TOKREPEAT-U21 CLOSED-MERGED+PROVEN
  (M27 + M27-T5a 21/21 ident flips 12/12 EXACT + COMP-R11
  21/21 ident + pins 21/21 + modes 12/12 + E-long
  generalization + zero non-ident COMP cells; #62 ->
  compverify-closed direct); E2c-take-gate LIVE-MERGED+PROVEN
  (M27 + M27-T5b 18/18 pins 15/18 ident + COMP-R11 witnesses
  21/21 + sweep 173/173 VETOEXACT + bandext 82 mapped +
  knife-edge 9/10 on 2248 cells 0 violations; G8-superset-8x4
  now veto-gated; battery 120-cell count owed R6); m25 veto
  pins FIXED (re-pinned green mid-M27 15/0 + 18/0,
  independent corroboration); triage refresh11 closes carried
  (M26/M27 merges + u23-merge-PROVEN + u24/u26 legs + R11-leg
  + C11-holds); u25 E2b-term LANDED second-hand (VERDICT,
  merge-pending M28, merge-watch filed); CLM-R3 held; verdict
  refresh9 carried (~92%, 8/21, G2 pins).
  Evidence: M27 (T5a 21/21 + T5b 18/18 transient), COMP-R11
  (M27: 40 tokrepeat + 21 witnesses + 2132 sweep + 116
  bandext + 179 + 40 + 45 + 124 + 175 + 36 + 8 + 283 + EXP +
  M12, 16/18 rerun files row-identical, 0 crash/nondet),
  smoke PASS 1232/0 M27, unit 760/4 M27 = R11 EXACT (pins BY
  DESIGN).
- Gaps CLOSED this round10: E2b-TERM CLOSED-MERGED+PROVEN
  (u28 merged M29: lit zero-overhang + tok-C0 + len-R-3, 5
  hunks, u27 racer excluded; M29 T5 145/145 ALL-PASS x3 runs
  pin-ident + n39-layout 32B EXACT + sweep + E2c + freeze +
  COMP-R13 21-cell EXACTLY 3 flips + 32B pin 11/11 x3
  full-hex ident all sels + SWEEP 5/5 + RSWEEP 6/7 + R2 7/7
  term R-3 generalizes + E2c 3 -> COMP32 + bandext 40 ->
  kept 64/64 + keptlegs 64/64 + 179 ROW-IDENTICAL + 20/24
  row-identical 4 improved 0 regress; E2b-459 resolved,
  E2b->E1-moves now identities, U25-OVH/LENORD closed per
  M28 pin); u25-35B REFUTED-CLOSED (M28 T5 111/9 SELF+ORACLE-
  refused + NONIDENT vs oracle 32B; U25-OVH/LENORD REFUTED
  S5.9.a; T5b oracle-32B pin full hex; REVERTED 3407/127544
  M27-green; 35B-ban); E2c veto-removal re-proof DONE
  (M29 T5-D + R13 sweep 2132 UNTOUCHED VETOEXACT 173/173 +
  kept 64/64 + keptlegs 64/64; veto fully live); m22-shaper
  4 pins FIXED (re-pinned RAW + m27-e2c-veto 21/0 +
  m27-tokrepeat 25/0, m22 42/0 GREEN, unit 810/0 GREEN
  second 0-FAIL); COMP-R12 second-hand (revert 21/0-flip +
  OPIN 11/11 GENERALIZES + sweep 5/5 + 24/24 row-identical,
  M27 CONFIRMED again); triage refresh12 closes carried
  (M28-refusal/u25-REFUTED/R12-leg/m22-pins + C11-holds);
  u28 LANDED + u27 PROGRESSED (wiring hunks1-3, hunk4 owed)
  + u6v ABSENT (lane-less third round); CLM-R3 held; verdict
  refresh10 carried (~93%, 8/21, G2 pins; M28 ABSENT there).
  Evidence: M28 (T5 111/9 + T5b pin + T6 810/0 transient),
  M29 (T5 145/145 transient), COMP-R13 (M29: 36 E2b + 7 R2
  + 64 keptlegs + 21 witnesses + 2132 sweep + 116 bandext +
  179 + 40 + 45 + 124 + 175 + 36 + 8 + 283 + EXP + M12,
  20/24 row-identical, 0 crash/nondet), smoke PASS 1232/0
  M28/M29, unit 810/0 M28 = R12 second-hand EXACT + 807/3
  M29 = R13 EXACT (pins BY DESIGN).
- Gaps blocking publish NOW (10 open groups held, composition rotated):
  match-FAIL row-level (u6r LANDED M23 7/7; COMP wrap-rerun decode round
  owed (R8+R9+R10+R11+R12-second-hand+R13 no rerun, tension
  STANDS #53/#58 third round, u6v ABSENT); R7 #53 fuzz
  leg CLOSED; Adv-s313-4 pending-reprobe (BAT-R5 M22, u6u
  discriminator second-hand, re-probe decides); C-NEW1 carve-out
  spec docket owed); E1-remainder (large-k Huffman +
  general/mixed/text + U23-R12C/D now u27-wiring hunks1-3
  hunk4 owed + trailing shorts + g2b-reverse + E1 growth from
  g2b only) + E2b-HUF (U25-HUF litc>10 RSWEEP-R9 + 3 ODDFLIP
  + j==0 blocked-first) + E2c-LIVE (battery 120-cell count
  owed R6; veto-removal re-proof DONE M29/R13) (BAT-R5
  M22-measured triply stale, baseline must re-freeze per R13) +
  U10-CNT n>65535 (2 cells by-design) + E-B2 seq/text
  (scheduler+R-100+R-002+Huffman packer; BAT-R5 M22 triply stale,
  fullbattery-R6 re-census owed post-M29; PERFMUST-a 90/288 now
  M21-DUT stalest-7, u19/u20/u22/u21/u23/u24/u26/u28 effect
  unmeasured, PERF-R4 owed; E2b-TERM + E2b->E1-moves +
  U25-OVH/LENORD + m22-pins OUT, m27-F5-pins + u27-wiring +
  U25-HUF/j==0 + n39-pins IN);
  REV-e00-8 + ZA-mut-415 P1 remainders (R8R1/R8R2 byte-stable,
  non-wrap non-cap non-overlong non-slack, u6t FINAL-negative +
  SQ-u6t-1/2 second-hand + u6v ABSENT, hunt LANE-LESS third
  round, FUZZDEC-R9 decides post-spec-answer);
  R13+ proof bundle (FUZZDEC-R9 post-next-dec-merge + COMP
  wrap-rerun + fullbattery-R6 post-M29 + PERF-R4 + u27 merge +
  COMP-R14 + killers pads/wrap-pair/K28/C14-vs-C16 +
  new-schedule re-probe + n39-shape pins (test-lane, now
  pin-able 32B);
  min2/fresh-22/SHAPE-R/SHAPE-R12/R12B/E2a-sched/E2a-sliver/
  E2a-DOUBLE/TOKREPEAT-U21/E2c-veto/E2b-TERM CLOSED);
  models R-002/R-100/Q26/U9-beyond (+U15-G4LONG/p31e01/U18-PMAX/
  PADHI/U19-codes/U23-R12C/D-u27-wiring/U27-REM9/U23-TOKREPEAT-
  watch/g2b-reverse/E2b-HUF/U25-HUF/j==0/rem<9-analogs/R-026
  style, R-011/R-015-cell/R-116-battery/dup-slot per-cell
  watches; E2b-TERM + E2b->E1-moves + U25-OVH/LENORD OUT);
  m27-e2c-veto 3-pin flip to 32B-COMP-pins (test-lane owned, G2
  stays RED; m22 4-pin FIXED; n39-shape pins now pin-able);
  D-B6-impl (R-115), D-B10/PERF §3 gaps (zeros-enc 0.49 may grow w/
  u19/u20/u22/u21/u23/u24/u26/u28 + zeros-dec 0.021 + raw 15-30%
  R3 stalest-7),
  E-B6 battery gate (#28/#34 + U18-PADHI/p31e01/LIT2-live/
  LIT3-live), E-B5-check,
  E-B11 editorial, DOCS re-pin, R-130/G5/G19/G20 publish gates.
- Chain integrity: every PASS row names its v2 clause + spec Evidence
  CRs; every MISSING row names its AUDIT bug id; every OPEN row names
  its R-number + gate. No port behavior lacks a clause; no clause lacks
  either a behavior or an explicit PARTIAL/OPEN marker. No MISSING rows
  remain in §A; §B holds one MISSING limb (E-B2 seq/text + E1-remainder
  + U10-CNT, narrowed: k-run + L0-sched + E2a-slivers + R12-lead
  + R12B-G2gap + TOKREPEAT-U21 + E2c-take-gate + E2b-term closed;
  E2a DOUBLE-CLOSED, E2b CLOSED, E2c LIVE+proven + re-proof DONE).
  Two
  PARTIAL rows carry match-FAIL row-level (S4.4/S4.5:
  EXP-CAP + TRUNC/REV-1024 closed, u6r LANDED, row-level + C-NEW1
  carve-out owed).
