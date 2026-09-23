# SPEC-VERIFY-R3 — v6 + CERT-R3 audit (supersedes nothing; adjudicates R2-F1)

Date: 2026-09-18. Lane: spec-verify-R3. Reads: SPECFINAL-v6 + DEF2-CERT-R3
+ DEF2-CERT-R2 ONLY (wall: no base, no main LZMESH, no evidence, no .c).
No v4/v5 reads available in this lane — v4/v5-byte claims below are
assessed for internal consistency only, flagged where uncheckable.

## 1. v6 spot-checks (all PASS as observed)

- Line count: 1276 (last line L1276 "spec text implicated."; no overhang).
  Consistent with CERT-R3 "1277 − 1".
- Head L1–8: 8-line block = title(v6) + blank + 5-line v6 Version para
  (ordered-revert text, R2 §5 branch-1 cite, body-verbatim, S5.6-unchanged,
  v4-scope→CERT-R3 §3 with 499d499 recorded) + blank. Matches CERT-R3 §2
  shape claim exactly.
- F1 zone L493–506: L499 "OPEN: none." ADJACENT to L500 "### S4.8 END
  handling and loop order" — no blank line. Ordered deletion present.
- S5.6 zone L590–650 (61 lines): B-TAB incl (10,4/5)->8 (10,6/7)->40
  SELECT-promoted; fail-closed DISCHARGED; band pool-rule ADOPTED-PROBABLE
  (289/289, tension RESOLVED Q26-side, tc7+nff1 gap recorded, NOT SELECT);
  evidence line carries Q28 + 2429/556/289 counts; CLOSED para notes R38
  extension. Matches CERT-R2 §2(a)–(c) scope item-for-item.
- Tail L651–1276: S5.7→§G-4 + appendices present, ends clean at 1276.

## 2. CERT-R3 certifies v6 (PASS, with one uncheckable leg)

- §2 (v5→v6: header identity + one blank deletion ONLY): header half
  VERIFIED against v6 bytes (§1 above); deletion half consistent (S4.8
  adjacency observed); "zero other body deltas" + "S5.6 61/61
  cmp-identical" NOT checkable here (no v5 read) — carried as
  apply-lane attestation, no internal contradiction found.
- §4 (supersedes CERT-R2 §4): corrected claims (v5→v6 header+del;
  v4→v6 header+S5.6+F1-revert; zero normative drift) are coherent and
  the v6-observable parts verify. F2 (R2-cert "ONLY/byte-identical"
  overclaim): CLOSED by replacement. TRUE.
- §3 arithmetic fully self-consistent: header +1 (7→8) + S5.6 +19 −
  F1-revert 1 = v4→v6 +19 (1257→1276); S5.6 start unshifted at L590
  (+1−1 cancel); post-S5.6 v4 L632–1257 ≡ v6 L651–1276 (626 lines
  each side, +19 shift). No internal error.

## 3. ADJUDICATION: R2-F1 premise ("v4 L499–500 adjacent") vs CERT-R3
   refutation ("on-disk v4 L499 IS the blank") — SPLIT VERDICT

- What this lane CAN decide from text: CERT-R3 exposes a genuine
  accounting gap in R2's carried arithmetic (+20 = S5.6 +19 + F1 +1
  has NO header term, yet CERT-R2 §2(d) itself lists a v4→v5 header
  change). A +1 header growth exactly displaces blame from F1 to the
  header, making "v5 L500 = v4 L499 blank shifted +1" arithmetically
  sufficient. R2's theory requires header net-0, which no allowed
  text establishes.
- What this lane CANNOT decide: the actual v4 bytes (wall-forbidden).
  Both theories predict IDENTICAL v6 bytes (L499 OPEN / L500 S4.8,
  1276 lines — as observed), so v6 verification cannot discriminate.
  CERT-R3's "byte-verified via sed" is apply-lane evidence, taken on
  attestation here.
- Finding: premise-refutation PLAUSIBLE and arithmetically favored,
  but NOT independently verifiable in this lane. Decisive test is one
  coordinator command (coordinator CAN read v4):
  `sed -n '495,502p' <SPECFINAL-v4> | cat -A`
  blank-at-L499 → refutation CONFIRMED; adjacency → R2 STANDS.

## 4. Verdict + rework question

- v6 VERDICT: v6 = ordered artifact correctly built (R2 §5 branch-1
  literally applied; CERT-R3's v5→v6 description matches v6 bytes).
  PASS as an ordered-revert deliverable.
- v6-as-v4-byte-identity: CONDITIONAL. If refutation confirms, v6's
  L500-del did NOT "restore v4 spacing" — it created a NEW 499d499
  delta vs v4, and check (3b) (v4-vs-v6 = header + S5.6 ONLY) FAILS
  on the ordered artifact (CERT-R3 §3/§5 correct).
- REWORK-NEEDED: CONDITIONAL-YES, pending the one-line v4 check:
  (A) refutation confirmed → RESTORE the blank (v6′ body = v5 body,
  header-only delta; CERT-R3 branch B) + R2 erratum striking F1 as
  false positive (keep F2 fix: CERT-R2 §4 still overclaimed "ONLY"
  on the header line R2 didn't count — or amend cert scope wording).
  (B) R2 stands → v6 correct as-is, no rework; CERT-R3 §3/§5 need
  erratum instead.
- Recommend coordinator run the sed check, then order branch A or B
  explicitly (CERT-R3 D-R3-1 owed decision AGREED — do not let v6
  ship with scope-claim ambiguity either way).
