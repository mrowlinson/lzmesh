# LANE-R27-TL5D (r27-tL5d: L0-ship gate + NEW stack leg hunt; DRAFT)

lane: r27-tL5d | base 2b7238fd4 | branch lanes/r27-r27-tL5d | worktree $NVME/wt-r27-r27-tL5d.
territory: flagship-A tL5d/L0. bank: lanes/r26-tL5d@95d03b6ba (d1 HOLD, L0d +19.5/+17.9 banked, D3 killed).

## 1. T1 L0-SHIP GATE (design DONE, bytes pending slot)

- PRE-REG v1 db99cbf2 (filed pre-data, ZERO R27 Air bytes): flagship tL0d,
  PRIMARY std, vehicle d1 (5a147a81), warmed-k7 SECONDARY non-binding.
- banked R26 G1 n=35 std (re-read first-hand): tL0d +20.1 SEP + mL0d +17.9
  SEP, 2 SEP/22 OV/0 slower; tL0e -1.0 OV / mL0e -0.3 OV (inheritance shape
  vs PGO-alone). warmed vetoes (tL0e -1.3 SEP) -> std primary quarantines it.
- package @0dbefb792: PRE-REG + dec-tip/d1/bench-w (5/5 pins EXACT, zero
  drift) + r27ab-{pre,gate,laypad,bytes}.sh (sh -n clean).
- SHIP iff 8-way (a)-(h) incl laypad PASS + FULL/HOLD/FRESH/d77 NEW=0
  std+PGO + units TRUE-scalar + smoke x2 + profdata pinned.
- pp on R27-matrix anchors only (matrix COMMITTED tL0d/mL0d anchors at
  job1 pull+rank, m1791184901); Q2 asks land flagship-arity + FRESH sense.
- addendum prereg2 (pre-data): falsifier gains opt-tail scan per t3watch1.
- Q2 PRELIM (memo opinion, land rules): single-flagship binds + FRESH
  byte-tier suffices (fresh-train NOT owed) + laypad concur. PRE-REG v1
  confirmed on all 3; dual numbers reported disclosed-not-gated.
- Q2 FORMAL 07:34Z (memo opinion, land adjudicates): single + FRESH-tier +
  laypad + prereg2 ALL CONCURRED. no bed owed. STANDBY NEXT (dispatcher):
  on RELEASE -> CLAIM + idle-verify + CONFIRM -> prescreen n=14 -> gate
  n=35 serial same claim. matrix oracle 1e627ce5 cited (their gate).
- memo sized T2 shortlist into 4 families (SFX pair->(a), MC->(b),
  ESC->(c), NEW-vs-REP covariate); beds after mL9-1 FORMAL.
- R27 anchors DELIVERED (matrix-1): tL0d 2136.75 (1984.13-2475.25) /
  mL0d 2314.81 (2272.73-2314.81) MiB/s. gate pp UNBLOCKED (same-wave).
- inheritance refs (matrix-2 PGO-alone R27): tL0e -1.4 OV / mL0e -2.8 OV
  (L0 PGO ~0, 15th round); tL0e drop-1 -1.3 OV (R26 SEP limit gone).
- DROP-r27-memo-duall01: READ, ignored (encode m8/acc_put_l0, out of terr).
- status: slot matrix-held (job1 running ETA ~620s + job2 PGO); prescreen
  submit after RELEASE.

## 2. T2 NEW STACK LEG HUNT (source pass DONE, beds pending memo FORMAL)

- D1-stack-add 0.0 PROVEN (std +3.3 OV reproduces B1B2a EXACTLY); no more D1.
- Q1 filed + PRELIM consumed: suffix-addr BED FIRST; prize needs
  PGO-misshape, not share; no leg pre-bedded >=5-plausible.
- source pass (dec-d1.c 2777-3007, fast loop): 5-candidate shortlist sent to
  memo (m1791184781): SFX-MASK (sb census) / SFX-WINMISS / MC-LADDER /
  LIT+ML-ESC / NEW-vs-REP. rotation-unroll explicitly excluded (D3 lesson).
- vehicle burns gated on FORMAL verdict table.
- staged (UNBEDDED, pre-FORMAL prep): dec-t2sfx.c e3781a97 = d1 + SFX-MASK
  table (3 sites eq/fast/generic, table values programmatically verified,
  cc -fsyntax-only clean 1.5s warn0). byte-identical by construction
  (table[sb]==(1u<<sb)-1, sb in 0..31).
- T2 CLOSED NO-VEHICLE (t2verdict1): Q1 FORMAL (WINMISS dead, MC/ESC/WBLK
  micro, SFX sole hunt) + memo -S price (+11 lines/+2 ld, ALU floor, no
  1-insn form) => DO NOT BURN. zero T2 burns. feeds land S44 seed.

## 3. T3 WARMED RIG (pre-registered)

- k=7 secondary, banked recipe verbatim, falsifier = run-parity + drop-1
  directional. rig-gap resolution only; verdicts non-binding.

## 4. RUN LOG

- slot CLAIMED 07:44Z (NEXT-r27-tL5d-1); idle-verify green (load 1.03,
  8cpu, 27.0.1, clang 21, queue-idle); CONFIRM m1791186237.
