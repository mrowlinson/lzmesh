# GAPF1 — lazy-constant BOUNDARY battery (P1 GAP-13-F1)

Style: terse fragments. Predictions deck (PREDICTIONS.md) committed BEFORE any probe
ran; all pred below = pre-registered. MOK=1 every cell w/ file (own dlopen harness,
Apple libcompression black-box). walk=True all. No disassembly contact (lldb unneeded;
zero binary reads beyond API). Suffix-lane decode implemented (S3.3/S3.5/S3.11) → exact
distances (validated: WA d40, S0 d60, WB-side d70, all exact).
Cells: 177 probe + derived markers (41 A-D + 55 E-H + 24 WJ + 36 WJ2 + 9 WJ3 + 3 WJ4 + 9 WJ5).
Transcripts: waves/*.json (full) + waves/*.txt (compact) + LOG_A-D/E-H/WJ.md + DERIVED.txt.
Inputs frozen: waves/FROZEN_A-D.sha256 (A-D never regen).

## Per-constant verdicts (gap-table order) — pred=meas + bytes + transcript

1. backext-7: FALSIFIED as cap; extent unbounded-to-24. F1-001..008 EXT==k (8/8:
   starts 48..41, ml 12..19, d40, enc 148→141 step -1). F1-009 k8: pred CAP-7, meas
   EXT-8 (start40 ml20; artifact: cap oob at src0). WJ-bx proper-cap k8/9/10: EXT
   full (starts 48/47/46). bx2 k12/16/20/24: EXT full (starts 60/56/52/48, ml
   24/28/32/36, enc 168/164/160/157). CLOSED (cap>24 or none; "7" dead).
   backext-immediacy: CONFIRMED. bx3b M04/M05 (k5/k2, M1 Δ+11): TAKE-extended
   (starts 165/168, d150); M06 (k0): LAZY+1 (60,23). CLOSED.
2. 39-threshold: CLOSED. WB L35..39 → LAZY+1 (start171, ml L+6, d60,new); L40..45 →
   TAKE (start170, ml L, d130,new). 11/11 pred=meas. Flip sharp 39→40 (enc 185→175).
3. +4/+8: FALSIFIED as rep penalties; CONFIRMED as literal-costs. +1rep0 edge Δ=-1→0
   (L01 LAZY Δ-1; K10 LAZY Δ0; rep-coded); +2rep0 edge Δ=-1→0 (L03 TAKE; L02 LAZY+2).
   +1/+2 thresholds differ by exactly 1Δ = +4 (one lit). Strict > (s6b Δ+1: 4>4 F →
   TAKE). CLOSED (reinterpreted).
4. step5-rep0@+1: EXISTS (REP-coded path). TRUE-rep0 (D0=120 aligned) wins Δ≥-1
   (s5b Δ0..+6 LAZY-REP c7; L01 Δ-1 LAZY-REP c6). s5-old was rep1 (side (90,8) taken).
   CLOSED. Floor below -1 untestable (M0-tail shadow) → U1.
5. step7-p+2: EXISTS, rep0-ONLY (rep1@+2 never to +10: WC-b/s7). TRUE-rep0@+2 wins
   Δ≥0 (s7b: L03 TAKE Δ-1; L02/K17..24 LAZY+2 Δ0..+10, REP-coded). CLOSED.
6. ORDER: NOT fixed rep-first; probe-recency decides +1 candidacy. J19 early→rep
   (REP); J20 late→fresh20 (NEW); N09 L0-9 tie→rep-REP; 066 tie→130 (recent). L09
   M1-shadowed (probe→M0src-tail 131>111 → TAKE) confirms recency (reverse). R==H →
   REP-code; H-alone → NEW-code. CLOSED (R-vs-H-diff-dist-tie → U2).
7. first-match: taken whenever longest (all S0/controls: 30+ cells). CLOSED-minor.
8. short-path: DEAD as coding-gate (L0 3..9 no-rival all REP: M03/s5d/s5b). 3B+rival
   corner → U3. CLOSED (dead).
9. L9-full-search: UNOBSERVED. E05==E09 bytes 37/37 paired (WE-a/a2/c, WF-b/b3,
   WG-a/d, K32). Late-decoy blocks BOTH (K29-31 TAKE both). CLOSED-as-no-lazy-effect;
   mechanism → F3.
10. E01-1B: CLOSED. 049: E05 LAZY+1/E01 TAKE-M0. 050 (+1B): E05→TAKE (flips), E01 same
    (TAKE-M0). E01 no-lazy ✓.
11. gap50: CLOSED flat. 055..059 (G40..60): 2 toks each (Ma-new/Mb-rep0), enc +5/step.
12. s1025: CLOSED no-effect. WF-b3 head toks identical S=1022..2048 @E05+E09
    ((60,12,40),(140,12,50)); enc 216 all. WF-b byte-diffs = Huffman coupling.
13. plus1-winning-q: = cost model (see 3/4/6). CLOSED.
14. tie-break: incumbent-ties→incumbent (063/J05/J07 TAKE); +1-duel-ties→recency
    (J19/J20/066/N09). Text-carrier VOID (067 HUFFMAN) → U7. CLOSED (synthetic).
15. masked: none→TAKE (033); +1rep→LAZY+1 (034/037, +1 beats +2); +2rep1→TAKE (036);
    +1fresh cells VOID-confound (035/038, dist30 prelude) — redone clean in WJ
    (J21/J22 fresh-only → LAZY-fresh ✓). CLOSED.
16. lazy-consts batch: cost 4x/+5/strict> CLOSED via s6 (150v60 edge Δ+1) + s6b
    (150v130 edge Δ+2): 2-bit dist-cost diff moves edge exactly 1Δ. K07/08 TAKE,
    K09/J06 LAZY.
17. L5-sub-+3: NO EFFECT. WG-a E05==E09 bytes (197/207/207), same LAZY. CLOSED.
18. p-len2: rep2 taken mid-block (072 c0, tc=3) — NOT terminator-only. Census 168/168
    covered+noterm. Term ⟺ E00-structural or uncovered (latter unobserved) → U10.
    CLOSED.
19. s3: fresh-3 taken (074 e1, d40). CLOSED (floor evidence).
20. ladders: E05 floor 3 (L2 run-only; L3+ take); E01 floor 6 (L5 notake/L6 take);
    E00 term-only (53); E09==E05 bytes (52). CLOSED.
21. T3-2B: local (078/079: tok1-2 same, tok3 140/12→142/10, run same; E09 same).
    CLOSED.
22. E01-slot: slot0-ONLY. WH-a VOID (period-251 ghost); WH-a2 LCG: K33 take rep0-2,
    K34-36 notake (slots1-3) @E01 AND @E05. 4/4. CLOSED. (E05 rep1-2 notake vs
    rep1-20 take (WC-c) → slot×length F3 note U8.)
23. +3B: base LAZY (085; pred gate-lose wrong — cost-win); up-kill-S0 SAME verdict
    (086, enc+3); down same (087). Robust. CLOSED (narrow).
24. min9-scope: NO gate @E05 (fresh floor 3: WE-c/WG-c; rep floor 2: 072/088/090b).
    E01: fresh 6 / rep0 2. S3.9.c "never <9" FALSIFIED as selection gate (gain
    artifact). CLOSED.
Supporting CLOSED: step1 rep short-circuit (WC-c 2/2 TAKE-rep; E01 rep0-2B 090b);
    E01 = rep0-only + hash (WE-c run-code flip c7/ff); probe = most-recent-prefix
    (3 geometries); determinism (048 SAME 241B); suffix-decode exact.

## Model (fitted, all cells)
score = 4·len − (bitlen(dist)+5) − 4·extralits; rep0 dist-cost <4 units (bitlen≈0);
strict >. +1rep0: Δ≥-1 (REP-code). +2rep0: Δ≥0 (REP-code). H/probe-path: cost,
NEW-code (rep1/fresh: edges Δ+1/+2 per ΔC). Ties→incumbent (vs current) / recency
(duels). backext: extend-to-mismatch + take-immediately. long-take: >39. E01: rep0
(≥2) else single-hash (fresh ≥6), no lazy. E00: lits + virtual len2-term. E05==E09.

## Unresolved (bounds + owner)
- U1 rep0 floor <Δ-1: untestable (M0-tail shadow). Wins ≥-1(+1)/≥0(+2). No owner.
- U2 R-vs-H different-dist tie: untested (all ties R==H/recency). Micro. No owner.
- U3 rival+M0-3 corner: win-edge (+3,+11] (N01 TAKE/K25 LAZY-NEW); NEW-code. Micro.
- U5 backext cap >24: untested ("7" dead regardless). Micro.
- U6 L9-full mechanism: 0/37 divergences; needs F3 finder design. → F3.
- U7 text-carrier ties: 067 VOID (needs Huffman lane decode). Minor.
- U8 E05 rep-slot×length: rep1-2 no / rep1-20 yes. → F3.
- U9 E01 hash width: floor 6 measured; 6B-vs-8B mechanism → F3.
- U10 uncovered-E05 terminator: 0 cases in corpus (E00 + spec stand). Minor.
- (VOID record: WC-d/F1-035/038 dist130-transitive (redone WJ); WH-a period-251
  (redone WH-a2); F1-009 cap-oob (redone bx/bx2); 067 Huffman; s5neg impossible.)

## Files (all under tmp/gapf1/)
PREDICTIONS.md (pre-registered) · GAPF1.md (this) · gapf1_enc.c · blkparse.py ·
gen_A_D/E_H/WJ/WJ2/WJ3/WJ4/WJ5.py · f1_common.py · run_f1.py · judge_derived.py ·
waves/inputs/*.bin + manifests · waves/{WA..WH-a2,DERIVED}.txt/json · LOG_*.md ·
FROZEN_A-D.sha256. No commits (per brief).
