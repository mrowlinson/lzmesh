# SANITIZER-R6 — post-M39 exec scope + M39-RECONCILE fold + owed sha256 one-liner (PLAN + records; NO execs)

Wall: sibling ONLY. Reads: tmp/sanitizer/SANITIZER-R5.md +
tmp/merge/M39-RECONCILE.md + tmp/fullbattery/ENCODE-BATTERY-PLAN.md +
tmp/verdict/VERDICT-R31-SUPPLEMENT.md + MAILBOX.md tail (#97
L4458-4504, file ends L4504). FORBIDDEN untouched (no LZMESH,
no evidence, no .c, no other lanes/rounds, no tmp/sanitizer
listing — harness-existence UNCHECKED, hence ZERO execs per
brief). No commits. Style: terse fragments.

Status: PLAN-ONLY. R4-CLOSED STANDS (lane-enc pack9-state,
sha1-29b69ff9). R5-execl legs (L0-L6) NEVER RAN (R5 was
PLAN+records, zero execs) — re-homed HERE as R6 scope,
re-based post-M39. This file satisfies the one verdict-immune
one-liner owed next sanitizer touch per M39-RECONCILE §5
(sha256-full pin + algorithm-naming rule).

## 1. SPLIT CLOSED — fold M39-RECONCILE (R5-G5 resolved records-level)

- Class: DISTINCT-HASH-BASIS. R14 pin = sha256 8-hex prefix;
  R4 pin = sha1 40-hex full. SAME 262577B/7413L byte string.
  Byte delta ZERO. No contradiction, no re-freeze, no re-run
  owed FOR THE SPLIT.
- Pins (BOTH govern jointly, cite with algorithm ALWAYS —
  bare 8-hex form caused this split, never again):
  - R4-CLEAN: sha1 29b69ff97549229a9c15e2bd66d95515cfe1e0eb
  - R14-FULL-freeze: sha256
    0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
- R5 §2 PRE-BAR-0: (a) lane re-measure DONE-HERE-via-reconcile
  (current lane c728224f, MOVED +65L/+2861B, cmp DIFFERS at
  char 552); (b) 0a4122e0 basis DECLARED (sha256 prefix of
  pack9-state bytes); (c) parent ruling still OWED but
  trivial (record both). T3 cannot fire on this split again.
- R5 cite rule NARROWED: R4-CLEAN only with sha1-29b69ff9;
  R14-freeze only with sha256-0a4122e0; either cite SHOULD
  name algorithm; merged cite re-pins explicitly (M39 B0
  pins BOTH + 262577B/7413L + cmp-IDENTICAL).
- Caveat carried: R14-FULL freeze record itself NOT re-read
  by reconcile (out-of-wall; pin via M39-PLAN §1 + R55-carry).
  If parent's freeze record names a different algorithm for
  0a4122e0, parent ruling (c) overrides — but sha256-prefix
  reproduction on R4 bytes is byte-fact, stands.
- Disposition: SPLIT-CLOSED records-level, merge-bar-immune,
  verdict-immune. R5-G5 CLOSED (records); byte-reconcile leg
  RETIRED (zero byte delta — nothing to reconcile at bytes).

## 2. Gaps update (R5 6 gaps + 739, post-M39-reconcile)

- G1 byte-IDENT-goldens-substituted (e5/h1/r43/d8/d9/t5a/t5b):
  OPEN. Wall NOT lifted per reads (#97: queryprobe still
  owner-side; Q15 NOW-SATISFIABLE post-GREEN but unrun).
  R6 re-runs IF wall lifts (L6), else substitutes + carries.
- G2 L5/L9/generalization-NOT-fuzzed (u34 gaps 1-7): OPEN,
  OUT-OF-R6-SCOPE (u34-owned; u34-bar re-run gate rides
  AFTER M39 per enc-plan §5-step-5, never inside R6).
- G3 time-bounded-6.4min + scratch-leg-OWED: OPEN. Scratch
  leg IN R6 SCOPE (L2); time extended via parity+ count (L3).
