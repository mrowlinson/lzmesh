# REFRESH-NOTES.md — derivation refresh checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with u6b/u6h/u10/u11 +
F-ADJUD + M1-revert (M14) + R2/COMP/PERF evidence + re-grade gates.
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.
Prior REFRESH-NOTES.md absent at start (no prior partial; storm-killed
attempt left no file). Flush fast, many small turns.

## Flush 1 (checkpoint open)
Reads complete:
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M1-M4 era)
- tmp/portrepo/DECISIONS.md (M1-M14 incl M1-revert round4; IOS-1..4)
- tmp/specfinal/AMENDLOG.md (37 rulings + AMEND2 + ADJUDICATION) +
  APPENDIX-F-ADJUD.md (R-E-B1/R-E-B8/R-D-B7 + C-ADJ1/2/4)
- tmp/verdict/VERDICT-DRAFT.md (NO-GO general, run-shape parity, ~45%)
- tmp/compverify/round2/COMP-VERIFY-R2.md (R2: 64 COMP, 64/64 self, 97/101 ident)
- tmp/perfmust/PERFMUST.md (MUST a FAIL 90/288, b FAIL 105/288 STALE pre-M13,
  c PASS 288/288 both, xAP 288/288, A1 PASS, A2 PASS*, A5 WARN, PM STATIC)
- tmp/triage/OPEN-FIXES.md (REFRESHED: 13 closed + 3 ruled, 16 open;
  sources M1-M13, predates M14)

Key sequencing note: triage refresh predates M14 (lists M1-REVERT OPEN,
sources M1..M13). M14 (DECISIONS.md) closes M1-REVERT: dual-accept
reverted, header+CLI+unit re-pinned, unit 127/0/4, smoke PASS.
Derivation records M14 as closing the triage-open item.

Next: DERIVATION.md header + §A rows.

## Flush 2 (DERIVATION.md updated in place)
- Header: refresh line + evidence shorthand (M9-M14/R2/PERFMUST); read
  notes now cite App F; base verdicts updated (triage closes, M1 conflict
  closed by M14, VERDICT-DRAFT ~45% predates M13/M14).
- §A: S1.3 PASS (R-E-B1 + M14); S2.5 PASS (D-B4); S2.7 PARTIAL (min2
  unproven); S3.1/S3.2 PASS; S3.3-S3.8 PASS (D-B1/D-B3 closed M9/M11/M13);
  S3.9 PASS unmasked; S3.10/S3.11 PASS (D-B2/D-B3); S3.12 PASS init/carry
  + LIVE BUG DEC-MTF (R-E-B8 DEDUP ruled, fix not landed); S3.13 PARTIAL;
  S4.1 PASS (D-B5); S4.2 PARTIAL (R-D-B7 ruled, D-B7-IMPL open, M12 live);
  S6.1 PASS; S6.2 PARTIAL (k28 unproven); S6.4 PASS shape; S7.1 PARTIAL.
  Zero MISSING rows left in §A.
- §B: S5.1 PASS (0 NONDET); S5.2 residual=E-B2-general+L0-cap; S5.3
  PARTIAL (runs CLOSED, general MISSING); S5.7 PARTIAL (u10 live + M12
  over-emit); S5.8 E-B5 DOC-CLOSED; S7.3 runs live; E-B3/E-B7 CLOSED,
  E-B6 OPEN-latent.
- §C: smoke PASS M10-M14, R2 97/101, killers PARTIAL, fuzz rerun pending.
- §D: PERFMUST verdicts folded (a FAIL 90/288, b FAIL STALE, c PASS,
  xAP/A1/A2*/A5, PM-D1/D2 implemented-unmeasured, PM-D6 suspect, D-B10).
- §E: scratch exact confirmed; CONST#23 resolved via M14 layer rule.
- §F: App F mapped; closed-list + 16-open list; chain integrity holds.

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 6/21, was 3/21):
- GREEN: G1 (M14 zero-warn), G2 (127/0/4), G3, G4 (NEW: smoke PASS
  1232/0 M10/M11/M13/M14), G7 (NEW: D-B1/B2/B3/B4/B5 all landed),
  G10 (NEW: M14 revert + header/CLI/tests moved + re-green).
- RED partial: G6 (run+Huffman killers green; min2/pads/wrap/K28/C14-16
  + R3 unproven), G8 (runs live; general + L0-62881 open).
- RED nearly: G9 (E-B3/E-B7 closed, E-B5 doc-closed; E-B4 pending).
- RED escalated: G13 (R-E-B8 DEDUP ruled, DEC-MTF live bug open).
- RED spec-closed: G15 (R-D-B7 T-PIN ruled, D-B7-IMPL open).
- RED: G5 (no DIVERGENCE files), G11 (R-002), G12 (Q26), G14 (R-130),
  G16 (FUZZDEC/FUZZPERF/PERFMUST-b all stale; R3 rerun owed),
  G17 (PERFMUST baseline only, O5 open, PM STATIC), G18 (no asserts;
  A1 PASS supports), G19 (ASan macOS-only interim; full re-audit owed),
  G20 (memo only), G21 (this refresh done in tmp/; README stale, shells,
  DOCS batch, E-B11 unratified).
Coverage delta: §A 7 MISSING -> 0 MISSING (flips to PASS/PARTIAL, 1 live
bug DEC-MTF); §B E-B2 MISSING -> runs CLOSED, 1 MISSING limb
(E-B2-general); S1.3 OPEN-conflict -> PASS. Gate set unchanged (21);
L0-62881 tracked under G8, DEC-MTF under G13, D-B7-IMPL under G15,
R3-rerun under G6/G16. No new gates added. No commits. Wall kept
(read_file on allowed lanes only; writes to the 3 allowed files only).
Refresh COMPLETE.
