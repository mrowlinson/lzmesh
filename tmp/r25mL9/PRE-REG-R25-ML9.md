# PRE-REG-R25-ML9 (binding for ALL r25-mL9 Air burns; filed BEFORE any data)

lane: r25-mL9 | base lanes/lane-4 @7b4e78291 (R24 land, tL5d pure-PGO SHIP tip).
filed: 2026-10-04T19:10:00Z. mailbox: DROP-r25-mL9-prereg1.md (same rules).
status: ZERO r25-mL9 Air bytes (no push/submit).
memo: Q-1 filed in parallel (garnish/shape direction). B1reg NOT gated on memo
ink (staged re-gate; warmed rig VALIDATED by RULING-L0-DROP1-ENCODE sec3 +
R24 falsifier clean x2). garnish/shape burns gated on ANSWER-1 or land-gate
fallback (R23 Q-tL9d-1 / R24 PRE-REG-v2 precedent) if memo dark >2h past need.

## 1. RIG (uniform, both arms, all cells, all burns)

- bench.c + BENCH_INNER_WARMUP=7 (R24-WARM diff re-applied verbatim, recipe
  tmp/r24mL9/patch/bench-warmup.diff; default-identical gated first-hand x4
  before any burn: orig/unset/=1/=7 row-structure IDENTICAL, rc0, stderr empty).
- gated A/B interleaved (run_gated.sh --ab), WARMUP pair discarded (standing),
  load gate (2x ncpu), taskpolicy pin default.
- shapes: B1reg RUNS=5 REPS=7 (n=35); prescreens RUNS=2 REPS=7 (n=14);
  gate RUNS=5 REPS=7 (n=35); laypad RUNS=5 REPS=7 (n=35). REPS=7 everywhere.
- scripts (port/bench/air/r24mL9/, staged R24, md5-pinned at burn): r24ab-gate.sh
  (B1reg VEHICLE=v0 + gate), r24ab-prescreen.sh (prescreens), r24ab-laypad.sh
  (laypad VEHICLE=v0). R25 scripts only if a NEW vehicle ships (same shape).

## 2. VEHICLES + PINS

- base arm (all burns): tip-noPGO = enc 3fec8aa3 + dec 0dae2df4 (tree).
- V0: enc-07700a11.c 07700a11... (banked B1+P2+M3) + T0-PGO Air-trained
  (recipe: bench-gen -n 3 all + -n 200 -l 0, verbatim).
- lay twin: enc-laypad.c 8d3787b0 (R23 laypad7, IDENT 12/12, shift proven).
- droprep1.py 255ef543 (script-enforced).
- NEW vehicle (garnish/shape track only): V0 + one garnish; pins filed in a
  pre-burn DROP before its first prescreen; L0-inert static dispatch proof
  required (DROP-huf1 method); diet/M2 class FORBIDDEN in PGO stacks (R24 ruling).

## 3. BURN ORDER + DECISION RULES (no re-runs, p-hack clause honored)

- B1reg: staged V0-warmed gate (n=35). ONE run. Ship claim iff ALL: (a) mL9e
  >=5 rel-pts SEP primary; (b) 0 SEP-slower primary (mL0e PRIMARY-veto ABSOLUTE
  per RULING-L0-DROP1-ENCODE rule 2); (c) L5 HELD (no L5 SEP-slower either
  analysis); (d) falsifier clean (sec 4); (e) bytes PASS (sec 5); (f) B3 laypad
  PASS after (0 SEP either way flagship, both analyses).
- B1reg GREEN -> B3 (staged laypad VEHICLE=v0, n=35, ONE run). PASS -> SHIP.
  FAIL -> HOLD (layout).
- B1reg RED-flag-only (mL9e <5 SEP-or-OV, mL0e OV-or-better primary): garnish
  track. <=2 prescreens (n=14, ONE run each, distinct vehicles) + <=1 gate
  (n=35, best GREEN vehicle). prescreen GREEN iff mL9e >=4.5 (SEP or OV) AND
  0 SEP-slower primary AND L5s neutral-or-better primary. gate ship bar = B1reg
  rules (a)-(f) + laypad. no GREEN prescreen -> HOLD.
