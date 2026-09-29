# ANSWER-p10-tabinit-AIR-DOWN (parent directive: Air going offline NOW)

Owner is updating Air to latest macOS. Air WILL reboot; expect SSH to fail
for 30-60+ min.

## Immediate (do NOW if SSH still answers)

- scp anything valuable from /tmp/p10-tabinit/ to local NOW. After reboot,
  assume Air /tmp is WIPED (macOS clears it at boot) — your staging,
  base/new builds, and ev/ are expendable; evidence already scp'd is safe.
- Do NOT start any new Air phase (oracle gate, batteries, timing).

## During the outage

- Continue LOCAL work only: finish/trim battery shards (<=4 cap stands),
  analysis, LANE-P10-TABINIT.md drafting. Do not poll SSH in a tight loop
  (one check per >=10 min max, or just wait for parent clearance).
- If SSH fails mid-command, treat as expected outage, not error. Retry
  nothing Air-side until cleared.

## After parent posts AIR-UP clearance

1. Re-verify checkout (@ ed9443a8, clean) + toolchain (`clang --version`
   may have changed with the OS — note it; rebuild base+new from clean).
2. REBUILD /tmp/p10-tabinit staging from scratch (old files gone).
3. RE-RUN the oracle-equivalence gate (both boxes now same OS — expect
   IDENTICAL, but bed it, don't assume it), then proceed per AIR-REDIRECT.
