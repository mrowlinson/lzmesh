# REFRESH7-NOTES.md — derivation refresh round8 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M26 +
COMP-R10 + DIVERGENCE-R5 + triage refresh10 + CLAIMS-R3 + verdict
refresh8 + u23/u24/u26 + re-grade gates (G2?).
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M24/M25
  era, 9/21 GREEN, G2 GREEN 691/0) + REFRESH6-NOTES.md (prior log)
- tmp/portrepo/DECISIONS.md M26 (round-14 enc-u23 SHAPE-R12B:
  G==2-gap k-run ([r2]/[r1,r1] via non-first lit3+extra0) +
  adjacent lead shorts L1/5/9, disjoint u19/u21; 8 surgical edits
  (NO wholesale, u24-nonfinal in lane file), post-diff == 6 u24
  Task-2 edits only, u23 bytes verbatim, port enc 3007->3369;
  u24 NOT final (implement-only, no compile/probe/verdict) ->
  EXCLUDED; u6t/u6u FINAL zero-code -> no dec merge; unit 721/3
  (3 = m25-shaper12-veto adjacent-shorts BY DESIGN, oracle-REFUTED
  u21-veto bytes); selftest OK; smoke PASS 1232; T5 21/21 flips
  sizes 29/27/29/29/30/33/27 EXACT self+accepts+p_dec_o, ident
  18/21 (g2b reverse delta), lit3 oracle-verified, e00 RAW 7/7;
  T6 g2b battery-consequence note S5.9.a)
- tmp/compverify/round10/COMP-VERIFY-R10.md (M26 DUT 5187e592,
  frozen bin, ALL probes vs freeze): SHAPE-R12B 45 cells — merge-7x3
  21/21 COMP pins 21/21 legs 21/21 ident 18/21, LIT3 15/15 accepts
  12/15 ident (risk CLOSED), LEAD11 6/6 ident (3 red pins REFUTED),
  g2b x3 reverse delta CONFIRMED S5.9.a, vetoes 7/7 RAW + extras
  6/6 + freeze 4/4; ZERO drift (179 + 40 + 124 + 175 + 36 + 8 +
  283 + EXP + M12 ALL row-identical, 16/16 files); unit 761/3
  (721 + m26-shaper12b 16/0 + m26-shaper12b-veto 24/0); 0 crash/
  nondet. Verdict: M26 CONFIRMED.
- tmp/fullbattery/round5/DIVERGENCE-R5.md (M22 DUT dc32d2bb, VALID
  campaign 59752/59752): ENC 20607->18768 (-1839) = E1 20372->18189
  (-2183 SHAPE-R/SUF; floor s03->s14, e00 floor s01-n43 UNCHANGED)
  + E2a 234->0 CLOSED by u20 alone + E2b 1->459 (+458 take-point
  bo=fo=16-vs-24, legs 459/459) + E2c 0->120 NEW (superset below
  TIER gates, M22-T5-predicted G8-class, legs exact); decode-0
  HOLDS full-tier; Adv 0->4 REGRESSION s313-maxlen (mc+2-wrap
  over-accept, u6p-suspect, M23-likely-closed, re-probe owed);
  COMP 32.3%->38.7%; per-sel e00 -234 (=E2a), e01/e05/e09 -535.