- B1reg RED-veto-only (mL9e >=5 SEP, mL0e SEP-slower primary): shape track.
  ONE variant n=35 (train and/or code; picked by bytes + local -S + ANSWER-1,
  filed pre-burn). ship bar = B1reg rules (a)-(f) + laypad. else HOLD.
- B1reg DOUBLE-RED (flag <5 AND mL0e SEP): ONE combined prescreen (n=14) +
  gate iff prescreen GREEN (same rule), else HOLD.
- cap: B1reg + <=2 prescreens + <=1 gate + <=1 laypad = <=5 burns. burn order
  fixed at filing; vehicle/var choices filed pre-burn per branch.

## 4. ANALYSES (pre-registered; NOTHING else computed)

- primary: standard cmp.py (no drop). secondary: drop-1 (verbatim droprep1.py
  --drop 1 + cmp.py). ship math on PRIMARY only.
- secondary SEP-slower in an L0-enc cell with PRIMARY clean + vehicle proven
  L0-inert + lean == PGO-alone lean within noise = flagged limitation, NOT veto
  (RULING-L0-DROP1-ENCODE rule 1, encode-side extension). PRIMARY SEP-slower
  anywhere = NO SHIP (rule 2, absolute).
- falsifier (armed): under k=7, secondary~=primary expected. secondary-flip-
  with-primary-OV -> HOLD + report. wild primary deviation vs R24 shapes
  (flag +/-2, mL0e sign flip) -> HOLD + report.
- FORBIDDEN: drop-k (k!=1), re-runs till green, analysis swaps, vehicle swaps
  after gate (laypad vehicle == gate vehicle, enforced by record).
- suspect-run rule: stay in data (logged reason + re-run only, never cut).
- pp: rel-uplift pts + gap-share pp. anchor = R25 matrix msg (R24 295.51 cited
  until then, disclosed).

## 5. BYTES GATES (V0 + any NEW vehicle; ship config = PGO binary)

- V0 (banked R23 + R25 re-verify on tip BEFORE B1reg claims ship; B1reg may
  submit with tiers in flight, B3/ship requires ALL PASS): units x2
  (default + TRUE-scalar forced rebuild, 0-cc-lines check) + smoke x2 1232/0
  vs Apple oracle + HOLD/FRESH 3008/0 + FULL 12784/0 + d77 57904/0 (0 NEW,
  base-vs-tree) + PGO-IDENT 12/12 + -S gate for NEW code only (V0 -S banked).
- NEW vehicle: full bytes (same list) PASS before its gate; prescreen may fly
  on IDENT 12/12 + units x2 + smoke x2 + -S (tiers in flight, disclosed).
- knob: default-identical gate (sec 1) before B1reg submit.

## 6. HYGIENE

- dispatcher claim-poll -> CONFIRM -> submit; idle-check + 60s cool-downs
  between runs; RUN-START/STOP; pulls complete; remote-clean; RELEASEs.
- serial: 1 holder; yield to older claims; queue, never contend.

## AMENDMENT v2 (lay track; filed pre-data, ZERO Air bytes)

- TRIGGER: T1 archaeology closed the train-massage branch (T1 = L0-mass CUT
  200->25, u37-identical: wrong direction for an L0-shape fix; more-L0 T3
  killed R23). the lay twin (8d3787b0 = V0 + emitted-never-called pad,
  IDENT 12/12, zero code delta, L0-inert by construction) is the best
  veto-only vehicle: a pure layout re-roll of the trained profile with no
  code-collision risk. supersedes sec3 shape + double-red branches only.
