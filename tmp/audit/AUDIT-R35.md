# AUDIT-R35 — Q12-close audit (Q12 + R25 + R26-absent + triage-R33-fallback + #53)

Date: 2026-09-17. Wall: read_file ONLY allowed lanes. NO main LZMESH, NO evidence, NO .c.
Writes ONLY this file. No commits.

## Flush 1 (reads + fallbacks — DONE)

- Q12-ANSWERS read direct FULL (19 vecs, 14/14 CC + 3/3 FZ, 53/60, gaps i–iv).
- REFRESH25-NOTES read direct FULL (10/21 HOLD, ZERO flips, G16-HOLD, G19 re-grade-owed, ver97-hold).
- REFRESH26-NOTES ENOENT-verified → REFRESH25 reuse per brief (NO R26 grade exists; R26 items OWED, §3).
- REFRESH34-NOTES ENOENT-verified → REFRESH33-NOTES fallback (4+2+0, open 29; R33 predates Q12/pack5/R25/A34).
- MAILBOX tail read direct (#53 filed: Q12 + R25 + pack5 + A34 rows, next-round-8).

## (1) Q12 basis — UPHELD (first-hand CLOSE, 4 caveats carried)

- 14/14 CC AGREE: arithmetic EXACT (L1 6 + L2 6 + L3 2 = 14). L1 6/6 ACC-exact
  x3 (outputs 45/46/47/68/65/31B EXACT); L2 3/3 pairs ACC w/ oracle 1B-out==OL-out
  per pair + u20==D1-exact + byte-compare vs u6z port 6/6 INCL inexact outputs;
  L3 u=2 pair both-REF (minimal-1B yet structural refuse both sides). UPHELD.
- FZ-mirror 3/3 REF x3 (9/9 legs rc10 empty): r017 == Q8 FLIP-rep bytes EXACT
  (Q8 30/30 consistent); r012==r063 byte-identical (6 legs same verdict);
  u20 pair DIVERGE same direction both sides (1B ACC via r062==r036 cmp-identity
  + OL REF r063). UPHELD.
- Mechanism-refinement JUSTIFIED: r006-vs-r012 (r011-vs-r017) differ ONLY lenc
  7-vs-3 → oracle ACC-vs-REF (hex verified single-field diff). Gate =
  count/form-consistency (footer lenc vs actual len bytes), NOT pure minimality.
  Q8 §c "form gate" REFINED (frozen-count refuses, CC passes). S3.10 MUST-accept
  HOLDS CC over-long (value-preserving + counts match). u6z-H1 (predict
  oracle-refuse on CC) REFUTED; P-CC-ACCEPT HOLDS L1/L2. UPHELD.
- Budget 53/60 EXACT (18+18+6+9+2=53; 7 headroom). 0 crash, 0 nondet (51/51
  triplicates identical + 2 singles). Encs ~20 uncounted (Q8 rule). L0 smoke
  e05-"test" 10B == R12 pin EXACT (rig corroborated). L0 6/6 sel-identical +
  byte-identical vs u6z bins (oracle enc == frozen enc). UPHELD.
- Vector census: L1 6 + L2 6 + L3 2 + L4 3 + L5 2 = 19 EXACT ("all 19 vectors").
  P0 DEAD (no oracle-ACC/port-REF pair anywhere). Closes R12 gap-ii + u6z gap-i. UPHELD.
- Gaps i+iii HONESTLY SCOPED: (i) 9 CC twin pairs unprobed (u=0,1,7,8,14,16,21,
  27,254), predict both-refuse per R19, spot-checkable — honest; (iii) CC floors
  u=255/256/300 unprobed, u255 minimal-5B trivially-accept vs port structural
  refuse = PREDICTED diverge, leg owed iff G16 scope includes floors — honest +
  conditionally scoped. (ii) FZ-twin1B u20 via byte-identity not direct decode —
  disclosed; (iv) port leg carried second-hand from u6z (wall) — disclosed. No
  hidden closes. UPHELD.
- Caveats (carried, not demerits): port==oracle claim rests on u6z-carried port
  leg (gap iv) → port-side replay of 19 vecs would harden (zero oracle, cheap);
  gap-ii direct decode owed (1 decode, headroom 7); gap-iii needs R26 scope ruling.

## (2) R25 — UPHELD (HOLD-right Q12-unseen; 469-adoption sound; prediction now SUPERSEDED)

- HOLD-right: R25 read "NO Q12 in lanes" (Q12 filed post-R25). CC leg
  load-bearing + untested + homeless at its read → G16 HOLD not REMOVE CORRECT.
  Triple-lock (triage-formal + verdict-folded + audit-upheld A33/A34) of B2-P1 +
  u18 closes VERIFIED against R33/A34-via-#53. ZERO flips CORRECT. UPHELD.
- 469-gap adoption SOUND: A34-F6 reword CLOSED-via-R21 ADOPTED as record clarity
  (R21 490/490 stands byte-proof) — carried note, not live leg, never redriven.
  Chain: A32 direct-audited R21 credible → A34 F6 reword → R25 adopts. Record
  clarity only. UPHELD w/ cite-form guard (never cite 469-redriven).
- G19 UP-HOLD SOUND: STALE-flag LIFTS to re-grade-owed, color UNCHANGED.
  Mailbox-grade + second-hand-audit never drives color; DIRECT fold + residuals
  owed. "Breach STANDS" retired correctly. UPHELD.
- ~97% HOLD SOUND: R33/A34 bank SAME two closes R24 already moved ver96→97 on
  (formal + uphold deepen confidence, add no new green leg). Movement-bar
  (CC-green / R1-DIRECT / Q11-bytes / R7-resume) correct — Q12 now supplies leg 1.
- A34-F1/F5 partial-mootness SOUND: A34 read pre-final R33 (4+1+0, #50 in flight);
  R33-FINAL folds #50 (4+2+0). No fault either side. R33b scope SHRINKS correctly.
- SUPERSEDE FLAG (not a fault): R25 "predict oracle-refuse, never bake
  lane-accept" REFUTED by Q12 (oracle ACCEPTS CC where counts match). R26 must
  INVERT posture; never cite R25 prediction as current. F1-NEW.

## (3) R26 — ABSENT (all items OWED, no grade to audit)

- REFRESH26-NOTES ENOENT-verified → R25 reuse per brief (fallback NOTE 1 of 2).
- Owed at R26: (a) CC-leg call (Q12 14/14 first-hand CLOSE — REMOVE vs HOLD?);
  (b) G16 call (qualifier REMOVE needs CC-tested + record closes; floors-scope
  ruling per gap-iii; port-leg-second-hand disposition per gap-iv); (c) percent
  re-derive (CC-green leg is NEW decoder-axis evidence — ver97 must move or hold
  w/ stated reason; R25's wash logic no longer applies to this leg).
- No CC-leg call / G16 call / percent exists to uphold or flag. AUDIT OWED post-R26.

## (4) Triage — R34 ABSENT → R33 fallback GRADED-as-carried (Q12 fold owed)

- REFRESH34-NOTES ENOENT-verified → REFRESH33-NOTES fallback (fallback NOTE 2 of 2).
- R33 (as read): 4 substance (R12-DIRECT B2-P1-CLOSE + Q10-DIRECT + A32-FULL +
  R24-DIRECT) + 2 intake (#49 + #50) + 0 notes; open 29 = 30−2+1 EXACT (B2-P1
  closed-verified −1 + u18-P1 closed-INFO −1 + Q11-docket NEW +1; Q10/R24-grade/
  CC-carried net-0). Grade split enforced, never bare-4/6. Arithmetic UPHELD.
- R33 Q11-docket +1 JUSTIFIED (HUF-forcing + grant + framing-gate; Q10-answered
  net-0). CC carried-gap net-0 CORRECT at its read (T1-gated homeless, Q10 spent
  26/60, headroom-10-iff-shared-cap coordinator-confirms). 469 carried (R21
  byte-proof) CORRECT at its read (A34-F6/R25 reword postdates it).
- R33 predates Q12/pack5/R25/A34: Q12 CC-close fold OWED (R33b/R34); pack5
  MOOT+Q11-filed intake OWED; R25/A34 intake OWED. R33 "predict oracle-refuse"
  SUPERSEDED by Q12 (same F1 as R25 — invert at fold).
- R33 already MOSTLY-UPHELD by A34 (per #53: B2-P1-close, u18-INFO, CC net-0,
  counts 29 EXACT, Q10-fold, R24-aligned). This audit CONCURS on counts/splits;
  no independent A34 read (A34 via #53 intake-grade only — never cite beyond).

## (5) Mailbox #53 — FAITHFUL intake (no color claimed, correctly deferred)

- #53 Q12 rows MATCH direct (14/14 + 3/3 + mechanism + budget 53/60 + gaps i–iv).
  R25 rows MATCH direct (10/21 zero-flip, G16 triple-locked narrower, G19
  STALE-lift, F1/F5 mootness). A34 rows intake-grade (SOUND, closes ×2, F1–F6,
  C1–C8) — consistent w/ R25's direct-A34 read. Pack5 rows (MOOT ruled, 127/127,
  Q11-filed, H-gate) intake-grade, no demerit signal. FAITHFUL.
- #53 "R26 adjudicates REMOVE vs HOLD" CORRECT. Next-round-8 SOUND (R26 owns Q12
  grade; R33b remainder + Q12/pack5 note; Q11 RUN; R7; CC follow-ups; M35-T5 +
  H38 merge + R25 queue; post-R11 confirmatory; carries). No fork (counts 10/21,
  0P0/1P1/29, ver97 all reconcile w/ R25+R33).
- #53 is intake-grade: never cite Q12-close beyond "filed-unfolded" until R26
  grades + triage folds. Gate delta "NO GO flips" CORRECT (grade lanes own color).

## NEW findings + carry-overs

- F1-NEW (posture inversion, R26+R33b): R25/R33 "predict oracle-refuse" REFUTED
  by Q12 first-hand (oracle ACCEPTS count-consistent CC). R26 must invert CC
  posture to accept-on-consistent-counts; R33b/R34 must refold CC row. Never cite
  the old prediction.
- F2-NEW (scope ruling, R26): gap-iii floors (u255/256/300) = PREDICTED diverge
  (u255 minimal-5B trivially-accept vs port structural refuse). R26 rules whether
  floors are in G16 scope; leg owed iff yes. Never cite floors-closed either way.
- F3-NEW (corroboration, cheap, port-side): Q12 port leg is u6z-carried
  second-hand (gap-iv). Port-side replay of the 19 Q12 vectors (zero oracle
  decodes) hardens port==oracle to two-legged. Suggest before/independent of R26.
- F4-NEW (1 decode, headroom 7): gap-ii FZ-twin1B u20 direct decode (byte-identity
  → first-hand). Queue w/ 9-pair spot-checks.
- CARRY (unchanged): M35-T5 T4-split revision (ZERO decodes) + 469 record-clarity
  cite-form + PINSET/R1 DIRECT folds + R22-direct + T5-full remainder + Q11 RUN +
  R7 resume + R7R1 triage + H1/H2-rollback HELD (zero HUF) + small-cap INFO +
  wrap #53/#58 + M12 + T5-replay-EXTENDED + pins batch + two-build + cleanup HELD.
- Weakest claim: PACK1-COUNT-REPLAY at P4 STANDS (R25 concurs; Q12/pack5 move
  decoder-axis + packer-proof, not packer-emission).

## Verdict

Q12 CLOSE UPHELD first-hand (14/14 + 3/3, mechanism refined, gaps honest, 53/60
exact). R25 HOLD UPHELD Q12-unseen (prediction superseded, not faulted). R26 +
R34 ABSENT (fallbacks noted; grades owed). #53 FAITHFUL intake. Decoder-axis
closer is EVIDENCE-COMPLETE-first-hand; color moves belong to R26 (verdict) +
R33b/R34 (triage), not this audit.
