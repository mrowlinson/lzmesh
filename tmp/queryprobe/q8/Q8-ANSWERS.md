# QUERYPROBE-Q8 ANSWERS — B2-oracle arbitration (first-hand, oracle live)

VERDICT: **P1**. Oracle REFUSES over-long-5B on every probed shape (30/30 over-long legs refuse).
M36 port agrees with oracle. NO accept->refuse regression. **M35-T5 c19 "ORACLE ACCEPTS
byte-exact 12/12" record REFUTED first-hand — needs revision** (see §d).

## Method
- Own rig `oq8` (C11 + system `<compression.h>` only, alg 0xE0x). oracle_probe absent on PATH;
  sibling q-dirs off-limits, zero repo contact. Natives via oracle enc; forges = 1B->FF+u32le
  (+4 bo/fo), framing-validated pre-probe. R20 B2-R20.txt holds verdicts only, zero bytes —
  exact R20 bytes rebuilt from oracle natives (deterministic per S1.6) + R20 pins.
- FLIP base `"A"*14+"X"*2+"B"*14+"Y"` reproduces R20 §2 pin EXACT (31B tag01 ds31 bo=fo=20
  modes0 3/3/5/0, first-len 0x04 @byte17). Forge = 35B bo=fo=24, matches R20 §3 parse note EXACT.
- u19n24 base `"A"*12+"B"*12` reproduces M22 pin EXACT (25B ds24 bo=fo=14 modes0x40 2/2/2/0,
  len-REPEAT 0x02). Forge = 29B bo=fo=18.

## (a) Replicas: oracle verdicts (value-preserving over-long @ first-len)
| shape | sel | native | replica | oracle |
| FLIP u=04 | e01/e05/e09 | 31B ACC exact x3 | 35B | REF x3 |
| u19n24 u=02 | e01/e05/e09 | 25B ACC exact x3 | 29B | REF x3 |
| L2R5 u=02 raw44 | — | INPUT OUT-OF-WALL (def in R20 rig, forbidden) | n/a | n/a; n44 analog A18X2B22Y2 (nat32B ln0=08 ACC exact, ol36B u=08): REF |
Controls: 7/7 natives ACC byte-exact. Replica bytes e05:
- FLIP nat: `011f00000014001400415858425907c74004000400000300030005000000ff`
- FLIP rep: `011f00000018001800415858425907c740ff04000000000400000300030005000000ff` → REF
- u19 nat:  `01180000000e000e00414207470240000200020002000000ff`
- u19 rep:  `01180000001200120041420747ff0200000040000200020002000000ff` → REF

## (b) Twin pairs FLIP-pos0 (twin=1B subst, ol=FF+u32le), oracle verdicts, x3 sels identical
| u | twin (oracle) | ol (oracle) | oracle pair | port R20 |
| 2 | ACC INEXACT 31B (`4141…414158584242…42595959` = A12 X2 B14 Y3) | REF | DIVERGE | DIVERGE (same dir) |
| 3 | ACC INEXACT 31B (A13 X2 B13? Y2, see twins.json) | REF | DIVERGE | DIVERGE (same dir) |
| 4 | ACC EXACT (== native, control) | REF | DIVERGE | DIVERGE (same dir) |
| 18 | REF | REF | AGREE both-refuse | DIVERGE (port twin ACC) — FLAG §e |
Twin bytes e05: tw2 `…07c740020004…`, ol2 `…07c740ff020000000004…`, tw18 `…07c740120004…`
(full hex: twins.json). Agree-spots u=0,1,5,27,254 e05: oracle both-refuse 5/5, matches port.
Lit-pos value-preserving ol (FLIP len-pos1 u=00): REF. All 12 ol-halves + 6 replicas + lit + n44 = 20/20 value-or-changed ol REF; full-census ol legs incl spots: 30/30 REF, 0 ACC.

## (c) Arbitration
- S3.10 decode-through MUST-accept does NOT hold on oracle: value-preserving over-long (RAW lane
  FLIP u=04, REPEAT lane u19 u=02, lit-pos u=00, n44 u=08) ALL REFUSE despite identical symbol
  values + exact cursor end. Oracle gates minimality (form gate, value-independent).
- P0 requires oracle-accepted bytes that M36 refuses. Set is EMPTY on all reconstructions → P0 dead.
- P1: M36 (refuse) == oracle (refuse). c19 accept-ening was oracle-DIVERGENT (fail-open dir);
  u6x/M36 restored agreement. Mechanism lane-owned.

## (d) M35-T5 12/12 re-measure
Bases out-of-wall (transient probe rm'd, bytes never kept) → exact re-measure IMPOSSIBLE.
Shape-analogs contradict the record: match-u8 analog (n44 u=08 ol) REF vs claimed ACC; lit-pos
analog REF vs claimed ACC (lit u16/u254); u254-value native not found in hunt (zeros64/AABA100/
AB50/ABC100/run22/altAB35 extras: 36/00/3d/41/03/3c/0c/00); u254-short construction unguessable,
no probe; u255 floors = minimal-5B, trivially accept per S3.13 min2 (no probe needed).
Record stands REFUTED where testable (match-pos + lit-pos over-long), UNREPRODUCIBLE elsewhere.

## (e) FLAG (lane-owned, out of Q8 scope)
u=18 twin (minimal 1B form, value 18): port ACC (R20) vs oracle REF (3 sels + redrive).
Port LOOSER than oracle on minimal-form bytes — fail-open direction, opposite of P0. Also bounds
S4.4 C17 clamp: +14 overhang (ml 13→27) does NOT clamp on oracle here. Suggest (floor,cap) sweep.

## Budget / hygiene
Oracle decodes: 53/200 (replicas 12 + twins 24 + q8b 11 + q8c 6). 0 crash, 0 nondet
(redrive rep [10,10], tw18 [10,10]). Encs uncounted (~40). Logs: replicas.json, twins.json,
q8b.json, q8c.json (full bytes). No commits. No forbidden contact.
