# REPSLOTS2_B — HUFFMAN rep minima + suffix-lane rep (gap-close)

Status: DONE. Selector 0xE05. Single COMP blocks throughout. 32/32 cells clean.
Target: dlopen /usr/lib/libcompression.dylib enc=0x1963549d8 dec=0x1963095a4.
Scratch E05 1388428/65536 (matches prior). Harness: repslots2B_probe.c + parse2b.py + gen2b.py + run2b.py.
Setup: 600B random base + filler NEWs (disjoint base windows, distinct D) + 4x NEW D20,24,28,32
(L16) -> rb [32,28,24,20]; test L@Dt + 16B tail. Anti-ext bytes enforced + brute-force longest checks.
Slots: rep0 Dt32, rep1 Dt28, rep2 Dt24, rep3 Dt20.

## (a) HUFFMAN tokens (nf=40, want tok=HUFFMAN)

| cell | L | token | kind | Dobs/Lobs | modes l/t/L/d | tc/dc | verdict |
|---|---|---|---|---|---|---|---|
| s0 | 2 | 0x40 | REP0 | 32/2 | 0/2/0/2 | 46/44 | MIN? REP0 at L2 |
| s0 | 3 | 0x41 | REP0 | 32/3 | 0/2/0/2 | 46/44 | ok |
| s0 | 4 | 0x42 | REP0 | 32/4 | 0/2/0/2 | 46/44 | ok |
| s0 | 5 | 0x43 | REP0 | 32/5 | 0/2/0/2 | 46/44 | ok |
| s0 | 6 | 0x44 | REP0 | 32/6 | 0/2/0/2 | 46/44 | ok |
| s0 | 7 | 0x45 | REP0 | 32/7 | 0/2/0/2 | 46/44 | ok |
| s0 | 8 | 0x46 | REP0 | 32/8 | 0/2/0/2 | 46/44 | ok, rep0 MIN=2 |
| s1 | 2 | -- | LIT | term c0 | 0/2/0/2 | 45/44 | NO-MATCH |
| s1 | 3 | 0x21 | NEW | 28/3 | 0/2/0/2 | 46/45 | FRESH not rep |
| s1 | 4 | 0x0a | REP1 | 28/4 | 0/2/0/2 | 46/44 | MIN=4 |
| s1 | 5 | 0x0b | REP1 | 28/5 | 0/2/0/2 | 46/44 | ok |
| s1 | 6 | 0x0c | REP1 | 28/6 | 0/2/0/2 | 46/44 | ok |
| s1 | 7 | 0x0d | REP1 | 28/7 | 0/2/0/2 | 46/44 | ok |
| s1 | 8 | 0x0e | REP1 | 28/8 | 0/2/0/2 | 46/44 | ok, rep1 MIN=4 |
| s2 | 2 | -- | LIT | term c0 | 0/2/0/2 | 45/44 | NO-MATCH |
| s2 | 3 | 0x21 | NEW | 24/3 | 0/2/0/2 | 46/45 | FRESH not rep |
| s2 | 4 | 0x12 | REP2 | 24/4 | 0/2/0/2 | 46/44 | MIN=4 |
| s2 | 5 | 0x13 | REP2 | 24/5 | 0/2/0/2 | 46/44 | ok |
| s2 | 6 | 0x14 | REP2 | 24/6 | 0/2/0/2 | 46/44 | ok |
| s2 | 7 | 0x15 | REP2 | 24/7 | 0/2/0/2 | 46/44 | ok |
| s2 | 8 | 0x16 | REP2 | 24/8 | 0/2/0/2 | 46/44 | ok, rep2 MIN=4 |
| s3 | 2 | -- | LIT | term c0 | 0/2/0/2 | 45/44 | NO-MATCH (D16L2 tie also unpicked) |
| s3 | 3 | 0x21 | NEW@16 | STOLEN | 0/2/0/2 | 46/45 | INVALID D16<L2 tie won, redo |
| s3 | 4 | 0x21 | NEW@16L3 | STOLEN | 0/2/0/2 | 46/45 | INVALID L3@16 beat L4@20, redo |
| s3 | 3b | 0xa1 | NEW | 20/3 | 0/2/0/2 | 46/45 | FRESH, clean (maxcomp L1) |
| s3 | 4b | 0xa2 | NEW | 20/4 | 0/2/0/2 | 46/45 | NOT rep |
| s3 | 5b | 0xa3 | NEW | 20/5 | 0/2/0/2 | 46/45 | NOT rep |
| s3 | 6b | 0xa4 | NEW | 20/6 | 0/2/0/2 | 46/45 | NOT rep |
| s3 | 7b | 0xa5 | NEW | 20/7 | 0/2/0/2 | 46/45 | NOT rep |
| s3 | 8b | 0xa6 | NEW | 20/8 | 0/2/0/2 | 46/45 | NOT rep, rep3 INF |

