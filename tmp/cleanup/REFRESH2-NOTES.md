# REFRESH2-NOTES.md — cleanup verifier round3 (2026-09-17 ~08:15 UTC)

Verify-only. No deletes/moves/commits. Zero forbidden reads
(no .c bodies, no portrepo/src contents, no evidence-dir bodies,
gaplog headers only via read_file head windows, src/results
listings filenames-only).

## What changed since round2 (~06:15 UTC)

- tmp/ 20G → 23G (+3G). Growth drivers: fullbattery 1526M → 3779M
  (+2253M: attempt5 NEW 614M + attempt6 NEW 360M + attempt4
  188M→617M + round3/run 617M + round4/run 614M NEW),
  fuzzdec 152M → 226M (+74M: round4 NEW 65M + round5/6 8.6M).
- fullbattery/round2/DIVERGENCE-R2.md filed (07:46, 10KB);
  round4/DIVERGENCE-R4.md NEW + filed (07:30, 6.7KB); round5/
  NEW staging (run/ EMPTY, writes 08:13). round3/run 617M
  orphan (idle 06:31, no divergence file — owner triage).
  attempt1 contaminated STILL PRESENT (154M, drop-first).
- portrepo results/ RE-POPULATED: r10e2a/ + r10shape/ NEW
  (08:13, tiny merge-verify files, active) — standing flag
  re-occurs. src/*.o + lib/port_cli rebuilt 08:08/08:13
  (gitignored). tmp/exp5 + tmp/r4verify scratch inside
  portrepo (SHOULD move). DECISIONS.md 08:11.
- Cruft: pycache 76 (=), dSYM 265 (=), .DS_Store 2 (=),
  .o 31 (=). oracle_probe 8 → 11 (+3). u13-* scratch
  STILL PRESENT (05:37).
- All other big dirs unchanged (arm64e 12.2G, decbattery
  751M, gapf4l9 496M, gapfollowup 466M, xbld3/4, hashmiss,
  freshfrac4B, encperf, oraclecache, gapf3/10/4).
- 377 tmp entries (+9 vs round1). ~15 active since round2,
  ~362 stale. KEEP (new publish inputs): DIVERGENCE-R4.md,
  FUZZDEC-R5.md, triage REFRESH6-NOTES, verdict REFRESH4-NOTES
  + VERDICT-DRAFT 08:12, derivation REFRESH4-NOTES +
  DERIVATION.md 08:11, MAILBOX refresh #6.

## Holds (active campaigns — no cleanup here)

- fullbattery/round5 staging (writes 08:13). fuzzdec/
  (R7 owed, no round7 dir yet). portrepo/results r10*
  (active 08:13). impldec/implenc (u6q/u19/u20 fresh
  08:03–08:10). HOLD all until campaigns complete.

## Dead attempts (flags, owner confirms)

- attempt1 (contaminated, drop-first), attempt2/4/5
  (superseded, idle 04:56/06:45/07:36), round3/run
  (orphan, idle 06:31). attempt6 (07:47) newest —
  evidence or dead, owner calls. R2 + R4 filed.

## Wall re-check

- 12 new gaplog headers (head-only): impldec
  u6k/u6l/u6m/u6n/u6p/u6q, implenc u15–u20. Old
  headers unmodified (mtimes pre-round2).
- All cite spec/appendices + lzmesh.h + DECISIONS + own
  .c + sibling gaplogs + cleanroom-authored reports
  (AUDIT/FUZZDEC-R3/R4/COMP-VERIFY-R3/OPEN-FIXES/
  PERFMUST-R2/DIVERGENCE-R4), with explicit no-contact
  lines ("No other reads" / "No port src" / "No
  evidence" / "No oracle" / "No impldec").
- Minor notes (not breaches): u6m cross-lane GAPLOG-u16
  headers-only read; u19/u20 DIVERGENCE-R4.md summary
  read. Positive: u6p wall-unreadable note, race-region
  discipline (u6l/u15/u16/u19/u20).
- WALL VERDICT: PASS (reaffirmed).

## Gates (per PROMOTE-CHECKLIST round4 + MAILBOX #6; reported, not re-graded)

- GO: G1 G2 G3 G4 G7 G9 G10 G13 G15 + WALL + iOS.
- PROVISIONAL/PARTIAL: G16 narrow-split, G8 partial,
  G6 partial.
- NO-GO: G5 G11 G12 G14 G17 G18 G19 G20 G21.
- OVERALL: NO-GO. No gate flipped GREEN since checklist
  grading; R5 staging, R7 owed.

## Mailbox

- MAILBOX refresh #6 fresh on M21/R6/COMP-R6/PERF-R3,
  matches FINDINGS tail (CR-1393, 5861 lines, unchanged).
  Minor lag: predates VERDICT-DRAFT 08:12, DERIVATION
  08:11, r10* results 08:13, u19/u20/u6q lanes. One-line
  bump owed after R5/R7 lands.

## Next (coordinator-owned)

1. Post-verdict sweep: arm64e probe, attempt1 drop-first,
   superseded attempts + round3/run triage, vectors prune,
   pycache/dSYM/.o/oracle_probe-dupe purge, big stale
   dirs, u13 scratch, portrepo tmp/ scratch.
2. Publish: `make clean` in portrepo + move results/ +
   tmp/ scratch out (confirm git-archive excludes).
3. Re-verify after R5/R7: gate flips owned by verdict
   lane, not this lane.
