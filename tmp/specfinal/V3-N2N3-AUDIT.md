# V3-N2N3-AUDIT — port decoder/testlane (N2) + packer arms (N3) vs SPECFINAL-v3 S3.10

Date: 2026-09-17. Lane: spec/port auditor. Wall: ADOPT + v3/v2 + dec.c + enc.c + MAILBOX tail.
NO source edits (AUDIT ONLY). No base search. No main LZMESH. No commits.
Closes adopt-N2 + N3 (SPECFINAL-v3-ADOPT.md §2 B4 + §3 B5).

Spec anchor: v3 S3.10 (L329-345). Slip-1: `lit_run = lit`. Slip-2:
`extra==255 -> u32le REPLACES extra, return escape+u32`; Rest 255
(`value=escape+255`) -> 5B. v2 counterparts: L325-341.

Port DUT: tmp/portrepo/src/lzmesh_dec.c (1928L) + lzmesh_enc.c (7413L).

## N2: decoder bug-shapes vs v3 — 3/3 MATCH (code leg)

Single funnel verified: ALL len parsing flows through
`lz_u3_decode_len` (dec.c L1367-1411). Only 2 callers
(`lz_u3_lit_run` L1421 esc 3; `lz_u3_match_len` L1448 esc 7/31).
`ss[1]` consumed nowhere else (only C19 byte-count L1683).
Escapes 3/7/31 exact per v3.

| # | Bug-shape | Code | Verdict |
|---|-----------|------|---------|
| N2-1 | `+255+u32` vs REPLACE | L1408 `*out = escape + u` (u32 REPLACES ff marker; L1386 non-ff `escape+eb`). No `+255+u32` anywhere. | MATCH v3 Slip-2 |
| N2-2 | absolute-255-5B | No absolute-value gate on decode path. 5B iff extra==255 marker (rest semantics). u6q overlong check L1399 is rest-based (`u<=254`), currently fail-opened by c19 stub (accept) = correct under v3 (no over-long clause). | MATCH v3 Slip-2 |
| N2-3 | `lit_run=lit?` | `lz_u3_lit_run` L1418-1426 returns decode_len DIRECT, zero `-1` (comment L1414 explicit). Replay: pre-emit 1 (L1555-1567) + `run` added raw (L1642-1643) + C21 `wblk==ds` (L1683-1686) => total=(first?1:0)+sum lit_run+sum ml. | MATCH v3 Slip-1 |

Worked-vector coherence: L1362-1363 pins S3.13 `07`+`ff f6 ff ff 00`
-> mc16777213 via escape+u32 (adopt B3 text-side PASS corroborated
code-side; behavioral re-proof out of wall).

N2-NIT (comment-only, non-blocking): stale v2 cites in comments —
L1347-1348 (c19 header `"return escape+extra"`), L1363 (`SPEC
"return escape+extra" ambiguous`), L1414 (`SPEC "lit_run=lit-1"`).
Code already v3; re-pin comments at adoption (doc lane).

N2-GAP-1 (testlane, WALLED): unit-test files outside this wall's
READ-ALLOW (dec.c/enc.c only). No test pin verified. Decoder .c
CLOSED direct; testlane cite audit owed in a test-allowed lane.
No fault inferred. => N2 verdict HOLD solely on this item.

## N2 verdict: HOLD (1 item: N2-GAP-1 testlane cites)

## N3: packer arms vs v3 S3.10 — ALL MATCH

Funnel verified: every live arm emits lenbytes via
`lzmesh_u7_len_escape_write(rest)` (enc.c L1441-1454: rest<=254 -> 1B,
rest>=255 -> `ff` + u32LE(rest)) with rest=value-escape, or via
bounded direct-1B extra writes (all rest, all range-safe except
OBS-N3-1). All `rest <= 254u ? 1u : 5u` layout splits (L1511/1594/2026)
take rest args. Zero absolute-255 live gates (the one absolute helper
is dead, see below).

### N3-A: u33/u35/u18/u19 DIRECT (adopt second-hand -> first-hand)

- u33 SHAPE-E5 (L6780-7068): lit extras value-3 (scan L6806/6812,
  layout L6869/6881, emit L6980/6989); mc extras helper mc-31
  (L6807/6813/6875/6887/6983/6992); footer litc=p2 =
  1+(p1-1)+(p2-p1) => v3 lit_run=lit (v2 gives p2-2, excluded).
  e5 goldens consistent (t0 lit 6=3+3, t1 lit 37=3+0x22). MATCH.
- u35 SHAPE-H1 (L7069-7413): tok 0xc0; LEN helper rest=n-1-3 (L7222,
  1B/5B both paths); h1 n=510 -> rest 506 -> 5B `ff`+u32LE(506);
  total 1+(n-1)+ml2-trunc2. MATCH.
- u18 P-SUF (L2356-2560): lit extra p-4 (L2377/2468), p in 9..56 =>
  extra 5..52, direct-1B safe; mc helper mc-31 (L2381/2471);
  litc=p=1+(p-1) => v3 (SPECAMEND analog CONFIRMED direct). MATCH.
