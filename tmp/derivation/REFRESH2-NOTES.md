# REFRESH2-NOTES.md — derivation refresh round3 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M15/M16 + R3 +
PERFMUST-R2 + SHAPE-P/MTF/D-B7/E-B4/ZA closures + re-grade gates.
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M9-M14 era)
  + REFRESH-NOTES.md (prior refresh log)
- tmp/portrepo/DECISIONS.md (M15: dec-u6i MTF + dec-u6j D-B7 + enc-u14 E-B4
  merged, gates green, smoke PASS, V1/V2 forges byte-exact; M16: enc-u12
  SHAPE-P + dec-u6l ZA-fetch merged, gates green, altAB35 + period7-n100
  byte-identical both legs)
- tmp/fuzzdec/round3/FUZZDEC-R3.md (FAIL-narrow: valid-DIFF 61->0, mut
  620->5 expansion-5 byte-identical, ZA 131+1475 + REV 16 set-identical,
  0 crash; DUT M15 frozen e27a08c4, oracle pinned)
- tmp/perfmust/round2/PERFMUST-R2.md (post-M15: (a) FAIL 90/288 unchanged,
  (b) PASS 288/288 +183, (c) PASS both, 0 NONDET, xAP 288/288, A1 PASS,
  A2 PASS* 1 skewed, A5 WARN 49/576)
- tmp/triage/OPEN-FIXES.md + REFRESH2-NOTES.md + DIFF61.md (triage refresh2:
  4 closed + EXP-CAP/REV-LENIENT new, 14 open; DIFF61 61/61 MTF 5/5)
- tmp/verdict/VERDICT-DRAFT.md (refresh2: NO-GO publish/general, ~70%,
  decoder ~92%, 9/21 GREEN; predates M16)
- tmp/specfinal/APPENDIX-F-ADJUD.md (R-E-B1/R-E-B8/R-D-B7 + C-ADJ1/2/4)

Key sequencing notes:
- VERDICT-DRAFT refresh2 predates M16 (SHAPE-P + ZA-fetch UNMERGED there;
  M16 merges both with oracle proofs). Derivation records M16 as closing
  the verdict-open SHAPE-P merge + ZA-fetch merge + R2-2cell shape.
- FUZZDEC-R3 DUT = M15 (pre-M16): its ZA sets do NOT contradict u6l
  (ZA-fetch rerun pending post-M16). Expansion-5 persists M15, needs own fix.
- PERFMUST-R2 DUT = M15 close (SHAPE-P unmerged): (a) 90/288 unchanged as
  predicted; (b) 288/288 PASS (Huffman M13 + MTF M15).

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round3 refresh line + M15/M16/R3/PERFMUST-R2 shorthand; base
  verdicts updated (triage refresh2 closes, M1-M16 gates, VERDICT-DRAFT
  refresh2 ~70% predates M16).
- §A: S2.7 min2 still unproven (M15/M16 noted); S3.1 fetch-order +M16
  both-legs; S3.3 +u6l ZA-fetch (fo==bo iff no-H, FETCH2 superseded);
  S3.12 DEC-MTF CLOSED (u6i M15 + R3 61/61 + 615/615, DIFF61 5/5);
  S3.13 +periodic probes + (b) 288/288; S4.2 D-B7-IMPL CLOSED (u6j M15,
  T/R math, zero regress); S4.4/S4.5 PASS->PARTIAL (LIVE P0 EXP-CAP:
  cap clamp + overhang trunc missing, R3 5/5 byte-identical).
- §B: S5.1 +R2/R3 0 NONDET; S5.2 residual = seq/text + L0-cap; S5.3
  +SHAPE-P periodic CLOSED (u12 M16, altAB35/period7-n100 both legs),
  seq/text still MISSING; S5.7 +R2 L0 confirms; S5.8 E-B4 CLOSED (u14
  M15); S7.3 +periodic live L1/L5/L9; MINORs E-B4 closed, E-B7 M10-M16.
- §C: smoke M15/M16 PASS, (b) 288/288, killers +periodic/R2-2cell
  closed, R3 done + post-M16/EXP-CAP reruns pending.
- §D: PERFMUST-R1 kept as baseline + PERFMUST-R2 folded ((a) unchanged,
  (b) PASS +183, A1/A2*/A5, PM-D5/D6 worst 0.008x, raw 25-40%, A1 x2).
- §F: prior-closed carried; round3 closed-list (MTF/E-B4/D-B7/SHAPE-P/
  ZA/PORT-DEC/DIFF61/R2-2cell); 11 open groups; chain holds (1 MISSING
  limb seq/text; 2 PARTIAL rows carry P0).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 9/21, was 6/21):
- GREEN held: G1 (M16 zero-warn), G2 (127/0/4 held M14/M15/M16), G3,
  G4 (smoke PASS 1232/0 M10-M16; M16 corpus lacks periodic flippers),
  G7 (strengthened: M15 MTF/D-B7 + M16 ZA-fetch merged, (b) 288/288,
  R3 valid 0), G10 (M14 revert holds M15/M16; R2 full-form confirms).
- GREEN NEW: G9 (E-B4 u14 merged M15, 4/4 probe, frozen, no-change),
  G13 (DEC-MTF u6i merged M15 + R3 PROVEN 61/61 + 615/615, DIFF61 5/5;
  live bug GONE), G15 (D-B7 u6j merged M15, T/R exact, zero regress).
- RED partial: G6 (decode-green: (b) 288/288 + run/Huffman/periodic +
  R3 valid 0; R2-2cell closed M16; min2/pads/wrap/K28/C14-16 + asym
  131 open), G8 (runs + SHAPE-P periodic live; seq/text + L0-62881
  open), G16 (R3 done on M15: valid 0, mut 5 EXP-CAP P0, ZA/REV
  set-identical, 0 crash; EXP-CAP fix + post-fix re-sweep + post-M16
  ZA rerun + A2* quiet-rig open).
- RED: G5 (DIVERGENCE files still absent), G11 (R-002; u12 assumes F5
  none), G12 (Q26; U12-HB unproven, cell unrun), G14 (R-130), G17 (R2
  numbers filed, O5 open, PM STATIC, worst tail 0.008x), G18 (A1 x2
  PASS supports, no asserts), G19 (full re-audit owed incl
  u6i/u6j/u14/u12/u6l; R3 ~223k clean interim), G20 (memo only), G21
  (round3 done in tmp/; README stale, shells, DOCS batch grows, E-B11
  unratified).
Coverage delta: §A S3.12 LIVE BUG->PASS (MTF), S4.2 PARTIAL->PASS
(D-B7), S4.4/S4.5 PASS->PARTIAL (LIVE P0 EXP-CAP, R3-found); §B S5.3
runs->runs+periodic (seq/text MISSING limb), S5.8 E-B4 interim->CLOSED;
§C R3 done + (b) 288/288; §D (b) STALE->PASS +183; §F 16 open->11
open groups. Gate set unchanged (21); EXP-CAP tracked under G16 (+S4.4/
S4.5 PARTIAL), ZA-rerun under G6/G16, SHAPE-P remainder under G8.
No new gates added. No commits. Wall kept (read_file on allowed lanes
only; writes to the 3 allowed files only).
Refresh COMPLETE.
