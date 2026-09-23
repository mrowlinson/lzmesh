# AUDIT-R41 — R29-grade + u7-fixlive audit (10/21 HOLD, P0-CLOSING, tree-verified-only)

Wall: read_file ONLY allowed lanes. NEVER base search. NO main LZMESH, NO evidence, NO .c.
Reads (4): REFRESH29-NOTES.md FULL direct + GAPLOG-u7.md FULL direct + triage
REFRESH38-NOTES.md FULL direct (REFRESH39-NOTES.md ENOENT — R39 absent, R38 used,
note per brief) + MAILBOX.md tail #62 section direct (lines ~2880-2923; #62 FILED:
A40 SOUND + u7 FIX-LIVE mailbox-grade). No commits.

## Task 1 — R29 grade (ALL UPHELD, 2 wording notes)

- 10/21 HOLD, ZERO flips: UPHELD. Matches R28 basis per #62 (R28 owns 10/21).
  In-lane green advances status text only; color moves need merged-tree evidence.
- P0-OWNED -> P0-CLOSING (in-lane, merge-pending, stays OPEN formally): UPHELD.
  Correctly REFUSES GAPLOG-u7 VERDICT label "closed" — lane proof is not
  tree-verified. M38-bar stated exactly: (a) merge H4 -> M38 freeze
  (coordinator-decides); (b) TAIL-RUN-R1 Blocks 1-4 + GREEN bar; (c) TWOBUILD
  M38 re-run. Then P0-CLOSED. Matches #62 next-round 1-3 + "fix-live
  lane-grade (merge + tail-reverify owed before P0-close)". Never-cites
  (P0-closed / u7-merged / TAIL-green) correct.
- Tree-verified-only rule: UPHELD. Right rule, consistently applied (no axis
  moves pre-merge; ~98% HOLD dec98/enc94/ver99/pub55 all HOLD).
- G6 NO-GO HOLD P0-CLOSING, HOLD-pending-merge: UPHELD. Decode-0 green in-lane
  does not close G6; CLOSE needs merged-tree + TAIL reverify. #53/#58 STANDS,
  62880B gap + B1 hi-leg + keyed n-small carry correct.
- G5 decode-leg FIX-LIVE-WITH-P0-OPEN: UPHELD. Two-build ABSENT = publish
  hard-blocker STANDS; TWOBUILD rig READY (M36 PASS/PASS one-vendor) stages
  the M38 re-run but grades nothing until run. Never-cite rig-as-grade right.
- G8 PRE-EMISSION HOLD + F4 DOWNGRADE: UPHELD. F4 SATISFIED -> CLAIMED applied
  HERE per R39-F1, exhibit absent from allow — correct exhibit-or-downgrade.
  Pack6d H1-PINNED held as triage-intake-grade only; verdict DIRECT fold still
  owed with grant. Never-cites (H1-pinned-verdict-grade / F4-satisfied /
  enc-reverified) right.
- G16 GO UNQUALIFIED HOLD: UPHELD. B2-only scope ruling stands; u7 pools-fix
  (Q1 51B e00 family only, zero B2 contact) corroborates R7R1-out-of-G16.
- G19/G2/G1/G3/G4/G7/G9/G10/G13/G15/G11/G14/G17/G18/G20/G12 HOLDs: UPHELD
  (R1-DIRECT + residuals still owed; G2 PINSET second-hand corroboration ≠
  direct fold; G15 o79-guard MANDATORY with 62880B carry).
- G21 STALER-17 (was -16): UPHELD. Verdict-count increment with deltas listed
  (u7-fix-live / P0-closing / F4-downgrade / A40-miss-callout); mailbox-35 vs
  verdict-17 counters differ by convention, STALER agreed.
