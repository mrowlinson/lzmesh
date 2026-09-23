# SPEC-VERIFY-R6 — v9 + CERT-R6 audit (spec lane)

Date: 2026-09-18. Auditor: cleanroom-re (spec lane, SPEC-VERIFY-R6).
Reads: SPECFINAL-v9.md (head L1-34 + S1.5 + S5.7 zone L685-758 + tail
L1294-1338) + DEF2-CERT-R6.md (full 52L) + oq.py (full) + MAILBOX tail
L5260-5283. No base search, no main LZMESH, no evidence, no .c.
Writes: this file ONLY. No commits.

## 1. Independent re-measure (oq rig, first-hand)

Ran libcompression `compression_encode_scratch_buffer_size` /
`compression_decode_scratch_buffer_size` directly (same calls oq.py
wraps), all four selectors:

| sel | enc (dec) | enc (hex) | dec |
|-----|-----------|-----------|-----|
| E00 | 323468    | 0x4EF8C   | 65536 |
| E01 | 1372044   | 0x14EF8C  | 65536 |
| E05 | 1388428   | 0x152F8C  | 65536 |
| E09 | 8728460   | 0x852F8C  | 65536 |

Match vs v9 S5.7.e table + CERT-R6 §1: EXACT, all four (E01 + E09
spot-check REQUIRED — both match; E00/E05 also re-measured, match).
Decode 65536 all four corroborates S1.5 decode column.

## 2. Rule check: +0x4000 iff bare level > 1 — CONFIRMED

Own numbers, own arithmetic:
- E05 − E01 = 1388428 − 1372044 = 16384 = 0x4000 EXACT.
- Low-20-bit: E00/E01 = 0x4EF8C; E05/E09 = 0x52F8C = 0x4EF8C+0x4000.
- Bump present exactly on bare level > 1 (E05=5, E09=9), absent on
  E00=0/E01=1. Hex expansions verified digit-by-digit
  (0x14EF8C=1372044, 0x152F8C=1388428, 0x852F8C=8728460,
  0x4EF8C=323468). v9 S5.7.e text states the rule exactly this way.

## 3. v9 zone checks

- Head (L1-5): title + "v9 = v8 + S5.7.e" version paragraph PRESENT;
  numbers in head (323468/1372044/1388428/8728460) match table.
- S5.7.e (L752-758): 7-line block PRESENT, numbers + hex + derived
  rule + decode corroboration + [SPEC-APPLY-R6] tag — content as
  CERT-R6 §3 describes.
- S1.5 (L81-89): pre-existing scratch table (E00 323468 / E01 1372044 /
  E05 1388428 / E09 8728460 + hex + decode 65536) CONSISTENT with
  S5.7.e — no contradiction introduced.
- Tail (L1294-1338): §G-2/§G-3/§G-4 + C-NEW1/C-NEW2 note intact;
  file ends L1338, no truncation.
- CERT-R6 §3 "body otherwise byte-verbatim (verified by diff)":
  NOT independently verifiable in this lane (v8 read-forbidden) —
  CERT's own diff claim stands unchallenged; S5.7.e insert shape
  (title + version para + 7-line block) matches the claim.
- Mailbox tail (L5260-5283): REFRESH155-158 audits + #111 staging
  intact, append-only, no fork; v9/CERT-R6 unmentioned there (grades
  ride next) — no conflict.

## 4. Verdict: PASS

v9 STANDING-CONFIRMED: S5.7.e first-hand numbers exact vs independent
re-measure, rule arithmetic exact, S1.5 consistent, zones intact.
CERT-R6 SOUND on every check this lane can run.

## 5. Gaps (carried, none blocking)

- v8-vs-v9 byte-verbatim diff: CERT-asserted only (v8 forbidden here).
- Full-body v9 read: zones only per brief (head + S1.5 + S5.7 + tail).
- Mailbox staging of v9/R6 grades: owed next round (REFRESH159+).
