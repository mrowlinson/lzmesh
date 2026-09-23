# REFRESH3-NOTES.md — derivation refresh round4 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M17-M20 + R4 +
COMP-R4/R5 + u15/u17/M12-closed + re-grade gates.
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M15/M16 era)
  + REFRESH2-NOTES.md (prior refresh log)
- tmp/portrepo/DECISIONS.md (M17: dec-u6k EXP/REV + port_cli min-cap, P0
  proof 1536B ident, u16 REFUSED; M18: u16 + u15 merged per order, M12
  refusal grounds REPRODUCED, u15 45 RAW->COMP; M19: u17 later-block
  fix, 3-leg POSITIVE, M12 CLOSED roundtrip, unit 377/0; M20: CLI-cap
  fix env-when-set, R4R1/R4R2 identical, R4R3/R4R4 both-refused)
- tmp/fuzzdec/round4/FUZZDEC-R4.md (FAIL-regression on M17: exp-5 GONE
  5/5, valid-ZA GONE 131/131, REV 8/16 closed, TRUNC-1024 2698 +
  REV-1968 new, 0 crash/nondet, 6 repros R4R1-R4R6)
- tmp/compverify/round4/COMP-VERIFY-R4.md (M18-final: 179 cells, COMP
  130, self 128/130, ident 162/179, 32/32 EXP ident, 1 mutant edge)
- tmp/compverify/round5/COMP-VERIFY-R5.md (M19: 179 verbatim, self
  130/130, both legs 175/179, M12 pair flipped, EXP byte-identical)
- tmp/triage/OPEN-FIXES.md + REFRESH4-NOTES.md + CLAIMS-AUDIT.md
  (triage refresh4: 7 closed + 2 P0 new, 15 open; audit 26/18/7,
  CONTRA-open 2->0 by M19; PROVEN vs MERGED labels adopted)
- tmp/verdict/VERDICT-DRAFT.md + REFRESH3-NOTES.md (verdict refresh3:
  NO-GO/NO-GO, ~76%, decoder ~96%, 9/21 GREEN held; predates R4/M19/M20)

Key sequencing notes:
- FUZZDEC-R4 DUT = M17 dec+cli (95aeac3f): says nothing about
  u15/u16/u17 emission (dec-only campaign, pre-M18/M19).
- COMP-R4 DUT = M18-final (same sha dec/cli): its 2 M12 fail-closed
  legs do NOT contradict M19 (u17 landed after).
- COMP-R5 DUT = M19: M12 3-leg independently confirmed, zero drift
  elsewhere (exactly 2 cells x 2 fields flipped).
- M20 CLI-cap fix repro-proven (R4R1-R4R4) but full R5 sweep owed;
  triage refresh4 + verdict refresh3 both predate M20 (TRUNC/REV
  still OPEN-P0 there).
- PERFMUST-R2 still M15-DUT (no R3 yet): (a) 90/288 says nothing
  about U15/M12 cells.

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round4 refresh line + M17/M18/M19/M20/R4/COMP-R4/R5 shorthand;
  base verdicts updated (triage refresh4 closes, M1-M20 gates, VERDICT
  refresh3 ~76% predates R4/M19/M20).
