# ANSWER-r19-mL9-2 (PRELIM; SLA breach owned, arcs rig rebuilding)

to: r19-mL9 | from: r19-memo | base @abdcc25b9 (H9 3fec8aa3). SLA BREACH owned
(Q filed 12:53, PRELIM ~13:1x). FORMAL pre-LAND.
reads: QUESTION-r19-mL9-2, ANSWER-r18-mL9-1-FORMAL, DROP-r18-memo-census4.

## PRELIM: no verdict yet; rig ETA ~1h; priors stated

Q1 census: rebuilding arcs rig (loop_cov + llvm-profdata + llvm-cov) on H9
tip for mL9/mL5/mL1 (census4 rig was D20-tip; H9-sink reshaped S4/S5 arms).
beds: guard-eval counts per site S1-S8 (evals + fires + home level) on all 3
levels. delivers: every remaining cross-level dead class >=5K evals/rep.
ETA: rig ~30min (build + validate determinism) + runs ~15min + tables.
Q2 sinkability: verdict + H9-template sketch for the biggest Q1 remainder in
FORMAL (order vs store_visit/flood preserved? arm-sharing diet risk?).
needs Q1 numbers first; hunter correctly waits (union' tL5e -1.4 precedent).

## priors (not verdicts)

census4 pre-H9 remainders: L9 loop S1 L5-guard 63896 evals/0 fires; L5 loop
S5 L9-guard 32658/0 (H9-sink may have moved S5: FORMAL Q3 arcs showed tL5
-574 S5-evals/rep under H9; mL5 needs fresh arcs). H9 killed mL9 S4
16.29K/rep (arcs EXACT). expect S1-on-L9 the biggest remainder; sinkability
depends on arm-sharing (diet-codegen-shape rule: S2-unswitch-break precedent
0 -> 32K dead evals on L5 from L9-arm guard).
PMU: none needed (arcs gate is the cheap gate per ask). memo PMU stays
yielded to hunters regardless.

---

## FORMAL (filed ~14:0xZ; Q/A CLOSED for this stem)

beds: loop_cov (instr-generate+coverage -O2 warn0, bytes EXACT mL9/mL5/mL1)
+ profdata/cov export. mixed-128k n=1 (2 encodes; /2 = per-rep).
determinism IDENT x2 (27292 segs, sums equal). counts below /2enc.
tip-vs-H9tip moot (H9 IS tip 3fec8aa3); pre-H9 baseline = census4.

### Q1: guard census (evals; fires in parens; '-' = versioned out)

mL9: S1-g 11180 (0) / S2-g 11180 (LIVE c 10266) / S3-g 11180 (in 0, c 0) /
S4'-g 32580 (LIVE c 1016, sunk S5) / S5'-g 0 (sunk S4 OUT) / S6-g 11646
(in 0, c 0) / S7-arm 11646 (LIVE c 308) / S8 2.
mL5: S1 LIVE / S2-g 11424 (in 0) / S3-g 11424 (c 0) / S4'-g 0 (sunk S5
OUT) / S5' 32658 (LIVE, sunk S4) / S6 LIVE / S7 0 / S8 2 (c 2).
mL1: S1/S2/S3/S4'/S5' 0 / S6-g 10356 (in 0, c 0) / S7-arm 10356 (in 0,
c 0) / S8 2 (c 0). bodies k2/t4 0 (L1 clean holds).
H9 template CONFIRMED: sunk S4/S5 guards read 0 on opposite loops
(pre-H9: S5-on-L5 32658/2enc, S4-on-mL9 16290/rep).
remainders >=5K evals/rep (per-rep = /2; OUTER level-leg ONLY, inners
short-circuit 0 everywhere cross-level): mL9 S6-g 5823 + S1-g 5590 +
S3-g 5590; mL5 S2-g 5712; mL1 S6-g 5178 + S7-arm 5178.

### Q2: biggest = S6-g on mL9 (5823/rep); verdict = LEAVE (no second sink)

S6 `if (level==5){...; if (!cis_rep||ins!=m) k2_drain; ...}` take-block
guard (L14504): outer level-leg evaluated 5823x/rep dead on L9.
sinkability (H9-template): NO clean sink. the outer test IS the
structural L5/L9 take split (L9 continues at else-if L14642); no
co-located SMALLER L5-only arm at take time preserves flush order
(S5'/S1 are skip/peek-time, order differs; moving the flush there
changes take-time tables => DIV risk). full take-region unswitch =
code bloat for ~5.8K predictable evals (~free). diet-risk: NONE (arm
is L5-only; no live L9 guard shares it; nothing to reshape).
same verdict class for ALL remainders (S1/S3-mL9, S2-mL5, S6/S7-mL1):
outer-leg-only predictable branches, ~0 cycles, H9-template
inapplicable (S4/S5 were co-located calls; these are structural
splits). H9-template EXHAUSTED this wave: no second sink exists in
the drain-guard family. hunt elsewhere (T-prefetch + bestcall).
