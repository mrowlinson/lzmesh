# QUERYPROBE-Q12 ANSWERS — CC-VS-ORACLE (first-hand, oracle live)

VERDICT (FINAL): **CC-vs-oracle CLOSED — port==oracle on all 19 vectors.**
CC leg 14/14 agree (L1 6/6 ACC-exact, L2 3/3 pairs ACC w/ byte-exact outputs,
L3 pair both-REF); frozen leg 3/3 REF + pair-direction agree. P-CC-ACCEPT HOLDS;
u6z-H1 (form-gate predicts CC-refuse) REFUTED. Oracle gate = count/form-consistency
(lenc vs actual len bytes), NOT pure minimality. R12 gap-ii + u6z gap-i closed.

## Method
- Own rig `oq12` (own transcription of q8 oq8; `<compression.h>` 0xE0x only).
  Smoke: enc "test" e05 -> 10B `000400000074657374ff` == R12 pin EXACT.
- Vectors: u6z vec-r19 as-is (same-task inputs); framing-validated pre-probe
  (tag01/ds/bo/fo/footer/`ff`, len==lenc for CC).
- Encs UNCOUNTED (Q8 rule); decodes COUNTED, cap = rawlen+1024 (Q8-matching).
  x3 = 3 independent dec invocations (decode sel-independent per R12 one-decoder;
  L0 proves natives sel-identical e01=e05=e09).
- Port leg CARRIED from u6z (allowed, both trees); zero port/oracle-enc contact
  beyond own rig. No commits. No forbidden contact.

## L0 — native enc validation (uncounted, S1.6 first-hand re-proof)
| vec | nat | e01/e05/e09 vs u6z .bin | sel-identical |
| r000 D1 | 31B | rc0+ID x3 | yes |
| r001 D2 | 32B | rc0+ID x3 | yes |
| r002 D3 | 36B | rc0+ID x3 | yes |
| r003 D4 | 37B | rc0+ID x3 | yes |
| r004 D5 | 33B | rc0+ID x3 | yes |
| r005 FLIP | 31B | rc0+ID x3 | yes |
6/6 byte-identical across sels AND vs u6z vecs. Oracle enc == frozen enc.

## L1 — CC replicas (count-consistent lenc+=4), oracle verdicts x3
| vec | shape | clen | lenc | oracle (rc/out) | exact==raw? |
| r006 | D1 u=20 | 35B | 7 | ACC 3/3 (45B x3) | EXACT 3/3 |
| r007 | D2 u=20 | 36B | 7 | ACC 3/3 (46B x3) | EXACT 3/3 |
| r008 | D3 u=10 | 40B | 8 | ACC 3/3 (47B x3) | EXACT 3/3 |
| r009 | D4 u=20 | 41B | 8 | ACC 3/3 (68B x3) | EXACT 3/3 |
| r010 | D5 u=20 | 37B | 7 | ACC 3/3 (65B x3) | EXACT 3/3 |
| r011 | FLIP u=4 | 35B | 7 | ACC 3/3 (31B x3) | EXACT 3/3 |
Raw hex (full, first-hand from q12_L1.json):
- r006: `012d00000018001800415858425907c740ff14000000000200000300070005000000ff`
- r007: `012e0000001900190041585842595a07c780ff14000000000200000300070006000000ff`
- r008: `012f0000001d001d0041585842595a57565507c7c0ff0a000000000a0200000300080009000000ff`
- r009: `01440000001e001e005041585842606162636447c7c0ff140000000014020000030008000a000000ff`
- r010: `01410000001a001a005858415959425a87c740ff14000000001400000300070007000000ff`
- r011: `011f00000018001800415858425907c740ff04000000000400000300070005000000ff`
Port-carried (u6z): 6/6 ACC exact both trees. **port==oracle: AGREE 6/6.**

## L2 — CC twins u=18/19/20 accept-pairs (D1 base, rawlen 45), oracle x3
| vec | shape | clen | lenc | oracle (rc/out) | exact==D1raw? |
| r032 | 1B u=18 | 31B | 3 | ACC 3/3 (45B x3) | INEXACT 3/3 |
| r033 | OL u=18 | 35B | 7 | ACC 3/3 (45B x3) | INEXACT 3/3 |
| r034 | 1B u=19 | 31B | 3 | ACC 3/3 (45B x3) | INEXACT 3/3 |
| r035 | OL u=19 | 35B | 7 | ACC 3/3 (45B x3) | INEXACT 3/3 |
| r036 | 1B u=20 | 31B | 3 | ACC 3/3 (45B x3) | EXACT 3/3 (==D1) |
| r037 | OL u=20 | 35B | 7 | ACC 3/3 (45B x3) | EXACT 3/3 (==D1) |
Raw hex:
- r032: `012d00000014001400415858425907c74012000200000300030005000000ff`
- r033: `012d00000018001800415858425907c740ff12000000000200000300070005000000ff`
- r034: `012d00000014001400415858425907c74013000200000300030005000000ff`
- r035: `012d00000018001800415858425907c740ff13000000000200000300070005000000ff`
- r036: `012d00000014001400415858425907c74014000200000300030005000000ff`
- r037: `012d00000018001800415858425907c740ff14000000000200000300070005000000ff`
Oracle 1B-out==OL-out within every pair (u18 sha342390e0fd00, u19 sha994caa6f2777,
u20 sha49e3aed362ab == D1 raw). Port-carried (u6z): 3/3 pairs ACC 45B, u20==D1-exact.
**Byte-compare vs u6z port outputs (or19.32-37.bin): oracle==port 6/6 incl inexact.**

