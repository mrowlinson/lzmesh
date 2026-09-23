# V3-N5FIX-NOTE — adopt-N5 L106-t5b-typo disposition (BIG V3-N5FIX)

Date: 2026-09-17. Lane: spec fixer. Wall: SPEC LANE — read ONLY v3 +
v2 + ADOPT + INTAKE + MAILBOX tail (#94/#95/#96/#97). No base search.
No main LZMESH. No evidence. No .c. No commits.

## Verdict: NO-EDIT — typo NOT in v2/v3; N5 stays parent/doc-lane owed

The brief premise (typo text inside v2/v3) is FALSIFIED in-wall.
No bytes changed in v3 or v2. This note is the only write.

## 1. Locate result (in-wall evidence)

- v3 full read (1228L, all lines): contains NO `33deeada…`, NO `u34`,
  NO 65-char pin string. Only sha tokens in v3: `e6c907c2` (L184,
  S2.7 min2-ACCEPT) and `sha876cb22` (L736, S6.2 J27b) — both
  unrelated pins, both correct per adopt audit.
- v2 L106 is a BLANK line (S1.8/S2 boundary); "L106-t5b" is NOT a
  SPECFINAL line cite.
- ADOPT §1 (DIRECT diff): v2 (1222L) vs v3 (1228L) = 3 hunks ONLY
  (title + 4 header lines + S3.10); outside-S3.10 byte-identical.
  A typo pin in either file would appear in both — it appears in
  neither.
- INTAKE B6 locates the typo OUT OF WALL: "Q15-ANSWERS.md L106
  65-char -> JSON-sha; u34-bar uses corrected sha 33deeada8eaac3f…"
  Parent/doc-lane owed. "L106-t5b-pin-corrected-at-u34" (mailbox
  #94-#97 carries) is a PIN DIRECTION for the u34 bar, not spec text.
- Corrected sha (second-hand, via ADOPT-N5 + #94-item-5 + #95-item-5):
  `33deeada8eaac3f…` (truncated form as filed; full JSON-sha lives
  in the out-of-wall Q15 answer file).

## 2. Fix applied: NONE (nothing to fix in-wall)

- v3: UNTOUCHED — no L106-t5b line exists; any edit would break the
  ADOPT-verified outside-S3.10-byte-identical property and the
  v2-FROZEN-until-N1-N5-close guard. Before/after: N/A (no-op).
- v2: UNTOUCHED (frozen) — hash before == hash after (below).

## 3. Hashes (frozen-proof)

- v2 before: ee1d0829f4f04c4218431c765d45f8fb5a3079808c565affcab16a236821594d (1222L)
- v2 after:  ee1d0829f4f04c4218431c765d45f8fb5a3079808c565affcab16a236821594d (1222L)
- v3 before: ecc53cb311cbd909991b3db09c2b08d728c02392ea204607058a5fa2feb1dc48 (1228L)
- v3 after:  ecc53cb311cbd909991b3db09c2b08d728c02392ea204607058a5fa2feb1dc48 (1228L)
- v2-untouched: YES. v3-untouched: YES (deliberate no-op).

## 4. N5 disposition

N5 (G-d hygiene: L106-fix filed so u34-bar pins corrected sha at
adopt) is NOT closable in this wall: the fix target
(Q15-ANSWERS.md L106) is a doc-lane file outside SPEC-LANE
read-allow. Owed: parent/doc-lane files the 65-char -> JSON-sha
correction; u34-bar then pins `33deeada8eaac3f…`. Never cite
N5-closed / v3-adopted / v2-superseded until N1-N5 close per ADOPT §4
guards.
