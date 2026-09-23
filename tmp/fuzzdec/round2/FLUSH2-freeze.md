# R2 FLUSH2 — rebuild + freeze + oracle check
- Rebuild: make -B port_cli clean, zero warnings, 05:41:13.
- Smoke: enc e05 "test" -> 10 bytes both sides (matches R1).
- Frozen to round2/bin: port_cli.frozen sha e362a6d8... ; oracle_probe.frozen sha 5bd4fef5...
  (oracle binary differs from R1 fuzzharness probe 60080c8a — in-lane portrepo build used; validated below)
- R1 repros vs frozen pair: R1/R2/R3 all oracle-ok (33/33/255B, matches R1 report) AND port-ok now, bytes EQUAL all 3.
- Oracle-equivalence spot check: PASS on 3/3 repro cells. DEC_ZERO_ASYM closure preview: 3/3 flipped.
