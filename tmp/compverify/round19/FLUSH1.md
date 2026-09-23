# R19 FLUSH1 — intake + build + unit gate (M35 DUT)

DUT: M35 tree (enc-u32 TC2 + dec-c19 B2 merged; enc 5735 lines /
206343 B, dec 1767 lines). FROZEN: bin-freeze/port_cli md5
859b22550706c088d2e406e18133f3e9, 109720 B, built 12:13. DIFFERS
from R18 frozen (cee3bfa3, 93048 B) — u32+c19 landed, expected.
cmp-identical to live. ALL probes vs frozen. No source read
(build+run only). No commits. No `make clean`. No smoke (oracle
wall). Wall same as R18: port-side first-hand + M35-T5 record
second-hand.

Reads (allow-only): COMPVERIFY-R18 + DECISIONS M1-M35 + GAPLOG-u32
(TC2 5/5 + 126/126) + GAPLOG-c19b (B2 + VERDICT) + CLAIMS-AUDIT-R18
(port-side-label rule) + P1/Q3/Q4/Q5-ANSWERS. Zero other reads.

Build: `make all` exit 0, zero warnings (build-make.log).
CLI contract holds black-box: run22 e05 -> 23B COMP, dec -> 22B.

Unit gate TIMELINE (test lane active mid-run):
- M35-T4 record: 925/8 (m24 14/5 + m26-veto 21/3, intended flips).
- R19 `make unit` (first): stopped at m26-veto 21/3 (set -e); m24
  already 19/0 (re-pinned pre-run).
- Test lane re-pinned m26-shaper12b-veto.c 12:20:03 + rebuilt
  12:20:13 (their own make, observed via mtimes).
- R19 direct full loop (34/34 binaries): 933/0. `make unit`
  re-run: exit 0, 933/0, per-binary EXACTLY M33/M34 baseline
  (64/84/4/18/18/3/7/47/17/16/9/55/91/8/27/42/12/18/19/15/18/
  16/24/21/25/20/21/18/19/8/20/17/5/127).
Gate GREEN. m24/m26 pin-flips: RE-PINNED (not OWED). Value-match
vs M35 record verified by black-box probes in Tasks 2-4 (cannot
read test .c per wall; pins green + own forges reproduce M35
record values = confirm).

Next: Task 2 TC2 census (rig.py + tc2_census.py).
