# EXEC-LOG.md — disk cleanup executor (2026-09-17 ~08:18 EDT / 12:18 UTC)

Role: BOUNDED deletes only. Result: **0 bytes freed, NOTHING deleted.**

## Why nothing was deleted

No explicit dead-dir delete allowlist exists. Both source files are
verify-only and explicitly defer every delete decision to owner/coordinator:

- CLEANUP-VERIFY.md: "verify-only — NO deletes/moves/commits made",
  "SHOULD-CLEAN list (verify-only)", "HOLD extends" (fullbattery/round5,
  fuzzdec, portrepo r10*, publish-cited inputs), "Do NOT clean
  fullbattery/ until run completes."
- REFRESH2-NOTES.md: "Dead attempts (flags, owner confirms)",
  "attempt6 newest — evidence or dead, owner calls",
  "round3/run orphan (owner triage)", "Next (coordinator-owned)".
- No coordinator/owner confirmation present in either file. No path is
  marked approved-for-delete. Per brief rule ("if allowlist unclear,
  delete NOTHING"), all deletes blocked.

## Live-agent check (independent reason to hold fullbattery/)

- fullbattery/round5: writes 08:13–08:14 EDT (FLUSH.md, probe.log,
  bin-port-r5-0813-75448) — LIVE, ~5 min old.
- fullbattery/round2/attempt6: checkpoint writes within last 30 min
  (run.log, checkpoints/seed-*.json) — LIVE. Files at 08:15 called it
  "idle 07:47"; it has since resumed. Must NOT be treated as dead.
- tmp/ total 23G (unchanged vs round3 survey).

## Per-candidate disposition (all SKIPPED)

| Candidate | Size | mtime (EDT) | >2h? | Verdict |
|---|---|---|---|---|
| fullbattery/round2/attempt1 (contaminated) | 154M | 04:50 | yes | SKIP — no explicit delete approval; lives inside lane with ACTIVE runs (round5 + attempt6); file says "Do NOT clean fullbattery/ until run completes" |
| fullbattery/round2/attempt2 (superseded?) | 60M | 04:56 | yes | SKIP — same; "owner confirms" only |
| fullbattery/round2/attempt4 (superseded?) | 617M | 06:45 | no (~1.5h) | SKIP — mtime FAIL + no approval |
| fullbattery/round2/attempt5 (superseded?) | 614M | 07:36 | no (~45min) | SKIP — mtime FAIL + no approval |
| fullbattery/round2/attempt6 | ~360M+ | LIVE (<30min) | no | SKIP — LIVE AGENT, never touch |
| fullbattery/round3/run (orphan?) | 617M | 06:31 | no (~1.8h) | SKIP — mtime FAIL + "owner triage" only |
| tmp/u13-enc.o + u13-probe + u13-probe.c | ~86KB | 05:37 | yes (~2.7h) | SKIP — "SHOULD move/drop / hygiene flag only" is suggestion, not explicit allowlist approval; lane-ownership uncertain → SKIP per unsure-rule |
| arm64e (12.2G), decbattery vectors (751M), stale sweeps, pycache/dSYM/.o/oracle_probe dupes | — | — | — | SKIP — SHOULD-clean suggestions only, post-verdict; no approval |

## Deleted list

(none)

## Needed to unblock future execution

Coordinator/owner writes an explicit per-path delete approval (e.g.
tmp/cleanup/APPROVED-DELETE.md listing exact paths + "approved HH:MM")
after live runs (round5, attempt6, fuzzdec R7) complete. Re-check mtimes
and liveness at exec time; attempt6 must be re-triaged (was flagged
idle, now live).
attempt1+attempt2 (216M, superseded contaminated/old round2 intermediates; DIVERGENCE-R2 filed, round2 complete)
