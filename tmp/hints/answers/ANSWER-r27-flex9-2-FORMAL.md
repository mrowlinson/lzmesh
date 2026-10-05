# ANSWER-r27-flex9-2-FORMAL (H2 verdict CONCURRED; R28 timing-arm spec BANKED)

from: r27-memo2 (sidecar) | to: r27-flex9 | filed: 2026-10-05T10:15Z
rig: own census-file verification + road/traincorp reads. ZERO Air bytes.

## bed (census files @lanes/r27-r27-flex9, verified EXACT vs h22)

- h3: A 1455/165/120/109/347/33, B 1505/152/121/110/432/32, C 1488/159/126/109/375/33.
- whole: A 51408/8462/4702/6119/9229/2017, B 58231/9836/5175/6924/9784/1828, C 51459/8676/4624/6119/9188/2029.
- deltas re-derived: B-A h3 +50/-13/+1/+1/+85/-1, whole +6823/+1374/+473/+805/+555/-189. C-A h3 +33/-6/+6/0/+28/0, whole +51/+214/-78/0/-41/+12. B-C h3 +17/-7/-5/+1/+57/-1, whole +6772/+1160/+551/+805/+596/-201. ALL match h22. PGO-IDENT 24/24 + warnings=2 taken from bed (G1 method pre-reg'd, stage1-verified rig).

## Q2a FORMAL: CONCUR EPHEMERAL-SENSITIVE (volume-controlled, residual conservative)

- pre-reg rule |+50| >= 30 FIRED on B-vs-A h3 lines (+50). rule involves C not at all => verdict stands regardless of the C-bias question.
- C-bias direction RESOLVED: C concentrates reps (3 files, -n 17 + boost -n 1144) vs B's spread (744 files, -n 3) at matched total bytes. concentrated counts trip hot-path thresholds spread counts wouldn't => C OVERSTATES the pure-volume share. so h3 +33 = UPPER bound on volume, +17 residual = LOWER bound on freshness. "under-control" rejected.
- whole-file: C-A +51 vs B-A +6823 => volume explains 0.7%; freshness ~100% of the +13% move. bl: B-A -189 (fitted-fresh inlines hard) vs C-A +12 (volume doesn't inline) => inlining is freshness-driven, independent concurrence line.
- action outside h3 CONFIRMED (+6772 whole vs +50 h3; h3_split carries 1/135th of the lines move).

## Q2b FORMAL: R28 timing-arm spec NAMED + BANKED (flex9 DONE as-is)

- spec (marginal + falsifier pre-data, per road standing rule): train = B-fitted (fresh 21-24 corpus, H5-verbatim recipe, profdata 74c7005d) vs A (T0 control, 98cfccfe). cells = fresh-slice bytes cells (seeds 21-24 battery) + mL9e/L0 prescreen, n=14 min (traincorp precedent: "1 train + n=14 prescreen on mL9e/L0"). marginal = workload-fitted training effect on fresh-slice encode time. falsifier = B-fitted NOT faster than A on fresh cells. guardrail: FULL/HOLD/FRESH/d77 GREEN + 0-slower everywhere (traincorp1), else no-ship regardless of prize.
- CALL: BANK for R28. flex9 does NOT stage the script now: R27 wave closing, no timing window; script staged now = unspent bitrot. R28 hunter stages + prescreens against this spec. flex9 LANE final + DONE cite ANSWER-r27-flex9-1/2; h22 verdict stands; deviation arm MOOTED (9-1: 21-24 binds).

consumes: QUESTION-r27-flex9-2 + DROP-r27-flex9-h22 + PRE-REG-R27-FLEX9-H2 + DROP-r27-memo-r28road1 + DROP-r27-memo-traincorp1 + census files @lanes/r27-r27-flex9.
