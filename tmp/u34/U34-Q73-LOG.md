# U34-Q73-LOG — G8-H3 NEXT-LAW: RUN8644-23RD? NO = RUNLEN-22TH + HUNT17 + STALL-STEP + P1-PROC
## (Q72 follow-up: adopt Q72 + NO carried OPEN — all candidates FRESH)

## Inputs (READ-ALLOW only)
- Q72 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 38 CONFIRM,
  0 OPEN, 0 NULL — CLEAN SWEEP).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q72.
- MAILBOX.md tail (~30 lines): READ.
  Hunter-relevant rows: NONE (audit
  spam only, #108 REFRESH158-167).
- S6/S7 + all else: NOT READ (out of
  Q73 READ-ALLOW). S6S7 map carried
  as ADOPTED-record, no fresh claim.
- Nothing else read. No commits.

## Adopted basis (Q72 CONFIRMs)
- RUNLEN 21/21 = 13 (last: 8610-run
  8610-22, 5+8, MID63/56).
- SAW resets 21st: 8615 (63->56);
  off-5 21/21.
- HUNT16 CLOSED: 8644 = 8610+34
  (gap 34 REPEAT x6). Pitch 32,32,
  33x7,34x6.
- STALLSTEP: 63 STALLS x7 (8440->
  8474->8508->8542->8576->8610->
  8644); 62 single step.
- EDGE-MARG: all 16 8k starts
  marginal (8610 22/42+3dev; 8644
  15/18+1dev, 4 batches).
- DELTA7 11/11 (63-56=7).
- MARGGATE LAW: triples x9 + splits
  x9 ({12,14}x7 + {12,13}x1 +
  {13,14}x1); match-rule 8th inst
  3/3; value-DEPENDENT 4th inst
  (robust x4 vs dep x4); RESISTANT
  #4 hunt 0/4 (no #4). Instance-spec,
  upper cluster holds.
- KILL LAW: combo-specific, upper-
  cluster {12,13,14} only; ^FF
  universal 8/8; KMAT match-indep
  4th inst; age-gradient WATCH;
  revive==kill within-cell overlap;
  16-pos pooled 6/336.
- DCONLY n=23 (0 fresh Q72); dcM-3
  n=27; dcM-4 n=2 ((4,3) 2ND FOUND);
  dcM-5 n=1 (no 2nd); DCDC n=6 (1
  live-drop + 5 dead-cell); FIRE n=11
  (~1%); DC-IDENT n=49 (~1%).
- EDGES: 8622|23 sharp x3; 8643|44
  maj-sharp x4; 8642|43 dead. RATIO
  majors [.115,.386] hold. UNIFORM
  91.3% (ex-marg 96.3%). PLATEAU
  8/8 xera + B12 11/11. DUPES
  118/118 agree. TRIG A-STATE.
- DROPSKEW WATCH: pooled alt 54/139.
- 0 OPEN, 0 NULL carried.

## Candidates (Q73 scope, ALL FRESH except ADOPT)
- Q72-ADOPT: adopt Q72 verdicts
  wholesale.
- RUN8644-73 (RUNLEN-22TH): 8644-run
  full map (predict reset 8649
  S10/MID56 — 63/56 pair REPEAT test,
  endcap 8656 S17/MID56, dead 8657;
  runlen after gap-34 x6).
- HUNT17-73: 17th 8k start hunt
  8676/8677/8678 (8644+32/33/34;
  pitch: 34 x7 vs revert).
- MARGVOTE12-73: 8644 5th+ batch +
  starts pooled + 8678 vote.
- SAW-RECUR-73: reset recurs (8649?;
  off-5 22nd).
- EDGE-RES1-73: new edges sharp res-1
  (8656|57; 8676-78 zone).
- DELTA7-73: 2nd-leg delta-7 law
  (63-56=7 repeat?; prior 11/11).
- STALLSTEP-73: 63 = stall again vs
  step (does 17th start repeat 63
  or advance?).
- PITCH14-73: 14th 34-vs-33-vs-32 vote
  (8676 = +32 vs 8677 = +33 vs
  8678 = +34).
- MARGGATE-73: resistant #4/#5 hunt
  on fresh dead combos + value
  generality (8th RVAL: 5th robust
  vs 5th dependent?) + split-shape
  census + procedure re-validation
  (P1 H1-both re-derive: V1 vs P1
  vs P2).
- KILLGEN-73: age-gradient WATCH test
  (8644 + 8678 hunter-grade sweep) +
  new kills + KVAL9 (pos-spec x9?) +
  revive==kill coincidence (8644/8678)
  + 16-pos scan kills.
- MIXED-73: MIXED hunt wider seed
  sweep (fresh s88/s89/s90/s91) +
  fresh MIXED hunt (mixed-tier 0/24
  Q72).
- DCLADDER-73: ladder mechanism hunt
  ((4,3) 3rd hunt/(5,4) 2nd? + sav
  scatter, n=42+fresh).
- DCRATE-73: DCONLY/dcM3/dcM4/dcM5
  rate sweep (+ DCDC 7th?).
- DCIDRATE-73: DC-IDENT ~1% re-test.
- DROPSKEW-73: alt 54/139 WATCH
  resolution (fresh drops pooled).
- FIRE-73: fire rate re-test.
- FORGE-REPRO-73: forge reproduces
  Q72 majorities + a0 lens.
- A-IDENT-73: s64 shared combos
  match Q72 exactly.
- COVER-73: >=200 encodes sweep (>=2
  probes per candidate cell).
- RATIO-BAND-73: pooled band vs
  [.115,.386].
- UNIFORM-73: within (cell,tier)
  sav constant except deviants.
- PLATEAU-73: MSUB==MID re-confirm.
- DUPES-73: determinism re-confirm.
- TRIG-73: seed/build trigger
  re-test (fresh s88/s89/s90/s91).
- (MORE candidates appended if runs
  reveal new structure.)

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q72: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream, c0=0 first.
- Builds [dkey,alt,str]; seeds
  s64 (Q72-overlap) + s65/s66/s67
  + fresh s88/s89/s90/s91 (rate/
  TRIG/RHUNT2); s68/s69 re-touched
  only for marginal votes/firefollow.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- GATE PROCEDURE (re-derived this Q,
  see P1PROC): P1-H1both = ^FF at
  BOTH occurrences {p, d+p} on BOTH
  sides (match-preserving). RMAT
  arity: Aonly = {p} both sides;
  Bonly = {d+p} both sides (=V1);
  Both = P1. RVAL/KVAL ops xorFF/
  xor01/set00/setFF at P1 arity.
- Operational defs (Q73): DEAD =
  maj sav0 both tiers; LIVE = maj
  sav>=9; drop = sav<=2 on LIVE
  cell; fire = sav>=9 on DEAD cell.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=200 probes; VALID only — DIAG off-procedure excluded)
