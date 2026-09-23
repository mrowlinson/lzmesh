# QUERYPROBE-Q13 ANSWERS — FLOORS-SCOPE (first-hand, oracle live)

VERDICT (FINAL): **floors port==oracle 3/3 AGREE-both-REF — predicted DIVERGE REFUTED.**
Oracle REF 9/9 on CC floors u255/256/300 (count-consistent, S3.10-minimal forms);
port REF x3 structural (u6z, carried). Q12 gap-iii ("PREDICTED diverge") CLOSED
as AGREE. Scope consequence: NO new P1 row; floors leg supports
G16-unqualified-GREEN (ruling moot — either scope verdict, port==oracle).

## Method
- Own rig `oq13` (own transcription of oq12; `<compression.h>` 0xE0x only).
  Build: `cc -O2 -Wall -Wextra -o oq13 oq13.c -lcompression`, zero warnings.
  Smoke: enc "test" e05 -> 10B `000400000074657374ff` == R12 pin EXACT (uncounted).
- Vectors INLINE in probe_q13.py (no vec reads — wall). Floors = Q12 r037
  OL-twin container with len-region match encoding swapped to ff+u32le(u)
  (S3.10 minimal multi-byte form); lenc=7 count-consistent.
  Framing-validated pre-probe (tag01/ds/bo/fo/footer/`ff`, len==lenc for CC).
- Decodes COUNTED, cap = 45+1024 = 1069 all vectors (D1-base rawlen 45).
  x3 = 3 independent dec invocations (Q8/Q12 method).
- Port leg CARRIED from u6z both-trees record (GAPLOG: floors refuse x3
  structural; CC u20 ACC; FZ REF; lane+M36 redrive out of wall, lanes
  forbidden; Q12 precedent).

## F1 — floor u=255 (len=`ffff0000000002`, lenc=7, lenok TRUE)
| leg | rc | out |
| 1 | 10 | empty |
| 2 | 10 | empty |
| 3 | 10 | empty |
Raw hex: `012d00000018001800415858425907c740ffff000000000200000300070005000000ff`
Oracle REF 3/3. Port-carried: REF structural. **AGREE both-refuse.**

## F2 — floor u=256 (len=`ff000100000002`, lenc=7, lenok TRUE)
| leg | rc | out |
| 1 | 10 | empty |
| 2 | 10 | empty |
| 3 | 10 | empty |
Raw hex: `012d00000018001800415858425907c740ff00010000000200000300070005000000ff`
Oracle REF 3/3. Port-carried: REF structural. **AGREE both-refuse.**

## F3 — floor u=300 (len=`ff2c0100000002`, lenc=7, lenok TRUE)
| leg | rc | out |
| 1 | 10 | empty |
| 2 | 10 | empty |
| 3 | 10 | empty |
Raw hex: `012d00000018001800415858425907c740ff2c010000000200000300070005000000ff`
Oracle REF 3/3. Port-carried: REF structural. **AGREE both-refuse.**

## C1 — control CC u20 OL (=r037 bytes EXACT)
Oracle ACC 3/3, 45B x3, sha `49e3aed362ab64a0` x3 == Q12 u20==D1-exact record
(`49e3aed362ab...`, Q12-ANSWERS L2). Port-carried: ACC exact. **AGREE.**
Rig + method validated end-to-end (byte-identical input, hash-identical output).

## C2 — control frozen-mirror (=r012 bytes EXACT, lenc=3, lenok FALSE)
Oracle REF 3/3 (rc10, empty). Port-carried: REF. **AGREE.**
Refuse-end pinned; floor REF is not a rig artifact (C1 ACC on same rig/session).

## Arbitration (floors-scope: CLOSED empirically)
- Predicted oracle-ACC (Q12 gap-iii "minimal-5B trivially accept") REFUTED 9/9:
  oracle refuses floor-magnitude matches despite count-consistency. Oracle gate
  at floors = value-magnitude/shape rule, NOT pure count-consistency (cf Q12 L3
  INFO: 1B-u2 minimal-form both-refuse — same class of structural refuse).
- R26 floors-scope-ruling: ANSWERED empirically — no scope in which port/oracle
  differ on floors (both refuse all probed floor shapes). No new P1 row owed.
  G16 floors qualifier leg GREEN either way (unqualified-GREEN supported).
- S3.10 MUST-accept: floors do NOT extend it (both sides refuse; S3.10 covers
  value-preserving count-matching accepts, floors are neither side's accept).
- S4.4: no clamp leg observed (no ACC anywhere on floors; clamp path untested
  at floor magnitudes — INFO, not a gap).

## Budget / hygiene (FINAL)
Oracle decodes: 15/15 (F1 3 + F2 3 + F3 3 + C1 3 + C2 3). 0 crash, 0 nondet
(15/15 triplicates identical: 12x REF-empty + 3x ACC-45B-hash-identical).
Encs: 1 smoke uncounted (Q8 rule). Logs: q13_F1/F2/F3/C1/C2.json (full bytes +
outputs + rc). Rig: oq13.c/oq13, probe_q13.py. Request: Q13-REQUEST.md.
No commits. No forbidden contact.

## Gaps (owed, not divergences)
(i) Floor forges are method-replicas (u6z vec-r19 out of wall), not byte-reuse —
same container + count-consistent method; u6z floor bytes unseen, shape-analog
risk noted. (ii) 1B-form floors (`ff`-led 3B len) unforged — codec-overreads
footer, different vector class. (iii) Port leg carried second-hand (wall).
(iv) Clamp-at-floors path (S4.4 ACC direction) unobserved both sides.
