# GAP07B8 — E01-slice battery (P3) — FINAL
Terse. 114 cells (W1 22, W2 20, W3 32, W4 20, W5 20). Decode+MOK 114/114. Harness: harness.py (own ctypes dlopen /usr/lib/libcompression.dylib + own S2/S3 parser + own H-dump); replay.py (own full decoder); padcheck2.py; termcensus.py. Preds locked pre-wave (PRED_W*.md); results flushed per wave (RES_W*.md). Logs: logs/.

## per-item verdicts (gap-table B8 order)
1. multi-H symbol decode impl — PROVEN. 38/38 H-blocks OK W1; replay.py 12/12 byte-exact (E00/E01/E05/E09 × text/rand/per/matchdist/tailmerge/RAW; multi-blk E00-1M-19blk, E05-1M-3blk). Hdr (11×3b+32b) + round-robin + suffix-pass model exact.
2. E01 tok/len caps — OPEN (bounded). Max seen tc=lc=8935 (W4F1b2) < 0x4000; no near-cap block found. Caps hold, fail-side unprobed (needs B1 carriers).
3. E01 1M-text — CLOSED. 3 blocks (ds 216716/409074/422786); E01<E05<E09 fails at top (E05==E09 byte-ident s2, esha b2fd8ee2); E01 beats E05/E09 on degenerate-s1 (107B vs 116B).
4. hash-step sizes — CLOSED (no-step). E01 pairs 2047/8, 4095/6, 8191/2: tok-sha IDENTICAL (1c405d10, 337c726e, 7b7ab4d5); 16383/4: b0 all-4-shas identical. Zero total-size dependence (E01 hb effectively constant).
5. estimator formula — CLOSED-as-fit. spend=litc+lc+tc+5dc vs budget: +7,+7,+6,+4,+4 (text), −14 (rand-a8), +1/+4/+0/+6/+0 (62K text). Slack two-sided [−14,+7] (n=11). Exact stop rule → B5 scope.
6. fresh-22 gate — CLOSED. E01 pure run: ≤21 RAW (elen=n+6), ≥22 COMP (elen=23, modes [1,1,1,0], rs=0). Gate 21|22 level-independent.
7. S5.5-test3-vs-4 — CLOSED. test3 exact (litc=2 u2, tok n2, len n3 → RAW); test4 exists (lit RAW n=51 u=44; n=5190 case). Test4 lower edge ≤51 (11..50 OPEN).
8. E01-vs-E05/09 census — CLOSED. Text: E05<E01, E09==E05. Noise-a8: E01 (26255) < E09 (29792) < E05 (30252) — E01 wins (E05's 2702 toks vs E01's 569 cost more than they save). Ordering content-dependent.
9. >1M inputs — CLOSED. Linear: 2M nblk=4, 4M nblk=7 (E01==E05 nblk); b0 prefix-stable; ~780K/block text (53K fig is random-alpha only — correction recorded).
10. E00-106B — PARTIAL. No flip at 106 text-s1 (100,112 RAW). Nearest flip F=121.
11. E00-186 — PARTIAL (covered). 180,192 both COMP; flip=121 (120 RAW elen126 → 121 COMP elen122 modes [2,1,1,0]) EXACT via 12-cell bisect.
12. SM66E rem≤39 cap — OPEN (E00-leg negative). R=30,36,39,42,45 → all nblk=4, b3 RAW ds=R. No merge/cap. (Likely S5.8.3 lazy scope, not remainder rule.)
13. SM66E final≠full — CLOSED. Full=budget-ended (spend=budget+[0..6]); final=input-ended (spend≪budget: 5497, 37451); modes same [1,2,2,2].
14. SM66E HUFFMAN-contents — CLOSED-as-census. tok u2..14 maxl1..6; dist u41..70; len-u text 5..8 vs noise 79; lit-H only on noise (text lit always RAW/REPEAT).
15. SM66E step4-site — PARTIAL (path proven, site OPEN). lldb: msh_encode_buffer +45952 hits; caller compression_encode_buffer+588; x5=level (0xE01→1); entry lsr#31/cbz/ret (2GiB guard). S5.8.4 cost-site needs inner-loop scope.
16. SM66E N1 lane-padding — CLOSED-as-contradicted. E01/E05/E09 pads NONZERO+deterministic (13 bad bits, e.g. 0x99-bit7, 0x55-bit6; exact-fit lanes prove accounting); E00 4/4 zero. S5.6.b false for E01+. Mechanism → GAP-05 stale-survey.
17. window-END 67/109/158 — OPEN. E01-tailmerge tails 64/70/106/112/158: smooth, no flips (litc−tail≈282-284 const; +1B/B). Multi-block-tail leg untested.
18. tot65186-gap — OPEN. E01-text-s2 65180/92: identical counts, elen 1618/1616 (H variance). No anomaly this leg.
19. term-2 mechanics — CLOSED-as-refined. c0-shape (newd=0,rep=0,len3=0) iff uncovered trailing literals (noise/E00-always); match-tiled endings (text/matchdist) end with real last match (0x3f/0x2a/0x47), no terminator. 17/17 classified.
20. non-final negative — CLOSED. Per-block rule: non-final noise b0 ends c0; final-only theory rejected.
21. tail-COMPRAW threshold — CLOSED (≤600). nblk=2 const, finals COMP, slope 1.0, litc−tail=4 const. Threshold >600 or none.
22. tail-merge generality — CLOSED. Single COMP ×4; litc−tail const/seed (341 s2, ~338 s7); seed-insensitive (<0.3%).
23. raw-split sweep — CLOSED. Fallback = per-block COMP-vs-RAW economics (E1 single COMP; E2 RAW tail ds=3852; E3 all-COMP); splits budget-driven, seg-blind (no 5000k ds); prefix-stable b0/b1.

