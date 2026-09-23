# AUDIT-R39 — R28-grade audit (G16-REMOVE + P0-R7R1 + T4-close + percent)

Date: 2026-09-17. Scope: (1) G16-REMOVE justified?; (2) P0-resurrection call;
(3) percent math (dec98/ver99/enc94/pub55); (4) blocker ranking; (5) NEW
findings + carry-overs. Read-allow ONLY: REFRESH28-NOTES + AUDIT-R38 +
T5-RECORD-R1 + DIVERGENCE-R7 (R7 record) + REFRESH37-else-36 + MAILBOX tail
(#57). No .c. No commits. No other lanes.

Fallbacks (disclosed): REFRESH37 ABSENT (ENOENT) → REFRESH36-NOTES read FULL
(653 lines) as triage base. DIVERGENCE-R7.md ENOENT at 4 wall-permitted
guesses (tmp/testlane/, tmp/verdict/, tmp/, tmp/triage/) — R7 tails graded
mailbox-first-hand via #57 R7-complete rows (RUN-R7 + DIVERGENCE-R7 direct
by mailbox author), same class as R28's brief-second-hand but one rung up.
MAILBOX tail read #55–#58: brief said "#57 filed" — #58 ALSO present
(R36 + pack6c + A38 staged); R28's #56-basis now 2 behind (sequencing, no
fault). R28's 8-attempt R7-ENOENT + #56-basis + 4-direct/1-brief honestly
recorded — wall held, no search.

## Verdict: CHAIN SOUND, zero fabrication. ALL UPHELD, 6 INFO (0 flags).

## (1) G16-REMOVE — UPHELD (T4 closed first-hand; B2-scope sound on precedent; R7R1 out-of-G16 mailbox-consistent)