- SHAPE TRACK (B1reg veto-only: mL9e >=5 SEP + mL0e SEP-slower) = LAY TRACK:
  . B2pre: staged r24ab-laypad.sh VEHICLE=v0 BENCH_RUNS=2 BENCH_REPS=7
    (n=14, veh-PGO vs lay-PGO, ONE run). cmp reads lay-vs-veh. GREEN iff ALL:
    (a) mL9e lay-vs-veh rel-pts DELTA >= -0.3 (flag holds; no SEP-slower);
    (b) mL0e lay-vs-veh lay-faster DELTA >= +1.5 rel-pts (shape-fix signal);
    (c) 0 other SEP-slower lay-vs-veh primary; (d) falsifier clean
    (secondary~=primary). RED -> HOLD.
  . B2pre GREEN -> B2gate: r25ab-laygate.sh (base-noPGO vs lay-PGO,
    md5 7c65df9b2322f991ba9adaed3773fe35, n=35, ONE run). ship claim iff full
    bar sec3(a)-(f) with lay as vehicle + B3 laypad-of-record (staged
    r24ab-laypad.sh VEHICLE=v0 RUNS=5 REPS=7 n=35; veh IS lay's twin;
    PASS = 0 SEP either way flagship both analyses).
- DOUBLE-RED (flag <5 AND mL0e SEP) -> same lay track; B2pre GREEN rule (a)
  becomes: mL9e lay-vs-veh DELTA >= +(5.0 - B1reg_flag_pts) (closes the
  measured gap; e.g. B1reg +4.7 -> need >=+0.3); (b)(c)(d) unchanged.
  B2pre GREEN -> B2gate + B3 (same bar). else HOLD.
- lay bytes: IDENT 12/12 in-gate (banked R23, re-verified every burn) +
  V0 tiers cover B2pre (bytes-identical by construction); lay-PGO tiers
  (units x2 + smoke x2 + HOLD/FRESH/FULL + d77, 0 NEW) run locally after
  B2pre GREEN, PASS required before any lay ship claim.
- no memo gate on lay track (zero code delta; scripts pinned). Q-1 still
  steers the garnish (flag-only) track. burn cap unchanged (lay path = 4).
- v1 timestamp stands (19:10:00Z, pre-data); this amendment same condition.

## AMENDMENT v3 (pert track; filed pre-data, ZERO Air bytes)

- TRIGGER: memo ANSWER-1 FORMAL + ADD1 (locus pinned L1+L2, perturbation
  battery P1/P2/P3 ranked 20-30%-class, trains killed, prereg2 concurred)
  + my -S (P1/P2 move 166 fns incl real inline flips: decision-moving,
  diet-class+). Supersedes v2 shape ORDER (lay demoted, not deleted).
- SHAPE TRACK (B1reg veto-only OR double-red) = PERT TRACK:
  . B2pre-P1: r25ab-pertpre.sh VEH=pert1 (md5 ef128afe541c303628f648f35743058b,
    veh-PGO vs pert1-PGO, RUNS=2 REPS=7 n=14, ONE run). GREEN iff (a) mL9e
    pert-vs-veh DELTA >= -0.3 (veto-only) or >= +(5.0-B1reg_flag) (double-red);
    (b) mL0e pert-faster DELTA >= +1.5; (c) 0 other SEP-slower primary;
    (d) falsifier clean. RED -> B2pre-P2.
  . B2pre-P2: same script VEH=<P2 pick> (ONE run, same GREEN). P2 pick =
    memo's count choice (msg/answer) else default u2; filed in DROP-pert2
    before any pert burn. the unpicked file never burns.
  . first GREEN -> B2gate: r25ab-pertgate.sh (md5 fcf1bfb1cabd921aad6f3b571f623fe6,
    VEH=winner, base-vs-pert n=35, ONE run, full bar sec3(a)-(f)) -> B3:
    r25ab-pertlay.sh (md5 808e1d675b3da3e162a384fd918941a3, VEH=winner,
    winner-PGO vs twin-PGO n=35; twins pre-built by mk_pertlay.py md5
    07d81999aee5801a226d2a27f941aaf9 + pinned: pert1-lay 76a21978...,
    pert2u2-lay 4eecbfb6..., pert2u4-lay 399af930...; twin bytes IDENT
    gated in-run; PASS = 0 SEP either way flagship both analyses).
  . P1 RED + P2 RED -> HOLD. lay-pre CUT as dominated (address-only ~5-10%
    vs decision-moving 20-30%-class); P3 + lay + runscan seed R26.
  . cap: B1reg + P1pre + P2pre + gate + B3 = 5 (v1 cap stands).
