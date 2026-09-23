# Q5 FLUSH1 — Task-1 reads done (R10 rows + audit + Q3-regime + u6x needs)

Wall: read_file-only outside q5. No base search, no port/main/evidence/.c.
No commits. Budget: <=6000 oracle decodes.

## R10 47 VALID rows (added_r10.log, every row read)

e00 26 (Q1-side, 51/59/75B):
51B x13: s01-n63-alphabet, s03-n100-period, s03-n64-sparse, s05-n64-period,
  s06-n64-alphabet, s07-n100-sparse, s08-n65-sparse, s09-n64-sparse,
  s11-n64-period, s11-n65-alphabet, s12-n64-alphabet, s14-n65-sparse,
  s15-n64-sparse.
59B x8: s00-n127-sparse, s04-n129-sparse, s05-n128-sparse, s06-n127-sparse,
  s10-n129-sparse, s11-n128-sparse, s12-n127-sparse, s14-n127-period.
75B x5: s01-n129-alphabet, s01-n257-sparse, s08-n127-period, s09-n255-sparse,
  s15-n255-sparse.

B1-side 21 (26-55B, none in {51,59,75}):
26B: s13-n31 e05+e09, s14-n65 e05+e09 (4 rows, 2 streams x2 sels).
27B: s01-n31 e05+e09, s12-n32 e05+e09 (4 rows).
32B: s11-n33 e01+e05+e09 (3 rows, SAME bytes 3 sels => byte-keyed gate).
35B: s09-n255 e05+e09 (2 rows). 39B: s02-n256 e05+e09, s13-n257 e05+e09 (4).
54B: s04-n513 e05+e09 (2 rows). 55B: s11-n512 e05+e09 (2 rows).
=> 10 e05/e09 same-stream pairs + 1 triple (s11-n33 32B).

## Audit-R17 verdicts (mechanism-unprobed split — Q5 must resolve)

- 47-count CONFIRMED; REV-8 8/8 closure CONFIRMED (binary-proven triple-agree).
- Split DOWNGRADED: <=26 Q1 / >=21 B1. Q1-vs-B1 split by SELECTOR but both
  gates are selector-agnostic (B1 can fire on e00 no-Huffman rows).
- Q3-match LOOSE-but-compatible (class prediction, not instance-match).
- Sub-leg (A1 vs A2/A3) of REV-8 closure UNMEASURED.
- Refutation experiment: parse-audit each e00 row (Huffman? dc0? bo==fo?
  tok pattern? L vs range?) + B1-SKIP redrive. Q5 is the oracle half.

## Q3-QA regime table (N-regime base for task-4)

(s01 09/10+2B low2 N=1 {01,10}; runs100/ab100 09/10+2B bit0 N=2 bit1-free;
sparse128 09/11+3B bit0 N=1 free; period4-100 41/12+4B bit0 N=4;
abc100 91/11+3B bit0 N=3 pinned L1-3; mix128 91/12+4B bit0 N=3 pinned;
p100..p200 01/14-18+5-10B low2 N=7 {01,10}; p16-128 01/17+9B low2 N=7 {11};
p12-120 02/16+8B STRUCTURED non-count. Key: L0[8]+L0[4,5,6] joint, no clean
factorization. P1-UNSAFE: tag-11-universal + shape-gated-N=1 REFUTED.)

## u6x needs (GAPLOG-u6x)

Narrow Q1 per Q3-QA (ACCEPT 26 valids, refuse REV-8 8/8); re-gate B1 off 21
valids; lane proof 47/47 ACCEPT + 8/8 refused + o79 + L0cap + 422-mut spot.
Q5 shapes answers to serve: sub-leg attribution, B1 edges, B2/B3 exclusion,
N-regime confirm, REV-vs-valid discriminant (= u6x gate predicate if exists).

## Mint plan (wall-compliant: NO R10 vectors read, oracle-encode own shapes)

- Q1-side: Q4a onset table gives mint recipes (e00 uniform-cycle u=3/4 n=50
  -> 11/40/51; u=5/6 n=58 -> 11/48/59; u=11 n=74 -> 11/64/75). Brute-force
  cycle alphabets via oracle ENC until 51/59/75 + modes 0x4a + bo/fo hit.
- B1-side: run inputs under e05/e09/e01 until bo==fo + dc0 + tok-pattern hit.
- REV-analogs: kill/move actives + L0 forges on minted valids (P1 §per-row).
- Harness: own ctypes dlopen in q5/ (NOT oq.py — outside read-allow).

Oracle decodes so far: 0.
