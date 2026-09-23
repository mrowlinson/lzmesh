# IOS-RESMOKE12.md — post-R31 iOS residue disposition, record-only (no re-smoke)

Date: 2026-09-17. Lane: iOS clerk round12 (BIG IOS-R5, post-R31 residue).
Priors: `IOS-BUILD.md` (floor 7.0, 4/4 smoke), `IOS-RESMOKE11.md`
(round11 M30, 558/558 sim+host).
Reads (wall-honored, 4 items): IOS-RESMOKE11.md + IOS-BUILD.md +
VERDICT-R31.md + MAILBOX.md tail (#92 L4221-4265 + #93 L4267-4318 +
#94 L4320-4363 direct). No main LZMESH, no evidence, no port .c,
no base search. No commits.

## 1. Verdict-grade intake: R31 FILED, iOS HOLD (not verdict-graded)

- VERDICT-R31.md read DIRECT (not via carry): R31 is INTAKE-GRADE on
  its allowed set (R53/A57/A58/R4/#92 + R54-claim-table-tail).
  10/21 HOLDS, 0 flips, ~98% HOLD (R30 owns dec98/enc94/ver99/pub55).
  Counts: 0 GO / 4 HOLD (R8-tail, P0, u34, v3) / 1 NO-CLAIM
  (enc-merge). #93-absent noted THERE (file ended L4265 at R31 read).
- iOS line (R31 §3, carried verbatim in meaning): iOS GO HOLDS, but
  scoped as R3 = no-drift+floors ONLY carried; IOS-R4 DUT-day-DONE is
  triage-grade via R53-carry — **verdict-grade DIRECT still owed,
  file out-of-wall**. Full IOS-R4 grade rides R31-supplement/next
  verdict under §5.2 grants (never beyond grade here).
- Mailbox #93 + #94 (both now filed, read direct) converge: iOS =
  "DUT-day DONE + triage-folded + audit-upheld + publish-advanced
  x2; verdict-grade rides R31" (#93 L4299, #94 L4344). #94 read at a
  #93-gap (its §0 says #93 absent) — #93 is present in-file now, so
  the gap is closed by merge order, no action.
- Disposition: **verdict-grade intake DONE-HERE as HOLD** — R31 filed
  and folded for the iOS line, but IOS-R4 itself remains
  triage-grade, verdict-grade DIRECT owed. No color move (iOS GO
  HOLDS, same scope as before).

## 2. u32-fire-ENC + u18-cap pin-batch status: CARRIED, not runnable here

- No pin-batch filing is visible in this round's allowed set.
  RESMOKE11 (M30 basis) contains no u32-fire-ENC / u18-cap / CAVEAT
  rows; IOS-BUILD.md predates them; R31 carries them only as
  residue labels (R57-F6/R58-F6 carry-lists: "u32/cap/CAVEAT";
  R31 §5.7 post-R11 confirmatory: "IOS-R4 residue u32-fire-ENC +
  u18-cap-caveat pin-batch"); #93/#94 carry "pins (+u18-cap
  exempt-or-re-cap; …)" and next-round item 7 "iOS residue
  post-DONE (verdict-grade R31 + u32-fire-ENC + u18-cap pin-batch +
  CAVEAT-A/B + sim-per-precedent)".
- The pin-batch definitions/outcome live in IOS-R4, which is
  out-of-wall to this read set (R31 §3 states it directly).
  Status: **owed/carried, unchanged this round**. No new pins to
  freeze, no re-cap signal, no exemption ruling in-wall.

## 3. CAVEAT-A/B standing: CARRIED (text out-of-wall)

- CAVEAT-A/B text lives in IOS-R4 (out-of-wall); not re-verified
  here, never restated from memory. Standing carried per R31 §5.7 +
  #93/#94 item-7 residue lists: both caveats OPEN, unchanged.
- In-wall consistent (not a re-grade): RESMOKE11 §4 closes "No
  physical-device run (none attached); device slice verified
  statically as before" — the sim-only posture persists; nothing
  in #93/#94 contradicts it.

## 4. Smoke-or-record: RECORD-ONLY (no re-smoke this round)

Decision: **record-only, rationale below**. Last sim proof stands:
RESMOKE11 M30, 558/558 sim-arm64 + 558/558 host, 51/51 mutant agree,
floor/symbols PASS, zero drift on 446 frozen pins.

Rationale (all four legs in-wall):
1. No change signal. No new port-repo merge/code notice appears in
   the allowed set — RESMOKE11 (M30, enc `5e130757…`, dec
   `2d962b7f…`) is the latest iOS basis on record, and #93/#94 show
   zero tree movement beyond M38 on the verdict track with no iOS
   code delta. Re-running the identical sim on unchanged artifacts
   adds zero signal.
2. No new verdict-grade demand needs fresh sim bytes. R31 graded
   intake only and explicitly left IOS-R4 verdict-grade DIRECT
   owed (out-of-wall); nothing in R31/#93/#94 asks the iOS lane for
   new sim proof this round.
3. Nothing new to pin. The pin-batch (u32-fire-ENC + u18-cap) has
   no new filing in-wall (§2), so a smoke run could freeze nothing
   it hasn't already frozen.
4. Wall bars the alternative confirmation. Artifact mtimes/hashes
   live in src/build dirs outside this round's read-allow; the
   disciplined move under the wall is record-only with rationale,
   not a blind re-run or an out-of-allow peek.

Next re-smoke triggers (any one): new port-repo merge notice in an
allowed read; IOS-R4 verdict-grade intake requiring fresh sim legs;
a u32/u18-cap pin-batch filing to freeze; coordinator order.

## 5. Gaps (owed, not closable in this round)

1. IOS-R4 verdict-grade DIRECT (R31 §3 owed; file out-of-wall).
2. u32-fire-ENC definition/outcome + u18-cap pin-batch contents
   (IOS-R4 out-of-wall; no in-wall filing).
3. CAVEAT-A/B text + closure conditions (same).
4. Artifact-change confirmation is wall-barred this round (§4.4);
   record-only rests on absence-of-signal, stated as such.
5. Physical-device leg still absent (sim-only posture, per priors).

READS: 4/4 hit (RESMOKE11, BUILD, VERDICT-R31, MAILBOX tail
#92/#93/#94). 1 write (this file). No LZMESH/ contact.