- prescreen SUBMITTED gate remote pid 79553 uncapped (r27ab-pre.sh n=14
  REPS=7). push 44.6MB EXACT (speedup 310x incremental).
- prescreen DONE GO: tL0d +20.1 / mL0d +17.9 SEP, 0 slower, drop-1 agree,
  oracle 1e627ce5, PGO-IDENT 24/24 x2, warns known-class. banked medians
  EXACT. evidence da8acccc9/d23f55d6f (text-only). RUN-STOP m1791186696.
- gate SUBMITTED pid 80057 uncapped serial same claim (stack + stackW n=35).
- gate DONE: tL0d +20.1 / mL0d +17.9 SEP, 0 slower/0 suspect, pp +31.8/+21.4,
  falsifier clean (drop-1 tL0e -1.2 flagged). ship-conds (a)-(c) MET.
  RUN-STOP m1791187099. laypad SUBMITTED pid 80928 serial same claim.
- laypad1 DONE: v1 FAIL AS WRITTEN (laystd 0/24 EXACT-median; laypgo tL0d
  +0.0 EXACT / 4 ENC SEP / 0 slower; drop-1 recomputed 7 faster). MECHANISM:
  code-driven prize (code +20.3 ~= stack +20.1) => v1 tested PGO-marginal
  (~0), unsatisfiable-by-construction. v1 FAIL recorded, no redefinition.
- prereg3 (pre-data corrective: tip-vs-perturbed-d1, PASS tL0d>=5 both + 0
  slower) + Q3 (adjudication) filed. laypad2 429bd3b6 SUBMITTED pid 81631
  serial. RUN-STOP m1791187460. land adjudicates v1-fail vs intent.
- laypad2 DONE PASS (L2a tL0d +19.5 / L2b tL0d +20.1 SEP, 0 slower/suspect,
  drop-1s agree, PGO-IDENT 24/24 x2, warns known). ship-cond (d) MET on
  intent (Q3 PRELIM: corrective-PASS ships, land rules).
- slot RELEASED 08:1xZ (REPORT+RELEASE m1791187825 x2; remote cleaned 13M;
  mL9 NEXT). PENDING: bytes (e)-(h) on batch window (GRANTED post-mL9/land-timing).
- Q3 FORMAL: (d) MET on corrective-intent (memo opinion, land adjudicates).
  Q/A 3/3 FORMAL, diff 0. evidence self-verify: 3/3 cmps IDENTICAL recompute.
- bytes SUBMITTED 08:35Z batch remote capped 4G/2cpu (early-window ruling;
  held till 08:35Z, slot absent). kill-on-land-claim ARMED. RUN-START
  m1791189370. covers (e)-(h). ETA ~2.5h.
- bytes DONE HALT-as-designed: (f) units 1067/0 x2 + (g) smoke 4928/0 x2 +
  FULL 0/0 MET. HOLD 3/FRESH 8/d77 90 x2, 101/101 ENC_DIFF zero-dec-side
  (dec-only vehicle exonerated by construction). (e) needs tip-baseline
  NEW-diff: tipbase SUBMITTED pid 72327 (tip tiers + cell-ID diff + scalar
  echo). RUN-STOP m1791193942. drop bytes1 filed.
- ERRATUM (f) VOID (flex8 catch, self-confirmed): m19-cli-cap SKIP, no
  ./port_cli (1074/1067+SKIP vs bar 1083/1076). bytes1 (f) claim WITHDRAWN.
  fix: r27ab-units.sh (port_cli first both modes) queued post-tipbase.
  tipbase scalar leg inherits SKIP (VOID on arrival, superseded).

## 5. VERDICTS (FINAL: SHIP-conditional, land adjudicates + lands)

- T1 L0-ship (d1 vehicle, tL0d flagship): (a) 0-slower + (b) tL0d +20.1 SEP
  (+31.8pp) + (c) mL0d +17.9 (+21.4pp) + (d) corrective-PASS (L2a +19.5 /
  L2b +20.1, 0 slower; v1-FAIL recorded, Q3 FORMAL (d)-on-intent) +
  (e) NEW=0 (FULL 0/0; HOLD/FRESH/d77 tip-equal sets) + (f) units
  1083/1076/0/0 x2 + (g) smoke 4928/0 x2 + (h) profdata pinned. ALL MET.
- T2: NO-VEHICLE (SFX ALU-floor priced; all legs micro/dead). T3: warmed rig
  secondary as pre-registered (veto quarantined, reproduces).
- wave criterion: DELIVERED narrowed-gate variant (>=5 SEP + 0 slower +
  laypad PASS + NEW=0 + TRUE-scalar + both conventions). land lands.

## 6. CONSUMES

- DROP-r26-tL5d-{d1,d3,verdict1,verdict2,prereg1,prereg2} + R26 G1
  cmp-stack/stackW (first-hand) + r26ab-{pre,gate}.sh + r24ab-laypad.sh +
  bench-warmup.diff + RULING-L0-DROP1-ENCODE + RULING-PGO-SHIP +
  DROP-r24-land-gates1 + LANE-R24-LAND (tier counts) +
  ANSWER-r27-tL5d-1-PRELIM + BUS-UP r27.
- DROP-r27-mL9-{prelim1,e1sites1}: READ, ignored (encode-side E1/P2, out of
  territory; no decode/L0 interaction except shared PGO-lean background).
