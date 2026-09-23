# REFRESH-NOTES.md — cleanup verifier round2 (2026-09-17 ~06:15 UTC)

Verify-only. No deletes/moves/commits. Zero forbidden reads
(no .c bodies, no portrepo/src contents, no evidence-dir bodies,
gaplog headers only via head).

## What changed since round1 (~04:55 UTC)

- tmp/ 19G → 20G. Growth drivers: fullbattery 218M → 1526M
  (round2/vectors 739M + attempt4 188M + attempt1 154M + attempt2 60M
  + findings 10M; round3 dir new), fuzzdec 107M → 152M
  (round2 19M + round3 13M).
- fullbattery/round2/DIVERGENCE-R2.md exists (05:59, 8KB) — G5 partial
  input; two-build PASS still owed. attempt1 contaminated archive
  STILL PRESENT (154M, drop-first candidate post-verdict).
- portrepo results/smoke/ RESOLVED: 231 vectors gone, vectors/ empty,
  findings 0B. .gitignore verified covers *.o, *.a, port_cli,
  oracle_probe, results/, tmp-selftest-*/ — remaining in-repo build
  outputs (src/*.o, root oracle_probe, liblzmesh.a, port_cli,
  tmp-selftest-*) are all gitignored. SHOULD-clean before publish
  stands, low risk.
- New loose scratch in tmp/ root: u13-enc.o, u13-probe, u13-probe.c
  (05:37). Misplaced (u13 scope claims enc-file + log only); move or
  drop post-verdict. Not wall contact (cleanroom-authored probe).
- Cruft counts UNCHANGED: __pycache__ 76, *.dSYM 265, .DS_Store 2,
  arm64e 12.2G. oracle_probe copies grew (4+ → 8: +portrepo root,
  +perfmust/bin, +fuzzperf/bin). .o maxdepth3 = 31.
- Newly surfaced big dirs (add to SHOULD-clean): xbld3 442M, xbld4
  432M, hashmiss 365M, freshfrac4B 363M, encperf 226M.
- KEEP (publish inputs, new since round1): specfinal APPENDIX-E-AMEND2
  + APPENDIX-F-ADJUD; triage REFRESH2-NOTES; verdict REFRESH-NOTES;
  derivation REFRESH-NOTES; MAILBOX refresh #3.

## Holds (active campaigns — no cleanup here)

- fuzzdec/round3 LIVE (writes 06:15). fullbattery/round2 (06:00) +
  round3 (05:47). perfmust/round2 (06:08). apifuzz/round2 (05:42).
  compverify round2/round3. HOLD all until campaigns complete.

## Wall re-check

- 13 new gaplog headers (head-only): impldec u6b/u6c/u6d/u6g/u6h/u6i/u6j,
  implenc u9/u10/u11/u12/u13/u14. Old headers unmodified.
- All cite spec/appendices + lzmesh.h + DECISIONS + own .c + sibling
  gaplogs + cleanroom-authored reports (AUDIT/FUZZDEC/COMP-VERIFY/
  OPEN-FIXES/VERDICT/PERFMUST), with explicit no-contact lines.
- Read-set wider than round1 (adds behavioral reports) but all
  cleanroom-authored black-box derivations — one-way flow preserved.
- WALL VERDICT: PASS (reaffirmed).

## Gates (per PROMOTE-CHECKLIST 05:51 + MAILBOX #3; reported, not re-graded)

- GO: G1 G2 G3 G4 G7 G10 + WALL + iOS.
- PROVISIONAL: G9 (triage-cleared), G13/G15 (merged, proofs pending),
  G6/G8 partial.
- NO-GO: G5 G8-rem G11 G12 G14 G16 G17 G18 G19 G20 G21.
- OVERALL: NO-GO. No gate flipped GREEN since checklist grading;
  G5/G16/G17 evidence in flight (DIVERGENCE-R2, FUZZDEC-R3 live,
  PERFMUST-R2).

## Mailbox

- MAILBOX refresh #3 (06:11) fresh on M15/merge state, matches FINDINGS
  tail (CR-1393, 5861 lines). Minor lag: DIVERGENCE-R2.md (05:59)
  existence not reflected; live campaigns (R3, u12) post-date it.
  One-line bump owed after R3 lands.

## Next (coordinator-owned)

1. Post-verdict sweep: arm64e probe, attempt1 drop-first, vectors prune,
   pycache/dSYM/.o/oracle_probe-dupe purge, big stale dirs, u13 scratch.
2. Publish: `make clean` in portrepo (gitignored outputs vanish) +
   confirm git-archive excludes results/ + tmp-selftest-*/.
3. Re-verify after R3: gate flips owned by verdict lane, not this lane.
