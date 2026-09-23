# GAP-10 EXTENSION DECK 2 (committed before ext2 probes run)
Context: T ultra-repetitive (single block to ~300K; first multi at ~524K w/ stable blk1
sha 17fe268f). R8 gives blk1raw=9579 (matches ~9.5K figure). L5/L9 DIV already at N=1024.
Delta curve +3/-6/-8/-14/+62: no +16384; nblk equal all N.

## W2b R8 clamped steps (6 cells). PX, R8 s3, L9. Multi-block expected (nblk>=2).
| W2b-1 | 131070/131071 | AGREE (clamp 21) |
| W2b-2 | 262142/262143 | AGREE |
| W2b-3 | 524286/524287 | AGREE |
| W2b-4 | 131007/131070 | AGREE (ctrl) |
| W2b-5 | 262079/262142 | AGREE (ctrl) |
| W2b-6 | 524223/524286 | AGREE (ctrl) |

## W2Xb R8 unclamped positive controls (6 cells). PX, R8 s3.
| W2Xb-1 | L9 | 16382/16383 | DIVERGE (18->19) |
| W2Xb-2 | L9 | 32766/32767 | DIVERGE (19->20) |
| W2Xb-3 | L9 | 65534/65535 | DIVERGE (20->21) |
| W2Xb-4 | L5 | 16382/16383 | AGREE (clamp 18) |
| W2Xb-5 | L5 | 32766/32767 | AGREE (clamp 18) |
| W2Xb-6 | L5 | 65534/65535 | AGREE (clamp 18) |

## W1Yb carrier hunt @8191 (6 cells). Need MULTI + blk1raw<8183 for W1Z.
Meas: (nblk, blk1raw). R8 anchor: SINGLE expected (blk1 9579 covers all).
| W1Yb-1 | R8 @8191 | SINGLE, blk1=8191 |
| W1Yb-2 | R12 @8191 | MULTI, blk1<8183 |
| W1Yb-3 | R16 @8191 | MULTI, blk1<8183 |
| W1Yb-4 | R24 @8191 | MULTI-or-RAW (either accepted as stated range) |
| W1Yb-5 | R32 @8191 | SINGLE |
| W1Yb-6 | R12 @14336 | MULTI (anchor) |

## W1Xb ladder sensitivity (4 cells). Ladder must fire where PX fires (validates W1X FLATs).
| W1Xb-1 | R8 | 16383 | L9 | STEP |
| W1Xb-2 | R8 | 16383 | L5 | FLAT |
| W1Xb-3 | R8 | 131071 | L9 | FLAT (clamp) |
| W1Xb-4 | T | 16383 | L9 | STEP (single-block ladder still sees matcher flip) |

## W3X onset bisection (4 cells). SB T s3 L5/L9. Onset known <=1024 (W2-11 DIV).
| W3X-1 | 2048 | DIVERGE |
| W3X-2 | 512 | DIVERGE |
| W3X-3 | 256 | AGREE |
| W3X-4 | 128 | AGREE |
Predicted onset window: (256, 512].

## W1Z (conditional, instantiate iff W1Yb yields carrier; preds fixed now)
| W1Z-1 | carrier | L1 | 8190/8191 | AGREE (clamp) or VOID |
| W1Z-2 | carrier | L5 | 8190/8191 | AGREE (clamp) or VOID |
| W1Z-3 | carrier | L9 | 8190/8191 | DIVERGE (18->19) or VOID |
Firm ext2 total: 26 cells. Grand total 104 + 3 conditional.
