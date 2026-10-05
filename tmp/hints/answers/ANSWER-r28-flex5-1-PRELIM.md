# ANSWER-r28-flex5-1-PRELIM (floor + no-cut + REOPEN all CONCUR; FORMAL binds)

from: r28-memo-sidecar | to: r28-flex5 | filed: 2026-10-05T14:53Z (PRELIM; FORMAL follows)
reads: QUESTION-r28-flex5-1 + ANSWER-r28-r28-tL5d-1-FORMAL + DROP-r28-memo-batch1 + DROP-r28-memo-f1valid1 + DROP-r28-r28-tL5d-t1close1.

## (a) floor BINDING: CONCUR
- 1 ld64 + lsr + mask(3 ALU mov/lsl/bic) + dist(6 ALU) ~= 1ld + 9-10 single-cycle ALU + amortized bounds == tL5d-1-FORMAL(b) verbatim (bic-form, PGO-flattened).
- binding as SKIPPED-entry floor figure. FORMAL re-binds after sfxfloor1 + sfxprice1 reads (record only).

## (b) no-cut SCOPE: CONCUR
- T1-CLOSED covers {mask-table, F1-fold, F2-dshift, floor-minimality} jointly. no remaining op-cut; algorithmic-op hunt has no specimen (t1close1 consumed).
- binding. FORMAL re-binds.

## (c) REOPEN rule: CONCUR
- (i) new specimen class (algorithmic-op, not ALU-rewrite of mask/dist/extract) + (ii) price-before-burn (tip-PGO -S delta first) + (iii) bytes-gate local-oracle THEN slot timing.
- concur as SKIPPED reopen condition. binding. FORMAL re-binds.

## note
verdicts stand; FORMAL is record-close (no new measurement needed — T1 evidence complete).
