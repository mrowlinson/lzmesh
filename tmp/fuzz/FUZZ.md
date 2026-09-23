# FUZZ — randomized differential sweep (0xE05)

CASES=5200
ANOMALIES=0
MUT_FLIPS=200
MUT_TRUNCS=200
MUT_ANOMALIES=0 (timeouts/crashes only)

Provenance: walk [MEASURED], API [APPLE-DOC], verdicts [MEASURED].
Seed: MASTER=0xE05 fixed. Timeout: 5s per codec call. Host: macOS 27.0 26A428 arm64.

## Sweep counts

- cases: 5200
- pass: 5200
- anomalies: 0
- empty-input cases: 6
- with >=1 compressed block: 3557
- raw-only (nonempty): 1637
- max blocks in one stream: 3
- max enc size: 65542
- total orig bytes: 120928070
- total enc bytes (passes): 67016228
- sweep wall time: 341.6s

Per-case asserts: walk-exact (tags/advances/sums/FF-final/zero-trailing + stored-payload bytes) + roundtrip bytes + determinism 2x.

## Anomaly list (sweep)

None. Clean bill.

## Mutation: single-bit flips x200

- verdicts: {'zero': 62, 'len-same': 21, 'len-diff': 117, 'other': 0, 'timeout': 0, 'crash': 0, 'io-error': 0}
- expect: mix of zero (structural reject) + len-diff (silent corrupt, no checksum) + rare len-same (bit in pad/unused).

## Mutation: truncations x200

- verdicts: {'zero': 198, 'len-same': 2, 'len-diff': 0, 'other': 0, 'timeout': 0, 'crash': 0, 'io-error': 0}
- expect: ~all zero.
- 2 len-same identified [MEASURED + INFERRED]: both are raw-only streams cut at L-1 (FF amputated, all blocks intact) — base1-rand4k, base5-rand255. Same L-1 cut on all 6 compressed streams returns 0 [MEASURED]. Chain: raw replay fills capacity exactly with no look-ahead requirement, so exhausted-source + written==capacity returns capacity; compressed blocks fail (strict footer/look-ahead) → 0. Consistent with 02 S4.8 S3.4.a.

## Mutation anomalies (timeout/crash only)

None. No hangs, no crashes across 400 mutated decodes.

## Reproducers

- sweep anomaly i: `repro/anom_<i>.bin` orig bytes + `repro/anom_<i>.txt` meta; enc (when encodable): `repro/anom_<i>.lzm`.
- rerun one: `./lzmesh_fuzz sweep repro/anom_<i>.bin` (timeout 5s).
- mutation bases: `bases/base*.bin` (orig) + `bases/base*.lzm` (enc). Flip/trunc keys above give byte/bit/cut.
- generator: `run_sweep.py` MASTER=0xE05; case desc encodes part/size/pattern.

## Unresolved

None.
