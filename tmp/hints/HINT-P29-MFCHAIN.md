# HINT-P29-MFCHAIN (W9 chain dead-verify + single-slot LWW + MSH discriminators)

CONSUMES: P9/P10 MF bets (B2 chain-depth + F2 chain-cap: both MOOT, below) +
P23-DIRTY-SEARCH V2 (MSH 1-cand/table zero-chains -- port now STRUCTURALLY
matches) + P28 (never re-derived). TARGET: P29 matchfinder reassess. Box
local, ZERO timing. BEDS: tmp/p29memo/{chaindead.py,chaindead.tsv,
mshdisc.py,mshdisc.tsv,runcells.py} on lanes/p29-memo.

## 1. CHAIN-REMOVAL: ALREADY DONE (tells to delete the corpse)

qlink NEVER written (memset-EMPTY only; w9_prev_record deleted P23-MIRROR
V5); qpick default 0. Bed (stock cli, no build): LZMESH_W9_QPICK=1 forced
walk vs base bytes 0/1883 DIV (roster1475 + crafted 408); W9TAKE fires 0
total. Walk code provably dead: SAFE TO DELETE (I-cache hygiene; lane
FULL-gates the deletion). P9 B2 (chain-depth hist) + P10 F2 (chain-cap
ladder) are MOOT -- do not bed chains again.

## 2. SINGLE-SLOT LWW CHECKS

- LWW-COMPLETE: every take served from slot heads (0 walk takes under
  forced qpick, 1883 cells). No chain-reads exist to preserve.
- Overwrite load-bearing per path (ANSWER-p29mf-1 mask drill @T2, 558
  div-sub + 200 controls): dropping run-interior overwrites breaks
  direct 234 / span 335 / flood 340 / g6 26 (e05); only g6big 0/758 +
  skipback 2/758 droppable. Single-slot shape NOT simplifiable by
  dropping writers (except those two); diets must preserve
  head-selection exactly. Span-only breaks 19 all-skip-IDENT controls
  (paths interact; single-path != composable).
- Stale shape is LAG, not stale-reads: single-slot always serves head,
  but catchup lags make OLDER interiors youngest-visible (duel cur=7@71
  from pos 41 while run-last 47 uninserted in that tier, ANSWER-1 sec3).
  Bed queue-aware rules, not overwrite diets.

## 3. MSH-SHAPE DISCRIMINATORS (oracle vs port bytes, 468 cells)

IDENT 401: dist-1 runs all L<=4096 any ctx (228/228); pure periodic d1-8
L<=64k (48/48); rep64 (4/4); gap1-1000 (8/8).
DIV 67 <=> EMBEDDED periodic (512B random prefix + period d + L>=128):
L>=512 54/54 (all d 2-257, both sels); L128 13/18 (IDENT: d257 both sels
= L<d non-periodic; d4/32/64 e05-only = L5/L9 duel wobble); L32 emb
18/18 IDENT; tail ctx 90/90 IDENT.
READING: port/MSH agree on all run/periodic STEADY states; diverge ONLY
at random->periodic BOUNDARY duels with L>=128 (take-start placement).
MF diets must preserve boundary-duel behavior; steady-state interior
fast paths (V8 run-skip SHAPE) are oracle-plausible but port's parse
couples them via duels (ANSWER-1: even L=2 interiors matter) -- any skip
needs duel-cover proof, not steady-shape take-IDENT alone.

NEEDS: N1 FULL gate on chain-walk deletion + g6big/skipback skips (knobs
predict, never ship). N2 PMU: walk-code icache share, boundary-duel
frequency (no timing here). Staged on ASK: boundary matrix (prefix-len x
L pinning the 32/128 edge + d257 edge); oracle take-source decode on 1
emb DIV cell (needs take-dumping decoder).
