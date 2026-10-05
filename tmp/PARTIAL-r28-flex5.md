# PARTIAL-r28-flex5 (STAGED-COMPLETE; tail = consume memo answers into SPEC + 1 commit, land-can-do)

lane: r28-flex5 | sub: sfx-spec | branch: lanes/r28-r28-flex5 @4e7185021 (+LANE-status commit follows)
filed: 2026-10-05T14:35Z(mtime-truth) | claims REMOVED at wrap.

## why PARTIAL not DONE

- owned mission 100% delivered (sec-DONE). ONLY tail: memo Q1/Q2 answers (PRELIMs owed 35min+ at
  wrap; memo backlogged on flex4/6/7 Qs; nudge m1791209527 sent). tail = consume PRELIMs/FORMALs
  into SPEC sec 6/7 (DRAFT→BINDING) + LANE sec 3 flip + 1 commit. land lane can do it at merge.

## DONE (committed — verify: git log --oneline lanes/r28-r28-flex5)

- SPEC-SFX-FLOOR-R28 (9 sec: base/2-gen, F1, F2, mask-table, floor theorem, no-cut+reopen, u32 tokens,
  S45 SKIPPED-draft, reads ledger) + vehicles (sfx_verify.c, sfxmicro_f5.c/.s) + LANE-R28-FLEX5.
- first-hand numbers: F1 0/10240 (sb0..31, indep pats) + -O2 -S base-9/F1-8 opcode-IDENTICAL to sfxf11
  + 3-site audit (S1/S2/S3 lines+guards) + F2 shift-32 footnote. DROP-r28-flex5-sfxfloor1 filed.
- Q1+Q2 filed (queries/) + memo/dispatch notified. bus: 4 sends, 2 inbox drained, hb1-3 at brief path. ZERO Air.

## LEFT: tail recipe (land or adopter, ~10 min)

1. Wait for ANSWER-r28-flex5-1-{PRELIM,FORMAL} + ANSWER-r28-flex5-2-{PRELIM,FORMAL} in tmp/hints/answers/.
2. In worktree (lanes/r28-r28-flex5): apply answers to tmp/flex5/SPEC-SFX-FLOOR-R28.md sec 6/7
   (DRAFT→PRELIM/BINDING + quote deltas) + flip tmp/LANE-R28-FLEX5.md sec 3 status;
   `git add -f tmp/flex5/SPEC-SFX-FLOOR-R28.md tmp/LANE-R28-FLEX5.md; git commit` (local-only, TMPDIR unset).
3. Convert this PARTIAL to DONE-note (or delete at land-merge).
4. No claim needed (no slot, no Air). No inbox watch needed (memo notifies; land drains).

## handoff notes

- land merges: SPEC + vehicles + LANE + Qs (+answers) + drop, all on branch / in mailbox.
- x-sib tL5d: T1-close consumed; SPEC records staged e6895ee99 DO-NOT-BURN + F2 footnote. no action asked.
- wave criterion: no narrowed-gate variant from this lane (spec-only by design); flagship burden stays mL9/tL5d.
