# AUDIT-R32 — Q9/R21-fold chain audit (2026-09-17)

Wall: read_file ONLY REFRESH32-NOTES + OPEN-FIXES-head
+ REFRESH23-NOTES + Q9-ANSWERS + COMPVERIFY-R21 +
MAILBOX #48 tail. No .c. No commits.

## Verdict: CHAIN SOUND, no fabrication. 1 minor + carries.

## (1) Triage-R32 — ALL UPHELD

- NEITHER-fold RIGHT. Leg-a: a01..a10+a11 unanimous
  RAW + c05 PASS + c11 MISSED both readings -> NO
  ruling per REQUEST rule. Matches Q9 L123-135
  verbatim. Shared n=11-REPEAT assumption refuted
  at container layer, correctly scoped (container,
  not token). UPHELD.
- Pads-unpinned RIGHT. b1..b4 RAW 57B, no lanes,
  rollback indist, len[44] NOT provisionable, b1
  conditional-only. Matches Q9 L185-204. UPHELD.
- Test4-rescope RIGHT. c1..c4 RAW, byte-HUF AS
  CONTAINER CLAIMS refuted -> re-scope DIRECTED,
  tok NOT confirmed, P-T1 NOT provisionable.
  Matches Q9 L246-259. UPHELD.
- Supersede CLEAN. Was REQUEST-intake 21/60 +
  Q9b-running; now ANSWERS 24/60 (21+3 fault
  probe = 13+3+4+4 per Q9 rollup L275). Headroom
  36 = 60-24, F2 correction APPLIED (not 39).
  R31 history lines stay as history (correct).
  UPHELD.
- R21-fold FAITHFUL. Every number triage cites
  matches R21 direct: F1 34064B 5bd4fef5; F3
  109720B 8fcc95b8 + R11==R20 freeze; line-1317
  comment-only; F2 469 (422+47) + 8 + 10 + 3 lin
  31/64/63B, 0 diverge; 422/422 regen; R10
  sha16/head24 3/3 + 23v24 artifact; ~980 execs
  (=490x2). Gate-CLEARABLE derivation sound:
  R21 gated on u6z, u6z filed post-R21; DUT=M36
  follows M37-vacated; u18 RECORD-only follows
  R21 battery-C + u6z cap-artifact; never-pin-
  accepts follows R21 gate-(iv). UPHELD.
- T4-C sha12 cites EXACT: c1..c4 964c/24b3/46dd/
  641d (Q9 L210-213); b1..b4 54e3/4e58/f80b/48c8
  (Q9 L141-144); c11 fe0aad9aa6c8 (L32/L119-121).
  UPHELD.
- Counts UPHELD. Closed 4 substance + 1 intake +
  0 notes, never bare. Open 30 = 31-1 (pair-prov
  closed-proven; Q9/Q10/N*/Test4-C/H-gate/R12-
  stageable/CC/#48 all net-0). 0 P0 + 2 P1.
  UPHELD.
- New rows COMPLETE: Q9-negative + R21-proven +
  R12-stageable + Q10 30/60 HEADROOM-30 + N*/Cmin
  net-0 (N*>11, mootness iff Cmin>16) + Test4-C/T/N
  + H-gate re-state + F2-done + F1-carry +
  C1-SATISFIED + C4-PARTIAL (R21 leg done,
  remainder named, not assumed) + R22-second-hand
  caveat + L0 + R32-bundle. UPHELD.
- A31-fold FULL correct (R31-upheld + R22-upheld-
  second-hand + Q9-sound + promote-legit +
  F1/F2/C1-C4). R22-via-A31-only caveat explicit,
  direct fold owed. UPHELD.
- #48-intake VERIFIED (R31/A31/R21/pack4 rows,
  Q9b-owed SUPERSEDED, counts unforked). UPHELD.

## (2) Verdict-R23 — ALL UPHELD

- 10/21 zero-flip RIGHT. Q9 = encoder-side
  negative, touches no R11 row; R21 = 0 diverge
  on fresh M36. Nothing flips either direction.
  UPHELD.
