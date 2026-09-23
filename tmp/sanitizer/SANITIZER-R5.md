# SANITIZER-R5 — next sanitizer touch: R4 residuals + R14/R4 SPLIT + R5 scope (PLAN + records; NO execs)

Wall: sibling ONLY. Reads: tmp/sanitizer/SANITIZER-R4.md +
tmp/merge/M39-PLAN.md + tmp/triage/REFRESH54-NOTES.md +
MAILBOX.md tail (#94 L4320-4363 + #93-gap note). FORBIDDEN
untouched (no LZMESH, no evidence, no .c, no other
lanes/rounds, no tmp/sanitizer listing — harness-existence
UNCHECKED, hence ZERO execs per brief). No commits. Style:
terse fragments.

Status: PLAN-ONLY. R4-CLOSED STANDS (R54-folded DIRECT FIRST,
A58-upheld SOUND-as-filed via #94, 0 faults). R5-exec OWED,
lane-enc, parent-sanctioned. This file satisfies the two
verdict-immune one-liners owed next sanitizer touch
(R58-F3 hash-note + 739-accounting per M39-PLAN §1/#94-carry).

## 1. R4 carry-overs (6 gaps + 2 owed one-liners)

- G1 byte-IDENT-goldens-substituted (e5/h1/r43/d8/d9/t5a/t5b;
  queryprobe out-of-wall): OPEN. R5 re-runs IF wall lifts
  (L6), else substitutes again + carries.
- G2 L5/L9/generalization-NOT-fuzzed (u34 gaps 1-7):
  OPEN, OUT-OF-R5-SCOPE (u34-owned; u34-bar re-run gate
  rides AFTER M39 per M39-PLAN §1, never inside R5).
- G3 time-bounded-6.4min + scratch-leg-OWED (runners pass
  NULL): OPEN. Scratch leg IN R5 SCOPE (new L2); time
  extended via parity+ count (L3).
- G4 LSan-Darwin-absent: OPEN/CARRIED (Linux LSan leg only
  if host available; low risk: library zero-alloc by grep).
- G5 brief-hash-mismatch (0a4122e0 vs 29b69ff9, size/lines
  match): ONE-LINER FILED HERE (§2); full byte-reconcile
  OWED (needs lane bytes + parent ruling, PRE-BAR-0).
- G6 lane-untouched (copies only): HOLDS, R5 same discipline
  (r5work/ copies; lane enc pristine; all artifacts here).
- A58-F4 739-delta (NOT one of R4's 6; audit INFO): ONE-LINER
  FILED HERE (§1.1); verdict-immune + merge-bar-immune
  CONFIRMED records-level; byte-level close rides R5 L4.
- R54 "sanitizer-r5? no such filing" note: SUPERSEDED by this
  parent-sanctioned filing for hash/739 one-liners + scope;
  R4-residuals still ride post-R11/R55/R31 per R54-owns until
  R5-exec greens (this file moves no triage row).

### 1.1 739-accounting one-liner (A58-F4 owed, FILED)

acc 391043 − (raw 271593 + comp 118711 = 390304) = 739
(~0.19% of acc); per-leg 194/189/194/162 systematic →
fixed per-leg unclassified count (API-gate probes /
accepted-but-unframed, excluded from framing-oracle
classes), NOT oracle misses (anom=0, oracle clean, gates
pass). Conclusion unaffected. Byte-level confirmation
(counter labels per accepted class) rides R5 L4.

## 2. R14/R4 SPLIT disposition (M39-PLAN §1; R58-F3 owed, FILED)

- TWO pins, SPLIT: R14-FULL freeze 262577B/7413L sha-0a4122e0
  (+ markers-5 + PMAX-56u + delta +32711B/+875L + harness)
  vs R4-bytes-as-read 7413L/262577B sha1-29b69ff9 (r4work
  cmp-copy IDENTICAL vs lane).
- R5 does NOT reconcile by fiat: size/lines match; hash-basis
  delta unknown (lane-move vs distinct basis — algorithm?
  range? prefix?). Record stands as-is.
- Cite rule (adopts M39-PLAN §1): R4-CLEAN ONLY with
  sha-29b69ff9; never cite 0a4122e0-as-R4-bytes; any merged
  cite re-pins explicitly.
- Reconcile needs (PRE-BAR-0, lane/parent, still OWED):
  (a) lane re-measures sha1 of current lane bytes;
  (b) basis of 0a4122e0 declared (what bytes, what hash);
  (c) parent ruling; M39 pins ONE sha (B0) or T3 refuses.
- R5-exec re-pins its OWN DUT (sha1 + size/lines + cmp) and
  cites that; inherits neither pin blind.
- Disposition: SPLIT-RECORDED, reconcile OWED,
  merge-bar-immune (T3 refuses into ambiguity; T5 refuses
  pre-GREEN in any case).

## 3. R5 scope (exec legs, when sanctioned)

- DUT: lane-enc pack9-state (SAME lane as R4), NOT merged:
  R8 6/11-partial pre-GREEN, M39 unsanctioned, no merged
  tree in read-allow. B6 merged-tree round rides post-merge;
  R4-CLEAN stays lane-grade evidence only.
- Method: R3/R4 carried (Apple clang ASan+UBSan -O1 -g
  -fno-omit-frame-pointer -std=c11 -Wall -Wextra -Ishim;
  UBSan print_stacktrace/halt, ASan abort, leaks off;
  leaks via `leaks --atExit` on plain -O1 -g twins).
- L0 build: enc 0-warning bar (both trees); throwaway
  warnings pre-existing-only; r5work/ copies cmp-clean.
- L1 selftest re-green: battery 14/14 ALL-OK +
  solver/u33dbg probe-match (pack1-ndif=0 / u4-ndif=18) +
  carryover 6/6 IDENT; 0 hits.
- L2 scratch leg NEW: non-NULL scratch sweep (sizes incl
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
  forged-vector cross-legs (framing-oracle + API-gates are
  NOT forged-oracle legs; credit ONLY M23-T6-7/7), v3-adopt,
  merge-bar legs, e00 (LANE-OUT, R37-ERRATUM).
- F1-note: map-then-record (EMPTY-set expectation re-checked
  against findings, never assumed; NO-NEW-EVIDENCE only if
  set stays empty).

## 4. Verdict

- Records: R4-CLEAN STANDS (lane-enc pack9-state,
  sha-29b69ff9); A58-F3/F4 one-liners FILED (§1.1/§2);
  SPLIT disposition RECORDED; R5-exec SCOPED (L0-L6).
- Bytes: NO-CLAIM (zero execs this round — no DUT contact).
- Next: parent sanctions R5-exec (lane-enc L0-L6) → file
  R5-exec record → folds ride R55/R31; merge timing still
  parent-owned (T5: never pre-GREEN).

READS: 4/4 hit (SANITIZER-R4, M39-PLAN, REFRESH54-NOTES,
MAILBOX tail #94). 1 write (this file). No LZMESH/ contact.
No commits. No code edits.