- tmp/triage/OPEN-FIXES.md refresh10 + REFRESH10-NOTES.md (6 closes:
  R5-folded, R9-leg, M25-census, u21-PROVEN, E2a-DOUBLE-CLOSED,
  CLAIMS-R3-integrated; u23 PROGRESSED compile+88/88; u6t LANDED
  reads-only; new E2b-459/E2c-120/Adv-s313-pending/TOKREPEAT-
  refined/R10-rollover/#53/#58-STANDS; open 19, 0 P0, 3 P1) +
  CLAIMS-R3-NOTES.md (PROVEN 40: +#56/#57a/#59/#61/#63; #57 SPLIT;
  #58/#62 LANE-ONLY; #60 CONTRA[open]; 40/17/11/7)
- tmp/verdict/VERDICT-DRAFT.md + REFRESH8-NOTES.md (verdict refresh8:
  NO-GO/NO-GO, ~91% decoder ~98% encoder ~81%, 9/21 GREEN held, G2
  re-greened; folds M25 + R5 + R9 + R8 + triage10 + CLAIMS-R3 +
  u6t-queries + u23-VERDICT-live; predates M26/R10)

Key sequencing notes:
- COMP-R10 DUT = M26 (enc/u23 material, dec == M24 — u6t/u6u
  zero-code). R10 rebuild found binaries current; unit 761/3 =
  merge 721/3 + 16/0 + 24/0 exact (only red = 3 by-design pins).
- DIVERGENCE-R5 DUT = M22 (predates u22/u6q/u21/u23 + M23 u6r fix
  for Adv). E2a 0-cell close is a u20-only verdict; E1 18189 is
  an M22 ceiling, not HEAD state. First battery fold in this lane
  since BAT-R4 (R2/base files still absent).
- Triage10 "u23 freeze+VERDICT owed" + "u6t FLUSH1" + "u24/u6u
  ABSENT" notes SUPERSEDED (u23 VERDICT-live per verdict8, now
  M26-merged + R10-proven; u6t FINAL per verdict8/M26; u24 Task-2
  implement-only per M26; u6u FINAL zero-code per M26).
- CLAIMS-R3 "u23 no VERDICT" note SUPERSEDED (same).
- Verdict8 "NO M26 / R10 owed" notes SUPERSEDED here (M26 + R10
  graded direct; G2 re-reds on pins).
- u26 ABSENT in all allowed reads (no gaplog, no DECISIONS entry,
  no triage/verdict mention) — no-show, not a lane, no gate.
- u6t FINAL negative + SQ-u6t-1/2 + u6u discriminator cited
  second-hand via verdict8/M26 text (gaplogs out of lane, never
  opened). Adv-s313 stays pending-reprobe (NOT closed, NOT
  open-on-HEAD) — u6u discriminator supports but re-probe decides.
- #53/#58 forged-vector tension STANDS (COMP-R10 also no wrap
  rerun; credit ONLY M23 T6 7/7 merge-proof, no PROVEN upgrade).
- No FUZZDEC-R9, fullbattery-R6, PERFMUST-R4 in lane (all owed).
  PERFMUST-R3 now staler (M21 DUT, 5 merges behind).

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round8 refresh line + M26/COMP-R10/BAT-R5/CLM-R3/u24/u26
  shorthand; base verdicts updated (triage refresh10 closes, M26
  gates, VERDICT refresh8 ~91% predates M26/R10).
- Read notes: BAT-R5 mapped (M22 DUT); base + R2 still absent.
- S3.1 +COMP-R10 zero-drift legs (179+40+124+175+36+8+283+EXP+M12,
  R12-40 = disjointness proof); S3.3 R8/R9/R10 no-rerun + tension
  #53/#58 + u6t-negative/SQ-1-2 second-hand + R10 283 re-frozen;
  S3.12 N35 holds R10; S3.13 +R12B 21/21 + lit3/LEAD11/g2b + 16/16
  zero drift + BAT-R5 38.7%, TOKREPEAT refined, residual restated;
  S4.2 m12proof R9/R10 + BAT-R5 E2a-0 DOUBLE-CLOSED; S4.3 u6t-neg
  + u6u discriminator second-hand + s313 pending-neither-way;
  S4.4 R8/R9/R10 no-rerun + s313 row; S4.5 +R10 283 frozen.
