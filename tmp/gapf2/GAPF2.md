# GAPF2 — context-ladder probe verdict

Verdict: NARROWED (richness ladder dead) + UNIFIED ALTERNATIVE (flat floor + artifact ladder).
170 valid pairs (340 enc + 340 dec), MOK 170/170, uniq-verified 86/86 (runs 3-5).
Style: terse fragments. Wall: zero forbidden contacts. No commits.

## Formula (replaces H0 richness curve)

L*_fresh(unique, E05/E09, MID/END, any r, either texture) = 3.
Take(L) = [L>=3] with footer signature dlit=-L, dtok=+1, ddist=+1.
Level gate: E00 never; E01 L* in (3,7]; E05/E09 = 3.
Gain-proxy artifact ladder (explains 7/9/14): L*_reported(cutoff c) on r1-RAND-E05 gains
{L2:0,L3:+2,L4:+4,L5:+3,L6:+9,L7:+10,L8:+12,L9:+15,L11:+19,L14:+19}:
c=+3→5, c=+8→6, c=+12→8/9, c=+15→9, c=+19→11+. Cutoff picks number, not behavior.
Cost slope (compressible carriers only): d(gain)/d(sb) ≈ -1 B/bit over sb 5..9
(r1-L10: 18/16/14 B at D256/1024/4096; run3-transcript.log F3C-r1.0-*).
Incompressible carriers: slope unmeasurable (churn ±70B, e.g. F4-RAND-r0.0-L07 gain+71).

## Evidence lines (pred vs meas + bytes + transcript)

- F0 floor E05: pred L2 NOTAKE. Meas 2/2 NOTAKE (r0: lenB4798/M4795 gain+3 dlit+3/dtok-1
  cascade-not-take; r1: 441/441 gain0 dlit0). run5-transcript.log F5-L02-*-E05.
- F0 floor E01/E09: pred NOTAKE. Meas 2/2 NOTAKE (E01 429/423 gain+6 dlit0; E09 445/441
  gain+4 dlit0). run5 F5-L02-r1-E01/E09.
- H0 richness 9→14: pred L* 9,9,10,11,13,14. Meas (run2 take_lit) 5,none-fresh(rep),3,3,3,5.
  H0 dead all rungs. run2-transcript.log F2-R0..R5.
- P3-MIN9-MID: pred 9±1. Meas L*MID 3,5,3 (r0,r05,r1). Dead. run3 F3-r*-MID-L*.
- P3-POS: pred END<MID. Meas END 5,3,3 vs MID 3,5,3. Dead (within noise). run3.
- P3-UNIQ: pred unique>=nonunique. Meas unique 3-5 < run2 3-5 equal-or-lower. Dead-inverted.
- P3-RICH-SMALL: pred |Δ|<=2. Meas holds trivially ({3,5}). run3.
- P3-R1SHAPE: pred rep<20%. Meas 3/48=6%. Holds. run3 (r0-MID-L11, r05-MID-L11, r0-D1024-L07).
- P4-RAND: pred take 12/12 incl L3. Meas 12/12 (r1: 444/442 L3 gain+2 dlit-3; r0-L03 lone
  NOTAKE run4 but take run3 — seed-flip at boundary). run4 F4-RAND-*.
- P4-TEXT: pred L5 NOTAKE, L*7..11. Meas TEXT-L05 TAKE (449/442 gain+7 dlit-5/dtok+1).
  Dead. All 7 TEXTuniq take. run4 F4-TEXT-*.
- P4-E00 keystone: pred 2/2 NOTAKE. Meas 2/2 NOTAKE (L03 4413/4376 gain+37 dlit0;
  L07 4404/4393 gain+11 dlit0) → gain-without-take proven. run4 F4-RAND-E00-*.
- Inverse: take-with-negative-gain: r0.5-L03 take gain-14 (run4); r0.0-L14 take gain-7
  (run4). Both error directions of gain-proxy demonstrated.
- P5-E01DD: pred ddist+1 (cascade theory). Meas ddist=2 replicates r1 2/2 (run4 + F5-E01DD-a
  450/439 gain+11 dlit-7/dtok+1/ddist+2). Systematic → downstream rep→fresh flip model. run5.
- P5-REP14: pred fresh ≥2/3. Meas 1/3 fresh (F5-REP14-b TEXT take; -a rep dlit-11/dtok0;
  -c L13 take-flagged but dtok0/ddist0 rep-shape). Cascade class systematic at
  r0.5/L13-14/RAND (3/3 with run4). run5 F5-REP14-*.
- P5-GAINCAL: pred L4 +2..+5, L6 +5..+9, L8 +8..+12. Meas +4,+9,+12. Holds. run5 F5-GAIN-*.
- E01 level: L3 NOTAKE (433/429 gain+4 dlit0), L7 TAKE (456/443 gain+13 dlit-7).
  run4 F4-RAND-E01-*. E09: takes L3+L7 like E05. run4 F4-RAND-E09-*.
- Cost-MID r1: holds sign+mag (above). Cost r0: chaotic, slope void there. run3 F3C-*.
- MOK: 170/170 (84+48+25+13 per-log census, zero mok=False). Walk single-comp-block
  throughout; footer C1-C12 readable every cell (logged fB/fM in cells{2,3,4,5}.jsonl).
- Run1: VOID-CONFOUND (66 pairs discarded for takes; ERRATUM-run1.md). MOK 66/66 retained
  as decode datum only.

## What closed, what narrowed

- CLOSED: rep-shape rate (6%, seed/cascade artifact, run2-R1 explained); E00 discriminator
  control; L2 floor (0/4 takes all levels); gain-cutoff→L* map (artifact ladder quantified);
  position independence (END≈MID); texture independence (RAND≈TEXT); cost slope in
  compressible carriers (-1B/sb).
- NARROWED (not single richness curve): CR-146/179/267-class numbers 3/7/14 re-explained as
  3=true floor + 7/9/14=gain-cutoff artifacts. Cannot certify closure of those CRs (bodies
  forbidden); owner lane should re-probe them with footer-delta discriminator.
- S3.9c-min9 tension: recorded, not buried. Reconciliation = method hypothesis (gain-proxy
  cutoff +12..15 manufactures 9). Direct test available to owner lane: re-run G1.MINMATCH9
  construction with footer reads.

## Unresolved list

- U1: r0.5/L13-14/RAND rep-shape mechanism (downstream-cascade vs merged-lengthen). Needs
  tokdump (GAP-07-B2 tooling). Bounded: affects L≥13 mixed-carrier only; L*≈3 finding rests
  on 40+ clean-signature short-L cells.
- U2: E01 ddist=2 systematic (downstream-flip model unconfirmed at token level). Same tooling.
- U3: E01 r0.0-L07 gain+194 NOTAKE (largest churn observed; mode-flip suspected, unproven).
- U4: r0.0-L03 seed-flip (take run3, NOTAKE run4) — boundary stochasticity at L=3, r0 only.
  Needs seed census (N≥20) for take-probability at (r0,L3).
- U5: D>4096 cost slope (N=8192 caps D; needs N≥32K inputs; multi-block confound then).
- U6: S3.9c direct replication (needs G1.MINMATCH9 construction; forbidden to this lane).

## Files (all under tmp/gapf2/)

PREDICTIONS.md (pre-run deck) + ERRATUM-run1.md + RUN3/4/5-prereg.md (pre-regs);
probe.py/2/3/4.py (own dlopen harness + own block parser); run{,2,3,4,5}-transcript.log;
cells{,2,3,4,5}.jsonl (per-cell bytes+footers+MOK). No commits per brief.
