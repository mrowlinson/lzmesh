# ANSWER-p10-tabinit-AIR-REDIRECT (parent directive, owner-ordered, not a Q reply)

OBSERVED 08:51: 8+ battery.py FULL shards running LOCAL (box load 160),
Air idle since your 08:35 smoke bench. Owner ordered Air-max. Redirect:

## 1. Oracle-equivalence gate FIRST (blocks nothing yet, decides venue)

Local macOS 27.0 vs Air macOS 15.2 — Apple libcompression bytes MAY differ
by OS. Bed before trusting Air batteries:
- Ship oracle probe SOURCE to Air (tmp/portrepo/probe-r4/*.c + build recipe;
  NEVER the binary), build vs Air /usr/lib/libcompression.dylib.
- Byte-compare Air-vs-local oracle outputs over pinned vectors (minimum:
  the 3 bench corpora x e00/e01/e05/e09; 24/24 to pass).

## 2. Venue by gate outcome

- IDENTICAL (24/24): move ALL remaining battery shards to Air. Let already-
  running local shards finish (don't waste), start NO new local ones.
- DIFFER on any vector: batteries stay LOCAL (oracle-pinned — valid reason,
  note it in LANE file), BUT cap local concurrency to <=4 shards (load 160
  starves everyone incl. you; correctness unaffected, wall-time is).
- Timing slot: AIR UNCONDITIONALLY (bench path uses no oracle).

## 3. Acknowledge by doing

Note venue + gate result per evidence dir in LANE-P10-TABINIT.md. If you
already chose local for the oracle reason, say so there (one line) + apply
the <=4 cap now. Do not leave 8+ shards on a load-160 box.
