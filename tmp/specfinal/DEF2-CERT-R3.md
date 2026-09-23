# DEF2-CERT-R3 — v5→v6 F1/F2 fix certification (supersedes DEF2-CERT-R2 §4)

Date: 2026-09-18. Lane: spec-apply-R3. Reads: SPECFINAL-v5 full
+ SPEC-AUDIT-R2 full + VERDICT-R38 full + MAILBOX.md tail
(REFRESH112–122 zone, file ends L5142 at read time). No base
search, no main LZMESH, no evidence, no .c. No commits.

## 1. R2 fault intake (carried, never re-graded)

SPEC-AUDIT-R2 verdict: FAULT (2 MINOR, whitespace/attestation
only; zero normative drift). Normative checks (1)–(3) PASS;
scope check fails strict byte-identity on one blank line.
- F1 [MINOR, v5]: blank line inserted before "### S4.8" (v4
  L499–500 adjacent; v5 L499 + blank L500 + header L501).
  Outside S5.6+header. Zero normative effect.
- F2 [MINOR, cert]: DEF2-CERT-R2 §4 attests "diff = header +
  S5.6 ONLY, every other clause byte-identical". F1 makes
  "ONLY/byte-identical" strictly false. Attestation gap only;
  cert's normative scope list exact.
- R2 line arithmetic (carried as record): v4 = 1257, v5 = 1277
  (+20); S5.6 block +19; remainder +1 = F1. Attribution
  corrected in §3 (header +1, F1 0).
- R2 §2 (v5 S5.6 vs R38 cell-for-cell): PASS — carries to v6
  unchanged (S5.6 untouched this round).

## 2. v5→v6 diff (one blank line + header identity)

- Body: exactly one deletion — v5 blank L500 before "### S4.8
  END handling and loop order" removed. v6 restores v4 spacing
  (OPEN: none. adjacent to S4.8 header). Zero other body
  insertions/deletions/substitutions.
- Header (identity, expected): title v5→v6 + Version paragraph
  rewritten to the ordered-revert text (R2 §5 branch-1; body
  otherwise verbatim; S5.6 unchanged; v4 scope → §3). Same
  8-line header block shape (title + blank + 5 version + blank).
- Line arithmetic: v6 = 1276 lines (1277 − 1). S5.6 block
  byte-identical v5→v6 (R38 extension intact, R2 §2 PASS
  preserved).

## 3. v4→v6 scope — DIVERGENT (499d499; R2 adjacency claim contradicted)

- v4→v6 hunks: 1c1 (title) + 3,6c3,7 (version para: v4 4-line
  L3–6 vs v6 5-line L3–7; v4 header block 7 lines L1–7 vs v5/v6
  8 lines L1–8) + 499d499 (v4 L499 blank DELETED in v6 — the
  ordered F1 revert) + S5.6 hunks (v4 L590–631 → v6 L590–650,
  +19, R38 extension). Post-S5.6 zero hunks (v4 L632–1257 ≡
  v6 L651–1276); pre-S5.6 zero other hunks.
- KEY FINDING: on-disk v4 L499 IS the blank line before
  "### S4.8" (v4 L497 Evidence / L498 OPEN / L499 blank /
  L500 S4.8 — byte-verified via sed). R2 §1/F1's "v4 L499–500
  adjacent" is FALSE on this file. The F1 blank pre-existed in
  v4; v4→v5 never inserted it (v5 L500 = same blank shifted +1
  by the header growth R2 did not count).
- Reconciled arithmetic: v4→v5 +20 = header +1 (7→8 lines) +
  S5.6 +19 + F1 0. R2's "+1 = F1" misattributes the header
  line. v4→v6 +19 = header +1 + S5.6 +19 − F1-revert 1.
- Task check (3b) "v4-vs-v6 = S5.6 extension only": FAILS on the
  ordered artifact — the F1-revert deletion (499d499) is an
  out-of-scope delta vs v4. True v4 byte-identity would require
  KEEPING the blank (header-only v6). Coordinator decision owed
  (see §5).
- S5.6 (10,k) SELECT-promoted + band-pool-rule ADOPTED-PROBABLE
  + tension RESOLVED per VERDICT-R38: unchanged v5→v6 (61/61
  cmp-identical), stays R38 cell-for-cell per R2 §2.

## 4. Attestation (SUPERSEDES DEF2-CERT-R2 §4 — corrected, no overclaim)

- v5→v6: header identity + one blank-line deletion before S4.8
  ONLY; every other byte identical (S5.6 61/61 cmp-identical;
  R2 §2 R38-cell-for-cell PASS carries). TRUE.
- v4→v6: header (+1 line shape) + S5.6 R38 extension (+19) +
  F1-revert deletion (−1, 499d499). NOT S5.6-only. TRUE.
- F1: APPLIED-AS-ORDERED (blank removed) but R2's premise (v4
  adjacency) contradicted by on-disk v4 — F1 status =
  premise-REFUTED, disposition owed to coordinator (keep v6 vs
  restore blank). F2 (R2-cert §4 overclaim): CLOSED — this §4
  replaces it with the verified claims above.
- Zero NORMATIVE drift across v4→v5→v6 (all deltas header /
  whitespace / S5.6-extension; S5.6 R38 content untouched). R2
  normative checks (1)–(3) carry.

## 5. Gaps / coordinator decision owed (1 item)

- D-R3-1 [scope-wording]: ordered v6 fails check (3b). Two
  branches: (A) KEEP v6 as-is (R2 revert-branch literally
  applied; v4-vs-v6 scope = header + S5.6 + F1 line; amend
  downstream scope claims to include the F1 line); (B) RESTORE
  the blank (v6′ body = v5 body, header-only delta; v4-vs-v6 =
  header + S5.6 ONLY; strike R2 F1 as false positive, amend R2
  §1/§4 record). Evidence favors (B) for byte-identity
  ("revert to v4 spacing" as R2 §5 intended it), but (B)
  contradicts this lane's written orders — coordinator must
  explicitly order it. Recommend (B) + R2-erratum.
- R2 INFO omissions: no action per R2 §5.