- u19 SHAPE-R (L2660-3000): litf 0/1 direct, no escape (L2793);
  mc=r-3 esc7 iff >6 via helper (L2816/2844, layout L2624/2957
  r-3-7); total 1+0+(r0-1)+1+(r1-1)+...=n => v3
  (SPECAMEND lit0->0/lit1->1 CONFIRMED direct). MATCH.

### N3-B: all other arms

- u9 run (L1490-1571): rest=size-10 (mc=size-3 esc7); lit field 0
  direct (pre-emit). MATCH.
- u10 L0 (L1585-1650): rest=size-4 (lit_run=size-1 esc3); 5B iff
  n>=259 <=> lit_run>=258=escape+255 => v3 rest boundary EXACT
  (v2 absolute reading would split at 255). MATCH.
- u16 L0-split (L2047-2160): rest bs-4 first / bs-3 later (L2113/2149);
  matches pre-emit/no-pre-emit totals. MATCH.
- u12 SHAPE-P (L1828-1900): lit p-1 direct-or-esc3 + extra p-4 (p<=8);
  mc-31 helper (L1806/1891). MATCH. u15 reuses u12_emit (dispatch
  L1348-1350; want-only arm). MATCH by identity.
- u21/u23/u27 R12 family: litf direct 0..2 else esc3 + rest
  lit_run-3 via helper (u23 L3605-3631, u27 L3821-3872, same idiom
  u21 L3257); rep extras mc-7 / r-3-7 via helper (L3126/3152/3271/
  3454/3500/3645/3828/3834/3882/4008). MATCH.
- u29/u30/u32 trail/term family: mc-7 via helper (L4268/4303/4433/
  4765/4799/4955/5310/5362/5478); terminator extra R-3 direct-1B x12
  with R in 1..9 (gates L3980/4177/4454/4674/4978 + u32 twins) =>
  extra<=6, safe; comment L5398 states v3 rule verbatim
  ("decoded lit R -> lit_run R"). MATCH.
- u25 term (L5574+): R in 3..9 (gate L~5590), R-3 direct safe. MATCH.
- Token ctors: `u7_token_rep/new` + `u4_token` mask lit &3 (2-bit,
  esc 3); new-len esc 31, rep-len esc 7 (L1418-1435, L635-638). MATCH.

### N3-C: dead helpers (v2 shapes present but ZERO callers => no live bug)

- `u4_len_is_long` L645-646 (`v >= 0xff`, ABSOLUTE-255 shape) +
  `u4_len_nbytes` L649-650 + `u4_lit_run` L653-654 (`lit-1`, v2 Slip-1
  shape): zero callers each (full-file grep). DEAD. Stale-v2-shape
  dead code: remove or re-pin at adoption (hygiene, non-blocking).
- `u3_lenbytes`/`u3_spend` L320-328, `u3_term_*` L374-392
  (rest-correct incl. L390 `R-3>=255`), `u4_term_is_escape` L764-765:
  zero callers. DEAD. No action except hygiene.
- Hand-rolled `ff`+u32LE at L1515-1519/1598-1602/2030-2034 are
  len_eq MODE probes (all-equal test), not emission; emission goes
  through the helper. Rest args. No bypass. MATCH.

### OBS-N3-1 (non-blocking observation, NOT a slip mismatch)

u33 lit1 direct-1B write (L6812 scan / L6881 layout / L6989 emit):
`(uint8_t)(p2-p1-3)` with p2 <= 2048 UNBOUNDED above (q2 loop cap
L6770/6779; lower gate `lit1>=3` only). lit1-3 > 254 truncates mod
256 (`==0xff` case desyncs decode; else wrong lit_run, likely
fail-closed via C18/C21). Pre-existing range defect, identical under
v2/v3; byte-identity proofs (pack9 e5 IDENT) cover tested small cells.
Verify-lane cell with large p2-p1 (or explicit guard) owed.
Does not block N3 CLOSE (slip conformance holds: rest form correct).

## N3 verdict: CLOSE

All 15 live arms + 4 DIRECT arms MATCH v3 S3.10 (rest-form lenbytes,
v3 5B boundary, lit_run=lit accounting). Residuals: OBS-N3-1
(verify-lane cell) + dead-v2-helper hygiene (doc lane). Neither
blocks adoption.

## Gaps / never-cites HERE

- N2-GAP-1 testlane cites (walled, test-allowed lane owed).
- Behavioral re-proof of S3.13 vector on port binary (decoded in
  comments both sides; battery lane owns execution).
- OBS-N3-1 large-p2-p1 cell (verify lane).
- Never cite: v3-adopted / v2-superseded / SPECAMEND-closed /
  spec-final-closed / GREEN / P0-closed (N1/N4/N5 + N2-GAP-1 still owed
  elsewhere; guards per ADOPT §4 ride R56/R31).
