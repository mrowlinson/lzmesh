# lane-c scratch (plain dir; NOT a git worktree — no .git in cleanroom, brief git orders unexecutable first-hand)
owns: tmp/verdict/VERDICT-R299.md (422L, flushed wave-1, md5-78553fd9-STABLE-3x-wave-2)
verdict: HOLD 11/21, 0 flips, ~98%, NO-GO, G21-96/20, pins-1..299, RUN-2-OF-8, CATCH-UP-33
folds: R696-FULL-run-END + X449-FULL + P563-FULL-NO-GO-8-of-24
absents-at-flush: R697-1ST X450-1ST P564-1ST A504-10TH Q119-46TH (all race-OPEN, never-fault)

## WAVE-2 VERIFY (20:49-20:57, this session; R299 NOT modified — flushed record immutable)
1) V298-FULL-422L-read (L1-422) + V299-FULL-422L-read (L1-422): adoption EXACT
   (counters Q119-45>46 A504-9>10 P556/R681/X447-closed R34-178>179 RUN-1>2; §1-§7 coherent).
2) Tips verified: R696-FULL-0+513-A692-run-END-marker + X449-FULL-695L-§§0-8 +
   P563-NO-GO-0-vs-P562 + A503-116L-SOUND; cites cross-checked
   (V298-40TH P556-49TH A504-96TH Q119-152ND R572 V283 A485 R21-191L L5310-231st).
3) Chains wc-verified: R639-648-45 R681-695-45 R680-45 X433-682 X434-693 X435/436-679
   X437-683 X438/439-689 X440/441-681 X442-696 X443-698 X444-691 X445-697 X446-727
   X447-700 X448-728 P552/553/554-44 P555-44 P556-562-45 A500-503-116
   Q113-683 Q114-441 Q115-364 Q116-215 Q117-178 Q118-173 R15-161 R16-179 R17-161 R18-187 R19-202 R20-233.
4) Post-flush filings (all supersede-not-flip, 0 flips vs R299):
   - R21-COMPLETE-231L (was PARTIAL-3-191L; FIXED-94 REGRESSED-0 §6-filled §7-R22-batch-7; L8-STATUS-COMPLETE; race-OPEN-satisfied)
   - R697-FULL-45L-0+514 (V299-HOLD-cited P564-NO-GO-cited) + R698-FULL-45L-0+515 (V299-CONFIRMED Q119-sighted R21-231L-noted) + R699-FULL-45L-0+516 (A504-PRESENT-fold V299-cited)
   - P564-NO-GO-0-vs-P563-run-9 + P565-NO-GO-0-vs-P564 (V299-current R697 A504 R21-COMPLETE) + P566-NO-GO-0-vs-P565 (V299-current R699)
   - Q119-PARTIAL-115L-then-PARTIAL-RETRY-199L-0-flips (Q115-364L-REMAINS-latest-complete-intact) + Q120-PARTIAL-162L-0-flips
   - A504-116L-SOUND-0-flips (A503-marginalia-wholesale FAULT-1/2-carried 0-new 0-forks split-0+39-HOLDS 3-GREEN-0-RED)
5) Mailbox: wc-5310 + L5311-0-bytes + L5310-6896B-giant + R167-x1 + R168-x0 = ZERO-new; G21-96/20-STANDS (advances-only-on-intake); pins-1..299-merged.
6) Close-probe 20:56:44: R700/X450/A505/Q121/R22/V300-ABSENT; R299-md5-unchanged.
7) Gates: N/A (no Makefile/tests/.git in cleanroom; matches A504/Q119-records). Commits: NONE (no-repo).
CLOSE: HOLD STANDS. 0 flips. 0 forks. 0 faults. Next: V300-adopts-V299 (R21-COMPLETE + R699 + P566 + A504 + X449 + Q119-RETRY/Q120-reads + hunter-COMPLETE-owed).

## WAVE-3 VERIFY (21:00-21:02 2026-09-20, this session; R299 NOT modified — flushed record immutable, md5-78553fd9-STABLE-4x)
1) V298-FULL-422L-re-read (L1-422) + V299-FULL-422L-re-read (L1-422): adoption EXACT re-confirmed
   (Q119-45>46 A504-9>10 R34-178>179 RUN-1>2 CATCH-UP-32>33 pins-1..299; §1-§7 coherent).
2) Tips re-verified first-hand: R696-FULL-45L-0+513-A692-run-END-marker + X449-FULL-695L-§§0-8-R572 +
   P563-FULL-45L-NO-GO-0-vs-P562-run-8-of-24 + A503-FULL-116L-SOUND-0-new-0-forks-0+39-HOLDS-3-GREEN.
3) Carry re-verified: R20-COMPLETE-233L + R21-COMPLETE-231L-FIXED-94-REGRESSED-0 (PARTIAL-3-closed) +
   Q115-FULL-364L-STATUS-FULL-REMAINS-latest-complete; R15-19/Q113/114/116/117/118/P552-555/A500-502
   chains wc-match wave-2 record (44/116/683/441/215/178/173/161/179/161/187/202).
4) Post-wave-2 NEW intake (all supersede-not-flip, 0 flips vs R299):
   - R22-PARTIAL-1-140L-NEW (filed-20:58:47-after-wave2-close; STATUS-PARTIAL-1-FIX-Q-landed-legs-1+3-OPEN-battery-not-rerun; V299-R22-UNBORN-now-FILED-next-round-folds)
   - P567-NO-GO-0-vs-P566-run-12-of-24-NEW (filed-21:01:11-DURING-wave3-race-caught-at-close-probe; R699-newest V299-carry-current-wc-re-verified R22-PARTIAL-1-FIRST-HAND R23-ABSENT-1ST Q119-156TH mailbox-L5310)
   - R697/698/699-FULL-0+514/515/516-markers + P564/565/566-NO-GO-markers + A504-116L-SOUND + Q119-PARTIAL-199L + Q120-PARTIAL-162L re-confirmed (0-flips-each).
5) Mailbox: wc-5310 + L5311-0-bytes + 1944150B-total + L5310-6896ch + R167-x2(L5309 hdr+L5310 row) + R168-x0 = ZERO-new; G21-96/20-STANDS; pins-1..299-merged.
6) Close-probe 21:01:35: R700/X450/P568/A505/Q121/V300/R23-ABSENT; R299-md5-unchanged.
7) Gates: N/A (no Makefile/tests/.git in cleanroom; matches A504/Q119-records). Commits: NONE (no-repo).
CLOSE: HOLD STANDS. 0 flips. 0 forks. 0 faults. Next: V300-adopts-V299 (R22-PARTIAL-1-read + R21-COMPLETE + R699 + P567 + A504 + X449 + Q119-199L/Q120-162L-reads + hunter-COMPLETE-owed).
