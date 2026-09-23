# M39-VERIFY — independent M39 merge verification (VERIFY lane)

Date: 2026-09-17. Role: merge verifier. Brief: rebuild merged tree +
recount + re-pin vs M39-LOG claims; CONFIRM/REFUTE per bar item.
Reads: M39-LOG + M39-PLAN + M39-RECONCILE + SANITIZER-R4 + MAILBOX tail
(#97 filed). Builds/tests INSIDE tmp/portrepo + tmp/merge only; ZERO
source edits (verify-only). No commits. No LZMESH/ contact.

Status: VERIFIED-IN-WALL (all re-runnable legs green; out-of-wall legs
carried as gaps, never claimed).

## Re-runs (this lane, fresh)

- R1 pins: src/lzmesh_enc.c 262577B / 7413L,
  sha1 29b69ff97549229a9c15e2bd66d95515cfe1e0eb EXACT,
  sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
  EXACT (BOTH RECONCILE §1/§4 pins reproduced on merged bytes).
- R2 dec: src/lzmesh_dec.c 70901B / 1928L,
  sha256 549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3
  EXACT (M38 freeze intact).
- R3 markers: 5 'pack9' markers + LZMESH_U18_PMAX 56u line present.
- R4 rebuild: make clean + make all exit-0; `make all` grep
  warn|error = EMPTY (0 warnings, -std=c11 -Wall -Wextra).
- R5 unit: make unit exit-0, 34 bins, PASS=934 FAIL=0 XFAIL=20 XPASS=6,
  0 warnings (m39work/unit_verify.log). Result bodies
  byte-IDENTICAL vs merger m39work/unit_post.log (diff EMPTY; only
  build-echo header lines differ — bins already built).
- R6 pre-vs-verify: exactly-1-line delta —
  `XFAIL nonrun-emit Le01 text-like n=2048` (pre, line 152) ->
  `PASS nonrun-emit Le01 text-like n=2048` (verify). Flip CONFIRMED.
- R7 selftest: make selftest exit-0, selftest-1 PASS cells=1232,
  selftest-2 FAIL-as-expected (ENC_DIFF 8 / CROSS_FAIL 16 /
  ROUNDTRIP_FAIL 8), verdict selftest OK.

## Per-bar verdict (M39-PLAN §2 B0-B6 + §3 T1-T5)

- B0 freeze-pin: CONFIRM. Both pins + size/lines re-pinned on merged
  bytes (R1). cmp vs r4work/enc_r4.c NOT run directly (file outside
  read-allow) — dual full-hash reproduction on the same bytes
  establishes byte-identity cryptographically; T3 cannot fire.
- B1 unit green: CONFIRM* (934/0/20/6 exit-0 0warn, R5; bodies
  IDENTICAL to merger post, R6 proves exactly-1-line improvement
  delta). *B1-EXACT deviation vs PLAN 933/0/21/6 = the recorded
  E-B2 xfail CLOSED by pack9 arms (improvement, fail=0, never silent).
- B2 battery fresh: PARTIAL-CONFIRM. Selftest leg re-greened HERE
  (R7, cells=1232 PASS). `make smoke` fresh re-run NOT done in this
  lane (wall); merger smoke_post.log claims PASS 1232/0 — taken as
  filed, NOT independently re-verified. No contradiction found.
- B3 R14-legs: NOT-VERIFIED (out of wall; vectors in queryprobe).
  Carried gap per LOG; no evidence for or against. Fresh re-run owed
  by a granted lane.
- B4 twobuild: NOT-VERIFIED here (wall). Merger O0==O2 proxy
  (unit counts + 264/264 cli-bytes) filed, not re-run. Canonical
  rig re-run owed where allowed.
- B5 decode frozen: CONFIRM (file-level, R2: dec sha EXACT). Full
  TAIL-REGRIND pins (ENC==16794/COMP==45.2%/RAW-89/N4/N5/N8/F2) NOT
  re-run here — gap carried. Note: MAILBOX #97 (post-merge) records
  R8-GREEN/supplement P0-close via campaign pool — decode-side
  posture now owned by supplement/next-verdict, not this lane.
- B6 sanitizer re-round: NOT-RUN (owed post-merge sanitizer lane).
  R4-CLEAN cited only as lane-state evidence w/ sha1-29b69ff9. Gap.
- T1 contamination: NO-FIRE observed in verified legs (merged bytes
  == pins; unit fail=0; pre/post delta = 1 recorded improvement).
- T2 unit/battery red: NO-FIRE (unit exit-0 fail=0; selftest OK).
- T3 sha-split: NO-FIRE (both pins reproduced on merged bytes).
- T4 scope-creep: NO-FIRE observed (dec file sha-intact; no u34/v3/
  P0/G8 claim in LOG; full diff not re-audited here — merger
  port-to-pack9.diff filed for next-audit).
- T5 freeze-break: FLAG-CONFIRMED (merge ran pre-R8-GREEN per
  explicit parent sanction, LOG-recorded; sequencing graded by
  next-audit. #97 supplement developments do not retro-change the
  exec-time flag).

## Gaps (owed, same as LOG §GAPS + this lane)

- Smoke fresh re-run, B3 R14-legs, B4 canonical rig, B5-full
  tail-regrind pins, B6 merged-tree sanitizer re-round — none run
  HERE; merger proxies/filed logs stand unrefuted, next-audit grades.
- Merger sweep (189-identical + 75 oracle-validated RAW->COMP) NOT
  re-run here (needs oracle env + wall); sweep.py + sweep_*.json
  filed in m39work/ for re-execution.

## VERDICT — M39 CLAIMS CONFIRMED IN-WALL

Every M39-LOG claim this lane could re-run reproduced EXACTLY:
both pins on merged bytes, DEC 549d27ab intact, clean rebuild
0 warnings, unit exit-0 934/0/20/6 with bodies IDENTICAL to merger
post and exactly-1-line pre-delta (the recorded improvement flip),
selftest OK. Zero REFUTEs, zero contradictions. Out-of-wall bars
(B3, B4-rig, B5-full, B6, smoke-fresh) remain owed, carried openly.

READS: 5/5 (M39-LOG, M39-PLAN, M39-RECONCILE, SANITIZER-R4, MAILBOX
tail #97). Writes: this file + m39work/unit_verify.log (fresh unit
evidence; build/test artifact inside allow). No LZMESH/ contact.
No commits. Zero source edits.
