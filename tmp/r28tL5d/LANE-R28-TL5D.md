# LANE-R28-TL5D (r28 flagship-B tL5d: T1 SFX F1 vehicle + T2 warmed-lean pricing; DRAFT)

lane: r28-r28-tL5d | base fdd6327ba (SHIP tip, dec 5a147a81 in) | branch
lanes/r28-r28-tL5d | worktree $NVME/wt-r28-r28-tL5d. slot 4th
(matrix->mL9-H1N1->mL9-stack->tL5d->land-timing).

## 1. T1 SFX OP-CUT: F1 VEHICLE STAGED (gate-owed)

- spec: single mask-gen fold `t=(8u<<sb); d=t+low3+((u32)(((u64)(w64>>ssh)<<3)
  &(u64)(t-8)))-7` replaces split `(1u<<sb)-1` + `(8u<<sb)` at 3 fast sites.
- validity: 0/10240 differential first-hand (sb0..31 x ssh0..7 x low3 x 5 w64,
  wrap-arm sb>=29 self-corrects mod 2^32) + memo independent 2232/2232
  (DROP-r28-memo-f1valid1). u32-clean carried (8u + u32 t).
- codegen (local -O2): 9 ALU -> 8 ALU (-1 static lsl/token); load-chain equal
  (and+lsl#3 folds), sb-chain +1c. memo skeletal: NEUTRAL-sup; tip-PGO -S owed.
- staged: e6895ee99 (helper lz_u3_sfx_dist + 3 sites restructured, syntax 0.24s
  warn0). F2 double-shift DEAD x2 (count-equal + 248/10240 mismatch).
- web research (web-shift-lat1.md): Firestorm shifted-ALU = 1uop/2issues/LAT2
  (dougallj) => F1 -1uop/-1issue, load-depth equal, sb-side +1c. marginal;
  gate decisive. memo NEUTRAL-sup stands.
- prize read: 1-op class ~= 1-2% (below >=5 flagship bar) => stack-leg or
  micro-bank pending gate. bytes (FULL/HOLD/FRESH/d77 NEW=0) on batch window.
- Q1(a) INVALID-reading filed-then-WITHDRAWN by own sweep (msg to memo,
  PRELIM concurs VALID).

## 2. T2 WARMED LEAN: PRICED, LOTTERY LIVE (mechanism-owed)

- lean: mL0e warmed-gap R26 +6.29% / R27 +5.64% (n=35 base medians, x-wave
  reproduce => mechanism, not luck); tL0e +0.39% EXACT-x2; mL1d +4.55/+5.83.
- triage: drain-BP KILLED (~50ns vs 19us). put-body D KILLED (0.5us, mL9 T3).
  solve pre-read: ~200-300K dyn-br/file, hist first-touch ~7us of 19us.
  BP/history DEMOTED (~1-5us, trains in-use). ~7-11us unassigned. phase job
  +W+k1 arm (layout-confound kill). put path EXONERATED interim.
- pre-reg: T2-PHASESPLIT (env-gated solve-vs-emit timers, slot-4th, n=14->n=35;
  falsifier sum~=total +-1pt; Heisenberg fallback PMU). rig pre-reg k=7
  verbatim + run-parity/drop-1 falsifier concurred by memo.
- memo Q1c bed owed FORMAL (spill census + mechanism decomp, rig shared mL9-Q3).

## 3. COMMS/QA (diff tracking)

- Q: QUESTION-r28-r28-tL5d-1 (filed, PRELIM consumed, FORMAL owed) + correction
  msg m1791206596 (F1 VALID flip) + QUESTION-r28-r28-tL5d-2 (solve-subphase
  audit, filed+acked, disjoint from Q1c; PRELIM consumed (audit accepted,
  FORMAL owes census+rank; memo screens my ~50Kbr assumption)).
- A: ANSWER-r28-r28-tL5d-1-PRELIM consumed (F1 concur + FORMAL-owed list);
  FORMAL pending. memo msg PRELIM-notice consumed. dispatcher lane-id ACCEPTED.
- drops filed: sfxf11 + leanprice1 + t2design1 + t2mech1 + t2solve1. drops read: t2verdict1,
  sfxprice1, decleg1, duall01, shipverdict, r28road1, f1valid1, rigvalid1,
  mL9-t3poskill1 (put -S consumed), mL9-h1n1regen1 (skim), flex2-stackmath1
  (enc-IDENT skim), R27-TL5D-T2sec.
- x-sib: mL9 pointer sent + ACK m1791206864 consumed (shared rig accepted,
  F1 ignored, F2-dont-mirror ACK). memo: F1-arm pointer sent (e6895ee99).
  mL9 msg m1791207346 consumed (my 3 T2 drops cited; COORD-COMMIT: no mL0e
  burn without heads-up; their T3 firms at shared-rig PGO census).

## 4. STAGED RIGS (all committed, sh-n/-S clean)

- r28ab-bytes.sh (33b486352): F1 FULL/HOLD/FRESH/d77 + smoke x2 + units x2,
  pins F1 417189aa + enc 3fec8aa3; batch window, kill-on-claim armed.
- phasesplit.diff (1261d3267): env-gated solve-vs-emit timers, applies clean,
  round-trip identical, syntax warn0; slot-4th with F1 gate (mL1d DROPPED
  from arms — decode-side, out of T2 territory; cited as context only).
- r28ab-pre.sh (9bd416fb4) + dec-base.c (5a147a81 SHIP pin) + r28ab-gate.sh
  (1471bcc07) + bench-w.c (BWQ banked) + r28ab-phase.sh (64fc22cc1) +
  phasesplit.diff job copy (PHQ 4e32c326): all sh-n clean, committed.
- r28ab-laypad.sh (8b658f6ee): corrective-pattern (base-vs-PERTURBED-f1),
  RUN CONDITION gate flagship >=5 (F1 est 1-2% => expected moot).

## 5. PENDING (slot-4th + windows)

- FORMAL-1 -> T1 verdict (burn F1 gate or HOLD) + T2 spill/mech steer.
- batch window (slot absent): bytes + oracle-gate 24/24 cite.
- gate slot 4th: F1 prescreen n=14 -> gate n=35 (std+PGO) + T2-PHASESPLIT.
- land: patch or HOLD-with-proof + batteries + TSVs.
