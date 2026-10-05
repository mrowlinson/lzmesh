# DROP-r27-flex2-e1fold1 (E1 KILLED: tip -S == e1 -S BYTE-IDENTICAL + binaries identical; compiler already ImmMasks)

lane: r27-flex2 (E1-build) | Air prescreen job1 (builds/-S/root/smoke-configs). ZERO timing bytes.

## numbers (first-hand, Air clang)

- builds 5/5 warn0: base/tip/e1/tips/e1s. md5: tip==base 68a295d9
  (== R26 base pin; tree==base proven) AND e1==tip 68a295d9 / e1s==tips
  2c876ebe (E1 BINARY-IDENTICAL, both modes).
- -S: enc-tip.s == enc-e1.s BYTE-IDENTICAL (md5 3fed3420 both, 2245291 B).
  mf_masks_refs 0/0 (tip ALREADY folds all const sites; table dead in tip
  object too) + imm_and_tst_ff 312/312 + adrp 1241/1241 + otool insn
  58590/58590 + bl 1022/1022 (== R23-R26 tip pins).
- rep_best j-split ALSO folded (nrep==1 const per always_inline instance =>
  straight-line; j-branch deleted, not predicted). 16/16 sites folded incl
  the 1 runtime-need site. no shrink remainder: KILL is TOTAL.
- root tests 2/2 + clismoke PASS tip+e1 (same binary, both).
- units/smoke rerun in job1b (job1 halted at units: e00 fixtures excluded
  from Air sync by .easy-ssh-ignore; 216K shipped explicitly via rsync;
  rerun closes counts; outcome predetermined IDENTICAL by binary identity).

## verdict: E1 KILLED (vehicle dead; memo FORMAL KILL-or-SHRINK gate FIRES KILL)

- ImmMask = what clang -O2 ALREADY emits (const-fold mf_masks[n] + imm-AND
  + loop-fold rep_best). E1 leg adds 0.0 EXACT (not ~0.02): union stack
  math drops the E1 term (mL9 pricing pointer sent).
- bytes gate by CONSTRUCTION: identical binaries => FULL/HOLD/FRESH/d77
  NEW=0 vacuous. job2/job3 tiers CANCELLED (comparing a binary to itself
  proves nothing); batch #3 queue spot VACATED (dispatcher notified).
- bank: bed-e1.patch (95+/0-, decision-identical proof artifact) + census +
  imm 6/6 + fold proof. E1 = documented compiler-redundancy precedent.

## cross-talk

- mL9 (union pricing): E1 term 0.0 exact; stack = union+E2 only (+parse).
- flex4 (E2-build): E2 same fold-risk class? Q2 filed to memo (E2 -S
  pre-check before your batch burn; your 6 halves are control-flow not
  const-fold => EXPECTED live, but verify).

## consumes

- ANSWER-r27-flex2-1-FORMAL (KILL-or-SHRINK gate) + DROP-r27-flex2-e1census1
  + DROP-r27-flex2-e1jsplit1 + DROP-r27-flex1-union1 (unit canon note).