Minima (HUFFMAN toks): rep0=2, rep1=4, rep2=4, rep3=INF. Same as prior RAW.

## (b) suffix-lane (nf=12, want tok=RAW, dc>10, d>8)

| cell | L | token | kind | Dobs/Lobs | modes l/t/L/d | tc/dc | verdict |
|---|---|---|---|---|---|---|---|
| s0 | 4 | 0x42 | REP0 | 32/4 | 0/0/0/0 | 18/16 | same |
| s1 | 4 | 0x0a | REP1 | 28/4 | 0/0/0/0 | 18/16 | same |
| s2 | 4 | 0x52 | REP2 | 24/4 | 0/0/0/0 | 18/16 | same (lit=1) |
| s3 | 4 | 0xa2 | NEW | 20/4 | 0/0/0/0 | 18/17 | same, NOT rep |

(b) lanes live despite RAW modes: lanes=[2,2,2,2,1,1,1,1] ib=2, dists filler D601-621
(suffix6b) + setup 20/24/28/32. dc=16/17>10, d>8. Minima same.

## Minima (all contexts)

| slot | Dt | RAW (prior) | HUFFMAN (a) | suffix-lane (b) |
|---|---|---|---|---|
| rep0 | 32 | ? (merged) | 2 (0x40-0x46 all REP0) | L4 REP0 (L2 from (a)) |
| rep1 | 28 | 4 | 4 (L2 LIT, L3 NEW 0x21, L4+ 0x0a+) | L4 REP1 0x0a |
| rep2 | 24 | 4 | 4 (L2 LIT, L3 NEW 0x21, L4+ 0x12+) | L4 REP2 0x52 |
| rep3 | 20 | INF (L2..32 NEW) | INF (L2 LIT, L3..8 NEW) | L4 NEW 0xa2 |

Token bytes mode-independent: same values RAW vs HUFFMAN.

## Observations (measured, not tasked)

- Tie-break smaller-D wins: ties at D_orig (D52/56/60) lost to Dt (16+ cells);
  D16 tie beat Dt=20 twice (s3L3 NEW@16; s3L4 L3@16 beat placed L4@20). Latter kept
  in log as encoder behavior: short small-D match over longer rep3-candidate.
- ds-clamp: every final terminator c0 overshoots ds by 2 (drop=2, 32/32 cells +
  tHuff blk1). Apple dec cap 51700 returns 51684 = ds sum. Decoder stops at ds.
- Fresh min 3 confirmed HUFFMAN: L3 NEW 0x21/@Dt (s1,s2), 0xa1 (s3, lit=2).

## Evidence

- raw_run2B.log: all CELL lines + TRY retries/steals.
- per-cell A_*.bin/A_*.enc, B_*.bin/B_*.enc + .dec (Apple round-trip cmp each cell).
- parser validation: s313.bin replay exact; tBig replay_match True;
  tHuff 2 HUFFMAN blocks 4453 toks replay_match True.
- B_s0L4/B_s3L4 parse: lanes live, dists filler D601-621 + 20/24/28/32.

## Unresolved

- rep3 L>8 in HUFFMAN blocks (only L2..8 here; RAW prior to L32 NEW).
- levels E00/E01/E09 in HUFFMAN context (E05 only here).
- tie-break full rule (smaller-D cases observed; mechanism unknown).
- distances-HUFFMAN isolated from tokens-HUFFMAN (co-occurred in (a); same minima).
