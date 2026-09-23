# GAPLOG-u31 — encoder HUF-R1: first Huffman-frontier probe (MEASURE + minimal-shape-or-negative)

Owner: enc-u31. Scope: `lzmesh_enc.c` NEW u31 region ONLY
(want_comp arm + encode seam + appended u31 section) + this log.
No commits. Priors frozen: u19/u21/u23/u27/u28/u29/u30 funcs verbatim;
terminator region untouched (E2b CLOSED compverify-grade).
No search outside lane. No port src. No evidence. No oracle
(merge decides ident; lane-decode black-box, zero source reads).
C11 -Wall -Wextra clean. MANDATORY real-decoder proof per flip.

## Task 1 — reads + bucket MEASURE (FLUSHED)

- Reads done (allow-list only): SPECFINAL-v2 S2.5/S2.6/S3.2/S3.7/
  S3.8/S4.1-Q18/S5.3/S5.4/S5.5/S5.6 + AMENDLOG (Q4/Q5/Q18 + R-081
  + E-B8/R-D-B7/C-NEW1 context) + lzmesh.h (API only, no HUF
  content) + DECISIONS M32 (MERGED u29, T5 202/202, R1/R2-ident:
  U29-R1ABS/U29-CLASS merge-ACCEPTED oracle-identical — REAL-
  decoder + oracle-cross-legs lesson) + P1-ANSWERS (Q1 e00
  lit-Huffman decoder gates + Q2 ZA bulk; both decoder-side, zero
  encoder-emission data) + GAPLOG-u27/u28/u29/u30 + triage
  REFRESH14/OPEN-FIXES/CLAIMS-AUDIT-R15. Q3-ANSWERS.md ABSENT
  (ENOENT at allowed path; per R15 audit spec-Q3 = decoder lane
  layout, irrelevant to emission; P1 has Q1/Q2 only).
- Battery-level k>10/lit-HUF E1 census: UNMEASURED and
  UNMEASURABLE in-wall (R5 18189 M22-DUT stale; DIVERGENCE-R5
  absent per u30 precedent; R6 re-baseline owed; S5.2 conformance
  MUST be byte-compare vs Apple per cell — oracle-forbidden).
- In-wall lit-HUF FAILSAFE counts (COMP-R14 M30 DUT, triage
  text): vetoes 18 -> oracle-COMP-on-LITHUF x3 + TRAIL2 x3, legs
  exact, fail-safe; sweep failsafe 48/987 legs exact (known-gate
  TIER/lit-HUF); E-e00 oracle COMP87 Huffman gap, legs exact
  (port-dec-oracle on Huffman bytes -> decoder Huffman path is
  merge-established; no decoder doubt).
- Lane-level lit-HUF veto shapes (exact, GAPLOG-pinned): u28 n29
  litc11->RAW35; u27 lead-12+A30 litc13; u30 R8-on-3-live-lit
  litc11 (exact-count, 180-cell sweep); u29 R>=10->litc>=11->RAW
  (HOLE ANALYSIS: TIER/HUF veto = correct RAW). Levels 1/5/9
  (L0 never takes). e00-E1 + seq/text E1 = same Huffman
  remainder, unmeasured.
- Bucket verdict: measurable in-wall ONLY as veto/failsafe
  shapes (above); WINNING-Huffman census (cells where Apple
  emits HUF) needs oracle byte-compare + R-081 bisection.

## Task 2 — minimal-shape pick (FLUSHED: HONEST NEGATIVE)

- Spec pins: S5.5 mode tests MUST-exact (0->RAW; all-eq->REPEAT;
  n<=10->RAW; speculative HUF + rollback iff bits>=8n; tok-RAW
  10-13 / HUF@14 single-step; Test4 11-13 RAW + multi-distinct
  rollback, T5 n=51 u=44; rollback residue in pads; const73);
  S3.8 two-level header (11x3b meta + 32b bitmap + Kraft1024 x2,
  degenerate single-value -> two 1-bit codes); S3.7 package-
  merge + quantum + canonical-bitreverse, maxlen 10/5; S3.5
  batch-40 lane split; S3.3 index build; S5.6 PAD1/PADHI/B-TAB
  byte-exact pads; S4.1 Q18 litc>=1; S2.6 count0-RAW; R-081
  test4 lower edge 11..50 UNBISECTED (spec-OPEN).
- Candidate A (literal-HUF single-symbol): REFUTED spec-illegal.
  S5.5 all-eq->REPEAT is MUST-exact; S3.2 single-value decodes-
  as-HUF but encoder emits REPEAT. Emitting HUF = mode-MUST
  violation, never a legal style delta (S5.9.a covers parse,
  not mode tests). Dead on spec, not on provability.
