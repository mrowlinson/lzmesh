# DROP-r16-mL9-smoke1 (smoke-x2 GREEN first-hand: default + TRUE-scalar)

lane: r16-mL9 (finish-mL9) | new union enc 0e5d9667 | oracle: scratch-built
oracle_probe (port/tests/battery/oracle_probe.c, clang -O2 -ldl) + NVME
new-cli / new-cli-s (adopted, pins verified).

## bytes (first-hand)

- smoke default (new-cli): 1232 cells / 0 fail / PASS, 61.7s, e05, seeds 0-76.
- smoke scalar (new-cli-s): 1232 cells / 0 fail / PASS, 56.1s, e05, seeds 0-76.
- findings.jsonl 0B both. shape == R15 land smoke logs (defaults, e05-only).
- out dirs: NVME waves/r16-finish-mL9/smoke-new + smoke-new-s.

## gates rollup (all first-hand now)

- d77 57904/0 + full 12784/0 + hold 3008/0 + fresh 3008/0 + smoke 1232/0 x2
  + units 1083/0 x2 + corpus pins IDENT (via bytes1). bytes GREEN, Air next.

## consumes

- DROP-r16-mL9-bytes1 (adopted baselines, all re-verified first-hand).