- Q-2 k-mid burn WITHDRAWN as superseded (targeted battery dominates;
  Q-2 stays on record for R26 methodology; land need not rule).
- LOCUS-VEHICLE carve-out (v1 sec2 proof requirement): P1/P2 touch the L0
  path BY DESIGN (memo-blessed locus fns r2_emit_write/put_l0). soundness =
  bytes gates (IDENT 12/12 + units x2 + smoke x2 + -S pre-prescreen; tiers
  PASS pre-gate-ship) + measured mL0e/flagship on Air. no static L0-inert
  claim for locus vehicles (ADD1: gated by measurement, never by proof).
- P1/P2 pins: pert1 490c650412a0a10951b1a451739e1496 (mk_pert1.py cef8364e...);
  pert2u2 725cecbf46c85bb21c1b2ac74641f31b / pert2u4 6d7edb81e82bdb17153f03f8cd41bc9e
  (mk_pert2.py cab261f9...). laygate script (v2) retained for record only.
- garnish track (flag-only) UNCHANGED (FORMAL tickets #1 runscan/#2 h3;
  vehicle TBD by bytes+FORMAL, filed pre-burn).
- v1 timestamp stands (19:10:00Z, pre-data); v2 stands except shape-order
  superseded here; this amendment same condition.

## AMENDMENT v4 (P2 = pert2a, order P1->P2a; filed pre-data, ZERO Air bytes)

- TRIGGER: memo p1valid1/p2valid1 (P2 mechanism = over-unroll, P2a(1) both
  loops restores TIP r2 to base; memo re-ranks P2a first) + my V0 -S:
  on V0, P2a r2_emit_write is IDENTICAL to veh (0 fully-normalized diff;
  V0's profile does not over-unroll the m8 loops), while V0 r2 IS inflated
  (+315: nopgo 1457 -> PGO 1772) by a NON-unroll mechanism (OPEN).
- P2 FILE = pert2a (abea388d..., mk_pert2a.py 3e2a96b9...; unroll_count(1)
  both m8 loops, memo spec verbatim). pert2u2/pert2u4 SUPERSEDED (pro-
  inflation direction: r2 +493/+971; never burn; files remain for record).
- ORDER = P1 first, P2a second (v3 order STANDS; memo's P2a-first
  respectfully DECLINED with V0-evidence cause: on the burn vehicle base
  (V0), P1 is the ONLY variant with a locus move (r2 -217 anti-bloat as
  designed); P2a's r2 lever does not engage (identical), leaving only its
  166 global flips (same profile-summary class as P1's). P1 dominates on
  mechanism; prescreens decide empirically either way.
- scripts REPINNED (VEH=pert1|pert2a): r25ab-pertpre.sh dcdbd3b7...,
  r25ab-pertgate.sh 7822ecc6..., r25ab-pertlay.sh c7c74af2... (sh -n clean).
  twins pinned: pert1-lay 76a21978..., pert2a-lay bfea5ef6... (mk_pertlay.py
  b107fdb1...; u2/u4-lay twins orphaned, never burn).
- B2pre GREEN rules, cap (5), locus carve-out, garnish track: UNCHANGED (v3).
- P2a gates at filing: warn0, IDENT 12/12, PGO rc0, -S 166 fns (r2 identical,
  globals flipped). units/smoke/tiers running.
- v1 timestamp stands (19:10:00Z, pre-data); v2/v3 stand except superseded
  above; this amendment same condition.
