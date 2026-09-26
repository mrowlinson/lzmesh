# LANE-T-E09RES (wave-T F1 re-verify: e09 take-m tlen cap onto lane-4 tip). verdict: 4 flips lane-SAME, NEW 0, SHIP.

branch lanes/t-e09res @ tmp/wt-t-e09res. base 2563d62b (full 50, holdout 13).
port of 9c453e4b (ROUND-F1, ae661f84 base) onto lane-4 tip. style: caveman.

## 0. score

- full-4sel 12784 (seeds 0-16): 50 -> 46, FIXED exactly F1-4
  (s14-n1025/s15-n1024/s15-n16384/s02-n32768 e09), NEW 0.
- holdout seeds 17-20 (3008): 13 -> 11, FIXED s20-n1025/s20-n32768 e09
  (F1's unseen-seed analogs), NEW 0, EVO 0.
- EVO 2, both lane-SAME (F1's own 2 cells, same signatures): s01-n65535
  (same-len 19803, fdiv 2203 on/off = lateral) + s03-n262144 (p_len +1
  76943->76944, fdiv 1->7 = converging head). non-regressing.
- U9-interaction 0: U9-4 IDENT, s10-n100k (U9 converging EVO) unmoved,
  V2-1 IDENT, J5 keep + T4 textlike untouched (no EVO outside F1-2 cells).
- knob-off (LZMESH_F1_TMLEN=7): F1-4 4/4 DIFF, p_sha == base-50 bytes
  (1ad8743e/bce1e320/46ba76cf/f4b2ed35); holdout analogs 2/2 DIFF.

## 1. fix (port/src/lzmesh_enc.c, +18/-1, 1 caller condition)

- byte-identical port of 9c453e4b hunk: lzmesh_f1_tmlen() (default 3,
  env override) + h3 take-m arm `tlen <= 7u` -> `tlen <= lzmesh_f1_tmlen()`.
- applied clean (lane-4 hunk line ~10997 identical shape to F1 parent).
- predicate-disjoint from U9 (h3 occupied tlen<=3 vs h2 empty tlen6/7)
  + V1/U8/V2/F2C/F3 (pads/L5/split/keyed/store-gate, all default-off or
  far code). downstream-only interaction surface; battery shows 0.

## 2. beds (own, first-hand; wall-legal)

- pins (tmp/te09_pins.py): F1-4 4/4 IDENT, U9-4 4/4 IDENT, V2-1 IDENT,
  J5 s00-n128/s10-n63 IDENT (s02-n512/s14-n512 absent from tier corpus),
  holdout analogs 2/2 IDENT. knob-off 6/6 DIFF repro.
- EVO drill (tmp/te09_evo.py): fdiv on/off per cell (above).
- consumed: A-F1-1 (s06 parse-div, V2-arm innocent) + A-F1-2 (d1 rule,
  T0 tables, pads joint) + A-U9-4 (td9 split, vanish gate) + A-V2-1
  (status adj) — all READ; none apply to the h3 take-m mechanism
  (owned: U9 h2-M3 / V2 e05-walk / pads), cited for EVO baseline only.
- open: QUESTION-t-e09res-1 (s15-n16384 site bed) + QUESTION-t-e09res-2
  (F1xU9 census re-judge); no ANSWER-t-e09res at commit.

## 3. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 2/2 (V1 pin holds).
- full 50->46 NEW 0 (tmp/te09/full); holdout 13->11 NEW 0 EVO 0
  (tmp/te09/hold). default env (F2_KEYED/F3_STOREG/F1_TMLEN unset).
- evidence uncommitted (F1/F2/F3 precedent): tmp/te09/{full,hold},
  tmp/te09_pins.py, tmp/te09_evo.py.

## 4. repro

git worktree list # tmp/wt-t-e09res lanes/t-e09res
make -C tmp/wt-t-e09res/port -j4 # 0 warnings
python3 tmp/wt-t-e09res/tmp/te09_pins.py # 13 IDENT (2 corpus-absent)
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-t-e09res/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full # 46 = 50-4 NEW 0
holdout: same --seeds 4 --seed-offset 17 # 11 = 13-2 NEW 0
