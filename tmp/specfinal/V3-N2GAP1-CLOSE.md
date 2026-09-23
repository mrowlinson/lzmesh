# V3-N2GAP1-CLOSE — testlane S3.10 pins vs SPECFINAL-v3 (N2-GAP-1)

Date: 2026-09-17. Lane: testlane auditor. Wall: v3 S3.10 + audit + tests/ (READ-ONLY) + MAILBOX tail.
Closes N2-GAP-1 (V3-N2N3-AUDIT.md N2 verdict HOLD item). No source edits. No commits.

Spec anchor: v3 S3.10 (L329-346). Slip-1: `lit_run = lit`.
Slip-2: `extra==255 -> u32le REPLACES extra, return escape+u32`;
Rest 255 (`value=escape+255`) -> 5B. Escapes lit 3 / rep 7 / new 31.

## Pins checked (7 claims)

| # | v3 claim | Test pin | Verdict |
|---|----------|----------|---------|
| P1 | u32 REPLACES extra, `escape+u32` | m23_match_wrap: mc=MAX-2 (extra=MAX-9) clamp-ACCEPT vs mc=MAX-1 (extra=MAX-8) REFUSE (L195/221-226). Exact top-edge arithmetic; `+255+u32` would refuse both. | MATCH (strong, discriminating) |
| P2 | Rest 255 -> 5B; 254 -> 1B | m24_u6q_dec twin ladders: match u8/u254 1B+5B ACCEPT, u255 5B ACCEPT (ds265=1+7+255+2); lit u16/u254 twins (ds258=1+3+254), u255 5B (ds259). m19_c21 rows mc261-max1B (extra 254) / mc262-ffu32 (extra 255); forge `lb=(extra<=254)?1:5` (L76). Absolute-255 reading (flip at value 255) refuted by mc261-1B + lit257-1B accepts. | MATCH (strong, discriminating) |
| P3 | Escapes 3 / 7 / 31 | P2 ladders pin esc3 (lit) + esc7 (match) via exact ds sums; m16_shapep_eb4 N35 pin: `7f`+`00` -> mc31 ml33, 25B (L125-150) pins esc31+extra add. | MATCH |
| P4 | `lit_run=lit`; total=(first?1:0)+sum lit_run+sum ml==ds | m19_m12: first extra=ds-4 (1+extra+3=ds), later extra=ds-3 (L7/299). m19_c21 accept controls (lit0->0). m24/m31 exact-fill twins assert ds sums literally. Headers spell `lit_run=extra+3` = same relation (lit=extra+3), NOT v2 `lit-1`. | MATCH |
| P5 | 5B byte form `ff`+u32LE iff extra==255 | Forges in m19c21/m21/m23/m24/m31 write 0xFF+u32LE; m19_m12 `check_l0_block` asserts ff+u32LE form + exact extra per block (o79 family, L60-106). | MATCH |
| P6 | Worked S3.13 `07`+`ff f6 ff ff 00` -> mc16777213 | m21_wrap_split P6: tok 0x07 + ff + u32le(16777206) [= bytes `f6 ff ff 00`] -> mc 7+16777206=16777213, clamp-ACCEPT 18x'E' (L173-175). Byte form EXACT. (Exact-value discrimination rides P1 MAX-edge pins; P6 asserts via clamp-accept.) | MATCH (form exact) |
| P7 | N263/264/265 ladder; run64 `07`+`36`; N34 `74`; rep7esc `c7`+`41 01 01`; N200p3 `bf`+`a4` | test_comp_roundtrip header cites ladder+run64 but pins are outlen SIZES only (265->27B, 264->27/23 long/short; L237-242) — both v2/v3 readings agree there, non-discriminating. N34/rep7esc/N200p3: ZERO hits in tests/. Battery dir: zero S3.10 pins (corpus axis only). | GAP (minor, non-normative vectors) |

Over-long note: m24 header documents M35 flip (5B u<=254 now ACCEPTs, oracle 12/12) —
consistent with v3 (no over-long clause; audit N2-2 fail-open correct). MATCH.

## N2 verdict: CLOSE

All NORMATIVE S3.10 pins (Slip-1, Slip-2 incl. REPLACE + rest boundary + byte form,
all three escapes) are pinned in the testlane and MATCH v3 text; two pins (P1/P2)
discriminate v3 against the v2 misreadings. Code leg already MATCH per audit N2-1/N2-3.

Residuals (non-blocking, same class as audit N2-NIT / OBS-N3-1):
- R1 (test-hardening): byte-pin run64 `07`+`36`, N34 `74`, rep7esc `c7`+`41 01 01`,
  N200p3 `bf`+`a4`, N263/264/265 lenbyte ladder. Illustrative vectors only; no
  normative rule rides them.
- R2 (doc lane): test headers cite "SPEC-v2" throughout; re-pin cites to v3 at
  adoption (values already v3; cites stale, zero behavior risk).

## Gaps / never-cites HERE

- Behavioral re-proof of S3.13 vector on port binary: P6 IS the behavioral pin
  (accept + fill); exact-mc assertion rides m23 MAX-edge pins. Nothing further owed.
- Never cite: v3-adopted / v2-superseded / SPECAMEND-closed / spec-final-closed /
  GREEN / P0-closed (N1/N4/N5 still owed elsewhere; guards per ADOPT §4 ride R56/R31).
