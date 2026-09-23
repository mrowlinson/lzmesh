# REFRESH29-NOTES.md — OPEN-FIXES refresh29 (FUZZDEC-R11 + AUDIT-R28 + VERDICT-R20 + COMPVERIFY-R20-B2 + MAILBOX-#41/#42)

Date: 2026-09-17. Folds: FUZZDEC-R11 DIRECT (P0-CLOSED
campaign 884->415 +0 new 47/47 + 422 MUT + REV-8 8/8 +
2240/2240 + sanity exact + SIB-retire) + CLAIMS-AUDIT-R28
FULL (T1 drain UPHELD + T2 comparability UPHELD w/
pre-R11-gate process FLAG + T3 counts UPHELD + T4 TWO-
LEGS T5-FROZEN-downgraded + T5 PAIR-PROVENANCE-REPLAY
NEW; P0-CLOSED UPHELD) + VERDICT-R20 DIRECT (10/21:
G16 NO-GO->GO narrow/qualified + G6 HOLD R7R1-gated +
~97% UP-1 + R7-partial + cross-pin) + COMPVERIFY-R20
§3 B2-TRACK (B2-OVERLONG-REFUSE P0-grade OPEN; Q8
arbitration + u6y repair IN FLIGHT, files ABSENT, P0-
vs-P1 PENDING) + MAILBOX #41 + #42 FOLDED-intake (#41
DRAFT1-prelim SUPERSEDED-by-FINAL; #42 R11-rows +
R7-RUNNING-stalled-e00.zip + a11-absent + L0-UNBLOCKED-
decoder-axis). No .c read. No commits.

## L0-COMP ticket status (HOLDS coordinator-owed; decision NOW UNBLOCKED decoder-axis per #42; SUFFICIENT-AS-OPEN graded; addendum owed; NO decision; triage NO position)

- No audit-R28 / R11 / R20-verdict / R20-compverify
  content on ticket (all dec/campaign/verify lanes;
  R20-B2 carries S3.10-arbitration Q8-owned, no ticket
  interaction).
- Addendum gaps STILL OWED (v2, not refold): (i) HUF-
  mass-gated 32.9% (4389/13325); (ii) option-B run-
  list; (iii) option-C criteria + latest-decision
  round; + Q6 cite as second witness to non-transfer.
  Mailbox #42 carries L0-UNBLOCKED correctly (decoder
  axis closed-verified by R11, coordinator bandwidth
  only; ticket still sufficient-as-open, addendum
  still owed).
- e00 43B golden stays LANE-OUT until ticket rules. e00
  stays RAW n+6. Never cite e00-E1 as closable; never
  lead any emission round with e00.

## Source-by-source delta

- FUZZDEC-R11 FOLDED DIRECT (was UNRUN-TOP; P0-CLOSED
  campaign on M36): DUT port_cli.frozen 8fcc95b8 (dec
  1879/68842B u6x-final+M23, enc 5735 u32-final
  untouched, dec-only; `make -B` clean zero warnings;
  DECISIONS md5 499f8faa M36-landed) + oracle 5bd4fef5
  BIT-IDENTICAL R2-R11 (any delta port-only) + harness
  decfuzz_r11.py md5-identical R2-R10 (stable seeds;
  415/415 carried byte-identical moved=0). Campaign
  107520 muts + 2240 valids = 109760 pairs ~223k execs
  8 shards rig-identical-R10. Findings 884->415: VALID
  47->0 + MUT 837->415; added 0 (added_r11.txt EMPTY
  0 lines); removed-469 == R10-added-469 SET-EXACT BOTH
  directions (drain_r11.log); carried ZA->ZA 415 zero
  other transitions. both-ok 27318->27787 (+469 == R9
  EXACT); both-refused 81558 == R9+8 (REV closes held).
  Sanity 27787+81558+415 = 109760 EXACT. Preview (all
  884 R10 rows vs frozen pair) == campaign EXACTLY.
  Closure 47/47 was-DEC_ZERO_ASYM/DEC_VALID/now-both-
  ok-equal on byte-identical R10 vectors (2240/2240
  valid agree). Split 26 e00 (HUNK-A keyed-N-only +
  F9c ctx-arm) + 21 e05/e09/e01 (HUNK-B B1 tc==1) =
  u6x-LIVE discriminant prediction CONFIRMED on merged
  binary. REV-8 8/8 regen both-refused zero R9 contact
  (3rd leg R9-open->R10-closed->R11-held; F7 class re-
  closed by HUNK-A keyed path). R10R1/R10R2/R10R3 ->
  both-ok EQUAL 31B/64B/63B (no silent change).
  Monotonicity 469 accept / 0 refuse / 0 DIFF / 0 REV.
  Remainder ZA-415 byte-stable (stable=415 moved=0;
  10/10 smallest ZA-CONFIRMED; e00 288/e01 49/e05 44/
  e09 34; byte1 108/bit3 96/bit1 87/byte4 83/swap2 41;
  append/dup/valid classes FULLY drained) = P1 accept-
  leg backlog lane-owned. SIB-fence RETIRES per own
  zero-mismatch rule (frozen table never touched; no
  re-labeling). Middle-band sibs==3 note lane-owned
  MOOT carried-not-decided. Gaps carried non-blocking
  x3 (62880B TRUE-vector absent F8-only; B1 hi-leg
  untouched; keyed n-small). 0 crash/timeout/nondet/
  ORACLE_BAD/plen>olen; expansion GONE.
- CLAIMS-AUDIT-R28 FOLDED FULL (was absent; T1-T5 +
  verdicts; P0-CLOSED UPHELD): T1 drain UPHELD first-
  hand (R10 423+469-8 = 884 EXACT + per-shard sum
  re-added EXACT; R11 884-469 = 415 EXACT + per-shard
  sum re-added EXACT; symmetric-difference zero BOTH
  ways drain_r11.log; 5 agreeing records + preview +
  byte-stability; carried stable=415 moved=0 ZA->ZA
  ONLY; sanity triple-lock R9/R10/R11 ALL 109760
  EXACT; both-ok +469 EXACTLY the closes; caveat
  scripts-outside-allow mitigated 6 legs) + T2
  comparability UPHELD behaviorally (pools/seeds by
  415/415 bytes not md5; oracle pin char-identical
  R10-vs-R11; bit-copy provenance single-source note;
  DUT=M36 record + behavioral legs; enc-mtime move
  EXPECTED M34->M35-u32 immaterial dec-only; 0-new-
  rows 3 legs SOUND; SIB RETIRED-respected + PROCESS
  FLAG non-blocking: pre-R11 gate ZERO completion
  evidence -> T4/T5-FROZEN/q1-gate/pre-gates/sanitizer
  now POST-hoc confirmatory not predictive; M31-
  tuning warning STANDS) + T3 counts UPHELD first-hand
  all (47/47 MEASURED 3 ways; 8/8 keys RE-VERIFIED
  vs R10 list incl ops; 2240/2240 DERIVED campaign +
  aggregate; sanity per-shard sums re-added EXACT;
  host-contention scheduling-only) + T4 TWO LEGS (R11
  independent: frozen CLI + full campaign 109760 vs
  T5 ~100 spot; ADDS 422-triage + 0-new + stability +
  regen-REV-8; shared target set NOT circular; R11
  corroborates T5; T5-FROZEN DOWNGRADED load-bearing->
  hygiene still-owed non-urgent; o79/MUT-SPOT T5-only
  record-only caveat) + T5 PAIR-PROVENANCE-REPLAY NEW
  (weakest = frozen-pair provenance: DUT sha<->M36 +
  oracle bit-copy; cmp oracle + fresh `make -B` + re-
  redrive 469+8+10+3; F1 pin / F2 DUT / F3 repro-
  ducibility; owner fuzzdec pre-R12 non-urgent).
  Verdicts: P0-CLOSED UPHELD + 4/4 legs; R28 "R11
  UNRUN / P0 HOLDS-merged" STALE -> R29 upgrades P0->
  CLOSED-verified, VERIFYING moot; weakest-1 challenge
  (publish-R2 spot-basis) HELD-as-graded; gaps carried;
  no fabrication anywhere in R11 chain.
