# GAPLOG-u6 — want_comp seam: decision wired, byte-fix BLOCKED (fail-safe kept)

Owner: enc-u6-RACER. Scope: `want_comp` + seam comment only
(enc lines 1016-1034). No other code touched. No sibling GAPLOG-u6
present at start; no race collision.
Sources read: SPECFINAL.md (S1-S7 + App A-E), `lzmesh.h`,
DECISIONS.md, lzmesh_enc.c (full), GAPLOG-u4/u4b/u4d. Nothing else.

## Verdict: NOT byte-fixed (blocked) — seam wired, fail-safe verified

Defect as filed (RAW tag-00 where Apple emits COMPRESSED tag-01,
run-pattern size>=22) persists at byte level. `want_comp` still
returns 0 on all paths BY DESIGN: every COMP byte the seam could
emit would be a guess. Guessed bytes risk Apple C-gate rejects
(C2/C4/C5/C6), strictly worse than currently-valid RAW (S5.9.a
non-parity path; S5.9.b label u1 G10 stands).

## Wired (this run)

- `want_comp` now evaluates spec-derivable anchors before fail-safe:
  invalid level -> RAW (S5.7a/S1.2, via u3 `level_parse_ok`);
  n<=1 -> RAW (S1.7/S2.7: enc0=ff handled by caller, enc1=A RAW).
- Seam comment records decision-vs-emit split + exact blockers.
- Behavior identical: all paths return 0; u1 RAW output unchanged;
  `lzmesh_encode` fail-safe (`if want_comp return 0`) untouched.

## Why byte-fix blocked (spec-grounded, each fatal alone)

- R-100: TIER-1 (COMP iff D>fo, S5.3) needs fo model. OPEN. n=1
  fo=10 shape + general model unknown -> decision undecidable.
- G-BOFO: bo/fo field widths unstated (S2.3 names offsets only).
  No COMP header byte writable. (u4d ruling carried.)
- G-HDRBIT: S3.8 two-level header bit layout + S3.3 lane index
  framing below emit detail. Lengths/codes exist; bit-packer not
  writable without guessing.
- No parse at seam: S5.5 per-stream tests need parsed
  tok/len/lit/dist streams; scheduler is merge work (u2/u3 exist,
  unwired). `want_comp(src,size,level,scratch)` cannot see D.
- S5.2: conformance = byte-compare vs Apple per cell. No Apple
  bytes behind wall -> any COMP emit unvalidatable by definition.
- Supporting gaps carried: G-LENENC (inline 3/7|0x1f map),
  G-MAP (m1..m4 mapping), G-TERMPAY (escape payload), G-GROUP
  (32-group stride), R-002 (F5 finder stub).

## Defect-cell notes (for merge, S3.13/S5.3)

- E00 'A'x22 -> COMP (tok 0xC0); fresh-22 pair n21 RAW 27B /
  n22 COMP 23B modes-[1,1,1,0]; E00-flip 120 RAW / 121 COMP.
- All flip on TIER-1 D>fo -> need R-100 first; boundary pairs
  (21/22, 110/111, 74/75, 41/42, 52/53, tails D9/D13) are the
  merge gate per S5.3 OPEN.
- L0 COMP shape (tc1 dc0 litc==dec, S5.7c) still needs
  G-LENENC + G-TERMPAY rulings before tokenization.

## Compile

- `cc -std=c11 -Wall -Wextra -fsyntax-only
  tmp/implenc/lzmesh_enc.c -Itmp/portrepo/include`: PASS, exit 0,
  zero warnings, 2026-09-17.
- `cc -std=c11 -Wall -Wextra -c ... -o /dev/null`: PASS, exit 0,
  zero warnings.
- No functional probe run (WRITE-ALLOW = enc.c defect region +
  this file only; behavior provably unchanged — all paths 0).

## Merge contract (unchanged + sharpened)

Scheduler (u1 carve + u2 finder + u3 lazy/budget) -> D + streams;
R-100 -> fo -> TIER-1 flip; G-BOFO/G-HDRBIT rulings -> header +
lane/bit emit; S5.5 speculative HUF + rollback residue into pads
(S5.5.b); R-002 -> F5 delays. Then flip this seam. Byte-identity
NOT claimed until all land.
