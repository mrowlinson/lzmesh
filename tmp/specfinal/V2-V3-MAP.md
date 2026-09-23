# V2-V3-MAP — SPECFINAL-v2 → SPECFINAL-v3-DRAFT line map

Date: 2026-09-17. Source: SPECAMEND-R1 (2 S3.10 slips, A56 SOUND-as-filed).
V2 FROZEN (1222 lines); v3-DRAFT 1228 lines (+6 net). Diff = EXACTLY
2 hunks (header + S3.10); all other bytes identical.

## Per-edit map

Edit 0 — version header (NOT a slip; draft label):
- v2 L1 (`...SPECFINAL-v2...`) → v3 L1 (`...SPECFINAL-v3-DRAFT...`)
  + v3 L3-L5 inserted version note (3 lines) + v3 L2/L6 blanks.
- Net: +4 lines. v2 L2..L326 → v3 L6..L330 (shift +4).

Edit 1 — Slip 2, rest-255 + u32-replaces-extra (S3.10):
- v2 L327 (`extra=*cur++, extra==255 -> u32le (cursor+=4),
  return escape+extra.`) → v3 L331-L332 (`extra=*cur++, extra==255
  -> u32le REPLACES extra (cursor+=4),` / `return escape+u32 (ff case).`).
- v2 L328 (`Escapes: ... Value 255 -> 5B`) → v3 L333-L334
  (`Escapes: ... Rest 255` / `(value=escape+255) -> 5B
  (`ff ff 00 00 00` = ff + u32le 255).`).

Edit 2 — Slip 1, lit_run=lit (S3.10):
- v2 L329 (`` (`ff ff 00 00 00`). lit_run = lit-1 (first-byte pre-emit;``)
  → v3 L335 (`lit_run = lit (decoded lit value; pre-emit counted
  in total;`). The 5B-bytes parenthetical moved into v3 L334 (Slip 2).
- v2 L330 total formula (`total=(first?1:0)+sum lit_run+sum ml==ds)...`)
  UNCHANGED → v3 L336. v2 L331-L332 UNCHANGED → v3 L337-L338.

Hunk shape: v2 L327-329 (3 lines) → v3 L331-335 (5 lines), net +2.
Combined with header +4: v2 L330..L1222 → v3 L336..L1228 (shift +6).

## Shift rules (summary)

| v2 range | v3 range | shift |
|----------|----------|-------|
| L1 (title) | L1 (retitled) | in place |
| L2..L326 | +4 | header +4 |
| L327..L329 | L331..L335 | hunk 3→5 |
| L330..L1222 | +6 | header +4, hunk +2 |

## Section-header table (all later sections)

v2 line → v3 line. Headers at/before S3.10 body: +4. S3.11 onward: +6.

| Section | v2 | v3 |
|---------|----|----|
| S1 (§) | 19 | 23 |
| S1.1 | 21 | 25 |
| S1.2 | 32 | 36 |
| S1.3 | 45 | 49 |
| S1.4 | 57 | 61 |
| S1.5 | 65 | 69 |
| S1.6 | 75 | 79 |
| S1.7 | 82 | 86 |
| S1.8 | 92 | 96 |
| S2 (§) | 107 | 111 |
| S2.1 | 109 | 113 |
| S2.2 | 116 | 120 |
| S2.3 | 124 | 128 |
| S2.4 | 135 | 139 |
| S2.5 | 148 | 152 |
| S2.6 | 168 | 172 |
| S2.7 | 177 | 181 |
| S2.8 | 184 | 188 |
| S2.9 | 194 | 198 |
| S3 (§) | 204 | 208 |
| S3.1 | 206 | 210 |
| S3.2 | 213 | 217 |
| S3.3 | 223 | 227 |
| S3.4 | 246 | 250 |
| S3.5 | 255 | 259 |
| S3.6 | 263 | 267 |
| S3.7 | 272 | 276 |
| S3.8 | 285 | 289 |
| S3.9 | 304 | 308 |
| S3.10 | 325 | 329 |
| S3.11 | 346 | 352 |
| S3.12 | 367 | 373 |
| S3.13 | 375 | 381 |
| S4 (§) | 384 | 390 |
| S4.1 | 386 | 392 |
| S4.2 | 399 | 405 |
| S4.3 | 416 | 422 |
| S4.4 | 450 | 456 |
| S4.5 | 467 | 473 |
| S4.6 | 477 | 483 |
| S4.7 | 485 | 491 |
| S4.8 | 493 | 499 |
| S5 (§) | 501 | 507 |
| S5.1 | 503 | 509 |
| S5.2 | 510 | 516 |
| S5.3 | 518 | 524 |
| S5.4 | 539 | 545 |
| S5.5 | 569 | 575 |
| S5.6 | 583 | 589 |
| S5.7 | 600 | 606 |
| S5.8 | 646 | 652 |
| S5.9 | 708 | 714 |
| S6 (§) | 718 | 724 |
| S6.1 | 720 | 726 |
| S6.2 | 728 | 734 |
| S6.3 | 736 | 742 |
| S6.4 | 745 | 751 |
| S6.5 | 752 | 758 |
| S6.6 | 776 | 782 |
| S6.7 | 787 | 793 |
| S7 (§) | 795 | 801 |
| S7.1 | 797 | 803 |
| S7.2 | 804 | 810 |
| S7.3 | 814 | 820 |
| S7.4 | 829 | 835 |
| App A | 843 | 849 |
| App B | 904 | 910 |
| App C | 947 | 953 |
| App D | 986 | 992 |
| App E | 1025 | 1031 |
| §G (§) | 1147 | 1153 |
| §G-1 | 1155 | 1161 |
| §G-2 | 1170 | 1176 |
| §G-3 | 1185 | 1191 |
| §G-4 | 1199 | 1205 |

## Verification record

- `diff -U3 SPECFINAL-v2.md SPECFINAL-v3-DRAFT.md` → 2 hunks ONLY:
  hunk 1 `@@ -1,5 +1,9 @@` (header, -1/+5); hunk 2 `@@ -324,9 +328,11 @@`
  (S3.10, -3/+5). No --stat on BSD diff; line counts: v2 1222,
  v3 1228 (+10/-4 = +6 net). All non-hunk lines byte-identical.
- v2 untouched (read-only this run; no edit tool touched it).

## Gaps (carried from SPECAMEND-R1 §Gaps + A56)

1. Decoder/testlane S3.10 cites — walled, parent audit owed.
2. Non-u33/u35 packer arms — unwalled (u18/u19 clean per GAPLOG).
3. S3.13 full text — unwalled; L333 cross-cite stands, parent re-confirms.
4. Evidence CRs — proof basis = Q15 filed goldens, not CR re-reads.
5. L337-338 (`implement escape+extra`) kept verbatim — reads with
   extra:=u32 on ff; optional spell-out deferred (zero-byte-change
   preferred for hunk-minimality).
