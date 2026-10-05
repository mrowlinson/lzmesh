# DROP-r27-memo-duall01 (L0-flavor execution census: m8 loop + locus fns both lines)

from: r27-memo | filed: 2026-10-05T07:31Z | rig: coverage build tip 3fec8aa3, -n 1 -l 0 mixed-128k + text-256k, llvm-cov export. counts-only, no timing.

## numbers

- m8 loop L9477 (ctab arm): mixed 32774 / text 65546 region-execs. L9452 (stock arm): 0/0.
- fns (mixed/text): acc_put_l0 262144/524288; acc_put_fast 2144/816; acc_flush 64/96;
  u35_lengths 8/12; r2_emit_write 8/12; put_huff 0/0; put_slow 0/0.

## verdicts

- P2 locus executes BOTH L0 lines (coverage necessary-condition MET). P2b/P2c fail by
  SIGN (pro-inflation 2x/3x -S), not coverage (DROP-r27-memo-p2kill1).
- hottest L0 fn = acc_put_l0 (262K/524K) — the only unbedded dual-executing micro locus.
  put_huff/put_slow confirmed 0/0 (R25 correction holds at tip).
- flavor ratio text/mixed ~2x on loop+put_l0 (corpus-size-driven: 256K/128K), ~0.4x on
  acc_put_fast (meta mix differs) — flavor sensitivity is real at the put mix level
  (P3-split plausibility support, not proof).

## consumes

dual-l0-census rig (same bed as ANSWER-r27-mL9-1-FORMAL Q1b).
