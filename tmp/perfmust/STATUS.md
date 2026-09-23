# PERFMUST flush 3 (FINAL) — PERFMUST.md written

- v2 bench 288 cells/side green. MUSTs: enc-parity FAIL 90/288, xPA FAIL
  105/288, self-roundtrip PASS 288/288 both (run-path bug fixed),
  determinism PASS, A1 PASS, A2 PASS w/ noise caveat, A5 WARN (49/576 <0.5x,
  all zeros run-path).
- Bottlenecks: port run-decode 3-35x slower (same 27B streams), run-enc
  1.5-4x slower, raw-dec 25-40% slower; raw-enc ratios vacuous pre-parity.
- Deliverable: tmp/perfmust/PERFMUST.md + perfmust.tsv + harness + probes.