- S5.1 +R10/BAT-R5 0 nondet + M26 suites + PERF-R3 stalest-5;
  S5.2 +R10/BAT-R5 legs + residual restated (R12C/D + E2b/E2c +
  g2b in, R12B-adjacent out, E2a DOUBLE); S5.3 +SHAPE-R12B
  CLOSED-MERGED+PROVEN (21/21, LIT3 VERIFIED, LEAD11 6/6, g2b
  open, R12C/D split); S5.4 BAT-R5 E2a-0 DOUBLE-CLOSED + R10
  reruns; S5.5 TOKREPEAT REFINED-OPEN + U23-watch + u24-next;
  S5.6 LIT3 VERIFIED out; S5.7 CLM-R3 #39 + R10 reruns + u23
  L0-exclusion + g2esc class; S5.8 F5-none + HB inherit u23 +
  R12C/D/g2b/E2b/E2c sub-gaps; S5.9 PB vindicated + u23 + g2b +
  E2c-120 quantified; S6.6 +R10 e09 legs; S7.3 +R12B live +
  BAT-R5 remainder; MINORs re-verified R10/M26 (E-B6 +LIT3-live).
- §C: smoke M26 PASS, unit 721/3 + 761/3 (G2 RED), COMP-R10
  legs, BAT-R5 folded, R10-bundle (R9/R6/PERF-R4 pending, R10
  done), DUT notes (R10 M26 enc, BAT-R5 M22, PERF-R3 stalest).
- §D: R3 now STALEST by M26 (5 merges behind, u23 unmeasured,
  R4 owed post-all). §E: unchanged.
- §F: mapped +M26/R10/BAT-R5/triage10/CLM-R3/verdict8; OPENs
  +R12C/D/TOKREPEAT-refined/U23-watch/g2b/E2b/E2c/E2a-DOUBLE,
  -R12B-adjacent/-LIT3; round8 closed-list (R12B/E2a-DOUBLE/
  TOKREPEAT-refined/triage10/CLM-R3); blockers 10 held
  (composition rotated: G2-green + R12B-adjacent out; veto-pins
  + R12C/D + g2b + E2b/E2c + s313 in; R9+ -> R10+ bundle);
  chain holds (1 MISSING limb narrowed +R12B-G2gap; S4.4/S4.5
  carry row-level + s313).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 8/21, was 9/21 — G2 re-reds 761/3 on pins):
