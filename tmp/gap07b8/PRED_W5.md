# PRED_W5 — locked before run
Basis: S5.3.a (term-2), S5.3.3 (per-block RAW fallback), S5.4 (budget splits).

5a term-2 (W5A1..A4; last-token census via replay):
- P1: EVERY COMP block's last token: newd=0, rep=0, len_short=0 (mc=0, mlen=2). All 4 cells.
- P2: lit_short of last token = min(trailing-lits,3) with escape iff ≥3 (len cursor consumed exactly).

5b non-final neg (W5B1..B4; last-token of EVERY block incl non-final):
- P3: non-final blocks ALSO end in term-2 (per-block terminator; rejects final-only theory).
- P4: B2==W2E3 bytes (esha e599fb7f), B4==W2E6 (esha 25fa578c) — determinism re-check.

5c tail-COMPRAW (W5C1..C5; E01 tailmerge 500K tails 0/150/300/450/600):
- P5: nblk constant (=2, same as W2E2) across all tails; final stays COMP.
- P6: elen grows ~1B/B tail (slope 0.9..1.1); no flip ≤600 (threshold, if any, >600 → OPEN-tail).

5d tail-merge generality (W5D1..D4; 100K, s2/s7 × t100/t400):
- P7: all single COMP; (litc − tail) ≈ const for same seed (tail bytes all literal).
- P8: s2 vs s7 same-tail elen differ <5% (head-mutation insensitive).

5e raw-split (W5E1..E3; rawsplit 20K/100K/200K):
- P9: ≥1 RAW block per cell (rand segs trigger per-block fallback).
- P10: splits NOT seg-aligned (no ds == 5000k for k≥1 in mid blocks; budget-driven).
