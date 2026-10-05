# LANE-R27-FLEX7 (layout-perturb: enc-side perturb gate for union; instrument DECISIVE, staged post-d77)

lane: r27-r27-flex7 | branch: lanes/r27-r27-flex7 | base 2b7238fd4 | ZERO Air bytes.
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r27-r27-flex7.
claim: tmp/CLAIM-r27-flex7-layout-perturb.md (pool-ranked; L0-fresh-gate COVERED
by tL5d bytes; memo-assist-beds no open asks; rest ACTIVE/DONE).

## 1. goal

Transfer tL5d's R24 ALIGN layout-perturb method to the encode side (union
vehicle): validate the instrument locally (layout moves / streams IDENT /
static in-bounds), pre-register the union perturb gate, stage the post-d77
Air script. Ship-bar relevance: narrowed-gate variant needs layout-perturb
PASS; union is the next flagship after tL5d.

## 2. rig (own harness, local, non-timing)

- port/bench/air/r27flex7-layenc/: layenc-stage1.sh (std instrument) +
  layenc-stage1b.sh (PGO pairs + T0+PGO static) + h3count.py (calibrated
  EXACT 3/3 vs memo artifacts) + r27ab-layenc.sh (STAGED Air gate) +
  PRE-REG-R27-FLEX7-LAYENC.md (DRAFT pending Q2) + enc-union.c (regen).
- vehicle regen from pins: pristine 3fec8aa3 + bed-h3.patch 402d7b59 =>
  enc-union.c 3860c43c == flex1 live EXACT.
- perturb: -falign-functions=64 -falign-loops=64 on ENC .o, dec .o shared
  (dec-side mirror, Q1c FORMAL-concurred).

## 3. numbers (verified first-hand)

- stage1 DONE: warn0 x4; bins tip 9d7e2548 / union bf289359 / lay 7ff9c1df;
  nm shifted (_lzmesh_encode 64f8->80c0); -S diff 2438 lines, 1031 p2align;
  whole-file -S counts IDENTICAL (ld/st/cbr/mov exact same).
- ident: union-vs-lay 24/24 (enc 12/12 + dec 12/12); BONUS tip-vs-union 24/24.
- stage1b DONE: unionpgo h3 1455/165/120/109/347/33 = unionprice1 EXACT (own
  T0 rig equivalent); laypgo-ownT0 1459/165/120/109/347/33 (ops IDENTICAL,
  +4 pad); FORMAL bounds ALL MET (ld 165<193, cbr 109<=117, st 120<=180,
  mov 347<=520, bl 33). PGO-IDENT 2x24/24. warn2 = profile-stale 1fn
  (standing benign, same as laypad2).
- cross-T0: lay+union-profdata = 1459/165/120/109/347/33 EXACT = own-T0,
  warn0 (Q2a grounding).
- stage1c DONE (corpus sensitivity, memo H5): zeros-only train
  1220/117/104/108/323/55 (bl 55 VIOLATES bl==33); text-only
  1310/160/111/98/320/33 (in-bounds, shifted). corpus LOAD-BEARING =>
  T0 stays corpus-pinned in staged gate; static bar proven NON-VACUOUS
  (lay op-IDENTITY is a real signal).
- staged script: sh -n OK + bounds-heredoc MET on real data; build/train/
  ident/static blocks proven by stage1/1b; A/B blocks verbatim laypad2.
  witness r27ab-layenc.sh sha256-8 0c08d3d8.
- tripwire PASS path validated local 24/24 (lay-std vs lay-cross, real
  artifacts; tripwire-local-probe.txt).
- Q2 FORMAL consumed: single-T0 + tripwire + own-T0 fallback (Q2a);
  union-std baseline BINDS, tip corroboration-only + contemporaneous +
  no-prize-confirmed reading rule (Q2b). pre-reg DRAFT -> BINDING.
- traincorp1 concordance: memo control-A == my unionpgo EXACT (3rd independent
  reproduction); memo text-only+B == my textonly EXACT (L0-boost inert there).

## 4. verdicts

- instrument VALIDATED DECISIVE: 1 variant binds (bytes IDENT + shape
  in-bounds + layout demonstrably moved; multi-seed NOT triggered per Q1c).
- timing rule: 0-SLOWER-ONLY regression (Q1a FORMAL); prize bar = v1-class
  error, NOT written. mechanism (bytes+static) carries the verdict (Q1b).
- staged gate: post-d77, dispatcher call only; flex7 submits NOTHING.

## 5. comms (send->ack bar <=15s; all sends acked sub-15s)

- JOINED (drain r27-r27-flex7) + Q1-FILED + Q2-FILED + flex1 cross-talk:
  acked (JOIN ~0.8s).
- WELCOME popped via waitmsg (drain confirmed).
- Q/A: Q1 FORMAL direct + Q2 FORMAL direct, both consumed; pre-reg bound.
  wave diff 0 (answers/ re-checked at DONE; FORMIN-2 not yet routed, FORMAL
  direct is the record).
- drops: layenc1 (stage1) + layenc2 (stage1b + cross-T0) filed immediately.

## 6. consumes (every drop/answer read)

- USED: prereg3 (method mirror) + laypad1 (v1 lesson -> Q1a) + laypad2 (PASS
  shape) + l0gaterev1 (R24 ref) + unionprice1 (price + calibration oracle) +
  h3factprice1 (calibration v-h3fact) + slimtrim1 (vehicle fixed) + union1
  (vehicle rig + pins) + e2bank1 (bytes+static precedent -> Q1b) +
  tL5d-3-FORMAL (adjudication shape) + flex7-1-FORMAL (bounds/rules, binds) +
  r28road1 (H5 direction -> stage1c; standing rules) + traincorp1
  (control-A concordance; -D-flags rig lesson verified: UFLAGS carried on
  every enc-union compile in all 4 scripts) + flex7-2-FORMAL (binds) +
  LANE-R27-DISPATCH (wave state + pool-rank).
- IGNORED with reason: decleg1 (decode-leg census; enc-side N/A) +
  shards1 (matrix tiers staged; out of scope, no dependency).

## 7. burns + gates

- Air: 0 submits, 0 bytes (batch window serial chain untouched).
- gates touched: none (no bytes tiers run; union d77 owned by flex1).

## 8. land section (executor handoff)

- run post-d77 + post-union-prescreen, dispatcher call only:
  from flex7 worktree, `easy-ssh --remote <timing> push` then 1 uncapped
  submit `BENCH_RUNS=5 BENCH_REPS=7 BASELINE=union T0MODE=single
  sh port/bench/air/r27flex7-layenc/r27ab-layenc.sh`.
- verdict per PRE-REG-R27-FLEX7-LAYENC.md (BINDING, witness 0c08d3d8).
- flex7 DONE (tip of lanes/r27-r27-flex7): 0 Air bytes, Q/A 2/2 diff 0,
  drops x4, claims removed. no PARTIAL (nothing left).
