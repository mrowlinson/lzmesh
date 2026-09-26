# LANE-X-MERGE8 (wave-X F2 merge-8; branch lanes/x-merge8)

BASE: 8deb6b13. WT tmp/wt-x-merge8. STYLE: caveman. TAG: x-merge8.
PRIOR: 4 F1 summaries bodies-thin ("structured result submitted") -> repo
state ruled (lane files + enc diffs + findings, all inspected this run).

## 0. SCORE (default env, base tmp/verify-w/m7-{full,hold})

- full-4sel 17 seeds: 17->16 NEW 0. HEALED s03-e01 (8087B IDENT).
  EVO 2 LAT lane-SAME (s12 e01 gap 89=89 a8c9199e; s13 e01 gap 23=23
  af8a7ca6; div-sets IDENTICAL per LANE-X-E01RAZOR). SAME 14.
- holdout 4 seeds: 8->7 NEW 0. HEALED s18-n128-e01 (90B IDENT).
  EVO 1 LAT lane-SAME (s18-n65536 e01 gap 4=4 5508e09e). SAME 6.
- FLIPS 2 (s03-e01, s18-n128-e01). DIV 0. NEW 0/0.
- Repro: merge findings byte-IDENT (sorted cmp clean) vs x-e01razor
  committed tmp/x-e01razor/final-{full,hold}/findings.jsonl.
- Gates: build 0 warnings; unit fail=0 (roundtrip 131/0, s3padsim 8/8
  incl x-s03 8087B + x-s18n128 90B pins; xfails pre-existing).

## 1. MERGE CALL (green heads only; red skipped + named)

- MERGED: lanes/x-e01razor d4212559 (B-TAB lastL1 row + V1 R1-vacuity +
  V2small tok12; 3 enc hunks + 2 unit pins). 0 conflicts (fast-forward
  off base; single head).
- RED (skipped, named): lanes/x-pins a32fe080 + lanes/x-tc2rework dc7d85b5
  + lanes/x-e09bulk f7b4b979. REASON: identical TC2N rule (enc diffs
  compared: same predicate, xp_ vs wc_ names; e09bulk adds env-gated
  XNTR trace), EVO-identical (6 CONV + 1 LAT s11 + 1 DIV s07-n4095 e09
  gap 2->4; holdout 2 CONV), F1 gate div-0 UNMET (bytes-div 1), flips 0,
  veto falsified 3x (lane) + 7th-kill (memo). W precedent: dropped for
  divs. Mutually redundant -> at most 1 representative ever merges.
- OVERRIDE NOTE (parent): memos concur ship-straight-TC2N (A-x-tc2rework-1:
  "0 takes-div... Gate call is parent's"; ADD1s concur; poison mooted by
  TC4-IDENT; Y over-store harmless). Takes: 5 pushed-CONV + 3 same-fd-LAT
  + 0 DIV. If parent takes-div-0 as gate, merge ONE rep (recommend
  x-tc2rework dc7d85b5: WC lineage + falsification in-code comment; NOT
  e09bulk: ships debug trace in prod path).

## 2. EVO ADJUDICATION (all lane-SAME: single head, pre-merge, 0 interaction)

- Full EVO 2 LAT: s12/s13 e01 takes-div cells (div#24/17), same lens,
  div-sets identical, values churn inside div regions (pads unverifiable).
- Hold EVO 1 LAT: s18-n65536 e01, same len 33086, div-sets 32886/32886.
- Carried: s04/s07/s12/s13 e01 takes-divs (visit-stride + cut-rule port,
  memo-grade); TC2N program (full bit2 rule = flip path per HINT-TC4FULL).

## 3. MAILBOX

- Filed: Q-x-merge8-1 (s04/s07 e01 takes-div cut+stride) + Q-x-merge8-2
  (s12/s13 e01 LAT verifiable-pads?). Quota 2/2. PARTIAL touched 2x.
- Consumed (inspected this run): ANSWER-x-tc2rework-1 (8-row EVO table,
  veto MOOT, ship-straight verdict -> red/green call) + -2 (V-lit STORE
  257/632/1193, 550 reclass) + -3 (3216 mooted, proxy 6th-kill) + 3 M1B
  ADD1s (concur). No ANSWER-x-merge8-* at commit (memos async); answers/
  re-checked <=15min + pre-commit.
- Q-x-e01razor-2 (TC2 DIV split) now MOOT for merge-8 (TC2N out).

## 4. OPEN (parent)

- Gate override: ship TC2N rep into lane-4? (sec1 note).
- Q-x-merge8-1/2 pending memo (e01 takes-div program).
- Residue post-merge: full 16 (e01x4: s04/s07/s12/s13; e09x12 unchanged),
  holdout 7.

## 5. REPRO

make -C tmp/wt-x-merge8/port -j4  # 0 warnings
make -C tmp/wt-x-merge8/port unit  # fail=0
python3 tmp/wt-x-merge8/port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe --port tmp/wt-x-merge8/port/port_cli --out tmp/wt-x-merge8/tmp/x-merge8-full --seeds 17 --seed-offset 0 --selectors e00,e01,e05,e09 --tier full  # 17->16 NEW 0
holdout: same --seeds 4 --seed-offset 17 --out tmp/wt-x-merge8/tmp/x-merge8-hold  # 8->7 NEW 0
python3 tmp/wt-x-merge8/tmp/x-merge8-setdiff.py tmp/verify-w/m7-full/findings.jsonl tmp/wt-x-merge8/tmp/x-merge8-full/findings.jsonl