- VERDICT-R20 FOLDED DIRECT (was owed; THE P0 re-grade;
  10/21 ONE flip): G16 NO-GO -> GO narrow/qualified
  (criteria = R15/R19 campaign bar: DUT-M36 + pinned
  oracle + same pools/seeds + 47/47 + 8/8 + 0-new +
  422-triage + R10R1/R10R3 + R9R1/R9R2 lineage +
  sanity exact — EVERY element MET; narrow = fuzzdec-
  pool P0-verified + P1-415 carried; qualified =
  T4/T5-FROZEN/q1-gate/pre-gates + sanitizer-M36 +
  quiet-rig/LSan + tag11-FAIL-branch + R7R1-watch;
  flip-not-hold: designed proof passed EXACTLY zero
  soft spots, remainders are other gates' axes;
  sequencing breach RECORDED pre-T3-class: triple-arm
  freeze window MISSED moot-or-redesign q1-gate-
  decides, post-hoc freeze FORBIDDEN; SIB recorded
  CLOSE by own rule) + G6 HOLD NO-GO UP-in-red P0-
  VERIFIED-on-fuzzdec-pools (R7R1 BLOCKS flip: 6 same-
  binary e00 valid-refusals untriaged Task3-pending;
  triage decides P0-tail vs out-of-scope) + G2 GO
  HOLDS (R7 Task1 933/0 EXACT = 6th leg; single-source
  caveat + T5-replay-EXTENDED carry) + G5 NO-GO holds
  (R7 RUNNING slices 0-6/11, decode-0 6-remain, single-
  build) + G8 small-progress (Task4+Task5, STILL PRE-
  EMISSION, P3-gated, PACK1-COUNT-REPLAY at P4) + G12
  UP-HOLD + G19 GO-M35-M36-STALE (MORE urgent, R11 DUT
  unsanitized) + G21 STALER-8 + wall/iOS GO + ~97% UP-1
  (dec98 UP-1 / enc94 HOLD / ver96 UP-1 / pub55 HOLD;
  NOT 98%: R7-complete + R7R1-triage + emission bytes
  owed) + R7-partial (Task1 DONE: build rc0 + 933/0 +
  freeze 8fcc95b8 == R11 DUT EXACT cross-pin + oracle
  pin + probe DONE + dry-run REMOVED; slices 0-6 DONE
  rc=1: 5432/5432 ENC 1586 == dry-run pre-u6x dec-only
  as-expected, DEC 6-remain R7R1 P0-WATCH untriaged) +
  R19 demoted SUPERSEDED inline. TRIAGE CARRY: R20-
  verdict predates R20-compverify B2-REFUTE -> B2
  carried as ADDITIONAL qualifier on G16-GO leg here
  (P0-vs-P1 pending Q8; G6/G16 DOWN-pressure until
  restored + re-proofed per compverify note).
- COMPVERIFY-R20 §3 B2-TRACK FOLDED (was absent; B2-
  OVERLONG-REFUSE P0-grade TRACKED-OPEN, not closed):
  port-side first-hand on M36 (port_cli 8fcc95b8 frozen
  cmp-identical; NO oracle/lane contact, oracle wall):
  replicas 0/9 ACCEPT (framing-validated 35B parses
  clean tag01 ds31 bo=fo=24 + twin-control green twin
  == native rebuild ACCEPTS byte-exact -> refuse is
  REAL decoder behavior) + twins 25/29 agree (0 accept
  + 25 both-refuse) + 4 DIVERGE (u=2,3,4,18: 1B-twin
  ACCEPTS, over-long REFUSES) vs R19-M35 13/13 agree
  (3 accept + 10 refuse); M35-accept SECOND-HAND (R19
  6/6+13/13 + sanitizer B2-540x via AMENDLOG-R13; M35
  replay wall-blocked; no M36-T1 re-gate intent);
  oracle-accepts second-hand M35-T5 12/12 -> NEW ZA-row
  class P0-class; S3.10 MUST-accept (AMENDLOG-R8 Q17
  precedent) VIOLATED port-side. B1 trio HOLDS 0-flip
  (ONLY-96 IDENTICAL R19/M35). P0-non-growth HOLDS
  except B2. §5: over-long NEVER re-proofed on M36
  (M36-T5 no B2 leg; lane F10b no B2 leg) — R20 FIRST
  check, REFUTES. Gaps lane-owned: B2 root-cause (u6x-
  vs-c19 interaction or gate over-fire) + over-long
  battery URGENT (R11 ran WITHOUT it -> owed at R12).
  Q8-ANSWERS.md ABSENT + GAPLOG-u6y.md ABSENT (both
  read-attempted ENOENT) -> Q8 arbitration IN FLIGHT
  (not filed) + u6y repair IN FLIGHT (M37-pending, not
  filed). B2-REFUTE stays OPEN tracked; P0-vs-P1
  PENDING Q8; R12 over-long battery owed; M37 u6y
  merge pending. Never cite B2-closed; never cite u6y-
  landed.
- MAILBOX #41 + #42 FOLDED-intake (was tail #40): #41
  (audit-R27-DRAFT1-prelim 5x PRELIM-UPHELD + R12-
  DIRECT-label FLAG + Task5-correctly-absent; 9/21
  HOLDS; R20 scope queued; G21 16-rounds; all rows
  fold-correct; DRAFT1 SUPERSEDED-by-FINAL folded R28;
  R12-label resolved audit-R27-FINAL T1 corroborated
  1-source-2-readers DIRECT-unverifiable substance-
  exact) + #42 (R11 P0-CLOSED rows VERIFIED-correct:
  884->415 +0 47/47 8/8 2240/2240 SIB-retire + pre-
  gate-still-unrun caveat; R28 3+1+1 rows fold-
  correct; R19-carry 9/21 ~96%; R7 RUNNING 14/77
  seeds -> STALLED INFRA FileNotFoundError oraclecache/
  e00.zip MISSING at 13:34:42: slices 0-6 DONE ENC
  1586 DEC 6-R7R1 + slices 7-13 DONE ENC +1544 cum
  3130 DEC +4 cum 10 + slices 14-20 CRASHED; ENC pace
  ~R6-track ~17.2k projection; decode-0 NOT held 10-
  cum pool-DIFFERENT flag vs R11 (battery corpus vs
  fuzz pools, NOT P0-reopen by itself); Task1 cross-
  pin + probe + dry-run-hygiene VERIFIED; a10/a11 ZERO
  bytes disclosed; L0-UNBLOCKED-decoder-axis carried;
  G21 17-rounds). "R11-UNRUN / R7-READY / VERIFYING-
  not-triggered" SUPERSEDED by R11-RAN; "R20-absent"
  SUPERSEDED (R20 filed HERE); "Task3-latest" stays
  SUPERSEDED. Cleanup-HOLD + breach + L0-COMP lines
  HOLD verified both rounds. Intake-lag notes: R19
  packer fold TWO-rounds-stale HERE (Task4+Task5) +
  R12 M36/Task3 folds likewise — intake-lag, no
  content falsified.
- Q8/u6y still-absent: time-bounded NOTE (Q8-ANSWERS.md
  + GAPLOG-u6y.md both ENOENT at read time; B2
  arbitration + repair both in flight per tracking
  row). NOT close per T3b precedent. B2-REFUTE OPEN
  tracked; P0-vs-P1 pending. Fold direct when files
  land in read-allow.

## P0 update (u6x-a8 CLOSED-VERIFIED OUT of open; B2-REFUTE P0-grade-pending IN as the P0 slot)