- G4 LSan-Darwin-absent: OPEN/CARRIED (Linux LSan leg only
  if host available; low risk: library zero-alloc by grep).
- G5 hash SPLIT: CLOSED-records (§1). Byte-reconcile RETIRED.
  Parent ruling (c) trivial-owed, pre-merge, not a sanitizer
  exec gate.
- G6 lane-untouched (copies only): HOLDS, R6 same discipline
  (r6work/ copies; lane enc pristine; all artifacts here).
- A58-F4 739-delta: one-liner FILED R5 §1.1 (stands, no
  restatement); byte-level close rides R6 L4 (was R5 L4 —
  R5-exec never ran, leg re-homed, scope unchanged).
- NEW G7 lane-moved-under-DUT: current lane tmp/implenc/
  lzmesh_enc.c = 7478L/265438B sha1-c728224f, NO LONGER
  pack9-state. R6 lane-legs MUST stage DUT from FROZEN
  pack9-state bytes (r4work/enc_r4.c or parent-blessed
  re-derivation), never from current lane. R6 L0 gates on
  sha1-29b69ff9 + 262577B/7413L + cmp-IDENTICAL vs frozen
  copy; any drift = STOP + flag, never silent re-baseline.
- R54 "no such filing" note: MOOT (R5 filed parent-sanctioned;
  R6 continues the sanctioned line; R4-residuals ride
  post-R11/R55/R31 per R54-owns until R6-exec greens — this
  file moves no triage row).

## 3. GREEN context fold (VERDICT-R31-SUPPLEMENT + #97)

- R8-GREEN verdict-graded campaign-pool (M38 DUT, 59752 cells);
  P0 CLOSED (campaign-pool + §3-pins qualifier ALWAYS);
  G6 GO → 11/21 PARTIAL-GO; dec98→99; enc94/ver99/pub55 carry.
- Sanitizer-relevant carries: G19 NO-GO HOLDS, UP-in-red (R8
  adds zero sanitizer legs; R4 lane-state + residuals stand);
  R4-residuals-7 ride post-R11 confirmatory (supplement §6-7);
  R1/R2/R3/PINSET-DIRECT → G19 REAL rides next-verdict.
- #97 mailbox-latest: open 29→28, P0 1→0, G21-70/20 (R57
  3+3+0 FORMAL; A60 SOUND FILED; #96-69 VERIFIED-HERE).
  TAIL-REGRIND RETIRED (never re-owed as grind).
