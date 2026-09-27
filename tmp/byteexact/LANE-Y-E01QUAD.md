# LANE-Y-E01QUAD (wave-Y F1 e01 quad; branch lanes/y-e01quad)

BASE: lanes/lane-4 @ c64ea926 (full-4sel 16, holdout 7). WT tmp/wt-y-e01quad.
STYLE: caveman. SCOPE: e01 quad s04-n100000 s07-n65535 s12-n65536 s13-n65535.
FORBIDDEN honored: no store-veto mechanisms (cut-rule + schedule diagnosis).

## 0. SCORE (post-strip batteries, default env, base tmp/verify-x/m8-*)

- full-4sel 17 seeds: 16->14 NEW 0. HEALED s04-e01 (49180B IDENT
  d68413ad4c93a967), s07-e01 (33178B IDENT 7f747ae54c02c67c).
  EVO 2 (s12/s13 e01, cuts fixed, takes-diverge = finder phase gap).
  All 12 e09 SAME (L1 change L9-neutral).
- holdout 4 seeds: 7->7 NEW 0. EVO 2 (s17/s18-n65K-alphabet e01,
  cut0 fixed 16381/16359, takes-diverge same finder gap). Rest SAME.
- FLIPS: 2 (s04/s07 e01). FALSIFIED 3 (bedded): (a) L5 L<=3 L-gate for
  L1 (s17-blk1 mlen-9 fires); (b) filler>=riding gate (s48: 34>=13
  flushes); (c) run1 gate (s04-blk1 run1 236 flushes).
- Gates: build 0 warnings; unit 38 suites fail=0 (roundtrip 131/0,
  s3padsim 8/8). No unit pin (mid-sea cuts need n>16K; battery cells
  s04/s07-e01 are the pins).

## 1. FIX (port/src/lzmesh_enc.c, +37/-2, gated-default-on LZMESH_YQUAD_L1MID)

- L1 mid-sea twin: L1 (e01) never cut mid-sea (f1mid=1 only L5/L9);
  oracle cuts L1 mid-sea with filler bridge (rep-2 slot-0 at M=cut,
  unemitted, takedec3:105). Twin = sea-loop arm (14749) + seacut
  lookahead (15107) for level==1. Trailing-run end rule untouched (L1 out).
- Remain gate >=43 (LZMESH_YQUAD_L1REMAIN), NO mlen gate. Bedded: 45
  oracle mid-sea cuts fire (remains 43..32768, pred==cut exact); 3 flush
  with crossing (remains 17/31/34). T in (34,43]; 43 = conservative top
  (flush all unobserved-low). Fires at mlen 2/3/6/7/9; nonfires at 2/6.
- Spent-model: cost=1+esc+run+(5 if new), B0=16384 B1=32768 M0=16391
  M1=32774. Baseline walk predicts port take-end cuts 4/4 EXACT (M-cap);
  arm cutpos == oracle cuts 51/51 exact (427-cell mine, blk0+blk1).

## 2. MECHANISM (beds tmp/y-e01quad/bed*.py; takes u_mb/mb_takes)

- bed0: census reproduces razor EXACT (gaps 7/6/89/23, div#93/52/24/17).
- bed1/2: oracle div takes = content-FALSE fillers (truemlen 0) at M=cut;
  port cuts 8/8 = take-ends; firstdiv=1 = ds field. Quad = blk0 cut.
- bed3/4/4b: spend walk; 147-cell mine crossings occur ONLY in 6 DIFF
  midsea cells (quad + 2 holdout), pred==oc0 6/6, takeend-crossing 0/42.
- bed5a-d: blk1 v1-overfire (s04 48938 vs flush 48907, remain 31) ->
  remain gate; wide mines (seeds 21-100) pin T in (34,43], kill L-gate
  (mlen-9 fires), kill filler>=riding + run1 gates.
- s12/s13 finder gap (NOT cut): cuts all match post-fix; parse takes
  nothing in [cut0,17881/18835). YQVIS ground truth: oracle sites NEVER
  queried (16425: visits jump 16417->16443 stride 26; 16520: land 16521
  off-by-one; s12 same shape x3). Stride-phase jump-over + post-miss
  cascade (missed take -> stride stays coarse). Needs memo's exact
  phase law (A-w-e01bulk-2 follow-up: per-pos map, never run).
- s12 decoding: takedec3 resets recent[] per block; DECODER CARRIES
  (7/7 content-true at carried 12644/16231). s12 missed = 12644-REP-2 x2
  + NEW-6 d16231 + 16231-REP-2/3 x4. s13 grafts: 16425-context TAKEN at
  2025/10025-grafted (positional, not content/decline).

## 3. EVO ADJUDICATION (lane-SAME: single cut-rule change, pre-merge)

- Full: s04/s07 CONV->IDENT (flips). s12/s13 CONV (cuts match, takes
  diverge; gap -89->-85/-23->-34, firstdiv pushed 1/2->8029/8273).
- Holdout: s17/s18 e01 CONV (cut0 fixed). Rest SAME (byte-identical).
- NEW target: 0/0. EVO count: 2 flips + 4 CONV (2 full + 2 holdout).

## 4. MAILBOX

- Filed: Q-y-e01quad-1 (cut candidate set; answered LANE-SIDE as L1 twin
  before memo reply) + Q-y-e01quad-2 (L-gate upper bound; answered
  LANE-SIDE: no L-gate, remain>=43) + Q-y-e01quad-3 (stride phase law
  handoff for s12/s13; OPEN for memos). Quota 3/2.
- Consumed: ANSWER-w-e01bulk-1 (no count law -> take-set-driven cut),
  ANSWER-w-e01bulk-2 (visit-stride law -> phase-gap frame),
  ANSWER-x-e01razor-1 (filler/fallback concurrence methodology),
  ANSWER-x-tc2rework-2-ADD1-M1B (cited only, TC2-side).
  No ANSWER-y-e01quad-* at finalize (no Y memo round yet).
- answers/ re-checked <=15min + pre-commit + post-battery.

## 5. OPEN (for memos/parent)

- Q-y-e01quad-3: L1 stride exact phase law (per-pos visit map s13
  [16300,16600] + s12 [16300,16700] + anchor/function) -> flips s12/s13
  (+ s17/s18 holdout, same gap).
- T=43 is conservative-top of (34,43]; remains 35-42 unobserved (427
  cells). A memo bed hitting that window sets T exactly.
- s04-blk1-class flushes (remain<T) ride M-cap take-end; unpressured
  crossings with remain<T unobserved (no corpus datum).

## 6. REPRO

make -C tmp/wt-y-e01quad/port -j4  # 0 warnings
make -C tmp/wt-y-e01quad/port unit  # 38 suites fail=0
python3 tmp/wt-y-e01quad/tmp/y-e01quad/bed0_census.py  # quad: 2 IDENT
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-y-e01quad/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full  # 16->14 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 7->7 NEW 0
knob: LZMESH_YQUAD_L1MID=0 restores baseline (take-end cuts)
