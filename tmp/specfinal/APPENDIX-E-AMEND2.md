# APPENDIX-E-AMEND2 — audit-triage amendments + guidance (v2)

Status: audit leg complete. Battery/fuzz legs pending (reports absent at
flush; re-read before final). 0 normative amendments. 3 spec-opens.

## 1. Classification (AUDIT.md Final: 7 MAJOR + 9 MINOR + 5 INFO)

MAJOR → all IMPL-BUG, no spec change:
- D-B1 (fetch/lane-index/Huffman absent) vs S3.3/S3.8/S3.13 Q3/Q4 PROVEN.
  Fix per spec. Kills 16M-run, min2, fresh-22, E00-flip vectors.
- D-B2 (lit_run/match_len codec absent) vs S3.10/S3.9.b Q5/Q6 PROVEN.
- D-B3 (suffix pass absent) vs S3.11/S6.1 Q7 PROVEN; R-011 corners gated.
- D-B4 (C8..C12 absent) vs S2.5 Q12 PROVEN. Latent over-accept; add
  counts_ok pre-replay (tok!=0; tok/len/lit<=ds; dist<=tok).
- D-B5 (first-byte emit missing) vs S4.1 Q18 PROVEN + S3.10 total
  identity total=(first?1:0)+sum lit_run+sum ml==ds. Add pre-emit.
- E-B1 (bare 0/1/5/9 at boundary) vs S1.3 Q20 PROVEN (full 0xE00-form at
  boundary, bare interior). Code predates ruling; ruling stands, no
  re-query. One-line flip.
- E-B2 (want_comp=0, COMP never emitted) vs S5.3/S5.4. v2 closed
  G-BOFO/G-MAP/G-HDRBIT/G-LENENC via Q1-Q6 PROVEN → merge re-drive
  actionable. True remainder already OPEN: R-100 fo, G-TERMPAY,
  scheduler, R-002 (identity only).

MINOR:
- D-B6 (Q14 lit pre-reject) → IMPL-DEVIATION, ret-0-identical per App C
  garbage rule. Tolerated interim; implement Q14 zero-fill w/ R-014
  guard or record deviation + battery gate. No spec change.
- D-B7 (T62912/T62913 ceiling) → SPEC-CLARITY-OPEN (see §2). No code fix
  until vector pinned.
- D-B10 (single bytewise loop) → IMPL-PERF, output-identical. Dual-path
  at merge per App B PM-D. No spec change.
- E-B3 (token lit&7, must be &3) → IMPL-BUG, one mask. Cheapest real bug.
  S3.9 grammar already 2-bit lit. No spec change.
- E-B4 (L5 short Dsb clamp>=0) → IMPL-DEVIATION vs Q33 PROBABLE
  4*Dlen>Dsb+4+P. Raw signed ds or record + per-cell gate. No spec
  change (Q33 caller-flippable via byte-identity).
- E-B5 (+1rep0-before-cost order) → IMPL-DOC. Steps 5/6 fine order OPEN
  per Q36; add no-claim note for R-020/R-039/R-044 cells. No spec change.
- E-B6 (meta-degenerate emit) → IMPL-BUG (declared u5 F2). Dummy-symbol
  shape at emit time. Decoder rule S3.8 stands. No spec change.
- E-B7 (comp_gates_ok omits C3) → IMPL-BUG trivial. Add ds<=MAX. No spec
  change.
- E-B8 (MTF dedup-vs-shift) → SPEC-GAP-OPEN (see §2). Needs spec-query.

INFO → docs/coordinator, no spec change:
- D-B8/D-B10/E-B10 banners stale; D-B9/E-B9 gaplogs stale vs v2
  (code v2-right). Re-pin at merge.
- E-B11 S5.9.b label content unstated → SPEC-EDITORIAL-OPEN (see §2).
- Transient probe claims unverifiable (probes removed) → re-run at merge.

ORACLE-UB: none new. M1/Q11 posture (fail-closed 0, no crash) holds;
no audit item alleges fresh Apple-UB.

## 2. Spec opens (non-normative; no CR → no normative text)

- OPEN-AM2-1 (E-B8, S3.12.a): "16B move-to-front shift" silent on
  dedup-vs-plain-shift. Lanes inconsistent (enc dedup / dec plain).
  Needs spec-query: rep-token recents trace (take repk, dump
  recent[4] before/after; dedup iff prior occurrence removed else
  shifted out). Interim: hold both, gate byte-identity on
  recents-sensitive cells vs Apple. No guessing a winner.
- OPEN-AM2-2 (D-B7, S4.2): T62912 ACCEPT / T62913 REJECT quantity
  ambiguous (what is T? which buffer sum?). Needs vector pin:
  exact input shape + sizes + which scratch bound binds. F1 model
  2576+32+32+round32up stands; Pal ceiling stays forbidden.
- OPEN-AM2-3 (E-B11, S5.9.b): non-parity label content unstated.
  Coordinator editorial (no oracle CR possible). Draft for
  ratification: {parse-id, level, "non-byte-identical, one-parse",
  date}. Harness MUST NOT gate conformance on label bytes.

## 3. Implementer guidance

Merge order: D-B1/B2/B3 fetch chain first (shared root), then D-B4
gates + D-B5 pre-emit (both latent-masked; land together or COMP
output wrong/over-accepts), then E-B1 one-line flip + E-B3 mask.
E-B2 re-drive after R-100 pairs gate TIER-1; R-002 still bars
byte-identity finder claims (F5 stub stays).
Invariants at merge: fetch guarantees p/n bounds for replay; pm
tie-break packages-first + G-W23NSYM + G-QUANTUM free choices
recorded; tok16385 tail-race policy scheduler-owned; L9
redundant L<=4 check dead-but-harmless.
Battery gates (no order asserts): C14-vs-C16 dst-prefix vectors
(R-015), end-check dual-fault cells (R-116), lit-overrun cap
ladder (R-115), rep3/sel5-7 forges accept (Q17), mc0 accept (Q16).

## 4. Consistency check vs 58 clauses

Zero normative deltas → zero conflicts. Opens vs existing text:
- AM2-1 narrows S3.12.a wording only; init {1,1,1,1} + carry-across
  (S3.12.b/c) untouched. No clash w/ S3.9 (rep grammar) or P-D6.
- AM2-2 narrows S4.2 T-cell only; R<=62880 boundary + multiblock
  >64K + F1 model untouched. No clash w/ S6.5 (entry/C3) or App C.
- AM2-3 fills S5.9.b editorial void; S5.9.a one-parse + P-E8/E10
  unaffected. No clash w/ P-H1 (byte-compare still gates).
Clause count check: S1 8 + S2 9 + S3 13 + S4 8 + S5 9 + S6 7 + S7 4
= 58. All referenced Qs (Q1-Q7/Q12/Q18/Q20/Q33/Q36) match AMENDLOG.
No renumber, no duplicate OPEN ids (AM2-1..3 fresh).

Wall: SPEC-v2 + AMENDLOG + AUDIT + FINDINGS CR-refs only. No lane
code, no port source, no evidence reads. No commits.
