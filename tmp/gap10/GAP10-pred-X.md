# GAP-10 EXTENSION DECK (committed before extension probes run)
Reason: W1 as-designed MISS-heavy by construction. Evidence: L0 (no matcher) diverges
identically to L1/L5/L9; nblk=(1,1) all 24 cells (budget 16384 covers everything <16K).
Single-block PX first-block compare cannot see steps: block spans whole input, +1B flips
header+tail trivially. Original W1 verdict: observable VOID (not theory refuted).

## W1X size-ladder (9 cells). Observable: d[i]=len[i+1]-len[i] over sizes S-4..S+4, seeds 1..6.
Meas per seed: argmax|d| == S-boundary ? STEP-HIT : FLAT. Cell meas: HIT-majority (>=4/6) ?
"STEP" : "FLAT". Isolates matcher via L0 control (table-noise baseline).
| cell | S | level | PRED |
| W1X-1 | 2047 | L0 | FLAT (no matcher; table noise uniform) |
| W1X-2 | 2047 | L5 | STEP (15->16 flips parse) |
| W1X-3 | 2047 | L9 | STEP |
| W1X-4 | 4095 | L0 | FLAT |
| W1X-5 | 4095 | L5 | STEP (16->17) |
| W1X-6 | 4095 | L9 | STEP |
| W1X-7 | 8191 | L0 | FLAT |
| W1X-8 | 8191 | L5 | FLAT (clamp 18->18; L0-like) |
| W1X-9 | 8191 | L9 | STEP (18->19) |
Content: M60 (same forcer).

## W1Y forcing survey (6 cells). New gens R4/R8 = xorshift%4/%8 (match-dense short-match).
Meas: nblk at (content,N,L5). PRED: R4 MULTI iff N>=12288; R8 SINGLE always.
| W1Y-1 | R4 | 10240 | SINGLE |
| W1Y-2 | R4 | 12288 | MULTI |
| W1Y-3 | R4 | 14336 | MULTI |
| W1Y-4 | R8 | 10240 | SINGLE |
| W1Y-5 | R8 | 12288 | SINGLE |
| W1Y-6 | R8 | 14336 | SINGLE |

## W1Z conditional PX rerun (3 cells). Run IFF W1Y yields MULTI carrier with blk1 raw < 8183.
Carrier TBD from Y (else VOID). Preds restate clamp discriminator at 8191.
| W1Z-1 | TBD | L1 | 8190/8191 | AGREE (clamp) or VOID |
| W1Z-2 | TBD | L5 | 8190/8191 | AGREE (clamp) or VOID |
| W1Z-3 | TBD | L9 | 8190/8191 | DIVERGE (18->19) or VOID |

## W2X unclamped-step positive controls (6 cells). Multi-block scale, PX, T s3.
Proves W2 AGREEs non-trivial (observable CAN fire when hb differs).
| W2X-1 | L9 | 16382/16383 | DIVERGE (18->19) |
| W2X-2 | L9 | 32766/32767 | DIVERGE (19->20) |
| W2X-3 | L9 | 65534/65535 | DIVERGE (20->21) |
| W2X-4 | L5 | 16382/16383 | AGREE (clamp 18) |
| W2X-5 | L5 | 32766/32767 | AGREE (clamp 18) |
| W2X-6 | L5 | 65534/65535 | AGREE (clamp 18) |
Total extension: 24 cells. Grand total 78.