- G16 HOLD RIGHT. GO-narrow carries, NO leg drops
  (R12 both-legs + T4-split + u18-spot + CC-leg +
  standing quals all still owed), staging advance
  recorded not banked. "Movement needs R12 GREEN,
  not R12 STAGEABLE" = right call. UPHELD.
- G8 re-scope SOUND. PRE-EMISSION holds; masking
  n<=51 @e01 pinned; Q10 30/60 COMP-framed filed;
  H1/H2 HELD refined, H3 pending; zero emission
  bytes before and after. Masking explains the
  miss, moves no gate. UPHELD (wording note: F1
  below).
- G2-on-R21 HOLD RIGHT (replay proves provenance
  + reproducible build; touches neither 933/0 leg
  nor T5-replay-EXTENDED caveat). G6 HOLD R7R1-
  gated RIGHT (no R7 file). Others hold. UPHELD.
- ~97% HOLD RIGHT (dec98/enc94/ver96/pub55).
  Gains (provenance green, masking pinned, Q10
  filed, A31 sound) vs record-debt (R12 unrun,
  R7R1 6+4, T1-homeless, T2-owed, Q10-owed, T6
  gap, sanitizer/pre-gates, docs) = wash, same
  shape as R22. Encoder 94 NOT down on masking:
  honest-negative + bounded re-scope = ground
  held. Publish 55. NOT-98% bar explicit. UPHELD.
- G21 STALER-11 consistent (+1/verdict-refresh
  from R22 STALER-10; mailbox 21/10 = different
  counters, agreed). UPHELD.

## (3) R21 basis spot-check — CREDIBLE

- 490/490 arithmetic EXACT: 469+8+10+3 = 490;
  469 = 422+47. Pins match record (closure EXACT,
  rev8 8/8, ZA rows+order+lens EXACT, lineage
  31/64/63B). ~980 execs = 490x2. Checker-
  artifact call (23B-vs-24B slice, bytes pin-
  exact) plausible + bytes-verified. F1/F3 cmp-
  SILENT + cross-pin = reproducible-build proof.
  Internally coherent, no round-number inflation.
  UPHELD.
- Pre-gate GREEN CARRIES on M36: R21 pre-gate
  says M36-carries/M37-reruns; M37 vacated ->
  DUT=M36 -> carries, no re-run. Logic sound.
  UPHELD.

## (4) Findings

- F1 MINOR (verdict wording, no gate effect): R23
  says masking converts two unknown-unknowns into
  "ONE bounded threshold question" — N* is
  half-bounded (N*>11 below, 51<N*<=? above
  UNBRACKETED). Triage states the unbracketed
  edge correctly; verdict's "bounded" over-reads
  by one side. One-word fix at next draft
  ("half-bounded" / "lower-bounded").
- F2 MINOR (triage-carried, staging must resolve):
  "30-count reconcile (25 unique ol + 4 redrive)"
  sums to 29 visible legs — the 30th leg is still
  unaccounted, which is exactly why reconcile is
  owed. Triage posture (owed at staging, not
  closed) is CORRECT; flagging so staging hunts
  the missing leg instead of restating 25+4.
- Carry-overs (all correctly carried, none
  dropped): C2 CC-probe HOMELESS (R12 CC
  BLOCKED); C3 T2-reconcile R12-owned; C4 T5-full
  remainder (#44/#45+u6y-FLUSH2/3+pack2); R22
  DIRECT fold owed (A31 second-hand only); F1-R31
  B5 one-liner merger-owned; Q10 answers owed
  (RUNNING, never cite answered); R12 STAGE;
  R7 stall 14/77; T6 enc-226; N*/Cmin upper edge;
  enc 6356 NO re-verify; rig patch-spec FILED-
  not-applied.

## Gaps (audit-lane limits, not findings)

- Pack4/Q10-REQUEST/A31/R22 read SECOND-HAND via
  #48 + triage restatements (not in read-allow);
  cite-form stays audit-grade for those rows.
- Cmin>16-mootness logic is packer-owned; audit
  confirms faithful carry, not the S5.5 proof.
