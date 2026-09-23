# T5-RECORD-R1 — M35-T5 12/12 T4-split revision (record-only, ZERO decodes)

Role: testlane recorder. Closes R27 sole record-close gate to unqualified G16.
Wall: sibling ONLY. Bases: Q8/Q12/Q13-ANSWERS + R27-NOTES + PINSET-R12 + MAILBOX #55.
No commits. No forbidden contact.

## (0) Current record as-is (quotes)

- Q8-ANSWERS L4-5: `M35-T5 c19 "ORACLE ACCEPTS byte-exact 12/12" record REFUTED
  first-hand — needs revision (see §d).`
- Q8-ANSWERS §d (full): `Bases out-of-wall (transient probe rm'd, bytes never kept)
  → exact re-measure IMPOSSIBLE. Shape-analogs contradict the record: match-u8
  analog (n44 u=08 ol) REF vs claimed ACC; lit-pos analog REF vs claimed ACC
  (lit u16/u254); u254-value native not found in hunt (zeros64/AABA100/AB50/
  ABC100/run22/altAB35 extras: 36/00/3d/41/03/3c/0c/00); u254-short construction
  unguessable, no probe; u255 floors = minimal-5B, trivially accept per S3.13
  min2 (no probe needed). Record stands REFUTED where testable (match-pos +
  lit-pos over-long), UNREPRODUCIBLE elsewhere.`
- PINSET-R12 L224: `M35-T5 exact re-measure impossible (bases rm'd).`
- R27-NOTES G16: `(a) M35-T5 T4-split revision owed (record-only, ZERO decodes,
  bases unrecoverable — NOW the sole record-close gate to REMOVE alongside
  standing notes)`.
