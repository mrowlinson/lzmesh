# PRE-REG-R24-ML9 (binding pre-registration for ALL r24-mL9 Air burns; filed BEFORE any data)

lane: r24-mL9 | base add6cd20d | filed 2026-10-04T14:59:50Z (10:59 ET).
mailbox filing: DROP-r24-mL9-prereg1.md (same rules, timestamped).
status at filing: ZERO r24-mL9 Air bytes collected (no push/submit yet).
memo gate: B1 gated on ANSWER-r24-mL9-1 Q1 FORMAL concur. fallback if memo
dark >2h past filing: proceed land-gated (disclosed, dispatcher witness);
any memo amendment before B1 submit SUPERSEDES this doc (re-file v2).

## AMENDMENT v2 (11:20 ET, still ZERO Air bytes: no push/submit yet)

- TRIGGER: memo WRAPPED 10:32 (STATUS-r24-memo hb4, affirmative done with
  handoff designating LAND as late-Q successor). waiting 2h for a wrapped
  lane is vacuous; invoking the land-gate fallback NOW with cause.
- Q-r24-mL9-1 stays OPEN for LAND-GATE (R23 Q-tL9d-1 precedent: land gates
  with code proofs). B1 proceeds when: tiers PASS (sec 5) + dispatcher
  CONFIRM + serial hygiene. methodology justified WITHOUT fresh memo ink by:
  (a) STANDING concurrence ANSWER-r23-mL9-1 FORMAL Q1(1)-(4) (same k=7 rig,
  same lane lineage, concurred with plateau/dec-climb beds + falsifier);
  (b) R24 plateau1 (per-process rep1 persists under W0; plateau <=1.15%);
  (c) falsifier ARMED in B1 data (secondary~=primary or HOLD+report).
- Q3(b) SELF-SERVED (first-hand, same bar): grep over committed memo beds
  (tmp/r23memo/), answers (r21/r22/r23), drops (emit1/climb1/pgoclose2/3):
  NO memo bed kills diet's mask-drop (emit1 priced leaf ceiling 0.5-1.0%
  without mask-vs-load decomposition; T2a caution is acc_put_fast's
  generic contract — units never reference put_huff, verified). verdict:
  NONE. batteries prove globally.
- Q3(a) MOOT (M2-H2H skipped, diet subsumes M2). Q3(c): KEEP B1P2M3 (banked
  vehicle; prescreen prices layout; V0 fallback pre-registered). Q2: memo
  opine unavailable; static L0-inert proof filed (DROP-huf1); RULING OWED
  from land/owner as before (I do not self-except: any primary SEP-slower
  = NO SHIP per sec 3).
- apple anchor PINNED: mL9e R24 = 295.51 MiB/s (matrix msg m1791126685).
- all other sections UNCHANGED. v1 timestamp stands (10:59 ET, pre-data).

## 1. RIG (uniform, both arms, all cells, all burns)

- bench.c + BENCH_INNER_WARMUP=7 (symmetric enc+dec untimed uses; timed
  rep1 = 8th use). bench.c md5 553c853dab2dc5d7b6f144449a598d5b.
  default-identical gated first-hand (row-structure IDENTICAL x4:
  orig/unset/=1/=7, rc0 x4, stderr empty x4).
- gated A/B interleaved (run_gated.sh --ab), WARMUP pair discarded
  (standing), load gate (2x ncpu), taskpolicy pin default.
- shapes: B1/B1b prescreen RUNS=2 REPS=7 (n=14); B2 gate RUNS=5 REPS=7
  (n=35); B3 laypad RUNS=5 REPS=7 (n=35). REPS=7 everywhere (R23 lesson).
- scripts (port/bench/air/r24mL9/): r24ab-prescreen.sh 7e4488ef...,
  r24ab-gate.sh 2d2ca845..., r24ab-laypad.sh 056c27eb... (md5s at filing).

## 2. VEHICLES + PINS

- base arm (all burns): tip-noPGO = enc 3fec8aa3 (staged r23 copy) + dec
  0dae2df4 (R23 ship, tree).
- V1 (diet): enc-diet.c 04d53d44... (07700a11 + R24-DIET) + T0-PGO
  Air-trained (recipe: bench-gen -n 3 all + -n 200 -l 0, verbatim).
