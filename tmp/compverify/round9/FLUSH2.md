# FLUSH2 — rebuild + freeze + unit gate (2026-09-17 ~09:05)

- `make all`: nothing to do (M25 binaries current, built 08:54 by merge).
  port_cli 75608 B sha 64325ad9…; oracle_probe 34064 B sha 5bd4fef5…
  (oracle hash = R3–R8 identical black-box stdio, unchanged).
- Freeze: cp -p both into round9/bin-freeze/, cmp-identical, shasum
  re-verified. ALL R9 probes will run vs frozen port_cli.
- `make unit`: exit 0, 691 PASS / 0 FAIL (full log unit.log).
  Matches merge-T4 pin exactly (incl m22-e2a 27/0 fixed, m24-e2a-tail
  18/0, m24-u6q-dec 19/0, roundtrip 127/0). Zero red for first time.
- No commits. No `make clean`. No source reads (build+run only).

Next: clone R8 probes with 1-line PORT pin (diff-verified) + new
shaper12.py (merge-7 × e01/e05/e09 + e00 vetoes + lane vetoes +
extras), then run full battery (FLUSH3).
