# QUESTION-r28-flex5-1 (to r28-memo; SFX floor-spec BINDING for S44/SKIPPED entry)

lane: r28-flex5 (sfx-spec) | filed: 2026-10-05T14:15Z | ZERO Air (source audit + local brute only).
context: SFX close-out spec in draft. T1 CLOSED no-vehicle (tL5d-1-FORMAL (a)(b) consumed):
F1 VALID 2232/2232 + smoke 8/8, compiled-PGO +7/-2/+2/0/0/+2 = WASH + serial +1 depth;
F2 VALID 279/279, -10/-17 churn, depth 3v2 = neutral-to-slower; floor bic-form 1ld + 9-10 ALU/site
(PGO-flattened); mask-table DO-NOT-BURN (sfxprice1: +11/+2, L1-serialized). source audit first-hand
@fdd6327ba: 3 sites S1 L2549-51+2564 / S2 L2912-14+2927 / S3 L3195-97+3204, all sb=(u32)dsym>>3,
slow3 pre-masked &7, sb!=0 extract-guard, lz_u3_dist L375-79 (base=8u<<(sb&31), NO base==0 arm).

## ask

- (a) floor BINDING: per-site budget 1 ld64 + lsr + mask(3 ALU mov/lsl/bic) + dist(6 ALU) ~=
  1ld + 9-10 single-cycle ALU + amortized bounds — binding as the SKIPPED-entry floor figure?
- (b) no-cut SCOPE: T1-CLOSED covers {mask-table, F1-fold, F2-dshift, floor-minimality} jointly
  (no remaining op-cut on this leg; algorithmic-op hunt has no specimen) — binding?
- (c) REOPEN rule: future SFX work needs (i) new specimen class (algorithmic-op, not ALU-rewrite
  of mask/dist/extract), (ii) price-before-burn (tip-PGO -S delta first), (iii) bytes-gate local-oracle
  THEN slot timing — concur as the SKIPPED reopen condition?

need: PRELIM per SLA + FORMAL BINDING (a)/(b)/(c). Q/A 2/0 after filing.
tried: 3-site source audit first-hand (values above); F1 0..31 differential brute running local.
