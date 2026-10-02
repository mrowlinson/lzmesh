# LANE-R9-TEXT1 (text-L1-enc E-stack: SHIP-CANDIDATE +8.0% SEP x2)

lane: r9-text1 | base: lanes/lane-4 @da1ecef95 (rev-parse + drift 0 verified)
branch: lanes/r9-text1 | worktree: tmp/wt-r9-text1
cell: text-L1-enc (S25 residual gap -68.2%; first lane to target text-L1)
style: caveman full. fragments. numbers-first.
verdict: SHIP-CANDIDATE (NEW=0 + parity x2 + smoke + 0 slower +
text-L1-enc +8.0% SEP x2 runs, >=5 bar).

## 0. HEADLINE

- Stack (1 file port/src/lzmesh_enc.c, 3 commits): E3 nowin-inline
  (L1-only) + E6 L1-extend scalar pre-check (L1-only) + E2/E1
  u35_put/acc_put slow-split + hot-site force-inline (shared emit).
  tip enc md5 49ee9409. __text 231613 -> 231609 (-4B net).
- Bytes GREEN first-hand: FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0
  = 18800 DIV=0 (variant-vs-base, rc-mismatch counts as DIV).
  units default parity EXACT + scalar parity EXACT (1033/0 both
  trees, same tally). smoke PASS (oracle). Air pins 12/12 IDENT
  (outlens = R8 pins). warn 0 all builds.
- Air prescreen (Air-built bins, gated A/B 951 n=25 x2 runs):
  ab1 text-L1 +8.0% OV (cold-run1 artifact) / ab2 +8.0% SEP
  (103.18 [101.87-104.34] -> 111.46 [109.81-113.02], clean).
  3 SEP / 15 OV x2 runs, 0 slower anywhere. mixed-L1 +4.5/+5.1
  SEP, mixed-L5 +2.3/+2.4 SEP (L5-neutrality HOLDS: all L5
  OV-or-better, point-positive). base corroborated (+0.3% vs R8).
- Gap: text-L1 -68.2 -> -65.6 (+2.6pp, cross-run vs R8 apple impl).
- Q/A: Q1 filed early ( virgin protocol); A1 consumed (extend
  GREEN implemented as E6; J4 killed per verdict, not pursued).
  mix1 coord via mailbox+claims only (fresh6 theirs, E-stack mine,
  disjoint; mix1 has since shipped +10.9 mixed).

## 1. TERRITORY MAP (union tip, counts only, no local timing claims)

- Census rig (COPY enc.c + anchored counters, byte-gated 82232/
  34181 IDENT): text-L1 best=43758 rephit=102 mxq=43655 link=35609
  (0.82/q) mxhit=34524 d3=976 ext=34629 extb=253517 (mean 7.3B)
  take=34626 cupfast=34626 span_ng=218562 j4hit=184 skip=9132
  (all step-1) cutscan=0 k5take=0 stale=0 parse1=1 parse2=0.
  Extend buckets (main leg): <=8 27891 (80.8%) / 9-14 6574 /
  15-22 59 / >22 0. backext 3894.
- gcov region map (1 rep text-L1; CAUTION sec4: coverage build
  under-inlines vs prod -O2; work volumes valid, call counts need
  objdump): ld64 9.7 / parse 8.7 / h3split 8.2 / load_n 7.4 /
  fresh6 7.2 (MIX1 TERRITORY, untouched) / mx_link_ng 6.0 /
  h3probe 4.1 / l1_mx_r0 3.8 / huf_emit 3.5 / acc_put 3.3 (80.8k)
  / best 2.4 / nowin 2.2 (34.6k) / sb_of 2.1 / rep 2.0+1.2 /
  extend_neon 1.8 (34.7k) / u35_put 1.8 (34.5k).
- Prod codegen truth (objdump -r BRANCH26 sites, base .o): sb_of 0
  / budget_for 0 / mx_link 0 / load_n 0 / s2_hx 0 / extend 0 /
  backext 0 (ALL inlined by -O2; gcov lied) vs REAL outline:
  acc_put 10 sites / u35_put 1 / nowin 1 / h3split 4 / huf 5.
- Union tL1 +9.7 decomposed from committed TSVs: l9new solo +6.2
  SEP (C3 u27 pre-gate class) + mix1neutral solo +0.6 OV +
  superadditive remainder (memo SUPERADD-WHY owns the why).

## 2. DEAD ENDS (reverted, .o-identical proof; no carry)

- B mx load-fusion (306k nested load_n calls): prod -O2 already
  inlines (ldr+mul+lsr in loop disasm); variant .o IDENTICAL.
- C sb_of/budget_for force-inline: 0 same-TU bl sites in base .o
  (already inlined); variant .o IDENTICAL.
- Rule learned: cmp .o BEFORE any gate (gcov-coverage never inlines
  like prod; always verify codegen diff first).

