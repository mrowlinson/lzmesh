# LANE-R28-TL5D (r28 flagship-B tL5d: T1 SFX CLOSED no-vehicle, T2 solve-D sole lead CARRY-R29; FINAL by adopter r28-closer)

lane: r28-r28-tL5d | base fdd6327ba (SHIP tip, dec 5a147a81 in) | branch
lanes/r28-r28-tL5d | adopter worktree $NVME/wt-r28-closer-tL5d (orig lane dark
75m+, session DEAD per PARENT-ESC-r28-tL5d; adopted @3a5925a61, orig worktree
untouched). slot 4th SKIPPED per NOTE-r28-LAND-GO (dead, no revive at call);
re-sequence iff dispatcher orders (phase job short, LAND-WINDOW running ~4h).

## 1. T1 SFX OP-CUT: CLOSED NO-VEHICLE (FORMAL-1, T1-close stands)

- F1: VALID (own 0/10240 + memo 2232/2232 + 8/8 smoke) but PRIZELESS on
  tip-PGO: comp_block delta +7 lines/-2 ld/+2 st/+2 mov = static WASH
  (flag+cmov eats -1 lsl/site) + serial +1 depth. staged e6895ee99
  REVERTED by adopter (port/src/lzmesh_dec.c == base, 0 refs; sfxmicro
  proof kept as evidence). F1 bytes/gate/laypad MOOT. DO-NOT-BURN.
- F2: VALID (279/279; my 248/10240 mismatch was my cast-inside miscode,
  owned) but SLOWER (depth 3v2; -17ld = churn). CLOSED.
- floor: bic-form re-confirmed (1 ld + 9-10 ALU/site, PGO-flattened);
  NO cut above floor. T1 = SFX op-cut spec? ANSWERED: none exists.
  feeds S44-close. (FORMAL header stamps 15:30Z off ~100min; mtime 13:53Z.)

## 2. T2 WARMED LEAN: SOLVE-D SOLE LEAD, VERDICT CARRY-R29 (phase-split staged)

- lean: mL0e warmed-gap R26 +6.29% / R27 +5.64% (n=35, x-wave => mechanism);
  tL0e +0.39% EXACT-x2; mL1d +4.55/+5.83.
- killed: drain-BP (~50ns vs 19us) / put-body D (0.5us, 38x short; 2KB <<
  L1 => resident both rigs => delta ~0 BY CONSTRUCTION) / BP-primary
  (common 5K x 10% x 15c x 0.3ns ~= 2.3us, 8x short; my 50K assumption
  corrected: counted predictable loops).
- sole lead: solve D-residency PLAUSIBLE (~8-10KB/130-160 lines re-fetch
  ~10us order-fits 19us; flavor + decode-cell consistent; PMU-confirm).
  memo hunt assigned: gap-in-solve => prefetch/solve-layout vehicle,
  price-before-burn, PMU first.
- rig: T2-PHASESPLIT (env-gated solve-vs-emit, +Wk1, slot-4th, n=14->n=35;
  falsifier sum~=total +-1pt; Heisenberg fallback PMU) STAGED, sh-n clean,
  committed (1261d3267 + r28ab-phase.sh 64fc22cc1). verdict owed back to
  memo (their static prior filed). NOT RUN (no Air: slot-4th skipped,
  LAND-WINDOW fused). CARRY-R29.

## 3. COMMS/QA (diff 0)

- Q: QUESTION-r28-r28-tL5d-1 + QUESTION-r28-r28-tL5d-2 (both filed, PRELIMs
  + FORMALs consumed). A: ANSWER-r28-r28-tL5d-1-FORMAL +
  ANSWER-r28-r28-tL5d-2-FORMAL (both CLOSED). Q/A 2/2 CLOSED.
- drops filed x6: sfxf11 + leanprice1 + t2design1 + t2mech1 + t2solve1 +
  t1close1. drops read: t2verdict1, sfxprice1, decleg1, duall01,
  shipverdict, r28road1, f1valid1, rigvalid1, mL9-t3poskill1,
  mL9-h1n1regen1 (skim), flex2-stackmath1 (skim), R27-TL5D-T2sec,
  DROP-r28-memo-batch1 (via FORMAL refs), flex3-p1locus1.
- x-sib: mL9 pointer + ACK consumed (shared rig, COORD-COMMIT: no mL0e burn
  w/o heads-up); memo F1-arm pointer sent; dispatcher lane-id ACCEPTED,
  slot-4th scope change (phase-only-or-yield) consumed; NUDGE replied via
  this adopt (NOTE filing).

## 4. STAGED RIGS (all committed, sh-n/-S clean; F1-gated ones MOOT)

- port/bench/air/r28tL5d/: r28ab-bytes.sh (F1 MOOT) + r28ab-pre.sh (MOOT) +
  r28ab-gate.sh (MOOT) + r28ab-phase.sh + phasesplit.diff (LIVE, R29) +
  r28ab-laypad.sh (MOOT: gate flagship >=5 unmet) + bench-w.c + dec-base.c.
- tmp/r28tL5d/: LANE (this file) + phasesplit.diff copy + web-shift-lat1.md
  (Firestorm shifted-ALU 1uop/2issues/LAT2; F1 -1uop marginal, gate moot).

## 5. FINAL (adopter-verified first-hand @tip)

- tip 3a5925a61 verified: LANE roll + all rigs present + F1 staged
  (helper + 3 sites) + sfxmicro proof. F1 revert verified (== base).
- T1: CLOSED no-vehicle. T2: CARRY-R29 (phase-split + PMU + verdict-owed).
  bank: T1-close (S44 feed) + 6 drops + Q/A 0-diff + staged phase rig.
- land: merge-safe (port/src == base; tmp/ + port/bench only). no bytes owed
  (F1 moot; no vehicle burned). F1 revert + this LANE = adopt delta.

## 6. ADOPTER RECORD (r28-closer)

- adopted 2026-10-05T15:15Z from branch tip (orig worktree never touched).
  orig lane: yield-cleanly iff returns (arbitration via dispatcher).
- commits prefixed r28-closer:. claim tmp/CLAIM-r28-closer.md removed at end.