- MAILBOX #55 next-round 7: `M35-T5 revision (T4-split record-only ZERO decodes,
  bases unrecoverable; G16-REMOVE co-blocker)`.

## (a) REFUTED-testable legs (claimed ACC → first-hand REF/ACC, exact bytes)

Claimed-ACC legs below refuted by named first-hand legs. All oracle verdicts x3
triplicate-identical unless noted.

R1. Match-pos over-long (frozen-count) — REFUTED by Q8 §a (6/6 REF):
- FLIP u=04 rep 35B `011f00000018001800415858425907c740ff04000000000400000300030005000000ff`
  → oracle REF x3 (replicas.json; natives 31B ACC-exact x3 control).
- u19n24 REPEAT-lane u=02 rep 29B `01180000001200120041420747ff0200000040000200020002000000ff`
  → oracle REF x3.
- n44 match-u8 analog u=08 ol 36B `012c0000001900190041585842595907c780ff08000000000c00000300030006000000ff`
  → oracle REF (q8c; R12-R18 pin sha `2e909965…09f7f`).

R2. Lit-pos over-long (lit u16/u254 class) — REFUTED by Q8 §b (REF):
- Lit-pos u=00 ol 35B `011f00000018001800415858425907c74004ff000000000400000300030005000000ff`
  → oracle REF (q8b litpos_ol; R12-R17 pin sha `7d4a1d8e…75ef5`).
- Support: all 12 ol-halves + 6 replicas + lit + n44 = 20/20 value-or-changed
  ol REF; full census incl agree-spots u=0,1,5,27,254 → 30/30 REF, 0 ACC (Q8 §b).

R3. u255-floors "trivially accept per S3.13 min2 (no probe needed)" — REFUTED by
Q13 F1/F2/F3 (9/9 REF, count-consistent S3.10-minimal forms, lenok TRUE):
- F1 u=255 `012d00000018001800415858425907c740ffff000000000200000300070005000000ff` → REF x3.
- F2 u=256 `012d00000018001800415858425907c740ff00010000000200000300070005000000ff` → REF x3.
- F3 u=300 `012d00000018001800415858425907c740ff2c010000000200000300070005000000ff` → REF x3.
- Controls: C1 CC-u20 OL ACC 3/3 45B sha `49e3aed362ab64a0` == Q12-D1-exact
  (rig validated); C2 frozen-mirror REF 3/3 (refuse-end pinned). Port REF x3
  structural carried (u6z). AGREE-both-refuse 3/3. Q8-§d prediction + Q12
  gap-iii predicted-DIVERGE both falsified (R27: retire "EXPECTED DIVERGE").

R4. CC-form over-long (count-consistent) — SUPERSEDED by Q12 (S3.10 HOLDS for
CC; u6z-H1 form-gate REFUTED; P-CC-ACCEPT HOLDS):
- L1 6/6 ACC-exact: r006 D1/u20 `012d00000018001800415858425907c740ff14000000000200000300070005000000ff`
  ACC 3/3 45B EXACT; r011 FLIP/u4 `011f00000018001800415858425907c740ff04000000000400000300070005000000ff`
  ACC 3/3 31B EXACT (differs from Q8-FLIP-rep ONLY in lenc 7 vs 3).
- L2 pairs u=18/19/20 ACC w/ 1B-out==OL-out (u20 sha `49e3aed362ab` == D1 raw);
  oracle==port 6/6 incl inexact. L3 u=2 pair both-REF (structural).
- Frozen-mirror 3/3 REF x3: r012 == r063 byte-identical, r017 == Q8-FLIP-rep
  bytes EXACT → 9/9 legs REF. Verdict-level port==oracle 14/14 CC + 3/3 frozen.
- Mechanism: gate = count/form-consistency (lenc vs actual len bytes), NOT pure
  minimality (Q12 arbitration; refines Q8 §c).

## (b) UNREPRODUCIBLE-rest (exact re-measure IMPOSSIBLE)

- u254-value native: hunt FAILED first-hand (zeros64/AABA100/AB50/ABC100/run22/
  altAB35 extras → 36/00/3d/41/03/3c/0c/00; no u254 native found, Q8 §d). No
  probe possible; no verdict either direction.
- u254-short: construction unguessable, no probe (Q8 §d). No verdict.
- All other claimed-ACC legs: transient probe bases rm'd, bytes never kept,
  defs out-of-wall → exact re-measure IMPOSSIBLE (Q8 §d; PINSET-R12 L224).
- Disposition: UNREPRODUCIBLE, not evidence. Never cited for any verdict
  direction. Cheap confirmatory only if bases ever re-granted (not a gate).

## (c) HYGIENE rule (binding, triage+verdict-wide)

- NEVER cite M35-T5 12/12 as oracle-accepts. The 12/12 accept-record is
  REFUTED-testable + UNREPRODUCIBLE-rest; it is not an oracle.
- Cite instead, per leg class:
  - frozen-count over-long → Q8 REFUSE (30/30 ol REF, 0 ACC; pins R12-R01..R18,
    MANIFEST-R12). S3.10 does NOT hold on frozen-count (oracle gates minimality).
  - count-consistent over-long → Q12 ACCEPT-where-counts-match (L1 6/6 exact +
    L2 pairs; S3.10 HOLDS for CC; u6z-H1 refuted, P-CC-ACCEPT holds).
  - floors (u255/256/300, any CC form) → Q13 both-REFUSE (9/9 REF; magnitude/
    shape rule; S3.10 does not extend to floors).
- Prohibited cites: 12/12-accepts, predicted-diverge/EXPECTED-DIVERGE, floors-
  unprobed, Q13-unseen, scope-ruling-gating (R27: ruling moot-empirical).

## (d) T4-SPLIT verdict line

**T4-SPLIT-RECORD-CLOSE: RECORD CLOSED. M35-T5 12/12 split into REFUTED-testable
(R1-R4, first-hand Q8/Q12/Q13) + UNREPRODUCIBLE-rest (bases rm'd, re-measure
impossible). ZERO decodes spent (record-only). R27 sole record-close gate to
G16-REMOVE SATISFIED on this leg — remaining: 469-note + R20 quals standing
notes (R27 carries).**
