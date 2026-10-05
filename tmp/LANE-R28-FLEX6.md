# LANE-R28-FLEX6 (memo-assist-beds; flex3-next bed owner)

lane: r28-flex6 | sub: memo-assist-beds | branch: lanes/r28-r28-flex6 | base: fdd6327ba.
claim: tmp/CLAIM-r28-r28-flex6.md + tmp/CLAIM-r28-flex6-memo-assist-beds.md (repo; removed at DONE).
worktree: NVME wt-r28-r28-flex6. posture: ZERO-Air static (slot HELD mL9 T1 all run).

## 1. mission (adopted ANSWER-r28-flex3-2-FORMAL(c) flex3-next)

- B-v2d writeback-micro: build + bytes-gate + BANK-or-close.
- B-hist lane-dial (1/2/4/8): bytes-gate per arm (N-gate re-tune per arm) THEN slot timing.
- B-canon O(n): bytes-gate THEN slot timing.
- falsifier: any bytes NEW>0 or any SEP-slower.

## 2. done (committed, verify: git log --oneline lanes/r28-r28-flex6)

- a0eb2d0db B-v2d: mk_v2d.py + enc-v2d.c + bytes-gate.sh + s-price.sh + loop excerpts + idents + warn/units/smoke logs + profdata md5s.
- efc56b00b B-canon + B-hist: mk_canon.py + mk_hist.py + enc-canon.c + enc-hist2.c + enc-hist8.c + canon_diff.c + web-canon1.md + idents + logs.
- rig: bytes-gate.sh (12 IDENT: 3 corpus x e00/e01/e05/e09 + 3 RT + 2 units + smoke_cli) + s-price.sh (memo T0+PGO recipe verbatim). stock profdata b9059d59 == land-pin EXACT (rig valid).

## 3. results

- B-v2d: bytes GREEN (12/12 IDENT + RT + units + smoke + warn0) BUT codegen NO-OP: stock T0+PGO -S (LBB202_125) + plain -O2 -S (LBB192_99) BOTH show 0 in-loop stores + 4 stp post-loop (tryq single stack-local caller L8927 => aliasing provable-absent). vehicle census DELTA +6/+6ld/+0st (seed loads only). => CLOSE compiler-subsumed, DO-NOT-BANK (proposed; Q2). HINT-v2d-subsumed-1.
- B-canon: bytes GREEN (12/12 IDENT, md5 == base EXACT) + differential 10000/10000 IDENT (2 seeds x 5000, 650 Kraft-exact success-path/seed) + RFC 1951 verbatim recurrence corroboration. failure-path partial-order unread at all 12 call sites (verified). => STATIC-DONE, timing-worthy (slot tail). HINT-canon-hist1.
- B-hist2/hist8: bytes GREEN (12/12 IDENT each + RT + units + smoke). N-gates PLACEHOLDER 1024 (Q1b rule pending; 1-line re-tune). => STATIC-DONE, timing-worthy (slot tail). HINT-canon-hist1.

## 4. Q/A (2/2 CLOSED; consumed by land-tail 15:4xZ)

- Q1 → ANSWER-r28-flex6-1-PRELIM + FORMAL(BINDING): (a) v2d construction
  concurred, CUT VOID, bank NOTE (SKIPPED row format; r29road1 L2 STALE).
  (b) hist N-gate = MEASURED per-arm re-tune (seed-only model; 1024 MUST NOT
  ship; 8-lane ALLOWED; 1-lane DEDUPE; hist2/8 TIMING-WORTHY slot tail).
  (c) canon vehicle + failure-path CONCURRED (12/12 sites + 10K diff + RFC),
  TIMING-WORTHY.
- Q2 → ANSWER-r28-flex6-2-PRELIM + FORMAL(BINDING): FORMAL(b) shape REFUTED
  (read error, 2v1 + mechanism + behavioral proof; memo own -S NOT RUN with
  cause); B-v2d CLOSED compiler-subsumed, DO-NOT-BANK vehicle (GREEN kept
  as EVIDENCE); PGO-churn-class precedent carried.
- re-tune (land, prescreen capped, Air-measured): hist-x.c v1 uniform =
  NO XOVER ≤32K (worst case, lanes never win random); v2 skewed text-like =
  XOVER lane2=2048 / lane4=2048 / lane8=4096 (correct=OK both inputs).
  gates set 2048 (hist2) / 4096 (hist8), 1 line/arm; 2nd hist site
  untouched (base 4-lane scope). NOTE: shipped 4-lane gate 1024 fires
  below measured 2048 on skewed input — flagged, NOT changed (shipped code).
- bytes-gate post-retune GREEN: hist2 fail=0 (12/12 IDENT + RT + units +
  smoke 10; warn-arm=3 PRE-EXISTING remote-clang, delta 0) + hist8 fail=0
  (warn-arm=0). prescreen scratch cleaned. PARTIAL-r28-flex6 tail DONE.

## 5. bus (all sub-1s acked)

- sent: boot/dispatch m1791208788-5842 + adopt/memo m1791208788-5843 + BUSUP-ACK m1791209024-19840 + memo-notify m1791209138-28358. recv: BUSUP-r28-late (drained). inbox drained every turn.

## 6. reads ledger

- USED: ANSWER-r28-flex3-1/2-FORMAL (bed order + specs; (b) challenged w/ evidence) + DROP-r28-flex3-p1locus1 (bed specs) + flex3 census TSVs + regions (via git show) + memo run_batch.sh recipe + LANE-R28-MEMO (NEEDS) + flex3 web-hist1 (spill caution) + RFC 1951 (public spec corroboration) + REPORT-r28-matrix (context) + DROP-r28-memo-batch1 (context) + tL5d sfxf11/t1close1 (context, no action).
- IGNORED (reason): mL9-t4watch1 (encode watch, out of scope) + flex1/2 drops+Qs (their subs closed, no dependency) + r27 drops (prior wave).

## 7. timing tail (NOT this lane; slot-dependent)

- B-canon + B-hist2/8 slot timing (mL9e + 24-cell 0-slower sweep, gate REPS, own-T0) + FULL/HOLD/FRESH/d77 + units + smoke gates per FORMAL(c). owner: land/R29 (flex6 static-only brief).
