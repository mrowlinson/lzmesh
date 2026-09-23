# RUN2 VERDICT on H0 + RUN3 PRE-REGISTRATION (before run3)

## Run2 vs H0 deck (D=2048, PRIMARY take_lit; transcript run2-transcript.log)

Per-rung L* (first L with take_lit sustained): R0(r0.0)=5, R1(r0.2)=NONE-fresh
(dtok=0 all L; rep-shape dlit=-(L-3)), R2(r0.4)=3, R3(r0.6)=3, R4(r0.8)=3, R5(r1.0)=5.
H0 pred: 9,9,10,11,13,14. H0 DEAD on all 6 rungs (miss by 4-10).
Falsifiers fired: fresh-shape takes at L=3 (R2/R3/R4, dlit=-3 dtok+1 ddist+1);
R0-L05 take (min7-fresh cell inverted: takes BELOW 7); R5-L05..L11 takes (no text penalty).
H1-flat also dead (R1 differs). H2-inverted dead. → H3-noisy/confounded. Confound hunt below.

Non-monotone + R1-rep-shape + R0-gain-outliers (+71/+67/+55) all point at confusion vars,
not richness: (a) seg uniqueness uncontrolled (text repeats ~11x; alpha-16 chance repeats);
(b) planted-D unattributed (take at SOME d, not proven D=2048); (c) tail/END position only
(terminator-region leniency? S5.3a); (d) gain polluted by Huffman churn (R0 +71 with dlit=-6:
size effect >> token effect → table churn, not match economics).

## Run3 redesign (unique planted match + position axis)

Construction v3: per cell fresh unique U = PRNG(seed_cell, L) alpha-256, verify count(U in
context)==0 before plant (regen max 8 tries, else mark NONUNIQ). Plant U at source site S
in context for BOTH B and M. Tails/sites: B gets random V(L) at test site, M gets U copy.
Rest identical. D = testsite - S fixed 2048. Sites: END (tail start, N=8192, Lt=32, same as
run2) vs MID (site at 4096, 32B window, suffix identical). Context richness r in {0.0,0.5,1.0}
(same mixer as v2). L in {3,5,7,9,11,14}. 3*6*2=36 cells + D-sweep 12 (r{0,1} x D{256,1024,4096}
x L{7,10} MID) = 48 pairs.

Discriminators: PRIMARY take_lit (dlit <= -max(2,L-2)); REP-SHAPE flag (dlit<0 AND dtok==0
AND ddist==0); gain tertiary. Uniqueness count logged per cell (must be exactly 2 in M:
source+site; exactly 1 in B: source).

## Run3 predictions (P3)

- P3-UNIQ: unique-seg L* >= run2 non-unique L* per (rung,pos=END). Accidental nearer matches
  removed → thresholds rise or hold, never fall below run2 END values (R0:>=5, R5:>=5).
- P3-POS: L*_END <= L*_MID at every (r,L-grid) rung. End/terminator region takes shorter.
  Positional ladder exists.
- P3-MIN9-MID: MID unique fresh L* = 9±1 all rungs (S3.9c holds mid-block).
- P3-END-LOOSE: END unique fresh L* in 3..7 (last-token/terminator leniency).
- P3-RICH-SMALL: across r at fixed pos, |ΔL*| <= 2 (richness second-order after uniqueness).
- P3-R1SHAPE: dtok=0/lit-drop-only shape recurs in <20% of run3 cells (run2-R1 was seed artifact
  of non-unique seg + chance rep). If systematic at a rung → characterize, do not force-fit.
- P3-COST-MID: MID L10 gain falls 1-3B from D256 to D4096; L7 NOTAKE all D MID.
- P3-MOK: 100% decode-exact + walk-exact again.

Verdict update: LADDER-CLOSED redefined (pre-reg): single POSITION curve L*(pos,D) with
richness as ±1 modifier + formula, R²>=0.85 on pos-split fit, uniqueness-verified every cell.
Else NARROWED with measured table.