- A40-ERRATUM CALLOUT: DIRECTION UPHELD, SCOPE NOTE (see F1-NEW below).
  Binding "decoder-REFUSE vs oracle-ACCEPT" matches A40-F1 correct form
  exactly (per #62). "NO A40-reword fold in R38 triage" VERIFIED TRUE direct
  (R38: A40 appears ONLY as rerun-8 NEXT-AUDIT owner-line, no reword).
- Sequencing: UPHELD. (a) R38 "u7 presumed RUNNING / NO new evidence"
  SUPERSEDED by u7 FILED-FIX-LIVE (same pattern as Q9/Q10/Q13/R7);
  (b) R28 open-28 SUPERSEDED by R38 open-30 adjudication, convention-delta,
  no fault; (c) R39-F1 downgrade applied; (d) 77=CHECKPOINTS adopted
  second-hand, own DIRECT fold owed with correct-path grant
  tmp/fullbattery/round7/; (e) weakest PACK1-COUNT-REPLAY at P4
  (8 legs + u7 pools-ninth-leg, never conflated).
- R29 fold-fidelity on checkable lanes: UPHELD. GAPLOG restatement
  (H4 +49/-0, 29/29, 8/8, 47/47, 352/352, 64/64, 90/90, 1-hunk,
  c19-identical, compile-clean, 3 gaps) EXACT vs GAPLOG direct. R38
  restatement (5+5+1, zero new rows, open 30, A39 FULL, R7-DIRECT +
  77-correction + canonical path, TAIL SOUND-as-plan, TWOBUILD READY,
  PUBLISH-R4 NO, pack6d H1-PINNED, F4-CLAIMED, bundle rollover) EXACT vs
  R38 direct. #61 restatement EXACT vs #61 section.

## Task 2 — u7 basis spot-check (ALL UPHELD, title wording stale)

- 29/29 ACCEPT byte-exact vs oracle: UPHELD. FLUSH5 proof_b.py + FLUSH4 smoke
  + FLUSH2 repro x4 (oracle rc0:len-n, bin-port rc10:0, lane ret0, m36 ret0)
  internally consistent; #62 confirms.
- Anti-regression battery: UPHELD. REV-8 8/8 REFUSE (2x N b8=02 + 1x A6
  b8=00/N=1 + 3x keyed N-kill + 2x 59/75, all keep-classes intact);
  R10-47 47/47 IDENTICAL; ACC51-352 352/352 IDENTICAL (6 acc-sig-other
  OK->SKIP, bytes unchanged); CC-64 64/64 IDENTICAL (12 accepts incl 6
  replicas; twin-agreement unchanged); Q8-census refuse legs REFUSE
  (18 pins / 30 legs, aligns TAIL Block 3 30/30 + 18/18 — runner confirms
  first-hand); PINSET-124 90/90 exit-0 frozen-match. Zero reopen.
- 1-hunk freeze-diff: UPHELD. EXACTLY 1 hunk @@ -599,6 +599,55 @@ (+49/-0)
  vs M36 sha be43628b == PINSET freeze; c19 region + fn byte-IDENTICAL
  (shifted +49); non-Q1-51B untouched by construction; verdict-monotonic
  (every post-fix FAIL fails pre-fix too). Compile CLEAN zero warnings
  (-fsyntax-only + -O2 -c + 4 links).
- Gaps honest: UPHELD. (1) m24 out-of-wall (port repo; no in-wall lane
  substitute — impldec has no unit harness) -> M38 must supply substitute;
  (2) b8-key exact-observed n=small (same caveat class as u6x gap 3;
  b8=02/00 refuse-evidence vs 17 accept-b8 values; b8=00 leg rests on
  s02-m31 + 0 accepted-sig b8=00 — thin but DISCLOSED) -> revisit on new
  N-evidence; (3) 62880B ceiling vector absent (u6x gap 1, untouched).
  Zero hidden closes.
- Direction wording in GAPLOG: BODY CORRECT, TITLE STALE (see F2-NEW).
  Body consistently port-REFUSE (rc10 fail-closed) vs oracle-ACCEPT
  (rc0 len-n); F7 "sig<=>s01" refutation + H4 rule + legs all refuse-side.
  Title L1 "u6x over-fire" carries the A40-F1-flagged inversion — cosmetic,
  zero code impact.

## Task 3 — NEW findings + carry-overs

- F1-NEW INFO (sequencing, no fault): R29 read MAILBOX #61 tail, predates #62.
  #62 FILES A40 (CHAIN SOUND, F1 direction FLAG load-bearing) + u7 FIX-LIVE
  mailbox-grade + SUPERSEDES R40-F4 (u7-watch -> fix-live). R29's "A40-reword
  MISSED" is triage-scoped-TRUE (verified in R38) but mailbox-STALE: A40
  EXISTS with F1 filed; reword owed at R38/M38 intake, not missing. R30/R38
  must fold #62. R29's binding direction already matches A40-F1 exactly —
  substance unaffected.
- F2-NEW NIT (wording, substance unaffected): R29 binding paragraph retains
  the noun "over-fire" ("narrows the port over-fire toward oracle-accepts")
  while stating the CORRECT direction. Per A40-F1 reword to
  "residual/under-narrowed refuse gate" at next draft edit. Same for
  GAPLOG-u7 title L1 "u6x over-fire" + u6 FLUSH5 title (A40-F1 hunt line):
  reword at R38/M38 intake, zero code impact. Never cite
  decoder-ACCEPT-vs-oracle-REFUSE / u6x-over-fire-accept / P0-accept-side.
- F3-NEW NOTE (label hygiene, R29 already handles): GAPLOG VERDICT
  "FIX-LIVE (P0-R7R1 closed)" over-claims the label — lane-grade only.
  R29's P0-CLOSING downgrade is the correct disposition. Never cite GAPLOG
  "closed" as verdict-grade.
- Carry-overs (no new rows; R29 blockers + #62 next-round + R38 reruns all
  concur): 1. M38-merge H4 (coordinator-decides; o79-guard + REV-8 8/8 +
  29-row regression MANDATORY; m24 substitute owed; b8-key caveat rides;
  F2 reword at intake); 2. TAIL-RUN-R1 Blocks 1-4 + GREEN bar (29/29 +
  470/470 + pins + full re-grind + ENC==16794 + COMP==45.2% EXACT);
  3. TWOBUILD M38 re-run (one-vendor ceiling); 4. Q11/R7/R1/PINSET/R26/R20
  DIRECT grants (correct path tmp/fullbattery/round7/) -> G8/H1/H2 REAL +
  R7 first-hand + G19 REAL + F3 + F4-exhibit-or-stands + R20-spot +
  INFO-2 bytes; 5. A40-audit + F1 reword FILED; 6. gap-i 9-pair Q14 spot +
  Q13-1B WATCH (post-fix); 7. merges (R36-remainder/R37 + H38/H39/H40 +
  PUBLISH/TWOBUILD/TAIL; H40-G7 + D5-H1 stale-per-pack6d at merge);
  8. post-R11 + S5.5 (k,g) + P3-fallback; 9. packer solver + P2->P4 ->
  VERDICT (PACK1-COUNT-REPLAY weakest); 10. T5-EXTENDED wall-lift;
  11. L0-COMP + v2 addendum (e00 LANE-OUT); 12. wrap #53/#58 + M12;
  13. pins batch (TC1/TC2/trailing/R10/R11 + iOS absolute + M38 re-green);
  14. Q7; 15. two-build + perf-GAPs/docs/license + cleanup-HELD (0 freed).

AUDIT-R41 VERDICT: R29 ALL UPHELD (HOLD-right, P0-CLOSING sound,
tree-verified-only right, G6-hold right, A40 direction right); u7 basis
29/29 + battery + 1-hunk + gaps all UPHELD, body direction CORRECT;
3 new notes (F1 mailbox-stale sequencing, F2 over-fire reword, F3 GAPLOG
closed-label hygiene), 0 flags. Chain SOUND.