- GREEN held: G1 (M26 zero-warn), G3, G4 (smoke PASS 1232/0 M10-M26;
  corpus lacks SUF/R12/R12B/sliver flippers + 62881 cells + E1/E2b/
  E2c textures), G7 (held: M26 no-dec-merge, R10 283 frozen, BAT-R5
  decode-0; s313 + spec answers ride G6/G16), G9 (E-B3 re-verified
  R10/M26, E-B7/E-B4 proofs owed, E-B5 interim + TOKREPEAT-watch/g2b),
  G10 (revert holds M15-M26), G13 (MTF holds; V1/V2 M16-M26, N35 pins
  R10 verbatim), G15 (D-B7 holds; m12proof identical R9/R10; boundary
  probe owed #14; C-NEW2 rides G6).
- G2 GREEN->RED (re-reds, test-lane owned): 721/3 M26 (3 m25-
  shaper12-veto adjacent-shorts BY DESIGN, oracle-REFUTED u21-veto
  bytes, M26 T5 proves oracle COMP) -> R10 761/3 (721 + 16/0 + 24/0;
  only red = the 3 pins). Path M25 691/0 -> M26 721/3 -> R10 761/3.
- RED partial: G5 (now TWO files R4+R5, FAIL-ENC, single builds each;
  R5 M22-DUT staler for u22/u21/u23; R6 owed post-M25/M26), G6
  (decode-green+++++: R10 16/16 zero drift + R12B/LIT3/LEAD11 + BAT-R5
  decode-0 + u6t-queries/u6u second-hand; pads/wrap/K28/C14-C16 +
  ZA-415 + REV-e00-8 + s313-reprobe + row-level + C-NEW1 + spec
  answers open), G8 (runs + periodic + LONG + SUF + SHAPE-R 42/42 +
  E2a DOUBLE-CLOSED + SHAPE-R12 21/21 + LIT2 6/6 + SHAPE-R12B 21/21
  + LIT3 15/15 + LEAD11 6/6 + M12-sched ident CLOSED; E1-remainder +
  R12C/D + trailing + TOKREPEAT-refined + g2b + E2b/E2c + U10-CNT +
  seq/text + style deltas open), G16 (narrow: R8 SPLIT + u6t/u6u
  second-hand + R10/BAT-R5 0-crash; spec answers + s313-reprobe +
  FUZZDEC-R9 + wrap-rerun + reruns owed; #53/#58 STANDS; CLM-R3
  #58/#59/#60 carried).
- RED: G11 (R-002; F5-none inherited by u23, u24 no finder change),
  G12 (Q26; +R12C/D/TOKREPEAT-watch/g2b/E2b/E2c, -R12B-adjacent,
  -LIT3), G14 (R-130), G17 (PERF-R3 now STALEST M21-DUT 5 merges
  behind; (a) u19/u20/u22/u21/u23 unmeasured; O5 open, PM STATIC,
  zeros-enc watch, R4 owed), G18 (no asserts), G19 (re-audit owed
  incl u23 + u6t/u6u notes; R4-R8 ~1.14M + BAT-R4/R5 + R10 clean
  interim), G20 (memo only), G21 (round8 done in tmp/; README stale,
  shells, DOCS batch grows, E-B11 unratified).
Coverage delta: §A S3.1/S3.13 +COMP-R10 legs (179+40 row-identical,
shaper12b 21/21, LIT3 15/15, LEAD11 6/6, g2b reverse, 16/16 zero
drift, BAT-R5 38.7%), S3.3 u6t-NEGATIVE/SQ-1-2 second-hand + R10
283 re-frozen + tension #53/#58, S3.12 N35 holds R10, S4.2 E2a->
DOUBLE-CLOSED + m12proof R9/R10, S4.3 u6t-neg + u6u-discriminator
+ s313-pending-neither-way, S4.4 s313 row + tension #53/#58, S4.5
+R10-frozen; §B S5.1 +R10/BAT-R5 0-nondet + M26 suites, S5.2 +R10/
BAT-R5 legs + residual restated (E2a DOUBLE, R12C/D + E2b/E2c +
g2b in), S5.3 +SHAPE-R12B (R12B-adjacent closed, R12C/D split),
S5.4 E2a-DOUBLE-CLOSED, S5.5 TOKREPEAT-REFINED + U23-watch + u24-
next, S5.6 LIT3-out, S5.7 CLM-R3-#39 + u23-L0-exclusion, S5.8/S5.9
+u23-inherit/PB-vindicated/g2b/E2c-quantified, S6.6/S7.3 +R12B-
live/BAT-R5-remainder; §C unit 691/0->761/3 RED + smoke M26 +
COMP-R10 legs + BAT-R5 folded + R10-bundle; §D R3-STALER->R3-
STALEST; §F 10 open held (G2-green + R12B-adjacent + LIT3-risk +
u23-merge out; veto-pins + R12C/D + g2b + E2b/E2c + s313 + spec-
answers in; R9+ -> R10+ bundle).
Gate set unchanged (21); u26 ABSENT (no gate, no row — no-show, not
a lane); spec-answers tracked under G16 (+S3.3/S4.3), s313 under
G6/G16 (+S4.3/S4.4), R12C/D/g2b/E2b/E2c under G8/G12, R10-bundle
under G5/G6/G16/G17, veto-pins under G2 (test-lane owned). No new
gates added. No commits.
Wall kept (read_file on allowed lanes only; R7/COMP-R8/u6t/u23-
gaplogs second-hand via triage10/verdict8/M26-text, never opened;
u26 not found in any allowed read — recorded absent, not chased;
writes to the 3 allowed files only).
Refresh COMPLETE.
