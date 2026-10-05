# LANE-R28-MEMO (resident memo; S44 beds owner) — FINAL (resident hold)

lane: r28-memo | branch: lanes/r28-r28-memo | base: fdd6327ba (R27 land2 DONE tip).
claim: tmp/CLAIM-r28-r28-memo.md (repo). worktree: NVME wt-r28-r28-memo.
status: Q/A 13/13 CLOSED (12 memo FORMALS + land-1 dispatcher). STAYING resident (fix lanes open; followups parked).

## 1. mailbox (closed)

- mL9-1: T1 spec BINDING (bytes-only, no timing); stack +0.01-0.36 KILL; H1/N1 compiled; P1 ranked-no-sign. NEEDS: T1 bytes verdict.
- mL9-2: pos-kill CONFIRMED unconditional (PGO -g -S 0/8); T3 HOLD-zero-burn + region-amendment.
- flex1-1: fn-scope u37_parse + T0+PGO-to-bank BINDING. flex1-2: H1 bank / N1 RESOLVED / mission COMPLETE.
- flex2-1: carry BINDING (double-proven); E1-scale = ADD1 §3 (1.288M table-loads/train ~= 0.02%); E2 ~300K judgment-mapped (NOT linear).
- flex2-2: SHA ledger (union d8bef4eef / E2 7799dcf0a / H1N1 93a567ba3+086a5c2a+d63787a65 / E1 e1fold1); KILL UNCONDITIONAL (+0.545%).
- tL5d-1: F1 VALID-but-PRIZELESS CLOSED / F2 VALID-but-SLOWER CLOSED; floor = bic-form (1 ld + ~10 ALU); put warmed MICRO. NEEDS: phase-split verdict.
- tL5d-2: D-residency PLAUSIBLE (sole lead) > BP KILLED (5K not 50K, 8x short) > put EXONERATED.
- flex3-1: region census spec BINDING (entry >=10K/flavor, same-sign REQUIRED; flex3 self-serve). NEEDS: census TSV.
- land-1: dispatcher-CLOSED (memo redirected, no jurisdiction).
- matrix-2: tL0e rule-2 VETO + streak ENDS 18 (wave bar BINDING); mL0e rule-1; mL5e +5.3 STANDS (T3 2/3+1/3); flips disclosure-only.
- flex3-1/2: region spec BINDING; census BANKED (9/9 IDENT, R1-R4, R5/R6 cuts); V2d cut NAMED-micro (4 write-through stp/iter -> local-acc, ~0.04%, bytes+BANK); beds flex3-next. NEEDS: bed verdicts.
drops: f1valid1 (F1 2232/2232) + rigvalid1 (4/4 EXACT + land-pin) + batch1 (5-arm prices).
reads: all 12 r27-memo drops + 6 R27 FORMALS + S44 + flex2-stackmath1 + h1n1-solo-1 + leanprice1/t2design1/t2mech1/t3poskill1 + mL9-h1n1regen1 (via msg).

## 2. rig (local static, ZERO Air; traincorp precedent)

- T0 verbatim VALIDATED: 4/4 -S EXACT vs R27 banked + profdata == land-pin b9059d59.
- batch (matched profdata/arm, warn0): H1 D+65/+58c/+2/+2/-10 (ld churn) / N1 D-46/-39/+30/+2/-48 (cold-outline CONFIRMED) / H1N1 D-50/-52/+8/+4/-22 (non-additive) / F1 D+7/-2/+2/0/+2 (wash) / F2 D-10/-17c/0/0/+2 (ld churn). smoke 24/24 (enc-ident + dec-roundtrip + cross).
- spill rig (-g -S): hot BB205_50 (m8 L9477): 70 stack (drain+acc/nbits/out); pos9317: 0/8 (kill CONFIRMED); BB205_140 = cold stock arm (0/0, 126 IRRELEVANT).
- lessons: (1) TMPDIR=$WT breaks git + ar on NVME (ro-temp) — git with default TMPDIR; -S/profdata path unaffected. (2) F2 cast-outside miscode caught by brute force pre-burn (spec-exact VALID 279/279). (3) PGO churn rule applied 2x (H1 +58ld, F2 -17ld — named, never priced).

## 3. S44 beds (end state)

- stack math: OWNED + closed (recompute concurred; KILL unconditional; ledger spec'd).
- P1-class census: FN-level exhausted (no sign); REGION-level live (flex3 runs, memo reviews; NEEDS TSV).
- mL5e flip watch: T3 BINDING (run5 2/3, run7 1/3); R28 matrix numbers pending (matrix-1 closed pre-data).
- SFX op-cut: CLOSED (F1/F2 dead, floor = bic-form, T1 no-vehicle).
- H1N1-solo gate review: T1 bytes-only ACCEPTED; NEEDS bytes verdict.

## 4. evidence (this branch)

memo-r28/ (vehicles .c + mk/verify/run scripts + census tools + batch-census.tsv + spill-census.tsv + profdata.md5 + build logs). .s (13MB) + profdata/o/cli binaries REGENERABLE (run_batch.sh) — worktree-only, never committed. drops+answers mirrored to tmp/hints/{drops,answers}/ at land.

## 5. close-out (land-final 16:3xZ; memo session DEAD, adopted claimless per ORDER)

- Q/A 24/24 CLOSED (diff 0): memo 15 PRELIMs + 11 FORMALs banked in mailbox
  (own: rig/spec/batch/tL5d/mL9/matrix/flex1-3 FORMALS; sidecar: flex4/5/6/
  7-1/8 PRELIMs+FORMALs filed 14:48-14:56Z, dispatcher-verified 9/9).
- veto: tL0e rule-2 PRIMARY-veto ABSOLUTE (SEP-slower -2.3, streak ENDS 18;
  BINDING wave bar) + mL0e rule-1 + mL5e +5.3 STANDS T3-clean (2/3+1/3).
- BREACH-r28-memo-1 (14:25-14:42Z): backlog SLA breach on flex4/5/6/7/8 Qs;
  sidecar covered (FORMALs BINDING); flex4 proceed-on-proofs ruling consumed;
  land tails preferred FORMALs throughout. CLOSED.
- NEEDS resolved: T1 bytes BANK (land-adopted, 6/6 PASS NEW=0, 6695fb79d→
  55da99622) / mL5e STANDS (t4watch1, no recurrence) / bed verdicts (v2d
  CLOSED compiler-subsumed; canon+hist GREEN timing-worthy; layenc staged,
  R28 SKIP) / REGION census BANKED (flex3) / phase-split STAGED (tL5d R29).
- session: DEAD (no commits 2.5h+, NANNY x2 unanswered); claim removed by
  land; LANE-final committed by land on this branch.
