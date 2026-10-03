# LANE-R19-PARENT (land: 0 SHIP + 1 HOLD + 1 KILL + ranking + memo 4/4 + bus; verdicts first-hand)

branch: lanes/r19-land | base: lanes/lane-4 @abdcc25b9 | style: caveman. numbers-first.
grade: A (every filing re-derived first-hand incl cmp x3 + DIV md5 + CONFIRM arithmetic + staged md5s + -S x2 + PMU x3 + bytes tiers + ack audit; 0 voids; 1 Q carried memo-dark).
ships: NONE. holds: mL9 V1 (Air-killed, banked 7af283f81, NOT merged). kills: tL9 E3 (PMU-killed pre-Air, banked aba4109cf, NOT merged).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- HOLD mL9 T-prefetch V1 (lanes/r19-mL9 @7af283f81, BANKED, enc 8784f62e):
  u37_best tier-prefetch hoist L9-only. Air ab1 n=35 V1-vs-tip: 0 faster /
  4 SEP-SLOWER / 20 OV: tL1e -2.8 / tL5e -2.4 / mL1e -5.2 / mL5e -3.4 SEP;
  flagship mL9e -2.6% OV (113.43->110.52, bands overlap); tL9e -0.6 OV.
  rel-uplift -2.6 OV (no claim); gap-share N/A (no SEP faster cell).
  kill = diet-codegen-shape (shared u37_best reshape; demand loads L2-hit).
  V2/V4 dead by association. tree reverted to tip (verified: no port/src diff).
- KILL tL9 E3 drain-outline (lanes/r19-tL9 @aba4109cf, BANKED, enc 2f166885):
  noinline k2+t4 drains. -S green (parse -24%) but PMU RED pre-Air: br +1.96
  SEP / ld +6.24 SEP (+679K) / st +7.41 SEP (+509K) / taken -0.32 wash /
  misses flat / cycles unread. +1.19M memops over ~32k drains = ~37/drain
  call traffic. R2-fuse vindicated. Air never claimed (correct).
  pp N/A (no Air). d77 MOOT-terminated post-kill (R18-D24 precedent stands).
- RANKED matrix (lanes/r19-matrix @9ad81e155, MERGED pins+evidence):
  fresh H9-tip n=70: 23 SEP / 1 OV (zL0d n=65/70 floor cell), zero flips.
  SHIP-CONFIRM 1/1: mL9e 112.77 in bnew (109.30-114.68), rel -0.9,
  gap-share +2.1pp. COGAIN 2/2: mL1e +0.1/+2.9pp, mL5e +0.1/+2.4pp, medians
  inside. HOLD tL9e UNCHANGED +1.1% (88.00 outside-above D21b base by 0.28,
  inside H9 opt band = ship nudge). UNMOVED 20/20. DIV md5 5d68b09c EXACT.
  PGO 5 SEP / 19 OV: tL1e +10.7 / tL5e +4.1 / tL9e +4.0 / mL1e +5.5 /
  mL5e +5.4 (mL9e SEP->OV flip on run9-opt transient, stands as measured).
  0 slower = 10th straight 0-slower round.
- CLOSED memo (lanes/r19-memo @97207554a, MERGED beds+Q/A+drops):
  Q/A 4/4 FORMAL (diff 0): fusion CLOSED all 3 ways (MOVE=NO lag0-DIVs;
  elision SOUND-but-KILLED PMU lo br+6.7/full br+15.5/miss_ld+112;
  STATIC=NONE pmok-refuted) + h1h2-identity NAMED (hunter-killed live) +
  H9-template EXHAUSTED (S6-LEAVE, no second sink). 6 drops. PMU 24/24.
  bytes FULL-lo/full + HOLD/FRESH-lo 0 NEW. bed-only, zero port diff.

## 2. FIRST-HAND VERIFICATION (every filing re-derived, not trusted)

- matrix/pgo/V1: base-tree cmp.py over branch TSVs => CMP-IDENTICAL x3
  (matrix 23/1 + pgo 5/19 + run9-suspect + V1 0/4/20, rows 168/168,
  n=70/70 + 35/35, pins uniform, 0 voids). medians/bands match filings.
- CONFIRM arithmetic hand-verified: rel -0.9/+0.1/+0.1 +
  gap-share (R19port-R18tip)/R19apple +2.1/+2.9/+2.4.
  top-5 gaps recomputed R19 + R18 refs match. L5-neutrality: tL5e +0.0
  (106.25 both, bands nested) + PGO tL5e SEP +4.1. HOLD +0.28 outside,
  inside H9 opt band. D21b ref md5 cc032ff4 + base 87.41 EXACT.
- DIV: datalines md5 5d68b09c == R12-R18 EXACT; per-run 9/3/12/0 x10.
- staged md5s: V1 8784f62e + E3 2f166885 + bases 3fec8aa3 EXACT;
  committed V1 == staged; NVME E3 == staged.
