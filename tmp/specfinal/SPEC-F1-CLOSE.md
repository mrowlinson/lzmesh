# SPEC-F1-CLOSE — F1 SPLIT adjudication (spec lane)

Date: 2026-09-18. Adjudicator: cleanroom-re (spec lane).
Inputs (wall): DEF2-CERT-R2.md (full, L1-81) + SPECFINAL-v6.md
header (L1-7) + L499-zone (L490-519) + MAILBOX tail +
coordinator decisive byte fact (in-brief). No v4/v5 re-read.
No commits.

## 1. Coordinator byte fact (taken as decisive, not re-derived)

v4-L499 IS blank:
- v4-L497 `Evidence: …`
- v4-L498 `OPEN: none.`
- v4-L499 EMPTY
- v4-L500 `### S4.8`
- v4-L501 `Rule: …`
Verified by direct sed (coordinator). Stands.

## 2. Observed record (read-allowed only)

(a) DEF2-CERT-R2.md ENDS at §4 L81. There is NO §5 in
this file. "CERT-R2 §5 F1 finding + arithmetic" as briefed
is ABSENT from the file on disk. F1 premise below is
therefore reconstructed from the v6 header + coordinator
brief, flagged as second-hand (see §5 gaps).

(b) DEF2-CERT-R2 §4 attests: v4-vs-v5 diff = header block
(L1-6) + S5.6 block ONLY. "Every other clause
byte-identical v4." S4.8 zone is OUTSIDE that diff scope,
so v5 MUST carry the same S4.8-separator blank as v4.

(c) SPECFINAL-v6 header (L3-7): "v6 = v5 minus R2-F1 blank
line before S4.8 (ordered revert per SPEC-AUDIT-R2 §5
branch-1; body otherwise verbatim)" + "v4 scope: see
DEF2-CERT-R3 §3 (499d499 recorded)."

(d) v6 L499-zone (read L490-519): v6-L499 = `OPEN: none.`,
v6-L500 = `### S4.8` — NO blank line between. The S4.7/S4.8
separator blank present in v4 (L499) is ABSENT in v6.

## 3. Verdict: F1-premise-REFUTED

The blank deleted in v6 was AUTHENTIC v4 content
(coordinator fact), and per (b) also authentic v5 content.
F1's operative premise — that the pre-S4.8 blank was
v5-introduced (or otherwise non-v4) and that deleting it
restores v4 bytes — is REFUTED by the byte fact.

v6's deletion is therefore NOT a restoration of v4 at
S4.8. It is a NEW 1-line deletion vs v4, executed as an
ORDERED artifact (SPEC-AUDIT-R2 §5 branch-1 order, carried
out faithfully). v6 stands as PASS-as-ordered (see §4),
with byte-fidelity-vs-v4 at S4.8 corrected, not claimed.

F1-UPHELD rejected: no reading under which
blank-confirmed-in-v4 still supports a revert-to-v4
premise exists. The only coherent UPHELD theory would
require redefining F1 as "delete authentic v4 blank on
purpose," which is exactly the REFUTED-premise +
ordered-artifact disposition adopted here under its true
name.

## 4. Corrected arithmetic + v6 standing

- v4: L499 blank PRESENT (fact).
- v5: S4.8-separator blank PRESENT (by DEF2-CERT-R2 §4
  scope: S4.8 outside v4-vs-v5 diff).
- v6: separator blank ABSENT (read L499/L500).
- v6-vs-v5 = exactly 1-line deletion (the blank).
- v6-vs-v4 = header (L1-6) + S5.6 block + 1-line S4.8
  separator deletion (499d499). Any F1 arithmetic claiming
  v6==v4 outside header+S5.6 is CORRECTED to v6==v4
  outside header+S5.6+1-line.
- v6 STANDING: PASS-as-ordered UNCHANGED. The order (delete
  the F1 blank) was executed exactly once, body otherwise
  verbatim per header; audit trail preserved via v6 header
  + DEF2-CERT-R3 §3 499d499 record (cited second-hand).
  What changes is the FIDELITY label, not the PASS: v6 is
  intentionally 1 line short of v4 at S4.8, by order.

## 5. Gaps / non-verified (wall-forbidden, stated not closed)

1. DEF2-CERT-R2 §5 text: ABSENT (file ends §4 L81). F1
   wording/arithmetic not verified first-hand.
2. SPEC-AUDIT-R2 §5 branch-1: unread (forbidden). Order
   text cited second-hand via v6 header.
3. DEF2-CERT-R3 §3 (499d499): unread (forbidden). Diff
   record cited second-hand via v6 header L7.
4. v4/v5 bytes: not re-read per brief (coordinator fact
   stands; no independent byte re-proof in this lane).
5. Downstream line-cite shift below S4.8 in v6 (all later
   lines −1 vs v4/v5): noted, mapping owed to V2-V3-MAP
   lane if v6 cites are ever used normatively.
