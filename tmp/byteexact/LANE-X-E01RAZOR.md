# LANE-X-E01RAZOR (wave-X F1 e01 razor; branch lanes/x-e01razor)

BASE: lanes/lane-4 @ 8deb6b13 (full-4sel 17, holdout 8). WT tmp/wt-x-e01razor.
STYLE: caveman. SCOPE: e01 razor gaps (s03 gap-0, s04 gap-7, s07 gap-6) + holdout
e01 pure-pad cells. Takes/cut cells classified, carried (memo-answered, no shortcut).

## 0. SCORE (final batteries default-env, base tmp/verify-w/m7-{full,hold})

- full-4sel 17 seeds: 17->16 NEW 0. HEALED s03-e01 (8087B IDENT).
  EVO 2 (s12/s13 e01, same lens, div-sets IDENTICAL fixed 0 broken 0 =
  pure LAT, lane-SAME). s16-n64 e05 kept IDENT (len-tiny gate).
- holdout 4 seeds: 8->7 NEW 0. HEALED s18-n128-e01 (90B IDENT).
  EVO 1 (s18-n65536 e01, same len 33086, div-sets IDENTICAL 32886/32886
  fixed 0 broken 0 = pure LAT, lane-SAME, stock bytes via w-merge7 binary
  verified s03 sha 1b14e0f8f716e38b).
- FLIPS: 2 (s03-e01 full, s18-n128-e01 holdout). FALSIFIED 3 (bedded):
  (a) universal btab(1) (177 e00 NEWs via u35 decline gate);
  (b) FB1 all-kk (1 NEW s01-n61 kk 3/4 TRUE 00);
  (c) VAC1 without len gate (1 NEW s16-n64 e05, vacuous-right).
- Gates: build 0 warnings; unit fail=0 (roundtrip 131/0, s3padsim 8/8
  incl 2 new pins x-s03 8087B + x-s18n128 90B).

## 1. FIX (port/src/lzmesh_enc.c, 3 hunks, unconditional, 0 warnings)

- H1 V1 Ns snapshot + R==1 vacuity gate (k!=0): Ns[k]>=bitc[k] (zero S2 bits
  in data) && len-RAW strn>=11 -> abstain (overhang is the len-call).
- H2 V2small tok gate 11 -> 12 (V1-abstained tok=12 blocks reach len sim).
- H3 G1+H3 fallback: lastL==1 && suf==0 && !pad0_one && kk in {6,7} -> fld|=1.
  Lives in fallback, NOT the table: pack1_btab(1,*) stays 0 for the u35
  decline gate (load-bearing on e00 tiny lanes, bedded by blowup).
- Pins: x-s03 (file 8087B) + x-s18n128 (inline 90B) in test_s3_padsim (8/8).

## 2. MECHANISM (beds tmp/x-e01razor/probe*.py, mine*.py; takes via takedec3)

- Census: s03 takes 38/38 IDENT (pure pad, 2 div bytes); s04/s07/s12/s13
  blk0-cut takes-divs (div#93/52/24/17); holdout s18-n128 takes 12/12 IDENT
  (pure pad, 6 div bytes), s17/s18-big/s18-sp takes-divs.
- s03: divs = lane3/4 LAST bytes (H3 lit+tok-HUF distc=3, V2small abstains
  mode gate, all FALL). TRUE pads 01/01 vs B-TAB 00/00; lastL=1 2/2 vs
  lastL=3 00 3/3. Mini n=1425 (G1 lane0, N1=npay vacuous, V1-sim 0b vs TRUE
  01) is a different block shape (prefix artifact), not scored.
- s18-n128: V1 R==1 lane4 vacuous trust sims 1c vs TRUE 02; V2small len-call
  6/6 EXACT (1a,12,02,1a,1a,12). KO scan confounded (tok+len co-change;
  8/128 pad-changes with tok+len fixed = geometry moves). Forced decode:
  q12=v3,q20=v0+S2V under tok-call (2 syms off) vs exact len-call.
- Boundary mines: e01 tokRAW8-16 all 30 IDENT (tok12/13 twins via abstain/
  other-path); V1-R==1 trusts corpus-wide = exactly {s02 (len15, V1==V2sm
  agree 08,00,02), s16 (len3, V1-only)} -> combined gate touches only s18.
- Takes cells: ANSWER-w-e01bulk-1 (no cut law, take-set argmin) + -2
  (stride 8..33+dead vs port 1..4) consumed -> carried, no lane beds beyond
  census (F1 razor scope = byte-level takes diffs; pads flipped 2/2 pure).

## 3. EVO ADJUDICATION (lane-SAME: single pads change, pre-merge)

- Full: s12/s13 e01 LAT (same lens, div-sets identical, values churn inside
  div regions: takes-div cells, pads unverifiable). s03 CONV->IDENT (flip).
- Holdout: s18-n128 CONV->IDENT (flip). Rest SAME (pending battery).
- NEW target: 0/0. EVO count: 2 LAT + 2 flips.

## 4. MAILBOX

- Filed: Q-x-e01razor-1 (s03 pad rule; answered LANE-SIDE as B-TAB row +
  fallback before memo reply) + Q-x-e01razor-2 (TC2-narrow DIV split;
  PENDING memo; carried task, no lane beds this run). Quota 2/2.
- Consumed: ANSWER-w-e01bulk-1 (cut law dead -> takes carried),
  ANSWER-w-e01bulk-2 (stride law -> visits carried),
  ANSWER-w-consume-2 (no store-side V/Y rule -> consume stays dropped).
- answers/ re-checked <=15min + pre-commit. No ANSWER-x-e01razor-* yet.

## 5. OPEN (for memos/parent)

- Q-x-e01razor-2: TC2-narrow DIV exclusion (s07big/s09 e09) still needs memo.
- s04/s07/s12/s13 e01 takes-divs: need visit-stride port + cut-rule port
  (memo-graded, multi-cell program, not razor scope).
- s18-n128-class: V2small tok bound (12) single-sided; tok>=13 R==1 vacuous
  unbedded (no corpus datum). V1 R==1 trusts corpus = 2 blocks (mine2).

## 6. REPRO

make -C tmp/wt-x-e01razor/port -j4  # 0 warnings
make -C tmp/wt-x-e01razor/port unit  # fail=0 (s3padsim 8/8)
python3 tmp/wt-x-e01razor/tmp/x-e01razor/probe1.py  # census (black-box;
  runs on final code; white-box XRZ numbers in secs 1-2 were temp debug,
  stripped pre-commit, reproducible via the padsim trust code paths)
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-x-e01razor/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full  # 17->16 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 8->7 NEW 0