- B0 FORGE-CHECK (a0 d0 x s64 x
  dkey/alt + 8280/8288/8182 x s64
  x3): 11 combos / 22 probes / 44
  encodes. 0 ENCFAIL. a0 2/2 sav0
  CC dc1/1, lens S24/MID29 EXACT.
  8280 S10/MID87 clean 3/3 EXACT
  (S CR dcM2; MID CC dc2/1).
  8288 DEAD clean 3/3 (S RR; MID
  CC dc1/1). 8182 S10/MID86 clean
  3/3 EXACT. FORGE BYTE-EXACT (H0
  c0=0 first-try).
- B1 RUN8644-A (8644-50, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8644 5/6 live S12/MID63
  + dkey/s64 dead (marg holds). 8645
  5/6 S13/MID63 + dkey/s64 DCDC#7
  cand (MID sav0 CC dc2/2, 1st).
  8646/47/48 clean S14/15/16 MID63
  6/6. 8649 RESET HIT 6/6 S10/MID56
  (63->56, off-5 22nd, DELTA7
  63-56=7). 8650 6/6 S11/MID56 clean.
- B2 RUN8644-B (8651-57, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT 7/7:
  8651 S12 + 8652 S13 clean MID56;
  8653 5/6 S14/MID56 + alt/s64
  dcM3#28 cand (S7/M75 dc3, 1st);
  8654 S15 + 8655 S16 clean MID56;
  8656 ENDCAP 6/6 S17/MID56; 8657
  DEAD clean 6/6. 8644-run = 8644-56
  = 13 (5+8, MID63/56) RUNLEN-22TH.
  Edge 8656|57 sharp res-1.
- B3 RUN8644-C (8644-56 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. ALL clean (8644 3/3
  live; pooled 8/9). 0 deviants.
- B4 RUN8644-D (8644-56 x s67 +
  8657 x s66/s67 + 8657 s66 dupes):
  48 combos / 96 probes / 192 encodes.
  0 ENCFAIL. 8644 3/3 live (pooled
  11/12). DCID#50 cand 8650 str/s67
  (S12/M57, 1st). 8657 6/6 + 3/3
  dupes dead (6/6 agree). Rest clean.
  Every 8644-run cell 3+ batches; edge
  8656|57 live/dead x3.
- B5 HUNT17-1ST (8676/77/78 x
  s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8676 DEAD
  6/6. 8677 DEAD 6/6. 8678 5/6 LIVE
  S12/MID99 + alt/s64 dead (marginal
  start signature). MID99 = NEW
  FIRST-LEG (63 does NOT stall —
  STEP). 17th start = 8678 =
  8644+34 (gap-34 REPEAT) pending
  wide-scan close.
- B5b HUNT17-WIDE (8658-75 x dkey/
  alt s64): 36 combos / 72 probes /
  144 encodes. 0 ENCFAIL. Dead zone
  8658-75 all sav0, 0 fires + 1 noise
  (8674 dkey/s64 MID sav1 CC dc1/1,
  sub-fire). HUNT17 CLOSED: 8678 =
  17th start = 8644+34 (gap 34
  REPEAT x7; pitch 32,32,33x7,34x7).
- B6 HUNT17-2ND (8676/77/78 x s66/
  s67) + 8644-10TH (8644 x s68/s69):
  24 combos / 48 probes / 96 encodes.
  0 ENCFAIL. 8676 dead 6/6 (2nd;
  pooled 12/12). 8677 5/6 dead +
  alt/s67 FIRE#12 cand (S13/M44,
  1st; pooled 11/12). 8678 5/6 live
  S12/M99 + dkey/s67 dead (pooled
  10/12). 8644 x s68/s69 6/6 live
  (pooled 17/18).
- B7 HUNT17-3RD (8676/77/78 x s88)
  + 8644 x s88 + 8657 x s88: 15
  combos / 30 probes / 60 encodes.
  0 ENCFAIL. 8676 dead 3/3 (3rd;
  pooled 15/15). 8677 dead 3/3 (3rd;
  pooled 14/15+fire). 8678 3/3 live
  (pooled 13/15). 8644 2/3 live +
  str/s88 dead (pooled 19/21). 8657
  dead 3/3 (pooled 15/15).
- B-PROC-DIAG (OFF-PROCEDURE, excluded
  from verdicts): V1 (B-only both-
  sides) 5 scans x34 = 170 probes:
  revive scans all-dead (proc FAIL),
  kill scans gradient p5-11 + kill
  p12-15 (NOT the MARGGATE law —
  diagnostic only). Offset-map sweep
  7 maps x32 + match variants x12 =
  236 probes, all NONE. Variant sweep
  44 probes (pre-sets/ins/del/multi —
  all dead). GATEVAL-P2 (stale-Bc)
  34 probes: IDENTICAL to P1 full
  scan (Bc-don't-care). DIAG total
  484 probes / 968 encodes, 0 ENCFAIL.
- B-PROC-P1PRE (folded VALID): pre-
  image A-flip+rederive p12/13/14 on
  8407 = P1 byte-identical: 3 combos
  / 6 probes / 12 encodes. Revive
  S12/M62 x3 (led to P1).
- B-GATEVAL-P1 (Q67 B9 repro, 8407
  alt/s64 P1-H1both 0..15): 17 combos
  / 34 probes / 68 encodes. 0 ENCFAIL.
  Baseline dead; revive {12,13,14}
  S12/MID62 full-maj; other 13 dead.
  EXACT (7th repro: Q67->Q68->Q69->
  Q70->Q71->Q72->Q73). P1 proc
  VALIDATED. RMAT region-reading:
  A-only/B-only dead (see RMAT9).
- B9 MARGGATE-1ST (8678 alt/s64
  REVIVE + dkey/s64 KILL, 0..15 P1):
  34 combos / 68 probes / 136 encodes.
  0 ENCFAIL. REVIVE {12,14} split
  (10th split, classic shape 8th)
  S12/MID99 full-maj. KILL 15/16
  robust + p14 KILL S0/MID0 (NEW kill
  combo 8678 dkey/s64 {14} — first
  scan-caught kill since Q70).
- B10 MARGGATE-2ND (8644 str/s88
  REVIVE + alt/s64 KILL, 0..15 P1):
  34 combos / 68 probes / 136 encodes.
  0 ENCFAIL. REVIVE {12,14} split
  (11th split, classic shape 9th)
  S12/MID63 full-maj. KILL 16/16
  live-robust, 0 kills.
- B-RHUNT (8678 dkey/s67 + 8644 dkey/
  s64, 16-pos P1 each): 34 combos /
  68 probes / 136 encodes. 0 ENCFAIL.
  8678 dkey/s67 revive {12,13,14}
  triple (10th triple) S12/M99.
  8644 dkey/s64 revive {12,13,14}
  triple (11th triple) S12/M63.
  Resistant hunt 0/4 pooled (B9+B10+
  RHUNT — all revived).
- B11a KILL-AGE (fresh 8644 x7 +
  8678 x7, base + p12/13/14 MID):
  14 combos / 56 probes / 112 encodes.
  0 ENCFAIL. 8644: 3/7 fragile (dkey/
  s65 p13 + str/s65 p13 + alt/s66 p13,
  ALL p13, ALL NEW). 8678: 3/7
  fragile (alt/s65 p14 + dkey/s66 p12
  + alt/s66 p12/p14, ALL NEW). 6 new
  kill combos + 7 new kill pos (MID0).
- B11a2 KCONF (8 kills x S+MID): 8
  combos / 16 probes / 32 encodes. 0
  ENCFAIL. 8/8 S0/MID0 CONF (7 B11a +
  1 scan). All new kills both-tiers.
- B11a3 KVAL9 + KMAT (8678 dkey/s64
  p14): 7 combos / 14 probes / 28
  encodes. 0 ENCFAIL. KVAL9 ^FF-only
  1/4 (xorFF kill, xor01/set00/setFF
  live); ^FF universal 9/9. KMAT
  Aonly+Bonly+Both kill S0/MID0
  (match-indep 5th inst).
- B11b1 RMAT9 + RVAL8 (8678 alt/s64
  p12): 7 combos / 14 probes / 28
  encodes. 0 ENCFAIL. RMAT 9th inst
  3/3 (Aonly dead, Bonly dead, both
  LIVE S12/M99 — region-reading
  CONFIRMED live). RVAL 8th inst 3/4
  (xorFF+xor01+setFF live, set00 dead
  — value-DEPENDENT 5th inst, NEW dep
  shape set00-only-fails; robust x4
  vs dep x5).
- B-S89 (8678 + 8644 x s89): 6
  combos / 12 probes / 24 encodes. 0
  ENCFAIL. 8678 2/3 live + alt/s89
  dead (pooled 15/18). 8644 3/3 live
  (pooled 22/24).
- B-FIREFOLLOW (8657 x s68/s69): 6
  combos / 12 probes / 24 encodes.
  0 ENCFAIL. 8657 6/6 dead fresh seeds
  (pooled 21/21 dead, 0 fires).
- B8 MIXED-1ST (8276 x s84/s85/s88/
  s89 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  11/12 clean S13/MSUB94/MID94 +
  8276 dkey/s85 S8/U69/M69 (dcM3#24
  REPRO 6th EXACT). Mixed-tier 0/12.
- B14 MIXED-2ND (8387 + 8276 x s88/
  s89 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  8387 6/6 dead (FIRE#11 cell quiet
  fresh seeds). 8276 6/6 clean (2nd
  touch vs B8, 12/12 agree). Mixed-
  tier 0/12. This Q 0/24.
- B12 RETOUCH (Q73 emerg 2nd, 4
  combos x 3 tiers): 4 combos / 12
  probes / 24 encodes. 0 ENCFAIL.
  ALL 4 EXACT: DCDC#7 (S0/M0/U0
  dc2/2) 2nd, dcM3-28 (S7/U75/M75
  dc3) 2nd, DCID50 (S12/U57/M57)
  2nd, FIRE12 (S13/U44/M44) 2nd.
  Plateau MSUB==MID holds all 4.
- B13 3RD-TOUCH (Q73 emerg 3rd, 4
  combos x S+MID): 4 combos / 8
  probes / 16 encodes. 0 ENCFAIL.
  4/4 EXACT 3rd. All emergents
  CLOSED x3+.
- B15 KILL-RETOUCH (8 new kill-pos
  x 2 rounds): 16 combos / 32 probes /
  64 encodes. 0 ENCFAIL. 8/8 dead 3rd
  + 8/8 dead 4th. All new kills
  hunter-grade x4.
- B11a4 OLDER (8474 x2 + 8542 x2,
  base + p12/13/14 MID): 4 combos / 16
  probes / 32 encodes. 0 ENCFAIL.
  8474 dkey/s64 p14 kill (Q72 repro) +
  alt/s65 robust (Q72 repro). 8542 dkey/
  s64 + alt/s65 robust (Q72 repro).
  Census holds.
- B13b PLATEAU + A0 (8 plat U+MID +
  a0 x2 s89 S+MID + a0 lens): 12
  combos / 24 probes / 48 encodes.
  0 ENCFAIL. PLATEAU 8/8 EQ (maj99 +
  maj63 + maj56 + dead0 + DCID50 +
  dcM3-28 + DCDC7 + FIRE12). a0 sav0
  CC dc1/1 lens S24/MID29 EXACT
  (fresh s89).
- B-AIDENT (8610 alt/s67 S+MID): 1
  combo / 2 probes / 4 encodes. 0
  ENCFAIL. DCID#47 REPRO S9/MID21
  EXACT 5th.
- B-S90/91 (8678+8644 x s90, 8678 x
  s91): 9 combos / 18 probes / 36
  encodes. 0 ENCFAIL. 8678 s90 3/3
  live + s91 2/3 (alt/s91 dead;
  pooled 20/24). 8644 s90 2/3 (alt/
  s90 dead; pooled 24/27). RHUNT2
  targets found.
- B-RHUNT2 (8678 alt/s91 + 8644 alt/
  s90, 16-pos P1 each): 34 combos /
  68 probes / 136 encodes. 0 ENCFAIL.
  8678 alt/s91 revive {12,14} split
  (12th split, classic 10th) S12/M99.
  8644 alt/s90 revive {12,14} split
  (13th split, classic 11th) S12/M63.
  Resistant hunt 0/6 pooled (no #4).
- TOTALS (VALID): 1170 probes / 2340
  encodes, 45 cells, 0 ENCFAIL. Quota
  MET 5.85x. DIAG off-procedure 484/
  968 excluded from verdicts (0
  ENCFAIL there too). Grand executed
  1654 probes / 3308 encodes.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 + a0 fresh s89.
- RUNLEN-22TH: 8644-56 = 13 (5+8,
  MID63/56). All predictions hit.
  Every cell 3+ batches.
- HUNT17 CLOSED: 8678 = 17th start
  = 8644+34 (gap 34 REPEAT x7; pitch
  32,32,33x7,34x7). 8676 dead x3
  (15/15). 8677 dead x3 (14/15+fire).
  8678 pooled 20/24 live S12/MID99
  (6 batches, maj-live). Dead zone
  8658-75 all sav0, 0 fires + 1
  sub-fire noise (MID sav1).
- PITCH14: 14th vote 34 (repeat, not
  33 revert).
- STALLSTEP: 63 STALLS x7 END — 17th
  start STEPS to 99 (8440->8474->
  8508->8542->8576->8610->8644 stall
  x7, then 8678 = 99). NEW first-leg
  99. Its 2nd-leg delta (DELTA99?)
  pending 8678-run map (Q74).
- DELTA7 HOLDS 12/12: 63-56 = 7 (8649
  x4 batches; prior 11/11 all 7).
- SAW RESET 22ND: 8649 (63->56)
  x4; off-5 22/22.
- EDGE-MARG: all 17 8k starts
  marginal (8644 24/27; 8678 20/24,
  6 batches).
- P1-PROC (procedure re-derivation):
  V1 (B-only both-sides) REFUTED as
  gate proc (revive scans all-dead;
  kill scans show foreign gradient
  p5-11 + kill p12-15 — diagnostic
  only). P1-H1both (both occurrences
  {p,d+p} both sides, match-
  preserving) VALIDATED via GATEVAL
  EXACT 7th repro. P2 (stale-Bc) ≡
  P1 on full 8407 scan (Bc-don't-
  care) — proc ambiguity noted, P1
  adopted (principled: match preserved
  both sides). RMAT region-reading
  (A-region vs B-region) CONFIRMED
  live by RMAT9 (Aonly/Bonly dead,
  Both live).
- MARGGATE LAW (6 revive scans + char):
  revive triple {12,13,14} x2 (RHUNT
  10th + 11th) + split {12,14} x4
  (B9 10th + B10 11th + RHUNT2 12th +
  13th, ALL classic shape — no new
  split shape this Q); match-rule 9th
  inst 3/3; value-DEPENDENT 5th inst
  (RVAL 3/4, set00-only-fails — NEW
  dep shape; robust x4 vs dep x5);
  RESISTANT hunt 0/6 (all revived,
  no #4 this Q). Instance-spec, upper
  cluster holds. Census: triples x11,
  splits x13 ({12,14}x11 + {12,13}x1
  + {13,14}x1) = 24 revive instances.
- KILL LAW (age-gradient test): 7 new
  kill combos + 8 new kill positions,
  ALL x4 (8644 dkey/s65 {13}, str/s65
  {13}, alt/s66 {13} — all-p13 cell;
  8678 alt/s65 {14}, dkey/s66 {12},
  alt/s66 {12,14} double-pos, dkey/s64
  {14} scan-caught); census 8474 4/8,
  8508 2/4, 8542 4/7, 8576 2/13, 8610
  3/12, 8644 6/14, 8678 4/8 — young
  mixed (8644 43% vs 8678 50% vs 8610
  25%), AGE-GRADIENT stays WATCH.
  Kill-generality = COMBO-SPECIFIC,
  upper-cluster {12,13,14} only
  (p13x3 + p14x3 + p12x2). Kill-value:
  ^FF universal 9/9 (KVAL1-9); KVAL9
  ^FF-only 1/4 (repeat shape). KMAT
  match-indep 5th inst. Revive==kill
  coincidence: within-cell upper-
  cluster overlap (8678 kills {12}+
  {14}x3 vs revives {12,14}+{12,13,
  14}; 8644 kills {13}x3 vs revives
  {12,14}+{12,13,14}). 16-pos scan
  pooled: Q68-Q72 6/336 + Q73 1/32 =
  7/368 (targeted upper-cluster hits
  higher).
- MIXED: 0 hits (B8 0/12, B14 0/12;
  pooled 8276 1/114 with Q67 hit).
  Mixed-tier 0/24 this Q. 8387 quiet
  (FIRE#11 cell, 0/6 fresh seeds).
- DCONLY n=23: 0 fresh this Q.
- dcM-3 n=28: 1 fresh (#28 S7/M75
  dc3) x3+ EXACT. MID scatter 55/52/
  14/75.
- dcM-4 n=2: NO 3rd (4,3). Miss.
- dcM-5 n=1: NO 2nd (5,4). Miss.
- DCDC n=7: 1 fresh (#7 live-cell drop
  8645 dkey/s64, MID sav0 CC dc2/2)
  x3+ EXACT. DCDC spans live+dead
  (2 live-drop + 5 dead-cell).
- dc-LADDER: (3,2) n=28 dcM3 + dc3-
  fire subset; (4,3) n=2; (5,4) n=1.
  Ladder holds; sav varies, no law.
- FIRE: 1 fresh x3+ (FIRE#12 S13/U44/
  M44 dc2) across ~96 dead-cell combos.
  Rare holds (~1.0%). n=12.
- DC-IDENT n=50: fresh #50 (S12/M57
  1-off) x3+. Rate ~1% holds (~0.5%
  this Q).
- DROPS: 1 non-marginal fresh (8645
  dkey/s64 DCDC#7: dkey) + 7 marginal-
  cell dead (8644 d3; 8678 d4). This Q
  0/0/1 by build(dkey); pooled alt
  54/140 WATCH continues.
- EDGES: 8656|57 sharp x5; 8677|78
  maj-sharp x4+; 8676|77 dead.
- RATIO: S/MID live-side = .121
  (12/99) + .190 (12/63) + .179
  (10/56) + .304 (17/56); majors hold
  [.115,.386] (.121 new near-low-edge
  member).
- UNIFORMITY sweep 535/558 = 95.9%
  (23 dev probes); ex-marginal 447/456
  = 98.0%.
- PLATEAU 8/8 EQ (incl maj99 + DCID50/
  dcM3-28/DCDC7/FIRE12) + B12 4/4
  MSUB==MID.
- DUPES 80/80 agree (60 retouch +
  20 proc-overlap) + 0 unexpected.
- TRIG: fresh deviants + kills span
  3 builds x 8 seeds. A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q72-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-73 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-73 | CONFIRM | DCID47 5th + dcM3-24 6th + gate 7th |
| COVER-73 | CONFIRM | 1170 probes / 2340 enc, 45 cells |
| RUN8644-73 | CONFIRM | 8644-run 13, 3+ batches, preds 7/7 |
| HUNT17-73 | CONFIRM | 8678=+34 repeat, 4+ batches |
| MARGVOTE12-73 | CONFIRM | 8644 24/27 + 8678 20/24 |
| SAW-RECUR-73 | CONFIRM | reset 22nd, off-5 22/22 |
| EDGE-RES1-73 | CONFIRM | 2 edges sharp x3+, 1 dead |
| DELTA7-73 | CONFIRM | 63-56=7, 12/12 pairs |
| STALLSTEP-73 | CONFIRM-step | 63 ends x7, 99 new first-leg |
| PITCH14-73 | CONFIRM | 14th vote 34, 4+ batches |
| MARGGATE-73 | CONFIRM | 6 rev scans; match-9th + dep-5th |
| RESIST5-73 emerg | CONFIRM-miss | 0/6 hunt, no #4 this Q |
| RVAL8-73 emerg | CONFIRM | dep-5th, NEW set00-only-fails shape |
| RMAT9-73 emerg | CONFIRM | match-rule 9th 3/3, region-reading |
| P1PROC-73 emerg | CONFIRM | H1both=P1; V1 refuted; P2=Bc-dontcare |
| KILLGEN-73 | CONFIRM | 7 combos/8 pos x4; combo-spec |
| KVAL9-73 emerg | CONFIRM | ^FF-univ 9/9; ^FF-only 1/4 |
| KMAT-73 emerg | CONFIRM | match-indep 5th inst |
| KILLAGEX-73 emerg | CONFIRM | census 7 cells; age = WATCH |
| SCANKILL-73 emerg | CONFIRM | 1/32 in 16-pos; pooled 7/368 |
| DCLADDER-73 | CONFIRM-hold | (3,2)x28+(4,3)x2+(5,4) |
| DCRATE-73 | CONFIRM-exists | dcM3 n=28, DCDC n=7 |
| DCIDRATE-73 | CONFIRM | n=50, ~1% holds |
| DROPSKEW-73 | CONFIRM-watch | 0/0/1 this Q; pool 54/140 |
| FIRE-73 | CONFIRM | 1 fresh x3+, rare holds |
| MIXED-73 | CONFIRM-miss | 0/24 hit, mixed-tier 0/24 |
| DCID50-73 emerg | CONFIRM | 1 fresh, x3+ exact |
| DCM3-73 emerg | CONFIRM | 1 fresh, x3+ exact |
| DCDC-73 emerg | CONFIRM | 1 fresh, x3+ exact |
| FIRE12-73 emerg | CONFIRM | 1 fresh, x3+ exact |
| DCM4HUNT-73 emerg | CONFIRM-miss | (4,3) 3rd + (5,4) 2nd: 0 |
| RATIO-BAND-73 | CONFIRM-hold | .121/.190/.179/.304 in band |
| UNIFORM-73 | CONFIRM | sweep 95.9%, ex-marg 98.0% |
| PLATEAU-73 | CONFIRM-xera | 8/8 + B12 4/4 |
| DUPES-73 | CONFIRM | 80/80 + 0 unexpected |
| TRIG-73 | CONFIRM A-STATE | 3 builds x 8 seeds |
| S6S7-GAPMAP-73 | ADOPTED-record | NOT READ (out of Q73 ALLOW); Q72 map carried, no fresh claim |

- Gate reading: RUNLEN 22/22 = 13,
  off-5 22/22, DELTA7 12/12. 8k pitch
  now 32,32,33x7,34x7 (fixed-32/33 stays
  DEAD at 8676/77; all 17 starts
  marginal). MID first-legs: 62 single
  step -> 63 STALLS x7 (8440+8474+8508+
  8542+8576+8610+8644) -> 99 STEPS at
  8678 (NEW leg; its 2nd-leg delta
  pending). DCONLY n=23 (0 fresh).
  dcM-3 n=28. dcM-4 n=2 (no 3rd).
  dcM-5 n=1 (no 2nd). DCDC n=7 (2
  live-drop + 5 dead-cell). DC-IDENT
  ~1%, no predicate. MIXED hunt MISS
  (mixed-tier 0/24, plateau holds).
  Marg-gate: H1-both = P1 BOTH-
  occurrences BOTH-sides (V1 refuted;
  P2 Bc-don't-care on 8407), match-
  rule 9th inst, revive value-
  dependence 5th inst (NEW dep shape
  set00-only-fails; robust x4 vs dep
  x5), no new split shape (4x {12,14}
  classic), RESISTANT hunt 0/6 (no #4),
  KILL (7 new combos/8 pos ALL x4, ^FF
  universal 9/9, KVAL9 ^FF-only 1/4,
  combo-specific generality, match-indep
  5th inst, age-gradient stays WATCH,
  scan-caught kill 1/32).

## Gaps -> coordinator
- 8678-run map (RUNLEN-23TH) is THE
  next batch: predict reset 8683
  (S10/MID?? — 99-leg 2nd-leg delta
  DELTA99? unknown: 99-?=7 → 92? or
  new delta), endcap 8690, dead 8691;
  tests runlen after gap-34 x7 + new
  leg structure.
- 18th 8k start hunt: 8678+32/33/34 =
  8710/8711/8712 (pitch: 34 x8 vs
  revert? 15th vote; does 99 stall or
  step again?).
- MARGGATE follow-up: resistant hunt
  continues (0/6 this Q); kill-value
  law (pos-spec x9 — 10th KVAL on new
  kill); split-shape census ({12,14}
  x11 vs {12,13} x1 vs {13,14} x1
  rates); revive==kill coincidence
  (within-cell holds); P2-vs-P1
  generality (test P2 on a NON-8407
  cell — does Bc-don't-care hold?).
- dc-ladder mechanism OPEN (n=44+:
  dcM3 x28 + FIRE x12 span (3,2)-and-
  beyond; dcM4 x2 (4,3) — 3rd (4,3)
  hunt + (5,4) 2nd hunt; DCDC mechanism —
  sav0-dc2/2 spans live-drop + dead-cell,
  n=7).
- MIXED-tier (MSUB!=MID) still 0
  (0/24 this Q; plateau holds in ALL
  deviants incl dcM3/DCDC/FIRE/DCID).
- DROPSKEW WATCH continues (alt 54/140).
- No commits. Q73 own counts: 1170
  probes / 2340 encodes VALID (B0 44;
  B1 168; B2 168; B3 156; B4 192; B5
  72; B5b 144; B6 96; B7 60; P1PRE 12;
  GATEVAL 68; B9 136; B10 136; RHUNT
  136; B11a 112; KCONF 32; KVAL/KMAT
  28; RMAT/RVAL 28; S89 24; FIREFOLLOW
  24; B8 72; B14 72; B12 24; B13 16;
  B15 64; OLDER 32; B13b 48; AIDENT 4;
  S90/91 36; RHUNT2 136). 0 ENCFAIL.
  DIAG off-procedure 484/968 excluded
  (V1 340; maps 472; variants 88; P2
  68). 80/80 dupe-grade agree + 0
  unexpected.