## cross-cutting evidence (pred=meas + bytes)
- E00 ds formulaic: 16385/32768/62448×N + rest (tc=1 lc=5 litc=ds dc=0 every COMP block).
- OVER-clamp +2: noise/E00/tail blocks emit ds+2 (term-2 past end); decoder clamps copies to ds (replay proof; bounds → GAP-06).
- Bitstream-without-H legal: 3+ instances (rs=5 ib=1, modes sans H) — S3.2.c converse not required.
- E05==E09 byte-identical on text1M-s2 AND text8K-s2 AND rand? no (rand: E09<E05). Level redundancy content-dependent.
- Determinism: 5 esha re-checks identical (W1H1×3, W3L1/L2, W5B2/B4).
- Seed1-text ≈ pure-83B-periodic (tc=1 covers 1M) — use seeds≥2 for text claims.

## unresolved list (7)
U1 item2 fail-side (0x4000-cap carriers) → needs B1 noisy-at-scale design.
U2 items10/11 gen-dependence of E00 flip (only text-s1=121 exact).
U3 item12 39-cap mechanism (S5.8.3 lazy leg untested).
U4 item15 S5.8.4 code site (inner-loop lldb).
U5 item16 pad-bit generation mechanism (→ GAP-05 P2 stale-survey).
U6 item17 67/109/158 (multi-block-tail leg; other gens/levels).
U7 item18 tot65186 (other gens/levels); item7 test4 edge 11..50 (minor).

## files
WAVEPLAN.md, PRED_W1..W5(+X/Y/Z).md, RES_W1..W5.md, w1..w5(+x/y/z).txt, harness.py, replay.py, padcheck.py, padcheck2.py, termcensus.py, w4census.py, w4s_enc.py, w4s*.cmds, termcells.txt, logs/{w1..w5,w3x,w3y,w3z,w4s,w4s2,replay,pad1,pad2,term}.log. No commits (per brief).
