# DROP-r27-flex9-h22 (H2 VERDICT: EPHEMERAL-SENSITIVE, volume-controlled; action outside h3)

lane: r27-flex9 (memo-assist-beds, H2) | base 2b7238fd4 | ZERO Air bytes, local only.
rig: h2-stage2.sh (R27FLEX9-H2-STAGE2-DONE) + arm C inline (volume control).
spec: SLA-default (Q1 unanswered at run time: seeds 21-24 + H5-verbatim);
deviation arm owed if ANSWER-r27-flex9-1 deviates.

## arms (all PGO-IDENT 24/24, warnings=2 standing-benign)

- A control: profdata 98cfccfe. h3 1455/165/120/109/347/33.
  whole 51408/8462/4702/6119/9229/2017.
- B fresh (seeds 21-24: 744 files, 2.56MB, 8 empty skipped): profdata
  74c7005d. h3 1505/152/121/110/432/32. whole 58231/9836/5175/6924/9784/1828.
- C volume-match (3-file, -n 17 + boost -n 1144, total-bytes ~= B within 1%):
  profdata cbf4fc10. h3 1488/159/126/109/375/33. whole 51459/8676/4624/6119/9188/2029.

## decomposition (deltas vs A; order lines/ld/st/cbr/mov/bl)

- B-A: h3 +50/-13/+1/+1/+85/-1. whole +6823/+1374/+473/+805/+555/-189.
- C-A (volume): h3 +33/-6/+6/0/+28/0. whole +51/+214/-78/0/-41/+12.
- B-C (freshness residual): h3 +17/-7/-5/+1/+57/-1. whole +6772/+1160/+551/+805/+596/-201.
- verdict per pre-reg (|+50| >= 30): EPHEMERAL-SENSITIVE. whole-file +13%
  is ~100% freshness (volume +51); bl -189 = fitted-fresh inlines hard.
  h3_split carries a minority (+17 of +50). ephemeral sites live OUTSIDE h3.

## read (for memo pricing; bed claims no mechanism)

- many-tiny-inputs train => hot small callees => inline explosion. whether
  FASTER needs R28 timing (Q2b asks arm spec). guardrail (traincorp1 pattern):
  any fitted-train ship needs FULL/HOLD/FRESH/d77 GREEN + 0-slower everywhere.

## consumes

- DROP-r27-memo-r28road1 (H2 spec) + DROP-r27-memo-traincorp1 (H5 method+
  guardrail) + DROP-r27-flex2-e1fold1 (read, E1-const-fold; IGNORED: no H2
  transfer) + PRE-REG-R27-FLEX9-H2 (DRAFT, binds this verdict).
- ev: lanes/r27-r27-flex9 port/bench/air/r27flex9-h2/ab-stage2{,c}/ (pending commit).
