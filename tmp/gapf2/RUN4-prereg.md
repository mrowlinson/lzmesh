# RUN3 VERDICT + RUN4 PRE-REGISTRATION (before run4)

## Run3 vs P3 (48 pairs, uniq 48/48 with cB=1 cM=2, MOK 48/48; run3-transcript.log)

- P3-MIN9-MID DEAD: MID unique fresh takes at L=3 (r0.0: dlit-3/dtok+1/ddist+1 gain+50;
  r1.0: dlit-3/dtok+1/ddist+1 gain+2). All 6 MID-L03 cells except r0.5 take; r0.5-MID-L03
  NOTAKE lone holdout (dlit0/dtok0). L*MID: r0.0=3, r0.5=5, r1.0=3.
- P3-POS DEAD-ish: END L*: r0.0=5, r0.5=3, r1.0=3. END≈MID within noise. No positional ladder.
- P3-UNIQ DEAD (inverted): unique thresholds FELL to 3-5, not rose. Non-uniqueness was NOT
  inflating takes; run2 pattern stood.
- P3-RICH-SMALL HOLDS trivially: L* in {3,5} everywhere; |Δ|<=2. Richness curve flat at ~3.
- P3-R1SHAPE HOLDS: rep_shape (dtok0+dlit<0) in 3/48 cells (r0.0-MID-L11, r0.5-MID-L11,
  r0.0-D1024-L07) = 6% <20%. Run2-R1 systematic rep-shape was seed artifact. CLOSED.
- P3-COST-MID MIXED: r1.0 clean (L7 take all D; L10 gain 18/16/14 for D256/1024/4096:
  -4B over sb5→9 ≈ -1/sb, sign+mag roughly P3); r0.0 chaotic (gains +74/-13/+3/-16:
  Huffman churn in incompressible carrier swamps distance cost). Cost slope measurable
  ONLY in compressible carriers. Partial.
- P3-MOK HOLDS: 48/48.

## Reframe: candidate literal-cost theory (resolves S3.9c tension)

S3.9c (allowed, 02 S3.9c) says fresh min useful = 9 with sharp step. Run3 takes unique
fresh-3. Both can hold iff take decision = match_cost(D) vs literal_cost(candidate bytes
under current tables). Run3 U = alpha-256 random → ~8 bits/byte as literals → even a
3-byte match (token+dist ≈ 2-4B) wins. S3.9c probe texture (unknown, forbidden to check)
plausibly compressible bytes → literals cheap → L*≈9. Ladder variable = CANDIDATE
TEXTURE (literal cost), not context richness, not position.
Predicts: compressible-candidate L* >> random-candidate L* in SAME context.

## Run4 matrix (25 pairs, MID pos, D=2048 unless noted, N=8192)

A. Texture sweep in text context (r=1.0): T in {RAND, TEXTuniq}.
   RAND L {3,5,7,9,11,14} (6, replicate run3). TEXTuniq L {5,7,9,11,14} (5; L3 excluded:
   no 3-gram unique in text context — pre-stated exclusion, else NONUNIQ-confound).
   TEXTuniq U: text-pool slices, uniqueness enforced (regen ≤40 tries across pool offsets).
B. RAND context-independence: r {0.0,0.5} x L {3,7,14} MID (6).
C. TEXTuniq robustness: r=0.5 x L {7,11} MID (2).
D. Level control: RAND MID L {3,7} x level {E00,E01,E09} in r=1.0 (6). E00 predicts NOTAKE
   all (S5.7c literals-only) = discriminator positive control. If E00 takes → disc broken.

## Run4 predictions (P4)

- P4-RAND: take all 12 RAND-E05 cells incl every L3 (dlit=-L,dtok+1,ddist+1). Gain r1.0:
  L3 +1..+3, slope +1.0..+1.5/L. Context-independence: same pattern r0/0.5/1.
- P4-TEXT: L5 NOTAKE (dlit 0±2, dtok0); L7 BORDERLINE (take or rep-shape, gain<=+3);
  L9+ TAKE with gains <= RAND gains at same L minus ≥2B (cheap literals save less).
  TEXT L* in {7,9,11}. If TEXT-L5 takes with fresh shape → texture theory DEAD.
- P4-E00: 2/2 NOTAKE (dlit0/dtok0). E01: takes at L7, L3 borderline (fast path, rep0-2B
  check + single hash per S5.7c → less lazy, threshold same-or-lower). E09: same as E05
  ±1 cell (more search, same economics).
- P4-MOK: 25/25.

Verdict rule final: LADDER-CLOSED(texture) iff P4-TEXT holds + P4-RAND holds + P4-E00 holds:
single formula L*(cl,D) with cl = candidate literal cost. Else NARROWED.
