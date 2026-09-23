# FLUSH1 — R7 task 1: rebuild M22 + freeze (2026-09-17)

M22 = enc-u19 SHAPE-R + enc-u20 E2a-split (lanes stable u19/u20 per
brief; proofs green; build immediately, no waiting).

- `make all`: nothing-to-do (binaries built 08:13:18 post-merge).
- Hashes: port_cli dc32d2bb… (75448 B, NEW vs R6 27f9ed01 75256 B),
  oracle_probe 5bd4fef5… (R3–R6-identical black-box stdio, 34064 B,
  built 04:55), liblzmesh.a 92dbd542…. Frozen copies in `bin-freeze/`
  (sha256 re-verified after copy).
- `make unit`: 638 PASS / 4 FAIL. Per-suite: boundary 64, comp-roundtrip
  84, e00-vectors 4 (+6 xpass COMP-landed), framing 18, huff-suffix 18,
  m16-db7 3, m16-mtf-za 7, m16-shapep-eb4 47, m19-c21 17, m19-cli-cap 16,
  m19-m12 5+4FAIL, m19-shapep-long 55, m21-shapep-suf 91, m21-wrap-split
  8, m22-e2a 27 (NEW, green), m22-shaper 42 (NEW, green), mtf 5,
  roundtrip 127. Full logs `unit.log` + `unit-rest.log` (rest run
  individually: `make unit` aborts at first failing binary via set -e).
- 4 FAILs ALL in m19-m12, ALL the u20-intended schedule flip: L0
  n=62880/62881/62882/65535 now 79B 3-block, test wants stale 27/53.
  u20 GAPLOG predicts exactly this (62880 was divergent single-27B;
  split = the E2a fix, not a regress). Merge/test-expectation owned;
  byte-identity decided by tasks 2–4 legs below.
- No source read. No `make clean` (preserves merge evidence). No commits.

Next: task 2 SHAPE-R corpus (self + oracle-accepts legs).
