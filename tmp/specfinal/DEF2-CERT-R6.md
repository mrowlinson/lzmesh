# DEF2-CERT-R6 — SPEC-APPLY-R6 certification (encode scratch + v9)

Date: 2026-09-18. Clerk: cleanroom-re (spec lane, SPEC-APPLY-R6).
Basis: SPECFINAL-v8 (1328L) -> SPECFINAL-v9. No commits per brief.

## 1. First-hand measurement (oq rig)

Method: `compression_encode_scratch_buffer_size` via
`tmp/queryprobe/oq.py` libcompression rig, algs 0xE00/0xE01/0xE05/0xE09.
Measured by this clerk, not taken from brief:

| sel | bytes (dec) | bytes (hex) |
|-----|------------|-------------|
| E00 | 323468     | 0x4EF8C     |
| E01 | 1372044    | 0x14EF8C    |
| E05 | 1388428    | 0x152F8C    |
| E09 | 8728460    | 0x852F8C    |

Coordinator note (E00=323468 / E01=1372044 / E05=1388428 /
E09=8728460): CONFIRMED exact, all four.

Bonus (same rig, decode sizer): decode scratch = 65536 (0x10000)
all four selectors — matches S1.5 decode column.

## 2. Rule verdict: +0x4000 iff level>1 — CONFIRMED

Own numbers support the derived rule, no OPEN needed:
- E05 - E01 = 1388428 - 1372044 = 16384 = 0x4000 EXACT.
- Low-20-bit pattern: E00/E01 = 0x4EF8C; E05/E09 = 0x52F8C
  = 0x4EF8C + 0x4000. Bump present exactly on bare level > 1
  (E05, E09), absent on E00/E01.
- Rule recorded in v9 S5.7.e as stated above.

## 3. v9 change record

- v9 = cp(v8) + title/version bump + S5.7.e 7-line insert.
- `diff v8 v9`: title line, version paragraph, S5.7.e block ONLY.
  Body otherwise byte-verbatim (verified by diff).
- S5.7.e content: 4 measured numbers + hex + derived rule +
  decode corroboration + [SPEC-APPLY-R6] tag.

## 4. Lane hygiene

Reads: SPECFINAL-v8 (full, chunked) + oq.py (full) + MAILBOX.md
tail L5261-5280 (#111 staging + REFRESH155-157 audits). No base
search, no main LZMESH, no evidence, no .c files.
Writes: SPECFINAL-v9.md + this file ONLY. No commits.

## 5. Standing

v9 STANDING: S5.7.e scratch-size table filed first-hand, rule
CONFIRMED. DEF2-CERT-R6 COMPLETE.