- P0 row CONVERTS: u6x-a8 CLOSED-VERIFIED (R11 campaign
  proof + audit-R28 UPHELD + verdict-R20 G16-GO; ZERO
  reverse anywhere; discriminants CONFIRMED on merged
  binary 26-e00/21-B1 split EXACT; monotonicity
  469/0/0/0; F7-regression re-closed; bake warning +
  A5-trap STAND as merge record). OUT of open — never
  re-owe. VERIFYING conditional MOOT (R11 ran to
  completion per audit-R28; never cite VERIFYING).
- NEW P0-slot occupant: B2-OVERLONG-REFUSE (compverify-
  R20 §3, port-side first-hand on M36): decode-through
  over-long-5B accept-path DEAD (0/9 + 4 diverges,
  framing-validated, twin-control green) against M35-
  accept record (R19 + sanitizer second-hand) + S3.10
  MUST-accept arbitration. Severity P0-vs-P1 PENDING
  Q8 arbitration (M35-accept + oracle-accepts both
  second-hand-via-record here; Q8 decides class).
  Q8 IN FLIGHT (answers absent) + u6y repair IN FLIGHT
  (gaplog absent, M37-pending). R12 MUST carry over-
  long battery (R11 ran without; over-long NEVER re-
  proofed on M36). Never cite B2-closed; never cite
  u6y-landed; never cite G16-GO without B2 qualifier.
- Discriminants audit-CONFIRMED carry as CLOSED record
  (B1 mechanism-PROVEN structural; 51B fail-open sound)
  with carried caveats (keyed n-small; tag11-FAIL
  branch ZERO traversal; armed-B1 ZERO post-fix
  traversal; 2 tag11 valids family-UNNAMED). N-alone
  DEAD both fronts; full-SKIP REJECTED; Q5-consumption
  CLOSED a8-scope; GAP-1/GAP-2 CLOSED; REV-8-base recon
  IMPOSSIBLE (documented inference).
- Gaps carried NON-BLOCKING unchanged x3 (62880B TRUE-
  vector absent; B1 hi-leg untouched; keyed n-small +
  overfit watch) + R11-landed additions: tag11-FAIL
  ZERO traversal; armed-B1 post-fix unmeasured; o79 +
  MUT-SPOT still T5-only record-only; pre-gates
  Pass0/R16/L0[6] UNRUN (now confirmatory); sanitizer-
  M36 ASAP (breach STANDS); T5-FROZEN now hygiene.
- Weakest claim ROTATES per audit-R28 T5: M36-T5
  transient RETIRED as weakest (R11 corroborates ->
  TWO LEGS) -> weakest-UNPROVEN = frozen-pair
  provenance (DUT sha<->M36 + oracle bit-copy, single-
  source record, behavior-corroborated) -> PAIR-
  PROVENANCE-REPLAY NEW (fuzzdec pre-R12, F1 pin / F2
  DUT / F3 reproducibility). PACK1-COUNT-REPLAY stays
  next-weakest packer leg (P4). T5-FROZEN (hygiene) vs
  T5-replay-EXTENDED (wall-lift oracle) vs PACK1-
  COUNT-REPLAY (packer P4) vs PAIR-PROVENANCE-REPLAY
  (fuzzdec pre-R12) are FOUR DISTINCT experiments —
  all owed, never conflate.