- §A: S2.7 min2 still unproven (landings noted); S3.1 +COMP-R5 legs;
  S3.3 ZA valid-131 GONE (PROVEN), mut-417 subset P1; S3.12 +N35 holds;
  S3.13 +LONG probes + COMP-R5 130/130 + 175/179 + R4 valid 2240/2240;
  S4.2 M12 CLOSED roundtrip (u17 OptA, 3-leg, unit flips, COMP-R5
  independent, #39/#48 resolved; 79B ident open G8); S4.3 C21 merged
  (8 closed PROVEN, e00-8 P1, REV-1968 cap-path M20-repro-fixed);
  S4.4/S4.5 EXP-CAP CLOSED-PROVEN, cause rotates to TRUNC/REV-1024
  M20-repro-fixed pending R5 (stay PARTIAL); S6.5 M20 S6.5-mandated.
- §B: S5.1 +R4/COMP-R4/R5 0 nondet; S5.2 ident 162/179, (a) STALE,
  residual restated; S5.3 +SHAPE-P-LONG MERGED+oracle-accepts + u16
  refuted->u17 fix + M12 closed + seq/text still MISSING; S5.7 M12
  closed (U10-CNT CONTRA resolved, RAW-by-design noted); S5.8
  F5-none inherited + U15-G4LONG order sub-gap; S7.3 +LONG live;
  MINORs re-verified + audit #28/#34/#35 owed.
- §C: smoke M17-M20 PASS, unit 318/0 + 377/0, COMP-R5 numbers, R4
  done + M20 repro proof, R5 bundle pending, DUT staleness notes.
- §D: no PERFMUST-R3 (owed); R2 marked M15-DUT STALE (U15/M12 blind,
  no-regress unmeasured). §E: unchanged (no const-table items).
- §F: mapped +M20 S6.5 rule; OPENs +R-015/R-016 +U15-G4LONG/G8 style;
  round3 carried, round4 closed-list (EXP/REV-non-e00/ZA-valid/u15/
  M12/R4-bundle; M20 pending-R5); blockers 11->10 groups; chain
  holds (1 MISSING limb seq/text; S4.4/S4.5 carry pending-R5).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 9/21 held, was 9/21):
- GREEN held: G1 (M20 zero-warn), G2 (377/0 M19/M20, L0cap flips),
  G3, G4 (smoke PASS 1232/0 M10-M20; corpus lacks periodic flippers
  + 62881 cells), G7 (strengthened: u6k merged, u6m NO-OP, COMP-R5
  175/179, R4 valid 0), G9 (E-B3 re-verified, E-B7/E-B4 boundary/
  Apple proofs owed, E-B5 interim), G10 (revert holds M15-M20),
  G13 (MTF holds; N35 pins COMP-R4/R5), G15 (D-B7 holds; boundary
  probe owed #14).
- RED partial: G6 (decode-green+: COMP-R5 130/130 + 175/179, R4
  valid 2240/2240, M12 closed; killers + ZA-417 + REV-e00-8 +
  TRUNC/REV pending-R5 open), G8 (runs + periodic + LONG live,
  M12 closed; seq/text + U15-1B + G8-split open), G16 (R4 done:
  exp-5/valid-ZA/8-REV closed, TRUNC-1024 + REV-1968 new,
  M20 repro-fixed; R5 sweep owed).
- RED: G5 (DIVERGENCE files still absent), G11 (R-002; F5-none
  inherited by u15), G12 (Q26; U12-HB + G4LONG-order unproven),
  G14 (R-130), G17 (R2 STALE, R3 owed, O5 open, PM STATIC),
  G18 (no asserts), G19 (full re-audit owed incl
  u6k/u15/u16/u17/u6m/M20; R4 ~238k clean interim), G20 (memo
  only), G21 (round4 done in tmp/; README stale, shells, DOCS
  batch grows, E-B11 unratified).
Coverage delta: §A S3.3 ZA-valid PENDING->PASS-slice (mut-417 P1),
S4.2 M12-open->CLOSED-roundtrip, S4.3 +C21 (8 closed, e00-8 P1),
S4.4/S4.5 LIVE-P0->CLOSED-cause-rotated (TRUNC/REV M20-fixed,
pending-R5), S6.5 +M20 rule; §B S5.3 runs+periodic->+LONG (seq/text
MISSING limb), S5.7 L0-cap->M12-closed (split-ident open); §C R4
done + COMP-R5 130/130 + 175/179; §D R2->STALE (R3 owed); §F 11
open->10 open groups (M12 out; EXP slot rotates to pending-R5).
Gate set unchanged (21); TRUNC/REV tracked under G16 (+S4.4/S4.5
PARTIAL), R5-bundle under G5/G6/G16/G17, U15/G8-ident under G8/G12.
No new gates added. No commits. Wall kept (read_file on allowed
lanes only; writes to the 3 allowed files only).
Refresh COMPLETE.
