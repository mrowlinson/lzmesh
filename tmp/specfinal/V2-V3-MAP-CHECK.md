# V2-V3-MAP-CHECK — adopt-N1 close-out (SPEC LANE)

Date: 2026-09-17. Lane: spec checker. Wall: read ONLY SPECFINAL-v3.md +
SPECFINAL-v2.md + SPECFINAL-v3-ADOPT.md + MAILBOX tail; read-only
diff/grep between v2/v3. No base search. No main LZMESH. No evidence.
No .c. No commits. Closes ADOPT-N1 (B7).

## 1. cites-valid: PASS (58/58 clauses)

- Every S1-S7 clause (58 ### headers: S1x8 S2x9 S3x13 S4x8 S5x9 S6x7
  S7x4) carries an `Evidence: CR-...` block with a leg tag:
  21 holds-host/sim27-bearing + 39 single-host27-bearing blocks
  (2 blocks carry both tags: S1.1, S1.2) + S7.4 [scope record].
  Verified by full read + tag census.
- Evidence blocks byte-identical v2<->v3
  (`diff` of all 58 `Evidence:` +3-line blocks: zero hunks).
  CR-cites therefore valid independent of any line map.
- All in-spec section refs resolve: every `S[1-7].n` token in v3
  (S1.1..S1.8, S2.1..S2.9, S3.1..S3.13, S4.1..S4.8, S5.1..S5.9,
  S6.1..S6.7, S7.1..S7.4 referenced at least once) matches an
  existing `###` header. Zero dangling section refs.
- Sub-clause labels (S3.3.b/d/f, S3.4.b, S3.9.b/c, S3.12.a/b/c,
  S5.3.a, S5.4c, S5.5.b, S5.9.a/b) + external doc pointers
  (AMENDLOG[.md], APPENDIX-G[-EDGE[.md]], `02 S...`) are unchanged
  v2 text (no diff hunk touches them); pre-existing posture, no new
  cite introduced except the map pointer (§2).
- §G-1..§G-4 carry inline CR cites (G-1: CR-1098/1146/1209; G-2:
  CR-077/1146/1098; G-4: CR-1099/077) or doc pointers (G-3 ->
  APPENDIX-G §2 + AMENDLOG); unchanged v2 text, no new cite.
- Appendix A P-D3/P-H3 S3.10-touching MUSTs unchanged (no diff hunk).

## 2. V2-V3-MAP pointer + line-map: EXACT

- Pointer: v3 L5 `v2 line-cites stay valid via V2-V3-MAP.md` —
  single mention, filename well-formed; v2 has 0 mentions (new in
  v3, correct). PASS.
- Diff re-verified HERE: v2 1222L vs v3 1228L = 3 hunks ONLY —
  (H1) L1 title v2->v3; (H2) +4 inserted lines v3 L3-6 (version/
  changelog); (H3) v2 L327-329 -> v3 L331-335 (S3.10 only).
  Matches ADOPT §1 hunk-for-hunk. PASS.
- Exact v2->v3 line map DERIVED from the diff (what V2-V3-MAP.md
  must contain; file itself out-of-wall, see §4):
  - v2 L1 -> v3 L1 (title, text changed in place)
  - v2 L2 -> v3 L2 (blank, unchanged)
  - v3 L3-6: inserted (no v2 source)
  - v2 L3..326 -> v3 L7..330 (shift +4, byte-identical)
  - v2 L327-329 -> v3 L331-335 (S3.10 remap; content changed per
    slips: `lit_run = lit` + `extra==255 -> u32le REPLACES extra,
    return escape+u32` + `Rest 255 -> 5B`)
  - v2 L330..1222 -> v3 L336..1228 (shift +6, byte-identical)
- Adopt's worked-vector + L330-332-STAND claims re-checked against
  v3 text HERE: v3 L339 worked vector (`07` + `ff f6 ff ff 00` ->
  mc16777213 ml16777215) present; arithmetic 7+u32le(f6 ff ff 00
  =16777206)=16777213 CONFIRMED; v3 L336-338 = v2 L330-332
  byte-identical (diff shows no hunk there). PASS.
- Adopt mailbox refs check out: ADOPT cites G21-68/19 current per
  #95; MAILBOX tail (#95) declares G21-68/19. PASS.

## 3. Dangling/invalid cites: NONE

Zero dangling section refs (§1). Zero changed Evidence cites (§1).
Zero new external pointers except the map pointer (§2, well-formed).
No invalid cites found in v3.

## 4. N1 verdict: CLOSE

ADOPT-N1 (B7: V2-V3-MAP cites-valid claim) is CLOSED: every v3
clause cites-valid (§1), map pointer exact + line-map exactly
derived from the verified 3-hunk diff (§2), zero dangling cites
(§3).

Residual (non-blocking, parent-side double-check, NOT a hold item):
V2-V3-MAP.md file bytes themselves are out-of-wall for this lane;
a parent with base access should confirm the file matches the §2
derived map (6 bullets). Map content is fully determined by the
verified diff, so no alternative outcome is possible.

Guards (unchanged): v2 FROZEN until ADOPT N2-N5 close (parent/doc
lanes). Never cite v3-adopted / v2-superseded / SPECAMEND-closed /
spec-final-closed until then. v3 is spec-final blocker, NEVER
battery blocker. G21-68/19 current per #95; never cite
67-or-earlier.

## 5. Gaps / never-cites HERE

Second-hand ledger: SPECAMEND-R1 body, A56 §3 arithmetic, L106-fix,
Q15/Q11 packs, u33/u35/u18/u19 CLEAN (all via #92-#95 folds only,
per ADOPT). Never cite: v3-adopted / v2-superseded /
SPECAMEND-closed / spec-final-closed / v3-graded-HERE /
v3-closes-P0 / GREEN / P0-closed.