- Post-R11 confirmatory owed (process flag T2; were
  pre-R11 gate, now grade-confirmatory not predictive):
  T4 native-11-x-key + T5-FROZEN replay + q1-gate
  review + pre-gates L0[6]/Pass0/R16 + sanitizer-M36.
  Triple-arm inventory: window MISSED, moot-or-redesign
  via q1-gate (post-hoc freeze = M31-class tuning risk,
  FORBIDDEN). SIB: RETIRED-recorded, row CLOSED (zero-
  cost close, cheapest-closes #3 per R20).

## Counts

- Closed this refresh29: 4 substance (FUZZDEC-R11 folded
  DIRECT: P0-CLOSED 884->415 +0 47/47 + 422 MUT + 8/8
  + 2240/2240 + sanity + SIB-retire; CLAIMS-AUDIT-R28
  folded FULL: T1-drain/T2-comparability+process-flag/
  T3-counts/T4-two-legs-T5-downgrade/T5-PAIR-PROV-NEW,
  P0-CLOSED UPHELD; VERDICT-R20 folded DIRECT: 10/21
  G16-GO-narrow/qualified + G6-hold-R7R1-gated + ~97%
  UP-1 + R7-partial + cross-pin + SIB-close + triple-
  arm-missed; COMPVERIFY-R20-B2 folded TRACKED-OPEN:
  B2-REFUTE P0-grade 0/9+4-div + B1-holds + over-long-
  never-reproofed + Q8/u6y-in-flight) + 1 intake
  (MAILBOX #41+#42 folded-intake) + 1 time-bounded note
  (Q8/u6y both absent, B2-track carries; NOT close per
  T3b) + R28-bundle ROLLED to R29-bundle. Grade split:
  4 substance + 1 intake + 1 note — never cite bare "4"
  or "5".
- New/updated this refresh29: P0-CLOSED-verified (u6x-a8
  OUT of open; VERIFYING moot) + B2-REFUTE P0-pending
  (Q8 arbitration + u6y repair in flight; P0-vs-P1
  pending; G16-GO qualifier; R12 battery owed; M37
  u6y-pending) + PAIR-PROVENANCE-REPLAY NEW (audit-
  R28 T5, fuzzdec pre-R12, F1/F2/F3) + SIB-retired
  CLOSED (zero-mismatch rule; triple-arm moot-or-
  redesign) + T5-FROZEN downgraded hygiene + verdict-
  R20 carried (10/21, G16-GO narrow/qualified, G6
  R7R1-gated, ~97% UP-1) + R7 RUNNING-stalled (14/77
  e00.zip infra; ENC on-pace; DEC-10 pool-flag; Task3
  triage owed) + #41/#42 staleness SUPERSEDED rows +
  L0-COMP UNBLOCKED-decoder-axis (ticket still open,
  addendum owed) + R29-bundle rollover.
- Open: 31 (R28 31 +0: -1 SIB-retired-CLOSED +1 PAIR-
  PROVENANCE-REPLAY-NEW; P0-slot converts u6x-OUT/B2-
  IN net-0; verdict/audit/compverify/mailbox net-0; Q8
  note net-0): 1 P0 (B2-REFUTE P0-grade-pending / Q8-
  arbitration + u6y-repair in flight / R12-battery +
  M37-merge owed; u6x-a8 CLOSED-verified OUT) + 1 P1
  (ZA-415 remainder byte-stable lane-owned; REV-8
  held 8/8 third-leg on merged binary); split-deciders
  3 (Pass0-overdue + R16-overdue + L0[6]-boundary-
  urgent, all post-R11 confirmatory); intake 1 (IOS-R2
  PENDING-direct + R3 absolute-pins follow-up; R3
  DUT=M35 one-tree-behind); audit-owed 1 (S5.2-gap /
  T5-replay-EXTENDED, G2-caveat load-bearing); encoder
  docket 5 (E1-remainder + E2c-floor + E-B2-general +
  ENC-PARITY + packer-core-RUNNING P3-gated Task5-
  index-DONE-rollback-HELD; TC2 merged, u33-negative);
  verify experiments 6 (S5.5-predicate-vs-Q6-corpus
  (k,g)-informed + P3-fallback; TRIPLE-ARM-moot-or-
  redesign-post-R11; T4-NATIVE-11-x-key-confirmatory;
  T5-FROZEN-hygiene; PACK1-COUNT-REPLAY-at-P4; PAIR-
  PROVENANCE-REPLAY-pre-R12-NEW; SIB RETIRED OUT);
  merges-pending 0 (M36 CLOSED; u6y/M37 + packer/u31
  merges future, carried in P0-slot/enc-docket);
  coordinator 1 (L0-COMP-ticket OPEN sufficient-as-
  open, decision UNBLOCKED decoder-axis, addendum
  owed); rerun bundle R29; models lump (R-002/R-100/
  Q26/ U9-beyond/ U15-G4LONG/ G8/R-015-mech/R-116/dup-
  slot/ S4.4-C-NEW1/ U25-HUF/ j==0/ U27-REM9-live/
  g2b-reverse/ rem<9-analogs/ U23-TOKREPEAT-watch/
  wider-trail+ NARROWED/QE-modes+ wording-fixed/tag-
  11-REFUTED/ N-regime- Q5-corrected+ L4-basis/Q4b+-
  followups/ S5.7c-L1-DENIED-M34/U32-TC2-MERGED/c19-
  MERGED/u6x- FLUSH9a-a7-recon-59-75-defect-reopen-
  realized/Q5- ANSWERED-abcdef/ Q7-ANSWERED-abcde-
  UPHELD-audit-R25/ R-081-partial/audit-R17-split-
  PROBED/Pass0- confirmatory-post-R11/R10-books/R18-
  books/audit-R18- split+label/ S5.2-gap/T5-replay-
  EXTENDED-G2-caveat/ publish-B1-B10/ R19-filed-TC2-
  port-side-B2-LIVE/ R20-filed-B2-REFUTED-port-side-
  P0-grade/ testlane-933-first-hand/ packer-core-
  RUNNING-P3- gated/audit-R19-SOUND/ R7-staged-
  60080c8a-READY-post- M36/ R7-running-14-77-stalled-
  e00zip-ENC3130-DEC10/ SPECAPPEND-R6-intake-only/ Q5-
  absent-vacated/ audit-R20-cut-5+2/R20-closes-
  corrected/ L0-COMP- ticket-sufficient-addendum-owed-
  UNBLOCKED-decoder/ L0[6]-boundary/ GAP-1-09-led-59B-
  SKIP-COMPLIANT-F9c/ GAP-2-B1-tok- pattern-CLOSED-
  tc1-leg-untouched/ u33-NEGATIVE-clean/ R16-
  superseded/ R17-filed-9-21/R17-stale-lines-3rd-
  round/ G2-GO-first-hand-UPHELD-2leg/ audit-R21-full-
  5downgrades/ non-transfer-UPGRADED-Q6a/HUF-mass-
  LOCATED/litc14-RETIRED/ u34-LICENSED-3constraints/
  a7-round-1-HONEST-PARTIAL-SUPERSEDED-F10b/F7-
  regression-BINARY-PROVEN-REPAIRED-audit-R25/R11-
  CLOSED-both-ok/ dense- island-CLOSED-inside-Q7-142-
  142/ T3-4pt-CLOSED- inside-Q7-8-8/ S5.5-predicate-
  experiment-owed-(k,g)- informed/ P3-fallback-owed/
  SIB-RETIRED-zero-mismatch-R11/ SIB-middle-band-moot-
  carried/TRIPLE-ARM-moot-or-redesign-post-R11/T4-
  native-11-x-key-confirmatory-post-R11/ T5-FROZEN-
  hygiene-downgraded-audit-R28/ PAIR-PROVENANCE-
  REPLAY-owed-audit-R28-pre-R12/ PACK1-COUNT-REPLAY-
  owed-audit-R27-P4/ R5-intake- fold-audit-grade-hold-
  direct-owed/R5-direct-absent- note-R28/ R4-closed-
  stale/R21-intake-split-4+2+2/ R23-u6x-row-
  SUPERSEDED-F9b-F9c/ R24-P0-a8-rows- SUPERSEDED-F10b/
  R18-u6x-premise-SUPERSEDED-LIVE/R25- Q7-absent-note-
  SUPERSEDED-Q7-filed/R26-sanitizer- absent-note-
  SUPERSEDED-R2-filed/R27-R5-note- SUPERSEDED-by-R28-
  note/ F9a-labels-narrowed/IOS-R3- GO-scoped-
  qualifier-blind/ ios-absolute-pins-owed/ SPECAPPEND-
  R10-HONEST-H38-H44/SPECAPPEND-R11- normative-NONE-
  H45-H54/ SPECAPPEND-R12-normative- NONE-H55-H61/
  R10-numbering-slip-5-tasks/overfit- watch-F9c-
  triples-F10b-L05/ 62880B-TRUE-vector-gap/ B1-tc1-
  discriminant-Q5b-mechanism-PROVEN/ B1-hi-leg-
  untouched/ 51B-keyed-N-only-Q5ae/u6x-VERDICT-LIVE-
  47-47-8-8-43-43/ u6x-MERGE-GRADE-audit-R25-process-
  conditional/ u6x-CLOSED-verified-R11-audit-R28-R20/
  M36-CLOSED-T1T2T3T4T5T6-933-0-smoke- PASS/ M36-T5-
  must-checks-post-R11-confirmatory/ M36-T5- citation-
  FAITHFUL-4citers-audit-R26/ R18-filed-9-21- G6G16-
  UP-G17-UP-G21-staler/ R19-filed-9-21-noflips- G6G16-
  intree-G12-up-G19-GO-M35-96pct/ R19-SUPERSEDED-by-
  R20/ R19-citations- FAITHFUL-7-audit-R27/ R20-filed-
  10-21-G16-GO-narrow-qualified-97pct/ audit-R26-full-
  5upheld/ audit- R27-full-5upheld/ audit-R27-DRAFT1-
  SUPERSEDED-by-FINAL/ audit-R28-full-P0-CLOSED-
  UPHELD/ R2-drift-spot-4-stale-honest-audit- R27/
  sanitizer-GO-M35-scoped-M36-STALE-PRE-T3- BREACHED/
  SANITIZER-R2-filed-GO-M35/ pack1-task4-S35- residue-
  53-enc-6036/ pack1-task5-S33-index-94-enc- 6130/
  rollback-HELD-re-scope-owed-coordinator/ R11- RAN-
  P0-CLOSED-DUT-M36-884-415-plus0/ R7-RUNNING-14-77-
  stalled-e00zip-READY-SUPERSEDED/ G21- staler-
  mailbox17-verdict8-countnote/ publish-R2- filed-M36-
  DUT-B6B7-closed/ R28-bundle-rolled; R12C/D
  closed, F5-moves reclassified, OVH/LENORD refuted,
  TOKREPEAT done, E2c-floor live, U29-labels CLOSED-
  out, U30-TC1 CLOSED-out, u6v-B1 refuted out, QB-
  closed-untestable out, Cand-A-DEAD out, k11-REFUTED
  out, s313-CLOSED out, REV-8-closed-leg out, R16-probe
  narrowed-IN, IOS-R2-GO out-to-intake, A5-one-hot
  REFUTED out, u33-queued RESOLVED-out, testlane-8pin-
  owed RESOLVED-out, Q6-owed RESOLVED-out, R19-runnable
  RESOLVED-out, R5-absent-note RESOLVED-out-via-audit,
  FLUSH8-a6-partial SUPERSEDED-by-FLUSH9a, FLUSH9a-
  recon SUPERSEDED-by-F9b-F9c, F9bc-partial
  SUPERSEDED-by-F10b, G4-stale-DONE reworded-APPLIED,
  IOS-R3-absent-note RESOLVED-out-via-direct,
  SPECAPPEND-R9-latest STALE-out, #34-no-M36 STALE-out,
  #34-a4-not-started STALE-out, #35-T3T6-pending
  STALE-out, #35-R25-ENOENT STALE-out, #35-Q7-miss
  STALE-out, #36-M36-hold STALE-out, #36-Task2-stands
  STALE-out, #36-audit-R25-ENOENT STALE-out, #36-Q7-
  ungraded STALE-out, #37-R26-must-regrade SATISFIED-
  out, #37-sanitizer-ENOENT STALE-out, #38-9-21-holds
  CONFIRMED-by-R19, #39-R19-owns-grade FOLDED-correct,
  #39-R26/audit-R26/R12-rows FOLDED-correct, #40-R27-
  rows FOLDED-correct, #40-Task3 SUPERSEDED-by-Task4-
  5, #40-VERIFYING-not-triggered SUPERSEDED-by-R11-
  RAN, #41-DRAFT1-prelim FOLDED-correct-SUPERSEDED-by-
  FINAL, #41-R12-label-FLAG RESOLVED-audit-R27-FINAL,
  #42-R11-rows FOLDED-correct, #42-R7-stalled FOLDED-
  correct, #42-a11-absent FOLDED-correct, #42-L0-
  UNBLOCKED-decoder FOLDED-correct); batch-7
  (+publish-R3 feeder).

## Ranking rationale (P0-slot converts u6x-OUT/B2-IN; R7-resume TOP then R20-reading; packer P3-gated; publish feeder B1+B5)

Decoder u6x-P0 is CLOSED-VERIFIED: R11 met the designed
campaign bar EXACTLY (set-exact drain both directions +
0 new + sanity exact + preview==campaign + pinned oracle
+ identical harness + DUT cross-pinned same-binary R7/
R11 + split-prediction confirmed + monotonicity 469/0/0/
0), audit-R28 UPHOLDS all legs first-hand (T1/T2/T3 +
T4 TWO-LEGS), verdict-R20 flips G16 GO narrow/qualified
— tree-side remedy + campaign proof COMPLETE, zero
reverse anywhere. NEW TOP decoder item = B2-REFUTE
adjudication track (Q8 arbitration decides P0-vs-P1 +
S3.10 reading; u6y repair -> M37 merge; R12 over-long
battery proves restored path; compverify G6/G16 DOWN-
pressure until then). PARALLEL TOP = R7 resume (e00.zip
infra fix -> slices 14-76 -> Task3 triage of R7R1 6 + 4
DEC rows: P0-tail vs pool-artifact decides G6 flip; ENC
pace on-track, decode-0 currently NOT held). Post-R11
confirmatory (T4 + T5-FROZEN-hygiene + q1-gate + pre-
gates L0[6]/Pass0/R16 + sanitizer-M36 ASAP + PAIR-PROV
pre-R12) informs R20-reading weight, predicts nothing.
N-alone DEAD both fronts; context/downstream carry every
split. REV-8 8/8 held THIRD leg ON MERGED BINARY (R9-
open->R10-closed->R11-held). ZA-415 persists P1 byte-
stable. Testlane pins DONE (933/0 EXACT M36 T4 + R7
Task1 6th G2 leg; G2 GO single-source caveat carries);
cheapest-close slot = R7R1 triage read (ZERO new work,
gates G6) + T4 (ZERO decodes) + SIB-retire record
(ZERO cost, CLOSE the row) + T5-FROZEN (~100 port
redrives, ZERO oracle decodes) + PAIR-PROV (2 builds +
~900 redrives, ZERO new pools) + L0[6]-boundary (~30
cells/<60 decodes) + S5.5 re-analysis (zero decodes).
Encoder: Q6 gating data FILED, Q7 packer batch UPHELD,
R5 MUSTs COMPLETE (audit-grade hold, triage direct owed)
— packer-core round is RUNNING (Task-5 S3.3-R1 flushed,
index-DONE rollback-HELD, P2-pads + solver + P3 + P4 +
proof owed with P3 gated on experiment + fallback line),
then u34 first-shape e05-63B lead under 3 binding
constraints (+ Q7 (family,k,g)+margin refinement); e00-
E1 waits the coordinator's L0-COMP decision (ticketed,
sufficient-as-open, decision UNBLOCKED decoder-axis,
addendum owed, no triage position). Proof bundle third
(R7-resume + Task3-triage + post-R11 confirmatory +
sanitizer-URGENT + S5.5-experiment + T5-replay-extended
+ PAIR-PROV + PACK1-COUNT-REPLAY-at-P4 + wrap + o79-
guard + pins + ios-absolute-pins + C-NEW1 + primes-
defs). Models fourth. Perf/docs batch last (R5 direct
still absent — intake-hold carries; +publish-R3 feeder:
B2/B3 close on R11-verified, R7->B4, sanitizer-M36->
B10/B11, promote only after B1-license + B5-GO-verdict).
Re-rank u6x/B2/pack1/L0-COMP: u6x = P0 CLOSED-VERIFIED
(R11 + audit-R28 + R20-G16-GO; NOTHING remains — record
only); B2 = P0-grade PENDING (port-side REFUTE first-
hand, M35/oracle legs second-hand, Q8 decides class +
S3.10, u6y->M37, R12 battery proves; G16-GO qualifier);
pack1 = PACKER-CORE running P3-gated (Task-5 S3.3-R1
flushed index-DONE rollback-HELD, enc 6130 =
5735+137+111+53+94 EXACT, zero behavior change by
construction, M36-excluded carries, re-scope owed);
L0-COMP = COORDINATOR ticket OPEN sufficient-as-open
(~4.5k e00 cells, 32.9% HUF mass gated, non-transfer
Q6-witnessed + mass LOCATED, decision UNBLOCKED decoder-
axis, v2 addendum owed, NO decision; publish B13 carries
correctly).

## Reruns owed (verify lanes, not triage; DUT currency pinned; R7 -> G5; R12 over-long battery owed; M37 u6y-pending)

1. R7 fullbattery post-M36 — TOP (RUNNING 14/77 then
   STALLED INFRA, DUT = M36 cross-pinned 8fcc95b8 ==
   R11 DUT EXACT; Task1 DONE: build rc0 + 933/0 + self-
   test + freeze + oracle-pin + probe DONE + dry-run
   REMOVED): fix e00.zip infra (restore oraclecache/
   e00.zip, verify 112/112 cache-audit holds) -> resume
   slices 14-76 (11-slice E1/TC1/TC2/E2b/E2c/TRAIL/g2b/
   E2a) -> Task3 triage (R7R1 6x e00-VALID oracle-ok/
   port-refused + 4 more DEC rows; disposition vs R11
   2240/2240 = POOL-DIFFERENT battery-vs-fuzz, flag not
   P0-reopen by itself) -> decode-0 verdict (Q1/B1 re-
   gate ON M36 TREE; currently NOT held, 10-cum) -> G5
   re-grade (two-build battery still absent, publish
   hard-blocker). ENC pace ~R6-track (~17.2k proj).
   R7-on-M35 = enc-census-only, FLAG not campaign.
2. FUZZDEC-R12 on M36/M37 — over-long battery OWED
   (NEW from R20 §3/§5; R11 ran WITHOUT over-long legs
   — over-long NEVER re-proofed on M36: M36-T5 no B2
   leg, lane F10b no B2 leg, R20 FIRST check REFUTES):
   same pools/seeds/pinned oracle + ADDED B2 over-long
   battery (R19 6/6 + 13/13 shapes + R20 9-replica + 29-
   twin forges vs fresh freeze; expect restored ACCEPT
   post-u6y/M37, or Q8-scoped refuses) + 0-new-rows
   gate + REV-8 8/8 standing leg + R11-lineage (R11R1/
   R11R2/R11R3 if named) + 422-mut stability. Doubles
   as B2-close proof + P0-slot close per Q8 class.
   PAIR-PROVENANCE-REPLAY FIRST (item 5: cmp + fresh
   build + re-redrive BEFORE R12 results land).
3. Post-R11 confirmatory (process flag audit-R28 T2;
   were pre-R11 gate, now CONFIRM future legs, predict
   nothing; all cheap): (a) T4 native-11-x-key cross-
   check over filed q7e artifacts (F1/F2 falsifiers;
   PASS corroborates R11 prediction); (b) T5-FROZEN
   replay (audit-R26 T5 now HYGIENE per audit-R28 T4:
   freeze M36 tree identity + rebuild T5 probe from
   filed description + re-run 4 legs expecting 47/47 +
   8/8 six-51B-3+3 + o79 6/6 + 43/43 byte-identical to
   record + M33 B1 lo-1/hi+1 legs; F1 row-flip / F2
   B1-lo-hi / F3 tree-lane-divergence; FREEZE redrive.c
   + vectors + per-row table + build hashes as kept
   battery R12 re-executes; may share triple-arm
   moot-decision artifact); (c) tag11-FAIL branch leg
   (ZERO R10/R11 traversal; 2 tag11 valids family-
   UNNAMED — name them); (d) THREE baked arms review
   (HUNK1 pow2 + F9c triples + F10b N-only key) +
   overfit watches + c19a/c19b extension legs. R11 ran
   WITHOUT all of this — R12 must not.
4. Sanitizer on M36 tree ASAP (GO-M35 now; M36/u6x-128-
   lines ZERO sanitizer executions incl R11 DUT itself
   — R20 notes MORE urgent; never cite R2-GO for M36;
   pre-T3 gate BREACHED-as-sequenced — breach recorded,
   not a merge defect; ENV-1: no M35 re-run possible,
   R2 evidence = flushed logs only): covers u6x hunks
   (F7-a5 + F9c + HUNK-A/B) + c19 accept-path on new
   tree (B2 leg: over-long forges under ASan) + u32 on
   new tree. F1 re-triage at re-run; F2 rides along.
   R20 + R3 + R5 + publish-B10 add usage/execution
   evidence, not a run.
5. PAIR-PROVENANCE-REPLAY pre-R12 (audit-R28 T5 NEW;
   fuzzdec lane; correctly non-urgent; 2 builds + ~900
   redrives, zero new pools): `cmp round10/bin/oracle
   round11/bin/oracle` + sha256 vs 5bd4fef5 pin (F1
   pin REFUTED -> R10<->R11 delta re-opens as oracle-
   delta) + fresh `make -B port_cli` from M36 tree in
   scratch + `cmp` vs round11/bin/port_cli.frozen (F3
   non-reproducible note if cmp-fails-verdicts-hold) +
   re-redrive closure 469 + REV-8 8 + carried spot 10
   + lineage 3 vs FRESH pair expecting 469 both-ok-
   equal + 8 both-refused + 10 ZA + 3 lineage-equal
   byte-identical (F2 flip -> DUT-identity REFUTED ->
   P0-CLOSED re-opens). PASS = cmp silent + sha match
   + all verdicts identical.
6. Pre-gates post-R11 confirmatory (all UNRUN, all now
   inform R20-reading weight; "if editable" branch
   gone): Pass0 parse 259 e00 + 21-valid tc census (no
   build) + R16 QA frozen oracle-accept tag-11 blobs +
   R8R1/s01 control to M36 port decoder (<50 decodes,
   no oracle) + L0[6]-boundary probe URGENT (~30 cells
   + controls, <60 decodes; ANY mismatch REFUTES
   extrapolation, draws ctx boundary for THREE CLOSED
   arms; N-alone DEAD on both fronts raises its load).
   Pass1 (1 build, only if Pass0 inconclusive): B1-
   SKIP-only redrive 259+21.
7. Fences POST-R11 (u6x lane; SIB CLOSED-recorded; triple-
   arm moot-or-redesign via q1-gate — post-hoc freeze =
   M31-class tuning risk, FORBIDDEN): (a) SIB-DIVERSITY
   RETIRED (audit-R23 T5 rule: zero valid-row
   mismatches -> fence RETIRES; R11 outcome; frozen
   table never touched; middle-band sibs==3 fix moot;
   row CLOSED HERE, record-only); (b) TRIPLE-ARM
   inventory (audit-R24 S4): q1-gate DECIDES moot
   (R11's 47/47 accept leaves no tail to arbitrate) or
   redesign (re-scope to R7R1/B2 populations); may
   share freeze artifact with T5-FROZEN-hygiene; (c)
   T4 predictions CORROBORATED (item 3a output rides
   along, predictive weight retired).
8. M37 u6y-pending (dec lane; GAPLOG-u6y ABSENT — repair
   not filed): u6y over-long repair (root-cause: u6x-
   vs-c19 interaction or gate over-fire per R20 §8)
   under Q8 arbitration (S3.10 MUST-accept reading +
   P0-vs-P1 class) -> merge M37 (dec-only expected,
   enc frozen) + unit 933 re-green + smoke + B2 forge
   battery green (R20 9+29 shapes) -> R12 campaign
   (item 2) proves restored path. Never cite u6y-landed
   until gaplog flushes; never cite M37 until DECISIONS
   lands.
9. S5.5-predicate vs Q6+Q7-corpus re-analysis (audit-
   R22 T5; packer lane; ZERO decodes; BEFORE P3 builds;
   (k,g)-INFORMED per Q7): freeze S5.5 emission
   predicate PURELY from spec text (0->RAW; all-eq->
   REPEAT; n<=10->RAW; speculative HUF + rollback iff
   bits>=8n w/ lane's current best accounting inc (k,g)
   header cost; tok-RAW 10-13 HUF@14; Test4 11-13 RAW +
   multi-distinct rollback) as pure fn over (family, n,
   tc/lc/lic/dc, lit-leg (k,g)), no tuning to Q6/Q7;
   score vs every Q6+Q7-measured cell w/ logged counts.
   Predict ALL reproduce incl island/hole/oscillation
   exact-shape. ANY systematic misprediction class
   REFUTES MUST-exact-from-text -> P3 pinned-only +
   merge-battery-decided + S5.5 accounting probe queued
   BEFORE any emission round. Clean pass retires Q6-#3-
   accounting-half + Q7-S5.5-accounting + hardens u34
   gate. One reviewable script, predicate frozen before
   scoring.
10. Packer-core round RUNNING P3-gated (DUT: pack1-lane
    enc 6130 = 5735+137+111+53+94 EXACT, cmp-verbatim
    M35 base for lane work; port enc stays 5735 until
    packer merge; Task-5 S3.3-R1 flushed index-DONE
    rollback-HELD): item-9 experiment + P3-fallback line
    FIRST (pinned-tests-first + merge-battery-decided,
    or gate on Q6/Q7-followup accounting probe — never
    bake a guessed predicate); then solver completion
    (CR-owned internals; non-degenerate meta +
    degenerate-symbol headers BLOCKED on it) + P2 S3.3-
    pads + S5.6 pads + P3 S5.5 mode tests + speculative/
    rollback + residue-emission + P4 self-tests pack->
    lane-decode RT on CONSTRUCTIBLE vectors incl R-081
    shapes (Q6 goldens' shapes + Q7 edges' shapes; Q4a
    e00-u2-n42 lane-internal ONLY); PACK1-COUNT-REPLAY
    at P4 battery (audit-R27 T4: freeze lane/port
    identities + re-derive region boundaries + no-
    callers check + pure-fn spot-checks lane_of/residue/
    index_bits/index_size/w23-kraft-canon + FREEZE kept
    packer battery; F1 delta / F2 callers / F3 spec-
    mismatch; zero oracle decodes); VERDICT vs byte-
    vectors at merge battery (merge decides ident).
    THEN u34 first-shape: e05-63B lit-only lead (LCG-u8
    s7 n62, dc0 tc2), exact-shape-routed NEVER edge-
    gated, gate on (parse-family, lit-leg (k,g)) with
    margin (Q7 (k,g) refinement carried). NEVER e00-
    first (L0-COMP ticket OPEN). Coordinator re-scope
    owed: "S3.3-rollback" brief label vs S5.5/S3.12 read
    grant (item 20).
11. Q7-followups (queryprobe lane; Q6-followups docket
    RE-GRADED post-Q7; Q8 ARBITRATION now TOP of lane):
    Q8 S3.10/B2 arbitration FIRST (over-long MUST-accept
    reading + P0-vs-P1 class; answers absent — fold on
    file) + S5.5 per-substream bits>=8n accounting
    (item-9 routes it, (k,g)-informed) + island-micro (5
    families: which table-cost step crosses 8n) + tokc-
    11 texture (11 vs 21 vs (13,14]) + dist-edge texture
    (lcg8-only) + s01-regime-input (low2/N=1
    unreproduced, P1-only) + sub-43B exhaustive (Q6
    carryover) + packer-side build (P1-P4 vs Q7 goldens/
    edges at merge battery, item 10 routes it). DONE-
    inside-Q7 (fold, never re-owe): dense-island 142/142
    + T3-4pt 8/8 + bisection 11..50 + tok/len/dist edges
    + higher-u + tag-11-r2 + H1/H2.
12. COMP-R10 fold (implied ran; u23 census compverify-
    grade; cite nothing beyond R11/R12/R13/R14/R17/R18/
    R19/R20 restatements until folded; verdict10 graded
    R10 direct — triage still owes fold).
13. T5-REPLAY at wall-lift, EXTENDED (audit-R18 + audit-
    R19 experiments; load-bearing for G2's inherited
    single-source caveat per audit-R22 T1, carried
    audit-R23/R24/R25/R26/R27/R28; DISTINCT from item-3b
    T5-FROZEN-hygiene AND from item-10 PACK1-COUNT-
    REPLAY AND from item-5 PAIR-PROVENANCE-REPLAY — all
    four owed): TC1-replay (6 goldens x4 legs ~72 execs
    + freeze) + TC2/B2-replay (5 TC2 goldens + flip cell
    + 5 c19 forges + R20 9+29 over-long shapes, ~24+
    cells x4 legs <200 execs + freeze/o79). Predict
    18/18 TC1-ident + 18/18 TC2-ident at pinned sizes +
    12/12 both-accept + cross-legs exact. ANY nonident/
    refuse REFUTES the load-bearing M34-T5 / M35-T5
    legs. Extensions: escape-31 over-long + u=254/255
    point (c19a) + explicit tag-11 forges (c19b) + 12-
    cell sweep-flip oracle-accepts samples (TC1 + TC2).
14. S5.2 battery at wall-lift: sweep-132 (TC1) + sweep-
    126 (TC2) oracle-confirm (E1 re-baseline) + TRAIL/
    R12CD oracle re-compare on M36/M37 DUT + R12CD lane-
    exact inputs (GAPLOG-u27 out-of-wall). Nothing
    sweep-level citable as S5.2 until then (gap NARROWED
    by TC2/B2 record-only, still OPEN).
15. Wrap-probe rerun with updated offsets (79B 3-block
    frames) + oracle cross-legs (closes #53 forged-
    vector + #58 u6r legs beyond merge-proof; R19 + R3
    + M36 T5 + R11 all no wrap coverage).
16. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
    byte-exactness; enc/fuzz lanes).
17. R-R15 discriminating cell (SG-2) + R-116 dual-fault
    battery (NO wrap-adjacent shapes until C-NEW1
    ruled).
18. D-B7 positive boundary probe (audit #14) + Huffman-
    emit cell + oracle cross-decode (audit #28) + Q26
    collision cell + F S2 MTF vector + A2 quiet-rig
    rerun + Linux LSan/ASan + HUF-bearing dec rate
    (perf-R4/R5 GAP) + sanitizer F1/F2 follow-up at re-
    run (item 4 covers schedule).
19. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP
    non-ident, R12+R13+R14+R17+R18 add zero; R17
    discovery gap/lead/xyz families silent) + u21/u23
    rem<9 analogs (sibling-owned; u23 n29 golden needs
    re-proof if gated; u27 carries its own U27-REM9
    live).
20. Spec: Q8 S3.10/B2 arbitration DOCKET (NEW TOP:
    over-long MUST-accept reading + P0-vs-P1 class;
    answers absent) + C-NEW1 docket (COMP-R6 7-probe
    vectors + M5/M6/M7 controls as CR battery) + D-G1..
    D-G4 coordinator application to SPECFINAL-v2 + Q1
    family-gating rule (QA P1-UNSAFE: (i)/(ii) s01-
    scoped or dropped; coordinator-owned; F10b key +
    triples + pow2-arm are the implemented evidence
    base; q1-gate review post-R11 item 3) + S5.7c L1-
    ticket (e01 take-point lane ticket; DENIED for M34
    per R18, stays lane-owned, oracle-side arbitration)
    + S5.2 conformance-battery spec (audit-R18 T4) +
    L0-COMP v2 addendum (32.9% mass-gated + option-B
    run-list + option-C criteria/deadline + Q6 second-
    witness cite; coordinator-owned; decision UNBLOCKED
    decoder-axis) + S3.3-rollback brief-label re-scope
    (coordinator: re-point to S5.5/S3.12 read grant;
    S3.3 text holds framing + index only — audit-R27
    T3b + GAPLOG-Task5 filed).
21. o79-leg guard (M31 lesson): multi-block L0 legs
    (self + oracle-cross on TRUE o79 79B/62880B) +
    tag-11-shape legs (QA) mandatory for every dec
    merge; R12 must run TRUE-79B legs (needs 62880B
    vector — gap stands) + over-long legs (item 2).
    Pools carry 0 multi-block muts + scan-all 0 large
    — never pool-infer this gate.
22. Test lane (G2 GREEN at R17, UPHELD audit-R22/R23/
    R24; 933/0 EXACT re-pinned at M36 T4 + R7 Task1 6th
    leg; all follow-up, not gate): G2 record hygiene
    (DECISIONS/test-lane log entry for R19 933/0-first-
    hand + R17 flip + M36 933/0 + R2 sanitized-933/0 +
    R7 Task1 933/0) + TC1 unit/battery pins (pin-able
    NOW vs M32 202/202 + R17 96/96 + M34 279/279) + TC2-
    shape pins post-M35 (pin-able vs M35-T5 + u32 1721-
    probe record + R19 18/18+126 census) + R10-shape
    pins (469 shapes unit-blind; pin vs R10R1/R10R3 +
    added_r10.log valid list + F10b 47/47 leg + M36 T5
    port-redrive + R11 closure) + R11-shape pins NEW
    (over-long 9+29 shapes post-M37; pin vs R12 battery)
    + trailing-short + m31-q1-gate 20/0 REVIEW (s01-
    scope, must not bake the refuted universal; A5 adds:
    must not bake L0[6] one-hot; HUNK1 arm + F9c triples
    + F10b N-only key under review until probe + proof;
    overfit watch STANDS; item 3 owns) + IOS-R3 absolute
    pins next round (u32-golden + over-long-5B sim pins;
    R3 DUT=M35 now one-tree-behind) + idx-8B rule check
    for N-rule consumers + n39-shape pins (M28 green-
    but-blind note carried). R19 blind spot (no TC1/
    TC2 short-live/r2-live+trail pins) folds into this
    item.
23. Primes definitions (coordinator): r0l/r3c/x8vo
    shape bytes or claim-set pointer + "R12EF+R13 legs
    per c19" definitions (R19/R20 re-check BLOCKED;
    proxy is NOT confirmation).
24. PERFMUST-R5 direct fold STILL OWED (SECOND direct
    fold exists at SPECAPPEND-R10; audit-R22 read
    direct; R18 cites at audit-grade + spec-record
    CORRECT; verdict-r19/r20 likewise audit-grade-only;
    publish-R2 B10 restates at second-hand — NOT a
    direct fold; triage holds intake-fold audit-grade
    hold: MUST COMPLETE + enc QUANTIFIED; fold direct
    when file lands in triage read-allow; R4 CLOSED-
    stale) + next perf round owed post-M36 (gaps: u30-
    vs-u32 split A/B, oracle (a)(b) ctx, HUF-dec
    unmeasured, PM-D1/D10 CLI-floor; no HUF-emit bytes
    exist -> no HUF-enc rate owed yet; Q6+Q7 add
    (family,k,g)+margin gate for islands/holes).
25. IOS-R2 direct fold (when file lands in read-allow;
    intake-only until then; agree-cells-only blind spot
    needs absolute pins next round). IOS-R3: folded
    DIRECT at R24 (GO-scoped + qualifier-carry; DUT=M35
    now one-tree-behind M36; absolute-pins follow-up in
    item 22).
26. Publish-R2 FOLDED (docs-only M36-DUT; D1-D14 fixed;
    B6/B7 CLOSED; B11-B14 new; feeder — promote ONLY
    after B1-license + B5-GO-verdict; never cite drafts
    as released) -> publish-R3 preview (R11 P0-
    verified GREEN -> B2/B3 CLOSE; R7 campaign resume:
    decode-0? -> B4 advance; sanitizer-M36 re-run:
    GO-M36? -> B10/B11; B2-REFUTE -> NEW B-row (P0-vs-
    P1 pending Q8); drop CLOSED B6/B7 rows; fold L0-
    COMP ruling if filed). (G4-stale DONE R16, out; R19
    verdict folded R17; R19 verdict-r19 folded R27;
    publish-R2 folded R28; R11-verdict folded R29.)
27. Re-grades after R7 + R12 + M37 (next verdict round,
    NOT triage): G16 hold-or-DOWN (B2-qualifier vs
    restored-proof: R12 + Q8 + M37) + G6 close-or-hold
    (R7R1 triage: P0-tail vs out-of-scope) + G12 Q7-
    UPHELD + T4-outcome + G8 packer Task5-index +
    P3-gate-status + G19 R2-GO-M35 + M36-re-run + G5
    R7-full + two-build battery (still absent, publish
    hard-blocker) + G17 R5-fresh + G21 S2/S3/S4 rewrite
    (17 mailbox-rounds / 8 verdict-refreshes stale —
    coordinators pick one counter).

## Traps (R29 new/changed; all R28 traps carry unless superseded below)

- R29 "4 closes" needs grade-split sentence (4 substance
  + 1 intake + 1 note). Never cite bare "4" or "5".
  (R20/R21-cut precedent; audit-R28 extends hygiene:
  R28 fold challenge HELD-as-graded.)
- u6x-P0 = CLOSED-VERIFIED (R11 + audit-R28 UPHELD +
  R20 G16-GO; ZERO reverse). Never cite P0-open (R11
  RAN GREEN); never cite P0-VERIFYING (MOOT — R11 ran
  to completion); never cite VERDICTED-in-lane-only
  (T3-T6 flushed + campaign proof); never re-owe u6x
  legs (record only).
- B2-REFUTE = TRACKED-OPEN P0-grade P0-vs-P1-PENDING
  (compverify-R20 §3 port-side first-hand; M35/oracle
  legs second-hand; Q8 decides class + S3.10; u6y->
  M37; R12 battery proves). Never cite B2-closed;
  never cite u6y-landed (gaplog ABSENT); never cite Q8-
  answered (answers ABSENT); never cite G16-GO without
  B2 qualifier (R20-verdict predates R20-compverify).
- T5-FROZEN-hygiene (audit-R28 T4 downgrade: M36-tree
  re-proof, confirmatory, zero oracle decodes) vs T5-
  REPLAY-EXTENDED (audit-R18/R19: wall-lift oracle
  legs, G2-caveat closer) vs PACK1-COUNT-REPLAY
  (audit-R27 T4: packer Task2->5 chain re-proof, P4
  battery, zero oracle decodes) vs PAIR-PROVENANCE-
  REPLAY (audit-R28 T5: frozen-pair provenance, pre-
  R12, F1/F2/F3) are FOUR DISTINCT experiments — all
  owed, never conflate, never cite one as covering
  another.
- SIB = RETIRED-CLOSED (R11 zero-mismatch rule; frozen
  table never touched). Never re-owe SIB freeze; never
  re-label rows post-hoc. Triple-arm = MOOT-or-
  REDESIGN via q1-gate (freeze window MISSED; post-hoc
  freeze = M31-class tuning risk, FORBIDDEN).
- Pre-R11 gate is now POST-R11 confirmatory (audit-R28
  T2 process flag: T4/T5-FROZEN/q1-gate/pre-gates/
  sanitizer ran ZERO before R11 results landed). Never
  cite future T4/T5-FROZEN/q1-gate outcomes as R11-
  predictive; grade them confirmatory.
- Publish-R2 = feeder FOLDED (docs-only M36-DUT, B6/B7
  closed, B11-B14 new; R3 preview: B2/B3 CLOSE on R11-
  verified + NEW B-row for B2-REFUTE). Never cite
  drafts as released (promote ONLY after B1-license +
  B5-GO-verdict); never cite R2-drift beyond audit-
  R27 T2 spot-basis.
- Packer Task5 = index-DONE rollback-HELD (S3.3-R1 94
  lines, enc 6130 = 5735+137+111+53+94 EXACT, compile
  clean, counts/index-only no emission, NO tests/proof/
  smoke). P3 GATED (S5.5-experiment (k,g)-informed +
  fallback BEFORE P3). Never cite Task4-latest;
  never cite "S3.3-rollback" as spec text (re-scope
  owed); never bake a guessed S5.5 rule. Lane enc 6130
  vs port enc 5735 — never cite 6130 as merged; M36-
  exclusion carries. a10/a11 = ZERO bytes (brief-
  carried only).
- Verdict-r20 OWNS grade (10/21, G16-GO narrow/
  qualified, ~97% UP-1 dec98/enc94/ver96/pub55). R19
  demoted SUPERSEDED. Never cite 9/21; never cite 96%
  (R19 basis); never cite 98% (R7-complete + R7R1-
  triage + emission bytes owed). R7R1 (6 + 4 DEC rows
  untriaged) gates G6; pool-DIFFERENT flag vs R11
  (battery corpus vs fuzz pools) — never cite R7-DEC
  as P0-reopen by itself.
- Mailbox #41 DRAFT1-prelim FOLDED-correct SUPERSEDED-
  by-FINAL; #42 R11/R7/a11/L0-UNBLOCKED rows VERIFIED.
  #40 VERIFYING/R11-UNRUN/R7-READY rows SUPERSEDED-by-
  R11-RAN. #41 R20-absent SUPERSEDED (R20 filed HERE).
- G21 staleness has TWO counters: mailbox-rounds (17
  per #42) vs verdict-refreshes (8 per r20) — same
  refresh12-basis, direction STALER agreed. Never cite
  either number as the other's basis; coordinators pick
  one counter at rewrite.
- R5-direct still ABSENT (intake-fold audit-grade hold
  carries; publish-B10 second-hand is NOT a direct
  fold). Never cite R5 numbers beyond audit's grade
  until direct.
- DUT currency: M36 CLOSED (dec 1879/68842B u6x-final+
  M23, enc 5735/206343B u32-final; unit 933/0; smoke
  PASS e05); R11 RAN GREEN on M36 (never UNRUN, never
  M35); R7 RUNNING-STALLED on M36-cross-pinned (resume
  + Task3 owed); R12 battery owed (over-long legs
  MUST ride; DUT=M36/M37); M37 u6y-pending (gaplog
  absent); sanitizer GO-M35 one-tree-behind (M36 re-run
  URGENT, R11-DUT-unsanitized); packer lane enc 6130
  UNMERGED (port enc 5735); ios-R3 DUT=M35 one-tree-
  behind (absolute pins owed); R5 DUT=M35 intake-fold
  (direct owed); R20-verdict DUT=M36; R20-compverify
  DUT=M36; publish-R2 DUT=M36 (docs-only).
