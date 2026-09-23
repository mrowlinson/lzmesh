# XBLD3 ROW3 checkpoint — MINLENE (CR-929..934) + SW3QE-C13 (CR-949..953)

## R3C1 MINLENE L-sweep
- alpha256 carrier 12 cells (L1..12 D1024): all whole-raw-fallback 8198B, SAME all legs, MOK7. Gate moot here.
- alpha64 carrier 18 cells (L1..12 D1024; L8/9 × D100/D16384; L1+L9 spots): all SAME, MOK7.
- L0 footer-count table (alpha64 D1024): tok fixed 52 / dist 50 from L3; lit 8036→8015 exactly −1/B from L4 → planted bytes match-covered but merged w/ background matches (tok const) → isolated L9 take-step NOT cleanly observed on this carrier. Long-match slope L16..512 ≈ 0.75B/B (taken).
- Verdict: MINLENE gate *behavior* holds-host/sim/Pal at every (L,D,level) cell (byte-identical enc). Isolated L=9 take/no-take bisection remains residual (needs zero-background-match carrier).

## R3C2 FORMAT-min2 (S3.13 27B vector)
- Decode cap 16777216: ret 16777216 all legs; 16M 'A's MOK all; sha e6c907c2... identical. Holds-host/sim/Pal. Proves len-2 rep0 ACCEPT incl Pal (cross-rename format stable).

## R3C3 C13/err forges
- trunc{1,5,9,16,20,24,26} cap16M → ret 0, all legs (7×3).
- tags 02/7f/fe cap1K → ret 0, all legs (3×3).
- tok27 (0x07→0x27: new_dist w/ dc=0 → C14) → ret 0, all legs.
- undersized cap=100 → ret 100 + 100×'A' prefix, all legs (S4.5 silent-trunc holds).
- C13 proper (dist 0 / dist>written) NOT directly forged (needs dist-substream craft) → residual w/ GAP-04 H1. C14 + truncation + tag + clamp edges hold-host/sim/Pal.

## R3C4 cross-block/window
- cross (827K periodic-mid): single block, SAME, MOK 9/9 FULL.
- cross2 (2.1M): single block, SAME, MOK 9/9 FULL.
- cross3 (4K head + 900K alpha128 + head): 16 blocks; dup-vs-random-tail delta 5658B → 904K/15-block match TAKEN. SAME both, MOK 9/9 FULL. Window=output + recents-persist + cross-block decode hold-host/sim/Pal.

## Transcripts
logs/R3C1-*.log (12) logs/R3C1B-*.log (18) logs/R3C2-s313.log logs/R3C3-forges.log logs/R3C4-*.log (3)
