# SPECFINAL-v3-INTAKE — v3 adoption intake (BIG SPECV3-INTAKE)

Date: 2026-09-17. Lane: spec clerk. Wall: SPEC LANE — read ONLY
v3-DRAFT full (1228 lines) + PUBLISH-R10 + VERDICT-R31 + REFRESH54-NOTES
+ MAILBOX tail (#92 L4221-4265 + #93 L4267-4318 + #94 L4320-4363; file
ends L4363). No base search. No main LZMESH. No evidence. No .c. v2 text,
SPECAMEND-R1 body, V2-V3-MAP all out-of-wall — delta list = draft-head
claim + second-hand compile notes only, DIRECT verify owed.

## 1. Draft-vs-v2 delta list

Draft head (L3-5): v3-DRAFT = v2 + SPECAMEND-R1 2 slips, both in S3.10.
v2 FROZEN bible; v2 line-cites stay valid via V2-V3-MAP.md.

- Slip-1 (S3.10 lit_run=lit): S3.10 L335-336 — lit_run = lit (decoded
  lit value; pre-emit counted in total; total=(first?1:0)+sum lit_run+
  sum ml==ds). Only exact byte-count step: extra 254->1B / 255->5B
  (lit_run 257->1B / 258->5B). Compile target: L329 per P10-D4/R31/#94.
- Slip-2 (S3.10 rest-255 + u32-replaces-extra): S3.10 L331-334 —
  extra==255 -> u32le REPLACES extra (cursor+=4), return escape+u32
  (ff case); rest-255 (value=escape+255) -> 5B (`ff ff 00 00 00` = ff +
  u32le 255). Compile targets: L327/L328 per P10-D4/R31/#94.
- UNCHANGED per #92/#94/R31: L330/L331/L332 stand; S3.13 stands (reconfirm
  owed, not retext); everything outside S3.10 stands (S1-S7 + App A-E +
  §G edge-rulings carried verbatim from v2 file state as read).

## 2. Compile blockers (all parent-owed, none closable HERE)

- B1 Slip-1 application verify: draft L329 vs SPECAMEND v3-compile-notes
  L329-replace. Arithmetic AUDIT-VERIFIED second-hand (A56 §3 via #92);
  application-verify DIRECT owed (R31 v3-grade-spec-leg).
- B2 Slip-2 application verify: draft L327/L328 vs compile-notes; L331
  rest-contradiction + L331-332/S3.13 STAND coherence check. Same DIRECT
  owed.
- B3 S3.13 reconfirm: min2-ACCEPT 27B->16777216 + 16M-run vectors must
  re-confirm under slipped S3.10 (golden 16777213 vs 16777468 FAIL cited
  second-hand via #92; no re-proof in-wall).
- B4 Decoder/testlane S3.10-audit: WALLED bug-shape +255+u32 /
  absolute-255-5B cited in port decoder/testlane — parent audit owed,
  out-of-wall HERE.
- B5 Non-u33/u35-arm audit: u33/u35/u18/u19 CLEAN second-hand (A56 §3 via
  #92); all other packer arms + decoder/testlane WALLED, parent audit
  owed.
- B6 L106-t5b-typo fix: Q15-ANSWERS.md L106 65-char -> JSON-sha;
  u34-bar uses corrected sha 33deeada8eaac3f…. Parent/doc-lane owed
  (A55-F3/A56-F3/A57-carry CONFIRMED second-hand). Blocks u34 pins, not
  v3 text compile — track alongside, don't conflate.
- B7 V2-V3-MAP check: cites-valid claim unverified in-wall (map file
  out-of-wall). Rides R31 v3-grade-spec-leg.

## 3. Adopt gates + sequencing vs R8-GREEN + R31

Gates (adopt = compiled + adopted; v2 FROZEN until then):
- G-a compile: B1+B2+B3+B7 DIRECT-verified (spec-lane + R31 grade).
- G-b audits: B4+B5 parent-complete.
- G-c verdict grade: R31 v3-grade-spec-leg (full-read + slip-verify +
  MAP-check + adopt-grade) + NEXT-AUDIT v3-draft-check.
- G-d hygiene: L106-fix filed (B6) so u34-bar pins corrected sha at adopt.

Sequencing:
- v3 is spec-final blocker, NEVER battery blocker (P10 §4 / R31 §2).
  R8 6/11-partial -> TAIL-REGRIND GREEN proceeds independent of v3.
- R31-INTAKE FILED pre-GREEN (this round); R31-supplement/full post-GREEN
  owns P0-close + full docket incl v3-grade-spec-leg (R31 §5.2 grants
  list SPECFINAL-v3-DRAFT explicitly). P10 §4-blk2 + #94-item-2 "R31 OWNS,
  not filed" now STALE as to intake — supplement/full still owed.
- Order per P10 §4: TAIL-REGRIND (sole P0 closer) -> R31-supplement/full
  (v3-grade) -> NEXT-AUDIT re-verify -> v3-compile/adopt + license/L0
  rulings -> wall-audit W1-W7 -> publish. Q11/u34 + Q15-probe + R4-
  residuals run parallel, AFTER-GREEN-preferred where noted.
- Mailbox note: #93 ABSENT at R31 wall but FILED in current tail
  (L4267-4318, R53/A57/R4 rows); #94 filed L4320-4363 re-based vs #92
  with #93-gap-carried + coordinator-confirms-numbering. R31 §1 "#93
  absent" + P10/R54 "#93 absent / no #93" STALE — no fault, wall-vs-
  filing timing. G21: #94 declares 67/18 (66/18 if #93-first re-base;
  coordinator confirms). Never cite 65-or-earlier as current once merged.

## 4. Gaps / never-cites

- DIRECT-owed second-hand ledger HERE: SPECAMEND-R1 body + v2 text +
  V2-V3-MAP + A56 §3 arithmetic + L106-fix + Q15/Q11 packs (all via
  #92/R54/A58/#93/#94 folds only).
- Never cite: v3-compiled / v3-adopted / v2-superseded / SPECAMEND-closed /
  spec-final-closed / v3-graded-HERE / v3-closes-P0 / N5-accepted-bare /
  e00-closable / R8-graded-HERE / GREEN / TAIL-green / P0-closed.
- Intake disposition: v3-STAGED stands (draft-record-never-row). Open-29
  unaffected (+0+0). Adopt-tracking rides R55 (R54-owns-OPEN-NEXT) + R31.