- Candidate B (k=11 minimal lit-HUF): REFUTED this round.
  B1 R-081: counts 11-13 sit in the RAW-or-rollback zone
  (tok (13,14] PROVEN; lit/len edges unbisected 11..50). Whether
  ANY n~=11 lit shape wins Huffman is oracle-measured,
  wall-forbidden. The SHAPE PICK ITSELF needs verify-lane
  probes. Exact blocker.
  B2 No packer in lane (through u30 every layout carries
  trivial-HUF vetoes; zero HUF emissions in any VERDICT; file-
  header "Huffman encode" slot unfilled). Minimal correct
  emission needs S3.7 + Q4-header + S3.5-split + S3.3-index +
  S5.6-pads + S5.5-tests/rollback/residue, multi-round build;
  formula-alone first draft with zero byte-compare = exactly
  what S5.2 forbids. Exact blocker.
  B3 Decoder-proof circularity: zero Huffman bytes exist
  in-wall (all lane emissions bo==fo; no evidence; no oracle).
  The lane-decoder HUF leg can only be fed by the unbuilt
  packer; in-probe forging = building the packer with zero
  carryover (probe deleted) + hand-replay (M31-forbidden) +
  uninterpretable failure (forge bug vs decoder bug, no
  oracle). Nothing feeds the decoder this round. Exact blocker.
  B4 Confounder (risk, not claimed blocker): lane Q1 tag-11
  shape-ungated refuse is on R15-audit PROBATION (B1-shaped
  Huffman/multi-block exposure; u6w keeps-Q1-as-is); its
  interaction with future Huffman lane heads is UNKNOWN
  in-wall (dec implementation behind wall). Sequence: audit's
  tag-11 cross-family probe (verify lane) BEFORE encoder HUF.
- Declined with reasons: building the packer "to prove the
  decoder" (decoder HUF capability already merge-established
  via R14 E-e00 legs exact -> ~zero value at large defect
  risk); bespoke fixed-table single-shape emission (hand-
  derived Huffman bytes + pads + index = M31-class defect
  factory under storm turns).
- VERDICT Task 2: HONEST NEGATIVE. Zero enc.c edits this round
  (deliberate, not omission). Oracle-shape thinking (M32
  lesson): future HUF emission MUST be byte-ident per
  S5.2/S5.5-exact/S5.6-pads (no legal mode-selection style
  delta; table deltas only if Apple also emits HUF there —
  merge decides).

## Task 3 — flips + legs + lane-decode (FLUSHED: NONE CLAIMED)

- No emission => no flips, no legs, no probe (nothing exists
  to feed the decoder; B3). No throwaway probe built.
- Proof standard recorded for u32+: every claimed flip needs
  lane-decode exact (ret==n + memcmp) + framing/C1-C12/Kraft/
  TIER/footer/bo-identity/walk pins + determinism + cap ladder
  (prior-round bar) AND merge-battery oracle cross-legs (M32 T5
  lesson: self + oracle-dec-port + port-dec-oracle + byte-ident;
  R1/R2-ident precedent).

## Task 4 — byte-freeze check (FLUSHED: FROZEN BY ZERO-EDIT)

- Code: zero enc.c edits (no decls, no want arms, no seam
  routes, no sections, no comment re-pins). All priors frozen
  by construction: u29 T1-T5/T0/T9 + u30 C1-C6 + u27 A1/B +
  u28 n39 + u19 n24 + u21 n25 + u23 n30/n28 + run22 + altAB +
  AABA + p9 + o53/o79/sliver + enc0/enc1 + bare+e02.
- No re-proof run (nothing changed; prior VERDICTs stand:
  u30 4025/0, u29 5439/0, u28 78/78, u27 7946/0).

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only
  lzmesh_enc.c` PASS + `-c -o /dev/null` PASS, zero warnings,
  observed this round (COMPILE-OK). No probe build (no probe).

## VERDICT (u31-HUF-R1: CLEAN NEGATIVE)

- Bucket: veto/failsafe shapes measured (R14: LITHUF x3 /
  failsafe 48/987 / E-e00 COMP87; lane: litc11 x2 / litc13 /
  R>=10 vetoes); winning-Huffman census unmeasurable in-wall.
- Shape: NONE. Candidate A spec-illegal (S5.5/S3.2); candidate B
  triple-blocked (R-081 shape-pick data + no packer + S5.2 /
  decoder-proof circularity) + tag-11 confounder. Zero enc.c
  edits; zero defect risk shipped.
- Proofs: none claimed, none owed (no emission). u32+ bar set
  (lane-decode + M32-T5 cross-legs).
- Frozen priors: u19/u21/u23/u27/u28/u29/u30 + run22/altAB/AABA/
  p9/o53/o79/sliver/enc0/enc1/bare+e02 (zero-edit).
- Gaps / sequenced requests: (1) R-081 bisection 11..50 x
  distributions -> RAW-vs-HUF verdicts + winning threshold +
  table/pad bytes (verify lane, oracle; unblocks SHAPE PICK);
  (2) R15 tag-11 cross-family probe (verify lane; unblocks
  lane-proof trust); (3) len single-step edge (R-081 scope);
  (4) u32 packer-core round (S3.7+Q4+S3.5+S3.3+S5.6+S5.5,
  VERDICT vs R-081 vectors at merge battery incl S5.5.b
  rollback residue), THEN u33 first shape (smallest winning n);
  (5) unchanged: seq/text E-B2, e00-E1, U23-TOKREPEAT + rem<9
  analogs (sibling), p33+ U18-PMAX, R-002/R-100/R-011/R-116.
- Compile: C11 -Wall -Wextra clean (observed). No commits.
- A clean negative beats a M31-class defect.
