# FLUSH2 — R8 task 2: rebuild M24 + freeze (2026-09-17)

M24 = dec-u6q P1-mech (e00 5B-overlong C16-FAIL + ZA slack tolerance) +
enc-u22 E2a-remainder (TEST2-only absorb + RAW tiny-tail). Both FINAL per
DECISIONS.md T1; lanes stable at merge.

- `make all`: exit 0, zero warnings (port_cli relinked 08:45 by merge).
- Hashes: port_cli beef761f… (75464 B, NEW vs R7 dc32d2bb 75448 B),
  oracle_probe 5bd4fef5… (R3–R7-identical black-box stdio, 34064 B),
  liblzmesh.a 21935fa9…. Frozen copies in `bin-freeze/` (sha256 re-verified).
- `make unit`: 649 PASS / 5 FAIL — matches M24 T5 exactly. Per-suite:
  boundary 64, comp-roundtrip 84, e00-vectors 4 (+6 xpass), framing 18,
  huff-suffix 18, m16-db7 3, m16-mtf-za 7, m16-shapep-eb4 47, m19-c21 17,
  m19-cli-cap 16, m19-m12 9 (M23-stale now fixed), m19-shapep-long 55,
  m21-shapep-suf 91, m21-wrap-split 8, m22-e2a 22+5FAIL, m22-shaper 42
  (rest-log), m23-match-wrap 12 (NEW, green), mtf 5, roundtrip 127.
  Full logs `unit.log` + `unit-rest.log` (set -e abort pattern as R7).
- 5 FAILs ALL in m22-e2a, ALL the u22-intended sliver flip BY DESIGN:
  16394-16397 → 41/42/43/44B, 49165 → 70B — all R7-oracle sizes. Test-lane
  pin flip owned; byte-identity decided by tasks 3–4 legs below.
- No source read. No `make clean` (preserves merge evidence). No commits.

NOTE (7-vs-8 + 36/36 target): R7 E2A.txt non-ident = 5 sliver cells
(16394-16397 + 49165) + 2 U10-CNT RAW-carried (65536/100000). u22 leaves
n>65535 RAW by design, so the 2 RAW cells CANNOT flip — achievable max is
34/36, not 36/36. Corpus samples 5 of the 8 sliver windows (49162/49163/
49164 absent). R8 will run the 36-cell corpus verbatim + probe the 3
missing windows additively to close the full 8-window class vs oracle.

Next: task 3 E2a corpus (self + oracle-accepts + p_dec_o + ident + sliver-shape).
