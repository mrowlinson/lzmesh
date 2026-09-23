# GAPLOG-u33 — encoder HUF-A: first BOUNDED Huffman emission (MEASURE-pick-or-negative)

Owner: enc-u33. Scope: `lzmesh_enc.c` NEW u33 region ONLY
(want_comp arm + encode seam + appended u33 section) + this log.
No commits. Priors frozen: u19/u21/u23/u27/u28/u29/u30/u32 funcs verbatim;
terminator region untouched (E2b CLOSED compverify-grade).
No search outside lane. No port src. No evidence. No oracle
(merge decides ident; lane-decode black-box, zero source reads).
C11 -Wall -Wextra clean. MANDATORY real-decoder proof per flip.
Base: M35 TC2 Final (enc 5735 lines / 206343 B, cmp-verbatim).

## Task 1 — reads + ONE-cell pick (FLUSHED: HONEST NEGATIVE, no pickable cell)

- Reads done (allow-list only): Q4-ANSWERS (Q4a R-081 edges + Q4b/Q4c/Q4d/Q4e)
  + HUF-CENSUS-R1 (E1-HUF 13325) + REFRESH20-NOTES + OPEN-FIXES (R20: u33
  QUEUED after R19, packer-core first) + CLAIMS-AUDIT-R19 §§1-2 (M35 SOUND,
  TC2 PROVEN-grade) + DECISIONS M33/M34/M35 tail (M35 MERGED u32/c19; M34
  lesson FLUSH ## VERDICT or HELD; M31 lesson REAL-decoder proof BEFORE
  flushing) + lzmesh.h (API, no HUF content) + GAPLOG-u31 (u31 negative:
  single-symbol never HUF, k=11 REFUTED) + GAPLOG-u32 (TC2 Final base).
  Q6-ANSWERS ABSENT (q6/ holds FLUSH1-2 + probes only, outside read-allow)
  -> Q6-OWED, proceed on Q4a per brief. AMENDLOG/spec-appendices unread:
  unneeded for a pick-negative (no cell => no machinery read owed).
- Q4a inventory: ALL 13 onset rows are e00 (L0) uniform-cycle, litc==n,
  edges u1 21->22(REPEAT, not HUF) ... u2 41->42 (MINIMAL HUF 43B) ...
  u26 106->107. Single-symbol emission-dead (n=8..51 NEVER HUF);
  k=11-as-minimal REFUTED (true minima (u=2,n=42) e00 / litc=14 e05-fam).