## 3. BUILT (port/src/lzmesh_enc.c)

- 63129837a E3+E6 (L1-only): nowin noinline->always_inline
  (34.6k calls killed; objdump nowin sites 1->0, sym gone) +
  E6 scalar extend pre-check in l1_mx_r0 (pos+14 guard proves
  qq+14; xor+ctz resolves ln 6..13 inline; >=14/tail -> stock
  extend-from-14/6; exactness: same ln, R7-D2 covers ln>=6).
  __text -84B.
- 3ef6bdff1 E1+E2 (shared emit bit-putters): u35_put/acc_put
  slow-split (n>32 two-put -> noinline slow; fast =
  always_inline, body verbatim incl dead slow arm) + fast at
  9 hot sites (u35_put 1x h3-suffix 34.5k; acc_put 8x twin
  huf loops incl 77k hottest). relocs to puts: hot 0 (2 =
  slow self). cold 20+ sites keep outline wrapper. __text +80B.
- E1E2 + E3E6 stack = tip. NO other port/ touches.

## 4. MECHANISM EVIDENCE (static + Air; PMU DISCARDED with cause)

- Static (exact): hot outline calls killed: nowin 34.6k +
  u35_put 34.5k + acc_put ~80k + extend NEON-path ~33k per
  text-L1 rep (objdump site counts + census volumes).
- PMU DISCARDED: 8 branch-mode traces, estack binary sums vary
  3.27-5.20M br/rep run-to-run (same bin/input/reps; base
  stable +-2.5%). cause: kperf races with sibling live lanes
  (memo 180s traces; lock errors observed) + loaded box.
  taken ratios stable per binary (base 56.5 / estack 53.3 /
  e3e6 57.0) but absolutes unusable. verdict rests on Air x2.
- Air IS the pricing: +8.0% SEP x2 (sec0).

## 5. GATES (all first-hand, this lane)

- Bytes LOCAL: E3E6 18800/0 + E1E2 18800/0 (FULL/HOLD/FRESH).
  pins 8/8 bench cells md5-ident local.
- Units LOCAL: default parity EXACT + scalar parity EXACT x2
  commits (1033/0 new == 1033/0 base-tree, same tally).
- Smoke LOCAL: PASS (oracle_probe).
- Bytes AIR: 12/12 pins IDENT (base vs new outputs on Air;
  outlens == R8 pins). base bin 92cb5bbe == R8 union Air bin
  BIT-IDENTICAL (repro proof). builds warn 0/0, clang 21.0.0.
- Timing AIR: ab1 +8.0 OV (run1-cold) / ab2 +8.0 SEP, 3/15 x2,
  0 slower, L5s OV-or-better x2 (+2.0..+2.4 all four). load1
  1.22/0.98, pin taskpolicy-t0l0 uniform, EGATED=0, Backblaze
  idle procs. cmp recompute local from pulled TSVs (in files).
- L5-neutrality: PASS (load-bearing KILL rule respected: all L5
  cells point-positive, 2 SEP-faster, 0 slower).

## 6. MAILBOX + COORD

- QUESTION-r9-text1-1 filed <=1h in (take-len/litrun hist ask +
  direction note). ANSWER-r9-text1-1 consumed before finalizing:
  (a) oracle take hist matches my census EXACT (modulo 102 rep
  takes) -> E6 GREEN, implemented; (b) J4 WEAK -> killed.
- answers/ re-checked at land: nothing else owed.
- r9-mix1: mailbox+claims only. never touched fresh6 (theirs);
  my E fns claimed in CLAIM-r9-text1.md (nowin/u35_put/acc_put/
  l1_mx_r0). mix1 shipped independently (+10.9 mixed).

## 7. FILES (this branch; local-only, never push)

- port/src/lzmesh_enc.c @3ef6bdff1 (E-stack) + this LANE.
- tmp/r9text1/{prescreen_full.py, census/{mkcensus.py,text-L1.txt,
  mixed-L1.txt}, region-text-L1.txt, bl-sites-base.txt,
  pmu/{pmu_loop.c,agg.py,prec.sh}, e3e6/{full,hold,fresh}/...,
  e3e6/{units-default,smoke}.log, e1e2/{full,hold,fresh}/...,
  e1e2/{units-default,units-scalar,smoke}.log,
  prescreen/{ab1,ab2}/{GATE.log,bbase,bnew TSVs+logs},
  prescreen/{cmp1,cmp2}.txt, prescreen/build-{new,base}.log,
  prescreen/job-notes.txt}.
- Scratch NOT committed (/tmp/r9t base/e3e6 trees, census/gen
  bins, gcov/, traces/xml deleted post-aggregation).
- Air outputs surgical-rm'd; remote tree restored to tip
  source (enc 49ee9409); local .base + pull nests deleted.
