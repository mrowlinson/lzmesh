# GAPLOG-u6b — enc-u6-RACER-B: always-RAW defect (want_comp seam) verdict

Role: u6-RACER-B (micro-fix lane). Marker check: defect NOT already
fixed on read (`want_comp` hard-returns 0, `lzmesh_encode` fail-safe
`return 0` on nonzero intact, lines 1016-1057). VERIFY path taken:
no code edit — seam is the CORRECT fail-safe; wiring guessed COMP
bytes would trade a byte-compare gap for decoder-invalid output.
Sources read (wall): SPECFINAL.md (full, S1-S7 + App A-E),
`lzmesh.h`, DECISIONS.md, GAPLOG-u4/u4b/u4d, `lzmesh_enc.c` (full).
NOT read: fullbattery, port src, specfinal-v2/AMENDLOG, GAPLOG-u5
(all outside lane).

## Defect reproduced (transient probe, removed after)
- `run22 E00: out=28 tag=00` — port emits single-RAW (22+6) where
  Apple emits COMP tag-01 per S3.13 (`'A'22 COMP (tok 0xC0)`,
  fresh-22 `n22 COMP 23B modes-[1,1,1,0]`). DEFECT PRESENT.
- `enc1 E00: out=7 tag=00 b5=41 end=ff` — S1.7 vector intact.
- Cause confirmed as suspected: `lzmesh_u4_want_comp` stub returns 0
  + fail-safe `return 0` in `lzmesh_encode` (u4d seam contract).

## Verdict: FIX BLOCKED on spec gaps — no conforming edit exists
A conforming COMP path needs, in order: (1) TIER-1 `D>fo` needs the
fo model — OPEN R-100 (`n=1 fo=10` shape + model generally open);
(2) TIER-2 `pre-ff outpos<=n` needs total COMP size — needs header
layout; (3) any COMP byte emission needs bo/fo field widths —
unstated (G-BOFO NEEDS-RULING), slot->stream map (G-MAP
NEEDS-RULING), first-literal placement (S4.1 entry-pos-1 byte has no
stated store), REPEAT value-byte presence; Huffman blocks further
need the S3.8/S3.3 bit layout (G-HDRBIT). S5.2 forbids formula-alone
conformance, and the only validation oracle (Apple bytes / decode
lane) is forbidden contact. Prior lane non-goal stands (u4d):
no guessed COMP bytes. S5.9 non-parity (one RAW parse) is the
conformant posture until merge rulings land.

## Supporting arithmetic (SPEC-ONLY inference, NOT a basis for emit)
- 23B fresh-22 vector: 1+4+W(bo+fo)+Y(bit)+10=23 → W+Y=8. u32-pair
  (W=8) gives Y=0, impossible (literal values need bytes) — u32-pair
  RULED OUT by spec arithmetic. u8-pair violates C4 (bo=7<9).
  u16-pair (W=4, bo=9, C4-tight) is the only natural fit — but
  implied, NOT stated; G-BOFO stands.
- 27B 16M-run vector (`flags 0x0009`, lit1/tok1/len5/dst0) fits u16LE
  + fetch-order slots (lit,tok,len,dist) + REPEAT-1B + 1 first-byte
  (1+4+4+8+10=27; 23B: 1+4+4+4+10=23) — 4 stacked assumptions, any one
  wrong = invalid output. Recorded for the ruling lane, not acted on.

## Gaps (merge needs, via coordinator — NOT direct lane contact)
- G-BOFO/G-MAP rulings + first-byte/REPEAT-value store ruling.
- R-100 fo model (else TIER-1 uncomputable) + R-002 F5 (byte-identity).
- G-HDRBIT bit-packer + G-LENENC inline map + G-TERMPAY payload.
- S5.9.b label content unstated in SPEC — cannot implement labeling.
- Sibling-racer note: if a racer lands COMP emit first, it MUST cite
  rulings closing the above; anything else is guess-emit, reject.

## Compile
- `cc -std=c11 -Wall -Wextra -fsyntax-only implenc/lzmesh_enc.c
  -Iportrepo/include`: PASS, exit 0, zero warnings, 2026-09-17.
- Behavioral probe compiled+ran (1 warning in MY probe file: stray
  `;` after #include — lane file clean), then removed with its dir.
- No commits per brief. No lane-file bytes changed this run.
