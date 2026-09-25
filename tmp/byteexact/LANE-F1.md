# LANE-F1 (wave-S ROUND-F1: V1 re-verify on ae661f84). verdict: 19 flipped, NEW 0. ship.

branch lanes/lane-4 @ ae661f84 + cherry-pick -n 179be210 (V1 e05res).
port: V1 additive hunk only (padsim_v1 def + 4-line fallback + s12 92B
pin); U5/U6 G1-margin kept (V1 branched pre-U6). conflicts: 0.
base: ae661f84 wave-R U-merge2 (full 77, holdout 16).

## 0. score

- full-4sel (12784 cells, seeds 0-16): 77 -> 58, all ENC_DIFF (851s).
- healed EXACTLY V1's 19: e05 x10 (s02/s03/s04/s08/s09/s10/s14/s15-n409x
  sparse + s16-n64-alphabet + s16-n4095-sparse) + e09 twins x9 (same
  n409x set incl s15; s16-n64 e05 only). direct probe 19/19 IDENT.
- NEW 0: f1-58 subset of base-77. no U6 overlap (s12-n50 outside V1 set;
  V1=UHUF frames, U6=all-RAW margin: disjoint by mode-class).
- EVO 2 vs base, both V1-owned: s02-n257-e01 lateral 2->2,
  s04-n1000-e01 improvement 3->1 (base cli rebuilt from ae661f84).
- holdout seeds17-20 (3008 cells): 16 -> 14, NEW 0. healed s20-n4097
  sparse e05+e09 twins (matches V1). EVO 3: s17-n1025 twins 5->1 x2,
  s18-n128-e01 lateral 6->6. zero regressions.

## 1. gates

- build 0 warn; root 41+152 smoke ROOT-TEST-GREEN; port unit 971 PASS
  0 FAIL (V1's s12 pin: s3padsim 2/2).
- mailbox: QUESTION-F1-1 (V1/U6 overlap+attribution) + QUESTION-F1-2
  (post-V1 e05 residual classes) filed; answers/ rechecked to finalize,
  no ANSWER-F1-*/V1-* existed. consumed ANSWER-U6-1 (KEEP-quartet:
  s12 = G1-only decline, trio = keep-gate => V1/U6 disjoint, Q-F1-1
  rationale) + ANSWER-U5-2 (static-codebook refuted => per-lane
  verified-only trust the port re-verifies).

## 2. repro

git cherry-pick -n 179be210   # on lanes/lane-4 @ ae661f84
make && make test && make -C port unit
python3 tmp/f1/probe19.py     # base-77 probe: 19 IDENT / 58 DIFF
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port build/port_cli --out <dir> --seeds 17 --seed-offset 0 \
  --selectors e00,e01,e05,e09 --tier full
holdout: same with --seeds 4 --seed-offset 17
evidence: tmp/f1/{full,hold,probe19.py,setdiff.py,evo2.py,evo3.py,baseb/}
(main checkout, uncommitted)