- V0 (fallback): enc-07700a11.c 07700a11... (banked) + T0-PGO Air-trained.
- lay twins: V1-lay c3d2a0c3... (IDENT 12/12 vs V1, shift proven:
  distinct bin md5s); V0-lay 8d3787b0 (R23 banked).
- droprep1.py tree canonical 255ef543... (pinned in every script).
- M2-solo H2H: SKIPPED with cause (diet subsumes M2's delete; isolation
  moot for vehicle; 408c6642 rebuilt EXACT + staged if land wants it).

## 3. BURN ORDER + DECISION RULES (no re-runs, p-hack clause honored)

- B1: prescreen V1 (n=14, ab-pre). ONE run. GREEN -> B2(V1) iff mL9e
  primary >=4.5 (SEP or OV) AND 0 SEP-slower primary AND L5s
  neutral-or-better primary. RED -> B1b. (secondary drop-1: flag only.)
- B1b (iff B1 RED): prescreen V0 (n=14, ab-pre0). ONE run. GREEN -> B2(V0)
  (same rule). RED -> HOLD, no gate, report with cause.
- B2: gate selected vehicle (n=35, ab-gate). ONE run. ship claim iff ALL:
  (a) bar as written on PRIMARY (0 SEP-slower + mL9e >=5 SEP);
  (b) L5 HELD (no L5 SEP-slower either analysis);
  (c) falsifier clean (sec 4); (d) bytes gates PASS (sec 5);
  (e) B3 laypad PASS after (0 SEP either way flagship).
  mL0e note: any PRIMARY SEP-slower (incl mL0e) = NO SHIP under this
  pre-reg. exception ONLY with the owed L0/drop-1 ruling in hand at land
  (ruling decides; I do not self-except).
- B3: laypad selected vehicle (n=35, ab-lay). runs IFF B2 claims ship.
  PASS = 0 SEP either way on mL9e (both analyses). FAIL = HOLD (layout).

## 4. ANALYSES (pre-registered; NOTHING else computed)

- primary: standard cmp.py (no drop). secondary: drop-1 (verbatim
  droprep1.py --drop 1 + cmp.py). ship math on PRIMARY only.
- falsifier (armed): under k=7, secondary~=primary expected (climb
  warmed out). secondary-flip-with-primary-OV -> HOLD + report (physics
  reopened). wild primary deviation vs R23 gate shapes -> HOLD + report.
- FORBIDDEN post-hoc: drop-k (k!=1), re-runs till green, analysis swaps,
  vehicle swaps after B2 (B3 vehicle == B2 vehicle, enforced by record).
- suspect-run rule: stay in data (logged reason + re-run only, never cut).
- pp conventions: rel-uplift pts + gap-share pp (R24 apple anchor TBD via
  matrix msg; R23 296.91 cited until then).

## 5. BYTES GATES (status at filing + requirements)

- V1 GREEN at filing: IDENT 12/12 + PGO-IDENT 12/12 + units x2
  1076/6/6/0/0 (streams md5-identical) + smoke x2 1232/0 + PGO-smoke
  1232/0 + -S (data loop branch+mask-free) + lay IDENT 12/12 + shift.
- RUNNING at filing: V1 FULL/HOLD/FRESH/d77 + PGO hold/fresh/full (local).
  B1 may submit with tiers in flight; B2 requires ALL tiers PASS (0 NEW).
- V0 banked by citation (R23: FULL/HOLD/FRESH/d77 + PGO tiers PASS).
- PGO checks per burn: Air-train md5 recorded (determinism vs local
  5af43fc8 disclosed either way; mismatch = disclosed, not fail) +
  PGO-IDENT 12/12 + mL0e PGO-inheritance compare (stack mL0e vs matrix
  PGO-alone mL0e; equality supports PGO-inherited; pre-registered).

## 6. HYGIENE

- dispatcher CLAIM-poll -> CONFIRM -> submit; idle-check + 60s cool-downs
  between runs; RUN-START/STOP; pulls complete; remote-clean; RELEASEs.
- serial: 1 holder; yield to older claims; matrix/tL5d burns preempt per
  dispatcher order (my burns queue, never contend).
