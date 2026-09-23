# Q4-FLUSH1 — Task 1 reads + design (QUERYPROBE-Q4, oracle-rig lane)

Wall: read_file ONLY outside q4/. Reads: SPECFINAL-v2 S3.7/S3.8/S4.1-Q18/
S5.5/S5.6 (offsets 235-394, 395-559, 560-724) + AMENDLOG full (Q4/Q5/Q18,
R-081 ctx) + oq.py (81 lines, lane instrument API) + P1-ANSWERS + Q3-ANSWERS
+ GAPLOG-u31 + COMPVERIFY-R17 + REFRESH15-NOTES. HUF-CENSUS-R1.md ABSENT
(ENOENT — no census attack order; own order: lit-edge first). No lane .c,
no port, no evidence, no base search. q4/ created. No commits.

## Base (must NOT re-ask)
- P1: Q1 exactly-N (s01-gated; Q3-refuted outside s01), Q2 unified-length +
  data-ranges + index-validated. Q3: QA regime table (9 shapes, key L0[8]+
  L0[4,5,6], full key OPEN), QB untested-capped, QC s313 edge, QD confirm,
  QE modes legs (0x40-lenient ACCEPT / 0x80 REFUSE / emit-00).
- u31 problem: winning-Huffman census unmeasurable in-wall; need minimal
  ACCEPTED Huffman-bearing shapes + winning-vs-veto boundary. Cand-A
  (single-symbol HUF) spec-illegal emission (all-eq->REPEAT); Cand-B
  (k=11) triple-blocked incl R-081 11..50 unbisected.
- Open rows (R15): U25-HUF, lit-HUF/k>10, e00-E1, seq/text E-B2, N-regime
  key, wider-trail R3-R9/gap/lead, u30-TC1 (R8, 180-cell, litc11 veto).

## Design (encodes uncounted per Q3 precedent; decodes budgeted <=6000)
- Q4a lit-edge: e00 sweep u(distinct) x n -> oracle RAW/HUF verdict per
  litc (bisects R-081 lit edge 11..50) + decode-confirm ACCEPT + bytes.
- Q4b veto-boundary: structured inputs (distinct-core k=11..14 x trailing
  R=0..9, lead-run variants) x e00/e05 -> oracle emission class vs lane
  veto neighborhood (u28n29/u27lead12/u30R8/u29R>=10 shapes, lane-blind).
- Q4c HUF x trailing: smallest HUF blob tail-byte + footer-count mutations
  (ACCEPT/REFUSE map) + trailing-R emission check from Q4b data.
- Q4d N-edge: mint p12-120; if Q3-p12 class matches, <=18 pin-mutation
  decodes; else DEFER. (Cap 20 total.)
- Q4e seq/text: 1 natural-text + 1 sequence sample x e00/e05 -> COMP class.

Oracle decodes so far: 0. UB/nondet: none yet.
