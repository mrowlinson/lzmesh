# Gate queue: r2-decode (Round-2 decode family)

Base: lanes/lane-4 @401b06b2 (port/src/lzmesh_dec.c md5 84c00b6b-class;
exact base bytes = `git show 401b06b2:port/src/lzmesh_dec.c`).
Lane branch: lanes/r2-decode. All prescreens LOCAL (load-robust).
NO timing claims here — gate lane adjudicates on Air.

## Variants (apply in order; V2 supersedes V1)

| variant | file md5 | effect | prescreen | PMU |
|---|---|---|---|---|
| v1-u32peek | 7b7ce763b3666938e4b87ef11106a208 | 3-load peek -> 1 u32 load/sym (all paths) | FULL 12784 NEW=0, FAIL-parity 482/482, units 1076 | L9: ld -2.53% (=1.01 loads/sym) |
| v2-reguard | dcfcb8832355526a13479aca8427e1a4 | V1 + re-guard loop (L0 tail -> rounds) | FULL 12784 NEW=0, FAIL-parity 482/482, units 1076+1076scalar | L0: branch -77.4%, ld -40.7%, st -59.7% |

## How to apply (gate lane)

- V1: `cp tmp/gate-queue/r2-decode/v1-u32peek/lzmesh_dec.c port/src/lzmesh_dec.c`
  (verify md5 first). Review: v1-u32peek/v1-vs-base.diff.
- V2: `cp tmp/gate-queue/r2-decode/v2-reguard/lzmesh_dec.c port/src/lzmesh_dec.c`
  (verify md5 first). Review: v2-reguard/v2-vs-v1.diff (delta) or
  v2-vs-base.diff (cumulative).
- Rebuild: `cd port && make port_cli bench` (expect 0 warnings),
  `make unit` (expect 1076 PASS, fail=0), `make LZMESH_SCALAR=1 unit`.
- Byte gate: battery FULL/HOLD/FRESH vs base tree (expect NEW=0 FIXED=0);
  local prescreens in tmp/r2decode/pre-{v1,v2}-{smoke,full}/ + failparity-*.
- Timing: matrix-gated (Air) base-vs-V1 and base-vs-V2, decode cells;
  V2's prize is L0 dec (volume -77% branches), V1's is L1/L5/L9 dec.

## Recommendation

Ship V2 if Air-green (it contains V1; V1 filed separately for attribution
only). If V2 shows any byte/timing anomaly, fall back to V1 (FULL-green
locally, smaller diff). Details + carried bets: tmp/byteexact/LANE-R2-DECODE.md.