## L3 — CC twins u=2 refuse-control pair, oracle x3
| vec | shape | clen | lenc | oracle (rc/out) |
| r022 | 1B u=2 | 31B | 3 | REF 3/3 (rc10, empty) |
| r023 | OL u=2 | 35B | 7 | REF 3/3 (rc10, empty) |
Raw hex:
- r022: `012d00000014001400415858425907c74002000200000300030005000000ff`
- r023: `012d00000018001800415858425907c740ff02000000000200000300070005000000ff`
Port-carried (u6z): pair both-REF (one of the 10). **port==oracle: AGREE both-refuse.**
Note: 1B u=2 is minimal form yet refuses both sides (shape-structural, value lane).

## L4 — frozen-mirror controls (lenc FROZEN, len!=lenc), oracle x3
| vec | shape | clen | lenc | lenok | oracle (rc/out) |
| r012 | FZ-rep D1/u20 | 35B | 3 | FALSE | REF 3/3 (rc10, empty) |
| r017 | FZ-rep FLIP/u4 | 35B | 3 | FALSE | REF 3/3 (rc10, empty) |
| r063 | FZ-twinOL u20 | 35B | 3 | FALSE | REF 3/3 (rc10, empty) |
Raw hex:
- r012: `012d00000018001800415858425907c740ff14000000000200000300030005000000ff`
- r017: `011f00000018001800415858425907c740ff04000000000400000300030005000000ff`
- r063: `012d00000018001800415858425907c740ff14000000000200000300030005000000ff`
Cross-checks: r017 == Q8 FLIP-rep e05 bytes EXACT (Q8 record) -> REF consistent w/ Q8 30/30.
r012 == r063 byte-identical (same D1+OL20+lenc3 forge) -> 6 legs same verdict, consistent.
Port-carried (u6z): FZ-reps 0/6 REF; FZ-twinOL u20 REF (pair-diverge side). **AGREE.**
FZ pair u=20 on oracle: 1B ACC via r062==r036 byte-identity (cmp-proven) + OL REF (r063)
= DIVERGE, same direction as port-carried. No extra decodes spent.

## L5 — native controls, oracle x1
| vec | shape | oracle | exact? |
| r000 D1 31B | native | ACC rc0/45B | EXACT |
| r005 FLIP 31B | native | ACC rc0/31B | EXACT |

## Arbitration (CC-vs-oracle: CLOSED)
- CC==ACCEPT? CONDITIONAL-YES: CC vectors ACC exactly where port ACC (L1 6/6 exact,
  L2 u18/19/20 pairs) and REF exactly where port REF (L3 u2 pair, structural).
  **Verdict-level port==oracle: 14/14 CC vectors AGREE** (12 ACC-side with matching
  exact/inexact shape + 2 REF).
- frozen-mirror==REFUSE? YES: 3/3 REF x3 (9/9 legs), incl Q8-byte-exact r017.
- port==oracle both legs? CC leg AGREE 14/14 (L2 byte-exact 6/6 incl inexact outputs);
  frozen leg AGREE 3/3 + pair-direction agree on u20. **Three-way (Q8+R12+Q12): full.**
- Mechanism: r006 vs r012 (and r011 vs r017) differ ONLY in lenc (7 vs 3) -> oracle
  ACC vs REF. Gate = count/form-consistency (footer lenc vs actual len bytes), NOT
  pure minimality. Q8 §c "form gate" REFINED: frozen-count is what refuses; CC passes.
  u6z-H1 (predict oracle-refuse on CC) REFUTED; P-CC-ACCEPT (brief) HOLDS on L1/L2.
- S3.10 MUST-accept: HOLDS for CC over-long on oracle (value-preserving + counts match).
  S4.4: no clamp leg here (all vectors ds-exact, no overhang).
- P0 still DEAD (no oracle-ACC/port-REF pair anywhere; all CC-ACC pairs are port-ACC).

## Budget / hygiene (FINAL)
Oracle decodes: 53/60 (L1 18 + L2 18 + L3 6 + L4 9 + L5 2). 0 crash, 0 nondet
(51/51 triplicates identical + 2 singles). Encs ~20 uncounted (Q8 rule).
Logs: q12_L0.json, q12_L1.json, q12_L2.json, q12_L3.json, q12_L4.json, q12_L5.json
(full bytes + outputs + rc). Rig: oq12.c/oq12, probe_q12.py. No commits. No forbidden contact.

## Gaps (owed, not divergences)
(i) 9 remaining CC twin pairs (u=0,1,7,8,14,16,21,27,254) unprobed (budget) — predict
agree-per-R19-record (both-refuse), spot-checkable; (ii) FZ-twin1B u20 covered by
byte-identity, not direct decode; (iii) CC floors u=255/256/300 unprobed (Q8 §d: u255
minimal-5B trivially accept; port refuses structural — a PREDICTED diverge, needs leg
if G16 scope includes floors); (iv) port leg carried second-hand from u6z (wall).
