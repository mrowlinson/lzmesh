# V3-N4B-PARENT-CLOSE — adopt-N4 closed parent/doc-lane (wall-coverage HOLD resolved by direct verification)

Date: 2026-09-17. Closer: parent (doc-lane). AUDIT-R64 executed N4b B1-B9 as
HOLD-with-items SOLELY on wall-coverage (owed bodies no single lane holds).
This note closes N4 by direct parent verification of every B-item. No commits.

## B-item close-out (all DIRECT, this session)

- B1 v2↔v3 diff: PASS parent-reran. `diff SPECFINAL-v2.md SPECFINAL-v3.md` =
  exactly 3 hunks (L1 title; +4 header L3-6; S3.10 v2 L327-329 → v3 L331-335),
  14 `<>` lines. v2 sha-prefix ee1d0829 (frozen, untouched).
- B2 MAP bytes: PASS parent-read. V2-V3-MAP.md per-edit map matches own diff
  (header +4 → v2 L2..326→v3 L6..330; S3.10 3L→5L; combined v2 L330..1222→v3
  L336..1228 shift +6). Pointer v3 L5 single + well-formed. N1 CLOSE stands.
- B3/B7/B9: PASS per AUDIT-R64 (executed: 58/58 recount by full v3 read +
  worked-vector arithmetic mc16777213 verified).
- B4 code/testlane-DIRECT: PASS. N2 code 3/3 MATCH (V3-N2N3-AUDIT DIRECT) +
  N2GAP1 7/7 MATCH (V3-N2GAP1-CLOSE DIRECT) + parent spot-check: dec.c
  `lz_u3_decode_len` returns `escape + u` (u32 REPLACES ff marker, L1408),
  no absolute-255 gate (overlong refused L1397-1402), lit_run = decode_len
  direct (comment L1413-1414, Slip-1).
- B5 enc-DIRECT: PASS. N3 all-arms MATCH (V3-N2N3-AUDIT DIRECT) + parent
  spot-check: `lzmesh_u7_len_escape_write` rest≤254→1B, rest≥255→ff+u32LE
  (enc.c L1443-1456), Slip-2 rule exact.
- B6 N5 application: CLOSED parent/doc-lane. Q15-ANSWERS L106 t5b sha typo
  (`8eaaac3f` extra-`a`) corrected to `33deeada8eaac3f...`, verified =
  recomputed sha256 of res_q15_t.json t5b.hex bytes = JSON field. Erratum
  appended in-file.
- B8 ADOPT formal: PASS parent-read. SPECFINAL-v3-ADOPT.md §4 verdict
  ADOPT-WITH-NITS (N1..N5); this note + cited records close N1/N2/N3/N5/N4b.

## N4 verdict: CLOSED (adopt-nits N1-N5 all closed)

N4a (verdict readiness-touch, R32 §3) + N4b (this execution) both satisfied.
v3 text ADOPTED spec-lane; v2 SUPERSEDED for S3.10 (v2 bytes frozen, cites via
MAP). Verdict-grade formal rides next verdict (lanes never bypassed — this
close is evidence, grade is theirs). Never-cites N4-lifted: v3-adopted MAY be
cited; SPECAMEND-closed / spec-final-closed ride next verdict.
