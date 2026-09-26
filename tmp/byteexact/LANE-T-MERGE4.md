# LANE-T-MERGE4 (wave-T F2: merge-4, green F1 heads onto lane-4 tip). verdict: 7 flips pure-union NEW 0 SHIP.

branch lanes/t-merge4 @ tmp/wt-t-merge4. base 2563d62b (full 50, holdout 13). style: caveman.

## 0. score

- full-4sel 12784 (seeds 0-16): 50 -> 43, FIXED 7 = exact union, NEW 0.
  t-e05res 2: s14-n32768-alphabet e05, s15-n262144-alphabet e05.
  t-e09res 4: s14-n1025-alphabet e09, s15-n1024-alphabet e09, s15-n16384-alphabet e09, s02-n32768-alphabet e09.
  t-s06veto 1: s06-n60-period e01.
- holdout seeds 17-20 (3008): 13 -> 11, FIXED s20-n1025-alphabet e09 + s20-n32768-alphabet e09 (t-e09res analogs), NEW 0, EVO 0.
- EVO 4, ALL lane-SAME (p_len+p_sha byte-exact vs owning lane): s01-n65535 e09 19803 6be0164399e07977 (t-e09res),
  s03-n262144 e09 76944 5c7ceb6d14f51642 (t-e09res), s05-n65537 e05 58359 b9fca184e8e27835 (t-e05res),
  s09-n262144 e05 236578 63b91f6709cf3420 (t-e05res). interaction EVO 0.
- merges: f006f4ef tree (t-e05res + t-e09res + t-s06veto onto 2563d62b), 0 conflicts (ort auto, lzmesh_enc.c disjoint hunks).
- SKIP red: lanes/t2-e05 @ c823651e, lanes/t4-e09text @ bd4042a1, lanes/tm1-memo @ b94b289d (stale pre-tip base,
  no wave-T re-verify on 2563d62b). lanes/m1t-memo memo-only, zero port/src, nothing to merge.

## 1. gates

- build 0 warnings (make -C port -j4 exit 0, grep -ci warning = 0).
- full 50->43 NEW 0 (tmp/t-merge4/full, 399.6s). holdout 13->11 NEW 0 EVO 0 (tmp/t-merge4/hold, 110.6s).
- default env (LZMESH_F2_KEYED/LZMESH_F3_STOREG unset).

## 2. mailbox (quota: 2 Qs filed)

- Q-t-merge4-1 (T2-3a recut x tlen-cap on s00-n4096-alphabet e05+e09 twins; pads-locus caveat from A-t-s06veto-2).
- Q-t-merge4-2 (s06veto x tlen-cap site-disjointness on s06 e09 pair).
- consumed (read, framed Qs + EVO baselines): A-t-e05res-1 (V1-sim MISS 3/3 rescued blk5), A-t-e05res-2
  (tip take-set flips T0/T1 split), A-t-e09res-1 (X=122 single-site, tlen exactly 4), A-t-e09res-2 (F1xU9
  independent 26/26), A-t-s06veto-1 (s06 pair: tie-duel @372 + zeros decline @165455), A-t-s06veto-2
  (s00 e05 = lane-tail pads, takes IDENT). no ANSWER-t-merge4-* at commit (Qs filed this run, memos async).
- PARTIAL-t-merge4 touched.

## 3. repro

make -C tmp/wt-t-merge4/port -j4 # 0 warnings
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-t-merge4/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full # 43 = 50-7 NEW 0
holdout: same --seeds 4 --seed-offset 17 # 11 = 13-2 NEW 0
