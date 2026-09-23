# F1 wave logs WE–WH (pred=meas; MOK=1 all; walk=True all)

## WE-a decoys-early (spots 56/68/80; M0 (150,16), M1 (60,22))
- F1-043..047: pred LAZY/LAZY/DIVERGE/DIVERGE/LAZY(E05) + L9LAZY.
  meas: ALL LAZY+1 (60,22,new) @E05 AND @E09. E05==E09 bytes (246/245/241/235/236).
  Decoys (8B, earlier-than-true) inert (probe→true by recency 111>80) + decoys TAKEN
  as len8 matches ((35,8),(12,8),(12,8-rep0)). L5/L9: zero divergence 5/5.
- F1-048 determinism: rerun SAME(241B) ✓.

## WE-a2 decoys-late (spots 135/145/155; same base)
- F1-K28 control: LAZY+1 both, E05==E09 (246) ✓.
- F1-K29/30/31 (1/2/3 decoys): E05 TAKE (M0 (150,16)) AND E09 TAKE (S=170).
  E05==E09 bytes (244/239/232). Late decoys block +1 at BOTH levels (probe→decoy
  short). L9-full does NOT rescue (no divergence 4/4). L9-full: UNOBSERVED.

## WE-b E01-1B pair (M0 (150,12), M1 (60,20)→(60,11) twin)
- F1-049: E05 LAZY+1 (60,20,new); E01 TAKE M0 (150,12) + tail (60,9,new).
  DIVERGENCE ✓ (E01 no-lazy).
- F1-050 (+1B twin): E05 TAKE (M0) — FLIPS ✓. E01 TAKE M0 + tail (60,8) — SAME ✓.
  E01-1B CLOSED. Bonus: E01 hash-path codes NEW for rep-slot dists (tail nd=1).

## WE-c ladders (single fresh (40,L) L=2..9)
- E05: L2 NOTAKE (run-only); L3..L9 TAKE (ml=L). Floor E05-fresh = 3. (pred mostly
  wrong — assumed min9; meas takes ≥3.)
- E09: identical takes + bytes (151..157 SAME). F1-052 ✓.
- E01: L2..L5 NOTAKE; L6..L9 TAKE. Floor E01-fresh = 6. (8B-word? no — 6B?)
- E00: all L: single len2-term token @ds (clamped virtual), no content matches.
  F1-053 ✓ lit-only+term. F1-054 ✓ differ.
- E01 run-code: rep0 (c7) when no prior match; NEW (ff) when dist1=rep1 → E01 =
  rep0-only + hash (S5.7.c ✓✓).

## WF-a gap (two (30,12), G=40..60)
- F1-055..059: all TAKE/TAKE (Ma new, Mb rep0), tc=3. enc +5/step (linear lits).
  Flat, no edge 40..60 ✓ 5/5. gap50 CLOSED (no threshold).

## WF-b sizes (Huffman blocks; byte-level)
- enc: 1022/1023→334, 1024/1025/1026→335, 2047/2048→345. First-block bytes DIFF at
  EVERY +1 step incl same-hb pairs → Huffman-table coupling (global), not finder.
  Question moved to WF-b3 (RAW).

## WF-b3 RAW sizes (head-fixed + zero tail; S=1022..2048)
- F1-N02..N08: head toks IDENTICAL all S @E05+E09 ((60,12,40),(140,12,50));
  run grows trivially. s1025 SAME ✓. hb-steps (1022v1023, 2046v2047) SAME ✓.
  E05==E09 (216) all ✓. NO size-dependence in finder/parser. CLOSED.

## WF-c ties
- F1-063 incumbent 20v20: TAKE ✓ (incumbent wins ties; 3rd datapoint w/ J05/J07).
- F1-064 +1rep20v fresh20 (true-rep0? side→(60,16)rep0 ✓): LAZY+1 (60,20) REP-coded
  (rep=0) ✓ pred. Tie+rival+M0-16 → REP.
- F1-065 +1rep v +2rep: LAZY+1 (ml25) ✓ (+1 beats +2).
- F1-066 two-fresh tie (150v130): took 130 (LARGER/recent, src40>20) — recency, not
  smaller-dist. pred wrong; finding: tie→probe-recency.
- F1-067 text tie: VOID (LIT-HUFFMAN → suffix-unknown; needs lane decode).
- F1-068 edge4 (Δ+4): LAZY+1 ✓ (redundant w/ WC-a ✓ consistent).

## WG-a L5sub3 (Δ+3/+3/+4 @E05+E09)
- F1-069/070/071: ALL LAZY+1 both levels, E05==E09 bytes. No L5-vs-L9 delta.
  L5-sub-3: NO EFFECT. CLOSED (edges follow cost at both).

## WG-b plen2
- F1-072: rep0-2 TAKEN mid-block (c0, tc=3). pred wrong. Floor rep = 2 (format min).
- F1-073 census: 168/168 E05 blocks covered-exact + NO len2-term. Term ⟺ E00-structural
  or uncovered-remains (latter unobserved in F1 corpus).

## WG-c short-alone (fresh (40,L) L=3,5,7,8)
- F1-074..077: ALL TAKEN (ml=3/5/7/8, new-coded). pred wrong ×4. NO min gate ≥3
  (with WE-c L2-notake: floor = 3). S3.9.c "never <9" FALSIFIED as selection gate
  (it's a gain threshold at best).

## WG-d T3-2B
- F1-078/079: toks 1-2 identical (40/90), tok3 140/12→142/10, run same. E09 same.
  Locality ✓. F1-080 ✓. CLOSED.

## WH-a (ramp, p=300): VOID ALL (period-251 self-match (251,49)@251 covers site).
## WH-a2 (LCG filler; E01 slot matrix)
- F1-K33 slot0: TAKE rep0-2 @E01 ✓ AND @E05 ✓.
- F1-K34/35/36 slots1-3: NOTAKE @E01 ✓✓✓ AND @E05 (run-only).
  E01-slot-0-ONLY CLOSED (4/4). Bonus: E05 len2-rep = slot0-only too (rep1/2/3-2
  not taken; rep1-20 IS taken (WC-c) → slot-coverage length-dependent (F3 note)).

## WH-b +3B (M0 (150,16) vs +1 (60,19) Δ+3)
- F1-085 base: LAZY+1 (pred gate-lose wrong — cost-win: 12>2).
- F1-086 up-kill-S0: LAZY+1 SAME verdict (enc +3B from killed S0 lits). No flip.
- F1-087 down-3B: LAZY+1, enc=len same. Same ✓.
  Upstream recency-perturbation does not flip cost-won verdicts. CLOSED (narrow).

## WH-c min9-scope
- F1-088 rep5: TAKE rep0 @E05+E01 ✓ (rep short OK).
- F1-089 fresh5@+1 vs M0-9: TAKE M0 both (cost-loss Δ-4, no min needed) ✓.
- F1-090a fresh5-alone: E05 TAKE; E01 NOTAKE (run-only) → level floors differ ✓.
- F1-090b rep2: TAKE rep0 @E05+E01 ✓ (E01 rep0-2B fast path ✓).
  min9: NO gate at E05 (floor 3); E01 floor 6 (fresh) / 2 (rep0). CLOSED.
