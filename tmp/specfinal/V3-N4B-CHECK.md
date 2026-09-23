# V3-N4B-CHECK — adopt-N4 audit-side support pack (SPEC LANE)

Date: 2026-09-17. Lane: spec checker. Wall: read ONLY SPECFINAL-v3.md
(compiled+N5-fixed) + SPECFINAL-v3-ADOPT.md + V2-V3-MAP-CHECK.md +
V3-N2N3-AUDIT.md + V3-N2GAP1-CLOSE.md + VERDICT-R32.md + MAILBOX tail
(#99 L4555-4598). No base search. No main LZMESH. No evidence. No .c.
No commits. Supports ADOPT-N4 (G-c) close via NEXT-AUDIT (A63).

N4 split: N4a = R31 v3-grade-spec-leg readiness-touch (DONE R32 §3,
line NOT fired, readiness only). N4b = THIS pack + NEXT-AUDIT direct
grade with all bodies in-wall (OWED). N4b CLOSE narrows adopt to
N5-only.

## 1. N4 evidence inventory

| # | Item | File / location | Claim |
|---|------|-----------------|-------|
| E1 | v3 compiled text | SPECFINAL-v3.md (1228L) | v2 + SPECAMEND-R1 2 slips, S3.10 only, v2 FROZEN |
| E2 | Adopt gate | SPECFINAL-v3-ADOPT.md | ADOPT-WITH-NITS; B1/B2/B3 PASS; N1-N5 owed |
| E3 | N1 close | V2-V3-MAP-CHECK.md | 58/58 cites-valid; diff 3 hunks; line-map derived; N1 CLOSE |
| E4 | N2 code + N3 | V3-N2N3-AUDIT.md | N2 code 3/3 MATCH; N3 all-arms MATCH; N2 HOLD on GAP-1 only |
| E5 | N2-GAP-1 close | V3-N2GAP1-CLOSE.md | Testlane P1-P6 MATCH (P1/P2 discriminating); N2 CLOSE |
| E6 | N4a readiness | VERDICT-R32.md §3 | Readiness-touch; adopt STILL OWED narrowed N4+N5; grade owed next |
| E7 | N5 erratum pointer | ADOPT §4-N5 + R32 §3 + #99 carries | L106-t5b 65-char typo -> JSON sha 33deeada8eaac3f...; scorer acceptance owed |
| E8 | Mailbox current | MAILBOX #99 (ends L4598) | G21-72/20 ACTUAL; R59 2+3+0; NEXT-AUDIT=A63 owns N1/N2/N3-DIRECT + C12 |

Normative S3.10 core (stable across E1/E2/E4/E5): Slip-1
`lit_run = lit`, total=(first?1:0)+sum lit_run+sum ml==ds; Slip-2
`extra==255 -> u32le REPLACES extra (cursor+=4), return escape+u32`;
Rest 255 (value=escape+255) -> 5B `ff`+u32LE(255); escapes lit 3 /
rep 7 / new 31.

## 2. Chain coherence: CONVERGE (11 checks)

| # | Cell | Sources | Verdict |
|---|------|---------|---------|
| C1 | v2 1222L / v3 1228L | E2 §1 + E3 §2 | CONVERGE |
| C2 | 3 hunks H1/H2/H3, S3.10-only | E2 §1 + E3 §2 hunk-for-hunk | CONVERGE |
| C3 | 58/58 clauses cites-valid, Evidence byte-identical | E3 §1 (+ E2 §2 spec-side PASS) | CONVERGE |
| C4 | Worked vector mc16777213 (7+u32le(f6 ff ff 00)) | E2 §1 + E3 §2 + E4 (L1362-63) + E5 P6 | CONVERGE 4-way |
| C5 | N2 path: HOLD-on-GAP-1 -> P1-P6 CLOSE | E4 N2 verdict + E5 N2 verdict | CONVERGE |
| C6 | enc.c 7413L DUT vs M39 freeze 7413L | E4 DUT line + E6 §1 (M39 pins) | CONVERGE |
| C7 | R59 2+3+0 + open-28 + 11/21 0-flips | E6 §1 + E8 #99 | CONVERGE |
| C8 | G21-72/20 (R32 combined/predicted -> #99 declared ACTUAL) | E6 §6 + E8 #99 | CONVERGE |
| C9 | N5 sha prefix 33deeada8eaac3f | E2 §4 + E6 §3 (prefix) | CONVERGE |
| C10 | Adopt narrowed N4+N5; N1+N2+N3 CLOSED | E6 §2 + E8 #99 item-5 | CONVERGE |
| C11 | Dates 2026-09-17, all files | E1-E6 | CONVERGE |

Notes (non-breaking, NEXT-AUDIT confirms):
- (a) S3.10 span cites vary: E4 L329-345, E5 L329-346, hunk
  v2 L327-329 -> v3 L331-335. Read as section-span vs hunk-span;
  confirm hunk-in-section containment.
- (b) E6 §3 INTAKE lines (Slip-1 L329, Slip-2 L327/L328) are
  DRAFT/INTAKE numbering, not compiled; confirm draft->compiled map.
- (c) dec.c 1928L (E4 DUT) has no second pin in-wall (E6 gives dec
  sha 549d27ab only); confirm line count at direct grade.
- (d) E6 §3 still lists "B4/B5-walled-audits" + "S3.13-behavioral-
  re-proof" as owed, while E4/E5 close B4/B5-shape legs and E5
  declares P6 IS the behavioral pin. E6 was second-hand on those
  bodies; NEXT-AUDIT direct grade decides (likely E4/E5 win, but
  must be ruled, not assumed).

## 3. NEXT-AUDIT N4b checklist (close items)

G-c line (per E6 §3 GIVEN-supplement): accept on v3-DRAFT full-read
+ Slip-1/Slip-2 application-verify + V2-V3-MAP-check + adopt-grade.
Grants: E1-E5 bodies + v3-DRAFT/INTAKE + V2-V3-MAP.md bytes (E6 §5
item-2 + E8 #99 item-9 A63 OWNS).

- [ ] B1 TEXT: full-read v3; verify both slips applied in S3.10;
  re-run v2/v3 diff (expect exactly 3 hunks); verify L330-332-STAND
  + S3.13 worked-vector arithmetic; Evidence blocks intact.
- [ ] B2 DRAFT-COMPILED: verify DRAFT/INTAKE slip lines map to
  compiled H3 (resolve note (b)); verify V2-V3-MAP.md file bytes
  match E3 §2 derived map (closes N1 residual double-check).
- [ ] B3 N1-DIRECT: grade E3 (58/58 recount, Evidence-identical,
  zero dangling refs, map pointer exact).
- [ ] B4 N2-DIRECT: grade E4-N2 (single funnel lz_u3_decode_len,
  escapes 3/7/31, N2-1/N2-2/N2-3 MATCH, DUT pins incl note (c)) +
  E5 (P1-P6 MATCH, P1/P2 discriminate v3-vs-v2, P6 form-exact,
  P7 minor, R1/R2 non-blocking).
- [ ] B5 N3-DIRECT: grade E4-N3 (len_escape_write funnel, u33/u35/
  u18/u19 DIRECT, all other arms MATCH, dead helpers zero-caller
  re-grep, OBS-N3-1 cell tracked verify-lane).
- [ ] B6 N5-POINTER: confirm L106-t5b erratum (65-char -> JSON sha
  33deeada8eaac3f...) filed/applied doc-lane; R14LEGS GOLDEN-7 pins
  per erratum; acceptance stays "demonstrated, acceptance-owed"
  (scorer-side ceremony, never cite N5-accepted-bare).
- [ ] B7 RESIDUALS: each tracked, none dropped, all non-blocking:
  N2-NIT comment re-pin, dead-v2-helper hygiene, R1 vectors, R2
  SPEC-v2 cite re-pin, OBS-N3-1 cell, N1 MAP-bytes check.
- [ ] B8 RECONCILE: rule note (d) — B4/B5 remainder status +
  S3.13 re-proof (E5-P6-closed vs E6-owed); record ruling.
- [ ] B9 GUARDS: v2 FROZEN until N4+N5 close; never-cite list
  (v3-adopted / v2-superseded / SPECAMEND-closed / spec-final-
  closed / GREEN / P0-closed-bare); adopt-tracking R56/R31;
  v3 never battery blocker; G21-72/20 current per #99.

On B1-B9 PASS: N4b CLOSE -> adopt N4+N5 narrows to N5-only;
ADOPT-WITH-NITS stands; adopt ceremony fires only after N5.

## 4. Gaps / never-cites HERE

- Second-hand ledger: SPECAMEND-R1 body, A56 §3 arithmetic,
  L106-fix bytes, Q15/Q11 packs, u33/u35/u18/u19 code legs (via
  E4 only), M39 freeze shas (via E6 only), P13/P14 folds (via
  E6/E8 only). No DIRECT code/testlane contact in this lane.
- Never cite: v3-adopted / v2-superseded / SPECAMEND-closed /
  spec-final-closed / v3-graded-HERE / v3-closes-P0 / GREEN /
  P0-closed / N5-accepted-bare / 71-or-earlier current.