- C10 tension (via #97 XWALL-R3 intake): DIVERGENCE-R8 11/11
  file vs #87-stated 6/11-carry — coordinator confirms
  PRE-BAR-0. Sanitizer takes NO position (out-of-wall); R6
  merge-adjacent legs never grind on ambiguity (enc-plan §0
  rule adopted: confirm first, never grind ambiguous).
- M39 sanction still parent-owned, post-supplement. R6-exec
  timing parent-sanctioned per leg-set (§4); sanction for R5
  does NOT auto-transfer to merged-tree legs (new DUT).

## 4. R6 scope (exec legs, when sanctioned)

DUT SPLIT (two leg-sets, two DUTs, never conflated):

### 4a. Leg-set A: lane-enc pack9-state (re-homed R5 L0-L6)

- DUT: FROZEN pack9-state bytes (sha1-29b69ff9 /
  262577B/7413L), staged from r4work/enc_r4.c or
  parent-blessed re-derivation. NOT current lane (c728224f).
  R6-exec re-pins its OWN DUT (sha1 + sha256 + size/lines +
  cmp) and cites that; inherits neither pin blind.
- Method: R3/R4 carried (Apple clang ASan+UBSan -O1 -g
  -fno-omit-frame-pointer -std=c11 -Wall -Wextra -Ishim;
  UBSan print_stacktrace/halt, ASan abort, leaks off;
  leaks via `leaks --atExit` on plain -O1 -g twins).
- L0 build: enc 0-warning bar; r6work/ copies cmp-clean vs
  frozen source; G7 gate (§2) fires before any leg runs.
- L1 selftest re-green: battery 14/14 ALL-OK +
  solver/u33dbg probe-match (pack1-ndif=0 / u4-ndif=18) +
  carryover 6/6 IDENT; 0 hits.
- L2 scratch leg: non-NULL scratch sweep (sizes incl
  tiny/0/odd + alignments) under same oracle + gates.
- L3 emission+solver fuzz parity+: 4 legs x 400K mixed =
  1.6M minimum (R4-7 seeds + scratch variants); storm-
  chunked ≤8min/leg w/ flush; stretch 4x1M if clock allows.
- L4 API gates + labeled counters (dst-NULL/src-NULL/cap0;
  per-class accept accounting closes 739 at byte level).
- L5 leaks sweep: R4-11 paths + scratch-leg paths; LSan only
  on Linux host, else Darwin-carried.
- L6 goldens IF wall lifts (e5/h1/r43/d8/d9/t5a/t5b
  byte-IDENT); else substituted + carried (never invented).
- OUT: L5/L9/generalization (u34), decode legs (zero),
  forged-vector cross-legs (credit ONLY M23-T6-7/7), v3-adopt,
  merge-bar legs, e00 (LANE-OUT, R37-ERRATUM), current-lane
  bytes (G7 — wrong DUT for this leg-set).

### 4b. Leg-set B: merged-tree sanitizer re-round (M39 B6)

- DUT: post-M39 merged-tree enc (M39 B0-pinned: BOTH hashes
  + 262577B/7413L + cmp-IDENTICAL merge-input gate).
  Exists only after parent sanctions + executes M39.
- Sequencing (enc-plan §5 adopted): R8-GREEN ✓ (supplement)
  → R31-supplement ✓ (filed) → M39 merge (parent-owed;
  PRE-BAR-0(c)-trivial + C10-confirm first) → leg-set B
  on merged tree → enc-battery grind → u34-bar gate.
  Leg-set B NEVER runs pre-merge; leg-set A NEVER cites
  merged-tree conclusions.
- Legs: L0-L6 same method as leg-set A, re-pinned to merged
  DUT (fresh sha1+sha256+size/lines+cmp); PLUS merge-delta
  legs: (B-diff) diff-scoped fuzz on merge-touched emission
  regions; (B-contam) decode-0 confirmatory (any DEC row =
  contamination, STOP + flag per enc-plan §3-G1).
- Bar: 0 sanitizer hits on merged DUT + leg-set A parity
  (no leg greens on merged that reds on pack9-state without
  explained merge-diff cause) + G7-N/A (merged DUT is its
  own pin; frozen-pack9 comparison informational only).
- F1-note (both leg-sets): map-then-record (EMPTY-set
  expectation re-checked against findings, never assumed;
  NO-NEW-EVIDENCE only if set stays empty).

## 5. Verdict

- Records: R4-CLEAN STANDS (sha1-29b69ff9); SPLIT-CLOSED
  (§1, both pins govern, algorithm-named); sha256-full
  one-liner FILED (§1, verdict-immune + merge-bar-immune);
  R5-G5 CLOSED-records, byte-reconcile RETIRED; G7 lane-move
  RECORDED with DUT-staging gate; R6-exec SCOPED (A: lane
  L0-L6 re-homed; B: merged-tree B6 re-round).
- Bytes: NO-CLAIM (zero execs this round — no DUT contact).
- Next: parent sanctions R6-exec leg-set A (frozen pack9
  DUT, G7-gated) and/or leg-set B post-M39 → file exec
  record → folds ride R57/R31-next-verdict; merge timing
  still parent-owned (T5: never pre-GREEN — GREEN landed,
  M39 sanction now satisfiable pending PRE-BAR-0(c) +
  C10-confirm).

READS: 5/5 hit (SANITIZER-R5, M39-RECONCILE, ENCODE-BATTERY-PLAN,
VERDICT-R31-SUPPLEMENT, MAILBOX tail #97 L4458-4504). 1 write
(this file). No LZMESH/ contact. No commits. No code edits.
