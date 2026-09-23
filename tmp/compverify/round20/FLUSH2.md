# COMPVERIFY-R20 FLUSH2 — unit + durability + B2 (M36)

## Unit gate: GREEN first-hand, 933/0 EXACT
`make unit` exit 0 (unit-make.log). 933 PASS / 0 FAIL, per-binary
EXACTLY R19/M36-T4 baseline:
64/84/4/18/18/3/7/47/17/16/9/55/91/8/27/42/12/18/19/15/18/16/
24/21/25/20/21/18/19/8/20/17/5/127 (34/34 binaries).
m24-u6q-dec 19/0 + m26-shaper12b-veto 24/0 re-pinned values present.
m30-shaper12cd 21/0 + veto 18/0 green (R12CD unit-carry).
m31-b1-len 19/0 + q1-gate 20/0 + q1-skip 17/0 green (B1/Q1 pins hold).

## TC2 durability: 0-flip on certain pin + 216 valid (TC2-R20.txt)
- FLIP n31 [A14,X2,B14,Y1] x3: 31B tag01 ds==n bo==fo==20 modes
  0x00 tokc3 lenc3 litc5 distc0 — EXACT vs R19/M35. PINSEL-ident,
  determ, e00-RAW-SELF all True. PASS.
- Proxy sweep 216 (own L1-4 x R1..9 x 2 trail-bytes x 3 sels):
  162 COMP + 54 RAW emissions, ALL framing-valid + SELF-exact,
  0 mixed-tag, 0 failures. L1/L2/L3 all-COMP (litc 5/7/9), L4
  all-RAW (litc-veto side) — litc<=10 mechanism live, boundary at
  LIVE level on these proxies (R19's R-varying matrix is a different
  live family; proxies are mechanism re-proof, NOT byte-replay).
- Veto proxies 5x3: V-multi/V-adj/V-tier2 RAW n+6; V-R10 COMP 32B,
  V-blocked COMP 30B (directions INFO — proxy inputs, not R19 bytes).
  All SELF-exact + pinsel + determ + e00.
- Term legs re-measured (FLIP-live + Y*R, all SELF-exact + PINSEL):
  R1 tok-tail 0x40 (31B), R2 0x80 (32B, litc 6), R3 0x40, R5 0x42,
  R9 0x46 (31B) — R>=3 tail = 0x40+(R-3) on THIS live family (INFO;
  R19's 0xC0 note is D-family; no pin contradicts).
- D1-D5 goldens: INPUT-GAP (GAPLOG-u32 out of wall); carried via
  FLIP-exact + enc-frozen + unit + M35-T5 second-hand sizes.

## B2: REFUTE — over-long-5B REFUSES on M36 (B2-R20.txt)
- Replicas 0/9 ACCEPT (FLIP/u19n24/L2R5 x e01/e05/e09, native-u):
  all rc=10. Forge framing-validated (35B parses clean, twin ==
  native rebuild ACCEPTS byte-exact) — the refuse is real dec
  behavior, not a forge bug. Forge format matches S3.10 spec
  example (FF + u32le) + R19 text method.
- Twins FLIP-pos0 u=0..27+254: 25/29 agree (0 accept + 25
  both-refuse) + 4 DIVERGE (u=2,3,4,18: 1B-twin ACCEPTS,
  over-long REFUSES). R19-M35: 13/13 agree (3 accept + 10 refuse).
- NAME: B2-OVERLONG-REFUSE (M36). C19 decode-through accept-path
  DEAD on M36 port-side (first-hand). M35-side accept is
  second-hand here (R19 record); first-hand M35 replay
  wall-blocked (R19 bin-freeze forbidden, port edit forbidden).
  No intent to re-gate over-long in M36-T1 (Q1/B1 hunks only).
  Oracle-accepts second-hand via M35-T5 (12/12 byte-exact) — if
  it stands, these are NEW ZA rows (P0-class). Lane adjudication owed.
- B1 trio HOLDS: base L=96 accept-exact 100B; lo-1 (95) + hi+1
  (125) refuse; edge 94..131 accepts ONLY 96 — IDENTICAL to
  R19/M35 port-side (u6x H2/HUNK-B do not fire on z100-shape).
- P0 legs: trunc/badEND/garbage refuse; run22/u19n24/flip spots
  SELF-exact. No fail-open anywhere.

## Freeze/TRAIL/R12CD/TC1 durability: 0-flip (DURABLE-R20.txt)
- Freeze 13/13 sizes EXACT + SELF + determ: run22 23 x3, altAB23
  24, u19n24 25 x2, u28n39 32, AABA100 28, p9n100 38 x2, o53 53
  (walk), o79 79 (walk, blk1 ds=16385), sliver16394 41 (walk).
- enc0 = `ff` 1B x4 sels (S2.7 ✓; DURABLE probe's enc0 "FAIL" is
  a probe-parse artifact — bare-END unhandled by parse_single,
  bytes correct). enc1 7B RAW x2 + SELF. (dec(ff) rc=10 INFO,
  pre-existing edge, lane-owned question.)
- CLI invalid 5/5 rc10 (e02/e0f/bare-1/bare-0/dec-e02).
- T0 28B x3 + PINSEL-ident + SELF (R19 leg re-proven).
- A30+R ladder 25/26/28/29/30/31/32/33/34 EXACT (incl R3 26→28
  jump). RUN22+R1 RAW29 + N24+R1 RAW31 (TIER holds).
- R12CD proxies: A30G5 28B x3 COMP (= R19 size!); lead3 32B x3
  COMP, REM9-r8/r9 27B x3 COMP (sizes differ from R19's 28B —
  proxy-input guesses, directions COMP both, INFO). All SELF-exact.
- TC1 proxies 30B COMP x6 SELF-exact (u30-path live).

Next: u6x-acceptance analysis (wall-blocked legs) + primes + ledger.
