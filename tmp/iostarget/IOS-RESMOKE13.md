# IOS-RESMOKE13.md — post-supplement iOS residue disposition, record-only (no re-smoke)

Date: 2026-09-17. Lane: iOS clerk round13 (BIG IOS-R6, post-supplement residue).
Priors: `IOS-RESMOKE12.md` (round12 R5, record-only post-R31)
+ `IOS-RESMOKE11.md` (round11 M30, 558/558 sim+host, last sim proof).
Reads (wall-honored, 4 items): IOS-RESMOKE12.md + VERDICT-R31-
SUPPLEMENT.md + PUBLISH-R12.md + MAILBOX.md tail (#95 rows
L4380-4410 + #96 L4412-4456 direct; file ends L4456). No main
LZMESH, no evidence, no port .c, no base search. No commits.

## 1. Verdict-grade intake: supplement FILED, iOS HOLD (not verdict-graded)

- VERDICT-R31-SUPPLEMENT.md read DIRECT: post-GREEN close-grade,
  P0-CLOSED campaign-pool + R8-GREEN + G6-GO flipped, 11/21,
  headline ~98% HOLDS (NOT 99%). R55-SOUND + A60-SOUND folded,
  #95-intake folded, R60-F1..F6 disposed, R59-F5(a)(b)(c)
  CLOSED. R31-INTAKE never re-graded (record stands).
- iOS line (supplement §4, carried in meaning): iOS GO HOLDS,
  scoped as R3 + IOS-R4-carry; **verdict-grade DIRECT still
  owed, file out-of-wall; M35-delta CONDITIONAL**. Full IOS-R4
  grade rides NEXT full verdict under §6-item-2 grants (never
  beyond grade here).
- Mailbox #96 (now filed, read direct) is PRE-supplement formal:
  10/21 HOLDS formally, "supplement OWNS, not filed"
  (#96-item-2), G21-69/19. Both stale-per-supplement-FILED
  (68/20 latest; /19-count + "not filed" timing, no fault).
  #96 item-7 iOS residue list UNCHANGED vs #95-item-7.
- Disposition: **verdict-grade intake DONE-HERE as HOLD** —
  supplement filed and folded for the iOS line, but IOS-R4
  itself remains triage-grade, verdict-grade DIRECT owed. No
  color move (iOS GO HOLDS, same scope as before).

## 2. P12 wall/iOS row converge

- PUBLISH-R12.md read DIRECT: Publish? NO (11 GO + wall/iOS GO,
  10 NO-GO; flips vs P11 RIDE supplement verdict-grade).
- Wall row: wall GO HOLDS (supplement §4). Converges, no action.
- iOS row (P12 §3, carried): DUT-day DONE + verdict-owed;
  IOS-R4 179/179 + WATCH-29 + one-tree-behind-CLOSED +
  CAVEAT-A/B + gaps; IOS-R5 record-only; R31-intake HOLD;
  re-smoke triggers; u32/u18/CAVEAT owed. Supplement holds
  iOS-GO (R3 + IOS-R4-carry; verdict-grade DIRECT still owed;
  M35-delta CONDITIONAL). **iOS-DROPS-OUT STANDS.**
- Never-cite honored: no IOS-verdict-graded claim anywhere HERE.

## 3. Pin-batch status: CARRIED, not runnable here

- No pin-batch filing is visible in this round's allowed set.
  RESMOKE12 §2 stands: pin-batch definitions/outcome live in
  IOS-R4 (out-of-wall); supplement §3 pins are R8-tail pins
  (N4 + N5-acceptance + N8/F2 + second-vendor-twin), not iOS
  pins — never conflated.
- In-wall carries only: supplement §6.9 pins batch
  ("…+ iOS-absolute + u18-cap + …"); P12 blocker-14
  post-R11 confirmatory ("u32-fire-ENC + u18-cap pin-batch");
  #96 item-7 ("u32-fire-ENC + u18-cap pin-batch") + item-12
  ("u18-cap exempt-or-re-cap"). No new pins to freeze, no
  re-cap signal, no exemption ruling in-wall.
- Status: **u32-fire-ENC + u18-cap owed/carried, unchanged.**

## 4. CAVEAT-A/B standing: CARRIED (text out-of-wall)

- CAVEAT-A/B text lives in IOS-R4 (out-of-wall); not re-verified
  here, never restated from memory. Standing carried per P12
  §3 + #96 item-7 residue lists: both caveats OPEN, unchanged.
- Sim-only posture persists (RESMOKE12 §3; nothing in
  supplement/P12/#96 contradicts it).

## 5. Smoke-or-record: RECORD-ONLY (no re-smoke this round)

Decision: **record-only, rationale below**. Last sim proof stands:
RESMOKE11 M30, 558/558 sim-arm64 + 558/558 host, 51/51 mutant agree,
floor/symbols PASS, zero drift on 446 frozen pins.

Rationale (all four legs in-wall):
1. No change signal. Zero tree movement beyond M38 (freeze
   549d27ab) per P12 headline + #96 gate-delta; RESMOKE11 (M30)
   remains the latest iOS basis on record. Identical sim on
   unchanged artifacts adds zero signal.
2. No new verdict-grade demand needs fresh sim bytes. Supplement
   graded close-grade + folds only and left IOS-R4 verdict-grade
   DIRECT owed (out-of-wall); nothing in supplement/P12/#96 asks
   the iOS lane for new sim proof this round.
3. Nothing new to pin. The pin-batch (u32-fire-ENC + u18-cap) has
   no new filing in-wall (§3), so a smoke run freezes nothing new.
4. Wall bars the alternative confirmation. Artifact mtimes/hashes
   live in src/build dirs outside this round's read-allow; the
   disciplined move is record-only with rationale, not a blind
   re-run or an out-of-allow peek.

Next re-smoke triggers (any one): new port-repo merge notice in an
allowed read; IOS-R4 verdict-grade intake requiring fresh sim legs;
a u32/u18-cap pin-batch filing to freeze; coordinator order.

## 6. Gaps (owed, not closable in this round)

1. IOS-R4 verdict-grade DIRECT (supplement §4 owed; file out-of-wall;
   rides next full verdict with grants).
2. u32-fire-ENC definition/outcome + u18-cap pin-batch contents /
   exempt-or-re-cap ruling (IOS-R4 out-of-wall; no in-wall filing).
3. CAVEAT-A/B text + closure conditions (same).
4. Artifact-change confirmation wall-barred this round (§5.4);
   record-only rests on absence-of-signal, stated as such.
5. Physical-device leg still absent (sim-only posture, per priors).
6. #96 staleness notes (timing, no fault): "supplement not filed" +
   G21-69/19 both stale-per-supplement-FILED 68/20.

READS: 4/4 hit (RESMOKE12, SUPPLEMENT, PUBLISH-R12, MAILBOX tail
#95-rows+#96 L4380-4456). 1 write (this file). No LZMESH/ contact.
