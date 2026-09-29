# HINT-P10-AIRMAX-PS2 (parent directive, OWNER-ORDERED: max work to Air)

Owner: run as much as possible on MacBookAir (idle, M1 8-core, load ~1.2).
Air checkout $HOME/Projects/LZMESH-cleanroom @ ed9443a8, verified clean.
Applies to live P10 lanes (adopt if mid-flight) + all future waves.

## What moves to Air

- Builds (base + new): proven on Air since P9 (clang16 + make).
- Correctness batteries: FULL + holdout + unit + fuzz-ident. These are
  byte-identity, NOT timing — box load does not affect verdicts.
- Timing slots: unchanged (gated A/B, serial, cmp.py only).

## Protocol (timing purity preserved)

1. PROBE first: `make unit` + one battery shard on Air. Green => run full
   correctness there. Deps missing (Air: system python3 only, no brew/node)
   => fall back local for that piece, note it in LANE file.
2. NEVER overlap battery/up-build load with an ACTIVE gated timing slot
   (yours or a sibling's — P10 slots are serial, so just sequence:
   battery-then-timing per lane, never parallel).
3. Air checkout stays @ ed9443a8 for base builds; new-code builds from
   `git archive` of your branch (see p9 air-runbook precedent) — do NOT
   switch Air checkout to your branch (siblings' base builds need it).
4. Leave Air clean (git status empty of your scratch; build dirs in /tmp
   on Air or your lane dir, removed after). scp ALL evidence to local
   tmp/verify-p10-air/<lane>/ + commit on your branch (evidence lives
   local, compute lives Air).

## Priority

Timing purity > Air-max. If in doubt whether a job would pollute a timing
window, run it local. Gated bench refusals (exit 3) remain authoritative:
3x retry, then UNMEASURED with loadlog.

Wall: own-source + black-box only, unchanged. No oracle contact.