- -S (land .s byte-identical to hunter beds): tip 14572/2745/1186/2419/332
  EXACT. E3: file -3135 + parse -3524/-24% + ld -596 + st -372 + br -421
  (excl-bl recipe) + bl -51 (bl-only; memo recipe -50, 1 blr; resolved).
  V1: file -10 + parse -3 + prfm +3 + ld -15 (ld[rp]) + st +26 (st[pr]) +
  br -2 (b.* only) + bl flat + spill +34 + reload +4 (recipes resolved;
  file = wc -l: 76994/76984/73859 EXACT).
- PMU re-aggregated from cells: tL9 E3 to the digit (+1.96/-0.32/+6.24/
  +7.41); mL9 V1 corroborated (+2.7/+3.3/+5.9/cyc-5; st +2.2-2.7 by
  median/mean vs filed +2.5, non-verdict rounding); memo qformal to the
  unit (24/24 tables EXACT).
- bytes tiers: V1 d77 57904/0 + full 12784/0 + hold/fresh 3008/0 +
  units x2 + smoke 1232/0 x2 (JSON fail_cells 0, times match);
  E3 full/hold/fresh/knoboff div 0 + units IDENTICAL x2 + smoke x2;
  memo FULL-lo/full + HOLD/FRESH-lo PASS logs (NVME, cells match).
- builds/GATE: V1 warn 0/0 + GATE 12 PASS + 0 fail; matrix builds warn 0/0
  + GATE 264 PASS + oracle-now == pinned cc1e7e4b EXACT + ev 767 + pgo 47
  files EXACT. matrix port diff = EXPECT pins only.
- merged-tree sanity: make unit + selftest rc=0 (1067 PASS + 6 XFAIL +
  0 FAIL, warn 0; sabotage FAILs as expected). port/src+include+tests ==
  base (land adds pins + records only).

## 3. LAND RULINGS (D21b; Q3; units count; E0; no Air; layout standing)

- D21b +0.5 BANKED-VIA-TIP (hunter reconcile-by-price CONFIRMED land-side:
  H9 abh9 tL9e +0.5 OV == D21b air1 +0.5 OV, same atom; S7-guard shape in
  tip; E0 residue killed by -S cold-path lottery). no rebase needed.
- Q-r19-mL9-3 carried to R20/S36 unanswered (memo wrapped post-commit
  despite resident pledge; dispatch ruled proceed-on-beds + parent
  realerted; verdicts independent: nothing named >=5). Q2a answered
  from M9-2 FORMAL (S6-LEAVE) stands.
- units count: tL9 1067 vs brief 1076 = counting-method delta (per-binary
  ^PASS vs make-unit linestart); land merged-tree make unit = 1067/6/0
  matching tL9 absolute; both lanes IDENTICAL-base + 0 FAIL. gate passes.
- E0 variant source NVME-only (wiped per hygiene); -S kill record stands
  in DROP-r19-tL9-e01 (cited-as-filed, recipe pinned by E3 corroboration).
- no union re-measure: zero ships => no union exists. layout-perturb gate
  NOT run by any lane (no ship claims; standing gate awaits future stack).
- gap-share conv: R18-conv (R19port-R18tip)/R19apple, verified x3.

## 4. COMMS GRADE: A (triples audited, land-tail clean)

- dispatch ack-log: 433 total; R19 rows 140/140 triples; 7 breaches ALL
  pre-boot R18-stem arrivals; post-boot 133/133 sub-15s (claim 125/132
  corroborated in kind, broader match stricter).
- Q/A 4/4 FORMAL diff 0 + Q3 open-carried (graded above, not memo's wave
  grade). drops 24/24 triaged. Air matrix n=70+PGO + mL9 V1 n=35 clean
  (claim-poll + idle-checks + cool-downs kept; 1 pre-CONFIRM form breach
  retro-CONFIRMED, logged). PMU mL9 10/10 -> memo 24/24 -> tL9 13/13
  verified, 0 raws. land-tail: ANNOUNCE + hb + DONE, all sub-second.
- memo: 1 SLA breach (~20min PRELIMs, owned+closed) + 1 truncated-pop
  (owned+fixed) + resident-pledge wrap (graded, Q3 carried).

## 5. EVIDENCE + CARRIES (S36 seed)

- tmp/r19land/: land cmp x3 + DIV log + -S census + PMU re-agg +
  md5.txt + merged-tree units/selftest log. land drop gates1.
- banked (NOT merged): mL9 V1 vehicle + Air kill (7af283f81) + tL9 E3
  staged + PMU kill (aba4109cf). merged: matrix + memo + 24 drops +
  4Q/4A + dispatch + this parent.
- S36: bestcall micros (~1-2%, unbuilt) + expert-SIMD (~1%, exactness
  risk) + peek-mixed (Q3 carry) + persistent-context API (memset 4% +
  malloc) + emit-side (parked shared-emit) + tL9d sliver +6.0 OV watch
  + PGO-stack closer standing by. next wave needs a FRESH mechanism
  (fuse/prefetch/sink/tabinit ALL dead R19).