- T4-record leg CLOSED first-hand: UPHELD. R28's R1–R4 split matches
  T5-RECORD-R1 EXACTLY (R1 Q8-§a 6/6 REF + n44-analog + R12-R18 pins; R2
  20/20 ol REF + 30/30 census 0 ACC; R3 Q13 F1/F2/F3 9/9 REF + C1/C2; R4
  Q12 S3.10-HOLDS-CC + u6z-H1-refuted + P-CC-ACCEPT; UNREPRODUCIBLE-rest
  u254-value-NOT-FOUND + u254-short-unguessable + bases-rm'd; ZERO decodes).
  A38 UPHELD the same record (R3 hex-verified first-hand, R1/R2/R4
  audit-grade, internal r011-vs-FLIP lenc-only delta PASSES, hygiene sound).
  R27 sole-record-close-gate SATISFIED on this leg — R28 claims ONLY the
  record leg + standing-notes disposition, never REMOVE-by-T4-alone. Correct.
- B2-scope ruling (G16 = B2 decoder classes ONLY): UPHELD as precedent-sound
  judgment. Every G16 leg ever named in read-allow (Q8-frozen B2-P1 per #52
  R12 rows; Q12-CC per #53; Q13-floors per #56 R27; T4-record per R27 sole
  gate; 469 CLOSED-via-R21 per R36/#56) rides the B2/decoder axis. Every
  R7/R7R1 item ever named gates G6 (+ G5-decode-leg), never G16 (#54–#58
  next-rounds + R27 G6-R7R1-gated, unanimous). #57 explicitly poses "G6/G16
  pressure?" for verdict — R28 answers B2-only with R7R1-watch-FIRED→G6.
  Right call, right lane.
- R7R1 correctly out-of-G16: UPHELD (conditional, mailbox-consistent).
  Pools/decode-0-class label itself is brief-second-hand (DIVERGENCE-R7
  ENOENT here too), BUT #57 DEC rows corroborate non-B2 shape first-hand:
  e00-51B olen-EXACTLY-51 tag-01 n=50..100, 29-refused/441-accepted boundary
  with same-12B-header splits (discriminator deeper than byte 12), F9c
  59/75 arms hold, fail-closed rc10, zero misdecode — no overlong/B2 marker
  anywhere. B2-P0 stays DEAD (R36 never-cite-B2-P0-open carries); pools-P0
  owned at G6. Disjoint-class treatment holds on all visible evidence.
- Standing-notes disposition: UPHELD (469) + PROVISIONAL (R20 remainder,
  see R39-F5). 469 CLOSED-carried via R21 490/490 + A34-F6 reword matches
  R36 + #56 R27 rows EXACTLY. R7R1-watch FIRED→G6-P0 struck from G16 —
  sound (watch fired, moves to owner). Q12 gap-i 9-pair + Q13 1B-form WATCH
  stay cheap-confirmatory non-blocking per R27 carries — correct, never
  qualifier legs.
- FIRST removal + HYGIENE adoption: UPHELD. Narrowed-4th at R27 (#56) →
  removed at R28 = first removal, no prior removal in chain. HYGIENE rule
  (never cite 12/12-accepts / predicted-diverge / floors-unprobed /
  Q13-unseen / scope-ruling-gating) adopted verdict-wide — matches T5 + A38
  binding scope. Posture-line extension net-0 ("pools P0-owned" appended,
  no conflict) correct.

## (2) P0-resurrection — UPHELD (FAIL-valid mailbox-corroborated; artifact refuted; 0→1 sound)

- R7 COMPLETE VALID: UPHELD mailbox-grade. R28 "77/77" exact count is
  UNVERIFIED-HERE (DIVERGENCE-R7 ENOENT; #57 gives 59752/59752 cells +
  11/11 slices CHAIN-DONE, not 77/77 — see R39-F4), BUT completeness +
  validity are corroborated first-hand: 59752/59752 cells 0 skipped, 11/11
  slices rc=1, Adv 180/180 0 findings, DUT M36 pins exact, oracle no-drift,
  cache incident CLOSED (regen 45s 59752/0 + 40/40 anchor + 16794/16794
  live re-encode + per-cell sha → VALID). Stall ENDED — R36-rerun-6 +
  #56-next-5 SUPERSEDED, same pattern as Q9/Q10/Q13. Correct.
- ENC 16794 −937: UPHELD EXACT. Matches #57 (E1 16032 −951 + E2a 0 + E2b
  654 +14 + E2c 108 ±0; check 16032+0+654+108 = 16794 EXACT; vs R6 17731).
  Pool-measure-NOT-emission disposition correct (battery diff; enc moves on
  emission bytes only per R27 rule, unbroken).
- DEC-29 FAIL-valid + pool-artifact REFUTED: UPHELD. 29/29 redrive CONFIRMED
  (oracle-ok-exact + port-refused-empty rc10 fail-closed, zero misdecode);
  470-stream boundary (29 refused / 441 accepted = 89 RAW + 352 COMP);
  same-12B-header ACC-vs-REF splits; F9c 59B/75B zero; DEC_DIFF/CROSS/
  ROUNDTRIP/NONDET/CRASH/TIMEOUT all zero; DEC_P clean; repro
  r7r1-e00-n50-olen51.bin + dec_triage.log 29-row list. Cache-artifact killed
  by regen+anchor+live-re-encode; systematic-pool-artifact killed by 441
  accepted siblings + header-split pairs. FAIL-valid stands.
- P0 0→1 (first live P0 since P0-DEAD): UPHELD. 0 P0 VACANT / P0-DEAD incl
  floors axis at R36/#58 (pre-adjudication) → 1 P0 row (29 legs = 1 row,
  standing convention; #57 anticipates "NEW P0-grade," verdict owns call,
  R37 formal adjudicates — R28 predicts, correct lane discipline). First
  resurrection in chain — no live P0 since DEAD declared (#52–#58 unanimous).
  #53/#58 STANDS + 62880B-gap + B1-hi-leg + keyed-n-small carries: no
  contradiction in lanes, UPHELD as carry.
- Never-cites (P0-dead / pool-artifact-open / R7-stalled): UPHELD, with
  precision nit — read "bare-P0-dead" (B2-P0-dead still citable, see R39-F3).

## (3) Percent math — UPHELD (dec98 DOWN-1 + ver99 UP-1 net-0; enc94/pub55 hold)

- Decoder 99→98 DOWN-1: UPHELD. Prior dec99 rested on decode-wide agreement
  + P0-dead-both-axes (#56); pools-P0 LIVE (29 FAIL-valid) breaks
  decode-wide four-way-agree. DOWN-1 proportionate (single e00-51B shape,
  29/59752 cells, fail-closed, fix owed). B2 99-subscore DONE-DONE
  unqualified-GREEN + pools P0-owned split explicit — never cite
  decode-wide-99. B2=99 (not 100) leaves gap-i + 1B-WATCH confirmatory. Sound.
- Verification 98→99 UP-1: UPHELD. Advances TWO R27 NOT-99-bar items
  (R7-complete + R7R1-triage of gap-i/R7-complete/R7R1/R1-direct-residuals/
  emission/Q11-grade) + T4-close (G16 gate, ver-adjacent). Remaining ver caps
  (gap-i + R1-direct/residuals + emission + Q11-grade + R7-DIRECT-first-hand)
  = 6 −2 +1(R7-DIRECT owed because second-hand) = 5, correctly listed. UP-1
  for two major battery milestones + record close is proportionate; ver99
  still carries a 7-item tail (P0-fix + reverify join) — near-99, not near-100.
- Encoder 94 HOLD: UPHELD. R7-ENC pool-measure only; ZERO emission; Q11-grade
  owed (Q11-ANSWERS not in R28 read-allow — R28 correctly refuses
  verdict-grade on R36's triage-formal fold). Extra-corroborated post-hoc by
  pack6c BLOCKED (S5.6 pads-only, len44 UNPINNED, #58) — enc94-HOLD would
  stand even with Q11 in hand.
- Publish 55 HOLD: UPHELD. Two-build still absent (R7 single-build only per
  #57); P0-fix + reverify JOINS path (correct — new gate, no bump); docs
  16-stale verdict-count (R27 −15 +1, arithmetic EXACT).
- NOT-99 bar rewrite: UPHELD. Prior 6 (gap-i + R7-complete + R7R1 +
  R1-direct/residuals + emission + Q11-grade) → now 7 (P0-fix + reverify +
  gap-i + R1-direct/residuals + emission + Q11-grade + R7-DIRECT-first-hand):
  2 struck (R7-complete, R7R1-triage SATISFIED) + 3 joined (P0-fix, reverify,
  R7-DIRECT) + 4 carried. Transformation EXACT. Overall ~98% HOLD on
  tree-verified state only — net-0 judgment (dec −1 + ver +1) sound.

## (4) Blocker ranking — UPHELD (P0 top correct; order sound; 4 sequencing carries)

- #1 P0-FIX + R7-TAIL-REVERIFY: UPHELD. P0 is P0 — matches #57/#58 #1
  (u7-fix lane → M38?; o79-guard + REV-8 re-close + 29-row regression).
  Gates G6 + G5-decode-leg + dec98→99. Correct TOP, no challenger.
- #2 Q11-GRADE + R7-DIRECT grants: UPHELD, EXTEND with grammar-grant (carry,
  not fault — R28 predates pack6c). Q11-ANSWERS + DIVERGENCE-R7 + RUN-R7 to
  verdict read-allow → G8/H1/H2 re-grade REAL + R7-tails first-hand + F3
  exhibit. Sound #2.
- #3 R1-DIRECT + PINSET-DIRECT: UPHELD (G19 re-grade REAL M36-CLEAN-with-
  residuals + G2 banked; matches #56 #4 / #57 #7 / R36-rerun-2).
- #4 gap-i spot + Q13-1B WATCH: UPHELD (cheap confirmatory AFTER P0-fix;
  non-blocking; matches #56 #1 / R36-rerun-4). Add A37-F1 Q14-numbering at
  fold (gap-i/F4/F3 under FRESH number, never Q13-cited — R28 predates A37).
- #5 R36b remainder + H38 merge: UPHELD-substance, 2 nits (R39-F2 + H39):
  "R36b" label novel (triage owns split call; next triage is R37 per #57/#58
  — rename R36-remainder/R37); H38-staged now H38+H39 (packet-2 Q11/Q12/Q13/
  R26/R27 staged #57, R28 predates it).
- #6 post-R11 confirmatory (incl S5.5 + P3-fallback-BEFORE-P3): UPHELD
  (matches #56 #7; non-blocking, after gates).
- #7 packer solver + P2→P4 → VERDICT (PACK1-COUNT-REPLAY weakest): UPHELD.
- #8 T5-REPLAY-EXTENDED wall-lift + T5-full remainder: UPHELD. #9 L0-COMP +
  v2 addendum: UPHELD (coordinator-owed, sufficient-as-open). #10 wrap
  #53/#58 + M12: UPHELD. #11 pins batch (R12-refuse DONE-via-PINSET): UPHELD.
  #12 Q7-followups: UPHELD. #13 two-build + perf-GAPs/docs/license +
  cleanup-HELD: UPHELD.
- Cheapest-closes 1–19: UPHELD (zero-probe → oracle-light → record-only →
  grants → owner-lane → merge order sound; "R36-F3/F4" = R36-gaps F4-1-decode
  + F3-19-vec-replay optional rides, correctly placed).
- Missing (all sequencing, R28 predates #57/#58 — carries, not faults):
  grammar-grant (pack6c #58 #2, NEW NAMED blocker); Q14-numbering (A37-F1);
  H39 packet-2; A38 INFO-2 byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP,
  A37 didn't, R28 couldn't — R29/next-audit).

## (5) NEW findings (6 INFO, 0 flags) + carry-overs

- R39-F1 (INFO, precision — F4 exhibit owed): R28 claims "F4 SATISFIED HERE
  (port leg NAMED second-hand u6z structural-carried, every cite names
  leg-fidelity)" but the grade text exhibits NO leg-naming (R1–R4 summaries
  cite Q8/Q12/Q13 verdicts without oracle-vs-port leg tags; no "14/14"
  with scope-naming appears). A36-F4 (name which leg is second-hand) NOT
  UPHELD as satisfied — CARRY to R29 with exhibit (or DOWNGRADE to CLAIMED).
  Substance unaffected (F4 is cite-form, never verdict-direction). F3 CARRIES
  R29 correctly (R26 text out of read-allow, enumerate-or-soften owed) — honest.
- R39-F2 (INFO/NIT — R36b label): "R36b remainder" appears in blockers #5 +
  cheapest #9 with no R36b in any lane (no split signal; next triage is R37
  per #57/#58). Triage owns the split call. Rename R36-remainder (rides R37).
- R39-F3 (INFO/NIT — bare-P0-dead): R28 G6 never-cite "P0-dead" is correct
  ONLY as bare (pools-P0 live); B2-P0-dead remains citable per G16 scope
  ruling. Qualify: never cite bare-P0-dead / R7-stalled / pool-artifact-open.
- R39-F4 (INFO — 77/77 pin owed): R28 "77/77" exact count unverified here
  (DIVERGENCE-R7 ENOENT; #57 attests 59752/59752 cells + 11/11 slices, never
  77/77). COMPLETE VALID upheld mailbox-grade; 77/77 byte-pin + R7-DIRECT
  first-hand fold OWED R29 (covers pools-class label upgrade too).
- R39-F5 (INFO — R20 remainder provisional): R28's R20-quals split remainder
  (T4/T5-FROZEN-hygiene, q1-gate, pre-gates L0[6]/Pass0/R16, sanitizer-
  residuals, quiet-rig/LSan, tag11-FAIL → GLOBAL post-R11 INFO) is
  consistent with visible post-R11 lists on the first 4 items but R20 text
  is out of all read-allows — last 3 items unverified. Disposition
  PROVISIONAL-UPHELD; R20-direct spot-check owed (any lane with grant).
- R39-F6 (INFO, sequencing — mailbox advanced): brief said "#57 filed";
  #58 ALSO present (R36 4+1+0 third-hit + pack6c BLOCKED len44-unpinned +
  A38 SOUND). R28 #56-basis now 2 behind; R28 staleness notes (R36 P0/R7/T4
  posture, H38-only, Q11-unseen) all correctly flagged by R28 itself. No fault.
- CARRIES (no new rows): P0-fix + R7-tail-reverify (owner lane, TOP) → G6/
  G5-decode-leg/dec99; Q11/R7/R1/PINSET DIRECT grants → R29 (G8/H1/H2 REAL +
  R7-tails first-hand + G19 REAL + F3/F4 exhibits + R39-F4/F5); gap-i spot +
  Q13-1B WATCH (Q14-numbered per A37-F1) AFTER P0-fix; open-28 R37-formal
  (29 −1 T4 −1 R7/R7R1 +1 P0-row — arithmetic EXACT, triage adjudicates);
  grammar-grant (HUF table-grammar → H1-symbolic re-attempt, pack6c NAMED);
  Q11-consume pack6 (parent/runner) + Test4-T-HUF + T6-enc + enc-reverify +
  rig HUF rows; H38+H39 + Block-D + Q11/Q12/Q13 merge (other-side merger) +
  R27/R28 draft queues (notes-only: header + OVERALL + Open + §1 rows G5/G6/
  G8/G12/G16/G19/G21/wall/iOS + posture-line + never-cites; §2/§3/§4 untouched
  refresh12-basis, 16-stale verdict-count); R33b remainder (#51 + A33-F1/F2/
  F5/F6 + #49-final-flush); A38 INFO-2 byte spot-verify (R29/next-audit);
  R22-direct + COMP-R10; T5-EXTENDED wall-lift (G2 caveat) + T5-full
  remainder; post-R11 confirmatory; S5.5 (k,g) + P3-fallback BEFORE P3;
  solver + P2→P4 → VERDICT (PACK1-COUNT-REPLAY at P4 weakest, now 8 legs:
  + T4-RECORD seventh + R7-COMPLETE-P0 pools-axis eighth, never conflated);
  L0-COMP + v2 addendum (32.9% + B-list + C-criteria + Q6-cite; e00 LANE-OUT);
  wrap #53/#58 + M12 rerun; pins batch (TC1/TC2/trailing/R10/R11 + iOS
  absolute + M36 re-green); Q7-followups; cap-ruling coordinator-owed
  (per-round x2 precedent); d17 + Q11-F1/F2 errata (queryprobe-owned);
  two-build + perf-GAPs/docs/license batch; cleanup HELD (0 freed).

## Never-cites (extended this round)
- Never cite bare-P0-dead / R7-stalled / pool-artifact-open / R7R1-untriaged
  / G16-qualified / T4-gate-open / M35-T5-12/12-accepts / decode-wide-99 /
  B2-P0-open / R7R1-as-G16 / Q11-graded / H1-pinned / HUF-emitted /
  enc-reverified / Q11-answered-as-emission / R7-DIRECT-graded / F4-satisfied
  (until R39-F1 exhibit) / R36-P0/R7/T4-posture-current / H38-only /
  gap-i-spotted-via-Q13 / F3/F4-done-via-Q13 / R36b (use R36-remainder/R37).