- REJECT e00 (brief's example u=2/litc=42 included): e00 = L0 lane-OUT.
  (a) Architecture: L0 never takes COMP (S5.7c no finder; every want-arm
  0 at e00; M35 T5 pins e00 RAW n+6 x5). Zero e00 COMP path exists;
  cutting one = new level path, not a u33 region. (b) Direction:
  census "Do NOT lead with e00 n=43 (lane-out)"; triage R20 "NOT
  e00-n43 lane-out"; u32 triage "e00-E1 = Huffman lane (out)".
  Three allow-listed sources countermand the example; example intent
  (smallest decoder-provable first) honored by the search below.
- NON-TRANSFER proof (e00 edge => lane levels): L0 has no matches
  (S5.7c), so L0 litc==n always; at L1/5/9 match parse eats low-u
  periodic textures (Q4b-C3: ALL COMP NON-HUF, litc<=12; "low-u never
  reaches HUF under L5"). Q4a's uniform-cycle family is low-u => same
  fate in-lane. The e00 RAW/HUF edge is a no-match-parse artifact and
  does not transfer. Cross-level byte reuse (emit e00-shape bytes at
  L1/5/9) = unmeasured cell, wall-forbidden (Q4c: litc EXACT-gate,
  off-by-one refuses; H2 stricter than H1; texture-dependent).
- In-lane measured-HUF candidates, ALL unconstructible in-wall:
  (i) Q4b-D2 R6/litc14 m1=2 HUF 47B SHARP: level + exact input bytes
  NOT stated in Q4-ANSWERS (probe scripts outside read-allow); a forged
  "u8 n60 + trail" input is NOT the measured cell (EXACT-gate forbids
  extrapolation). (ii) Q4e text240 e01 HUF lit+tok 103B / e00 190B:
  inputs undescribed => unconstructible. (iii) Census footer cells
  (s68-n000052-random-v1 e01 n=52; s05-n000056-random e05/e09 n=56,
  modes 0x042 litc12): input bytes live in R6 pools (evidence,
  forbidden) + footer-only (k-shape underivable) + DUT M28c stale
  (membership upper bounds only). (iv) Census shape-1 e00 n=43 mass:
  lane-out (same as Q4a reject).
- PICK VERDICT: NO CELL. Zero measured-ACCEPT HUF-winning cells are
  simultaneously in-lane (L1/5/9 COMP path), measured (oracle ACCEPT
  on record), and constructible (input bytes in read-allow). Exact
  blocker B1 (cell). Emission scope collapses: nothing to emit FOR.

## Task 2 — implement ONE-cell emission (FLUSHED: BLOCKED, zero edits)

- B1 (no cell, from Task 1): no pick => no shape gate => no emission.
- B2 (no packer; u31-B2 STANDS through M35): zero Huffman emission
  machinery in lane (u32 built non-HUF TC2, all layouts bo==fo, trivial-
  HUF vetoes carried). Minimal correct emission needs SIX subsystems:
  S3.7 package-merge + quantum + canonical-bitreverse (maxlen 10/5) +
  S3.8 two-level header (11x3b meta + 32b bitmap + Kraft1024 x2) + S3.5
  batch-40 lane split + S3.3 index build + S5.6 byte-exact pads
  (PAD1/PADHI/B-TAB) + S5.5 mode tests / speculative-HUF + rollback iff
  bits>=8n + residue. One storm-round blind build of all six with ZERO
  byte-compare vectors = S5.2-forbidden formula-alone draft (S5.2 MUST
  byte-compare vs Apple per cell) + M31-class defect factory (u31
  declined with reasons; precedent: ZERO enc.c edits, deliberate).
- B3 (proof): validity-proof machinery EXISTS for the future round
  (lane HUF decode merge-established: R14 E-e00 legs exact, port-dec-
  oracle on Huffman bytes; u30/u32 black-box link precedent, compile-
  only contact, zero source reads). What stays unprovable in-wall is
  byte-IDENTITY (S5.2 per-cell Apple compare, oracle-forbidden); S5.5-
  exact/S5.6-pads leave no legal mode-selection style delta (u31), so
  blind bytes risk an M31-class defect the merge battery can only
  reject after shipment. Merge-decides-ident needs EXISTING bytes;
  none can be built provably this round.
- B4 (sequencing + owed gating data): triage R20 queues u33 AFTER R19
  census with packer-core as its OWN round first (census attack order);
  Q6-owed items gate any emission rule (higher-u onset u>26, C2-vs-C4
  texture mechanism = S5.5 bits>=8n per-substream accounting, H1/H2
  confound split, R-081 bisection 11..50 still partial). Building the
  emission before its gating data = E2-class misfire risk.
- Declined with reasons: bespoke fixed-table single-shape emission
  (hand-derived HUF bytes + pads + index for a forged input) = u31-
  declined M31-class defect factory, now with the added defect that
  the input itself would be unmeasured (B1); L0-COMP path for an e00
  cell = architecture violation + triple-countermanded (Task 1);
  packer-without-emission (dead code, no flips) = unprovable bytes,
  zero value at nonzero risk (u31 "building the packer to prove the
  decoder" decline).
- VERDICT Task 2: HONEST NEGATIVE. Zero enc.c edits this round
  (deliberate, not omission). u31 B1(now B2-pack)/B2(now B3-proof)/
  B3(now B4-confounder R15 tag-11 probation, still owed ahead of
  encoder HUF per R20 Q6 scope "tag-11 round-2") all STAND; new B1
  (no pickable cell) dominates.

## Task 3 — flips + legs + lane-decode (FLUSHED: NONE CLAIMED)

- No emission => no flips, no legs, no probe (nothing exists to feed
  the decoder; u31 Task-3 precedent). No throwaway probe built.
- Proof bar re-affirmed for the future packer-core + first-shape
  rounds (u31 Task-3 + M32 T5 lesson, unchanged): every claimed flip
  needs lane-decode exact (ret==n + memcmp) + framing/C1-C12/Kraft/
  TIER/footer/bo-identity/walk pins + determinism + cap ladder AND
  merge-battery oracle cross-legs (self + oracle-dec-port +
  port-dec-oracle + byte-ident; R1/R2-ident precedent extends to
  HUF-shape legs).

## Task 4 — byte-freeze check (FLUSHED: FROZEN BY ZERO-EDIT)

- Code: zero enc.c edits (no decls, no want arms, no seam routes, no
  sections, no comment re-pins). Verified this round: 5735 lines /
  206343 B = M35-close verbatim (DECISIONS M35 Close); whole-file
  grep u33 = 0 hits. All priors frozen by construction: u19/u21/u23/
  u27/u28/u29/u30/u32 + run22/altAB/AABA/p9/o53/o79/sliver/enc0/enc1/
  bare+e02 (u32 Task-4 golden list stands: u30 C1-C6 + u29 T-goldens
  EXACT x3, u19n24/u21-class/u23n30+n28/u27A1+B/u28n39, M35 T5 178/178
  record-only).
- No re-proof run (nothing changed; prior VERDICTs stand: u32 1721/0
  PROVEN-grade, u30 4025/0, u29 5439/0, u28 78/78, u27 7946/0).

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only
  lzmesh_enc.c` PASS + `-c -o /dev/null` PASS, zero warnings,
  observed this round (COMPILE-OK). No probe build (no probe).

## VERDICT (u33-HUF-A: CLEAN NEGATIVE)

- Cell: NONE PICKABLE. All Q4a HUF-winning cells are e00 lane-out
  (L0 never takes COMP; no e00 COMP path; census + triage R20 both
  direct NOT-e00); e00 edge provably non-transferable to lane levels
  (no-match-parse artifact vs Q4b-C3 match-eats-low-u); every in-lane
  measured-HUF candidate (Q4b-D2 litc14, Q4e text240, census n52/n56
  footers) has input bytes outside read-allow => unconstructible, and
  Q4c EXACT-gate forbids forged-input extrapolation. B1 dominates.
- Shape: NONE. B2 no-packer (six subsystems, u31-B2 stands thru M35;
  blind storm-round build = S5.2-forbidden + M31-class defect factory)
  + B3 byte-identity unprovable in-wall (validity-proof machinery
  exists for the future round; identity needs oracle) + B4 sequencing
  (packer-core round first, after R19; Q6 gating data owed). Zero
  enc.c edits; zero defect risk shipped.
- Proofs: none claimed, none owed (no emission). Future-round bar
  re-affirmed (lane-decode + M32-T5 cross-legs).
- Frozen priors: u19/u21/u23/u27/u28/u29/u30/u32 + run22/altAB/AABA/
  p9/o53/o79/sliver/enc0/enc1/bare+e02 (zero-edit, size-verified).
- Gaps / sequenced requests (unchanged order, re-confirmed): (1) R19
  TC2 census post-M35 (runnable NOW, precedes Huffman work); (2)
  packer-core round (S3.7+S3.8-header+S3.5+S3.3+S5.6+S5.5-tests/
  rollback/residue, VERDICT vs R-081 vectors at merge battery);
  (3) Q6 round (higher-u onset, C2-vs-C4 texture mechanism, H1/H2
  split, R-081 bisection completion, tag-11 round-2 — the emission
  gating data); (4) THEN first shape: smallest winning in-lane lit-
  only with constructible input (census nominates e01/e05/e09
  n52..64 class once input bytes are wall-legible); (5) unchanged:
  e00-E1 (needs L0-COMP architecture decision, coordinator-owned),
  seq/text general (scheduler + HUF), U23-TOKREPEAT + rem<9 analogs
  (sibling), p33+ U18-PMAX, R-002/R-100/R-011/R-116.
- Compile: C11 -Wall -Wextra clean (observed). No commits.
- A clean negative beats a M31-class defect.
