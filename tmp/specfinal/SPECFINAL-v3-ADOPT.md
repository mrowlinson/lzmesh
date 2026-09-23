# SPECFINAL-v3-ADOPT — adopt-gate audit of compiled v3 (V3-ADOPT-AUDIT)

Date: 2026-09-17. Lane: spec auditor. Wall: SPEC LANE — read ONLY
SPECFINAL-v3.md + SPECFINAL-v2.md + SPECFINAL-v3-INTAKE.md + MAILBOX tail
(#94/#95). No base search. No main LZMESH. No evidence. No .c. No commits.

## 1. Diff-verify (G-a compile leg: B1+B2+B3)

diff v2 (1222L) vs v3 (1228L) = 3 hunks ONLY:

- H1 L1: title v2 -> v3.
- H2 after L2: +4 version/changelog lines (v3 = v2 + SPECAMEND-R1
  2 slips; changelog S3.10 only; V2-V3-MAP cite-valid claim).
- H3 v2 L327-329 -> v3 L331-335 (S3.10 ONLY):
  - Slip-2 APPLIED (B2 PASS): `extra==255 -> u32le REPLACES extra
    (cursor+=4), return escape+u32 (ff case)` + `Rest 255
    (value=escape+255) -> 5B (ff ff 00 00 00 = ff + u32le 255)`.
  - Slip-1 APPLIED (B1 PASS): `lit_run = lit (decoded lit value;
    pre-emit counted in total;`.
- L330-332-STAND (B2 coherence PASS): v2 L330-332 text
  (`total=(first?1:0)+sum lit_run+sum ml==ds). Only exact
  byte-count / step: extra 254->1B / 255->5B (lit_run 257->1B /
  258->5B). "L195" / names no separate boundary...`) byte-identical
  at v3 L336-338. Coherence holds under slips: extra 254 -> value
  escape+254 = 257 (1B); rest-255 -> value escape+255 = 258 (5B).
- S3.13-STAND (B3 PASS text-side): S3.13 section byte-identical
  (no diff hunk); worked vector v3 L339 (`07` + `ff f6 ff ff 00` ->
  mc16777213 ml16777215) recomputed under slipped rule: extra=255
  -> u32le(f6 ff ff 00)=16777206, return 7+16777206=16777213. PASS.
  Old-rule 16777468 FAIL golden correctly excluded.
- Outside-S3.10-byte-identical: PASS (diff shows zero other hunks;
  S1-S7 + App A-E + §G all identical modulo +4 header shift).

B7 V2-V3-MAP check: NOT verifiable in-wall (map file out-of-wall).
Owed alongside (R31 v3-grade-spec-leg / NEXT-AUDIT).

## 2. Decoder/testlane cites audit (B4)

- Spec-side cites: PASS. All Evidence CR lists byte-identical incl
  S3.10 Evidence (CR-982/1096/1138/1141/1307/066/064/102/103/063)
  and P-D3/P-H3 S3.10-touching MUSTs (unchanged text).
- Port-side cites (walled bug-shape +255+u32 / absolute-255-5B in
  port decoder/testlane): WALLED, parent audit owed. NOT closable
  HERE. No fault inferred.

## 3. Non-u33/u35 arms audit (B5)

- u33/u35/u18/u19 CLEAN: second-hand only (A56 §3 via #92); DIRECT
  verify owed outside this wall.
- All other packer arms + decoder/testlane: WALLED, parent audit
  owed. NOT closable HERE. No fault inferred.

## 4. Adopt verdict: ADOPT-WITH-NITS

Compiled v3 text VERIFIED adopt-ready: S3.10-only delta, both slips
applied, L330-332 + S3.13 stand, outside byte-identical, cites
intact, worked-vector coherent. Zero text defects -> REFUSE not
warranted. Full ADOPT premature per gates below -> nits:

- N1 (B7): V2-V3-MAP cites-valid claim unverified (out-of-wall).
- N2 (B4): port decoder/testlane bug-shape audit parent-owed.
- N3 (B5): non-u33/u35 arms + u33/u35/u18/u19 DIRECT parent-owed.
- N4 (G-c): R31 v3-grade-spec-leg + NEXT-AUDIT v3-draft-check owed.
- N5 (G-d): L106-t5b-typo fix parent/doc-lane owed (u34-bar pins
  corrected sha 33deeada8eaac3f...).

Guards: v2 FROZEN until N1-N5 close. Never cite v3-adopted /
v2-superseded / SPECAMEND-closed / spec-final-closed until then.
Adopt-tracking rides R56 (R55-owns-OPEN-NEXT) + R31-supplement.
v3 is spec-final blocker, NEVER battery blocker (R8 GREEN proceeds
independent). G21-68/19 current per #95; never cite 67-or-earlier.

## 5. Gaps / never-cites HERE

Second-hand ledger: SPECAMEND-R1 body, A56 §3 arithmetic, L106-fix,
Q15/Q11 packs, u33/u35/u18/u19 CLEAN (all via #92-#95 folds only).
Never cite: v3-adopted / v2-superseded / SPECAMEND-closed /
spec-final-closed / v3-graded-HERE / v3-closes-P0 / GREEN / P0-closed.
