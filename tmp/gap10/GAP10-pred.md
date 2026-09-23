# GAP-10 PREDICTIONS DECK — OF-08 hash_bits residual W1+W2+W3
Committed BEFORE any probe runs. Falsifiable per-cell. Terse fragments.
Date: 2026-09-17. Leg: host27 /usr/lib/libcompression.dylib ONLY (single-build; XBLD3 rows cover breadth).

## Formula under test (S5.7.d, allowed read)
hash_bits = floor(log2(size+1)) + 5; clamp 18 (L1/L5), 21 (L9). L0: no matcher.
Steps (size where hb increments) at size = 2^k - 1:
2047 (15->16), 4095 (16->17), 8191 (17->18), 16383 (18->19), 32767, 65535, 131071, 262143, 524287, 1048576-1...

## Content gens (python driver, deterministic seeds)
T: synthetic text (~60 distinct sentences cycled w/ seeded word jitter). Match-rich.
P64: period-64 bytes (i%64 ^ 0xA5). Match-rich, trivially parseable.
M60: first 60% xorshift32(seed) full-byte (incompressible), last 40% T. Multi-block forcer <16K.
M80: same, 80/20 split. Robustness variant.
R: 'A' run. Degenerate control.

## Compare modes
PX(A,B,L): encode full F len B + prefix P len A (same leading bytes); AGREE iff first-block bytes identical (parser walk). Catches split-move + parse-diff.
SB(N,a,b): same input len N at levels a,b; AGREE iff full outputs byte-identical.
SZ(N): sizes + block counts at L5/L9; delta = len(L9)-len(L5).

## W1 sub-16K L1/L5 step observability (24 cells). Steps: 2047/4095/8191.
Theory: table-oversize -> single-block AGREE; forced-multi-block M60 -> mask-change collisions flip tail matches -> DIV except clamped.
| cell | mode | content | level | sizes | PRED |
| W1-01 | PX | M60 s1 | L0 | 2046/2047 | AGREE (no matcher) |
| W1-02 | PX | M60 s1 | L1 | 2046/2047 | DIV (15->16) |
| W1-03 | PX | M60 s1 | L5 | 2046/2047 | DIV (15->16) |
| W1-04 | PX | M60 s1 | L9 | 2046/2047 | DIV (15->16) |
| W1-05 | PX | M60 s1 | L0 | 4094/4095 | AGREE |
| W1-06 | PX | M60 s1 | L1 | 4094/4095 | DIV (16->17) |
| W1-07 | PX | M60 s1 | L5 | 4094/4095 | DIV (16->17) |
| W1-08 | PX | M60 s1 | L9 | 4094/4095 | DIV (16->17) |
| W1-09 | PX | M60 s1 | L0 | 8190/8191 | AGREE |
| W1-10 | PX | M60 s1 | L1 | 8190/8191 | AGREE (clamp 18->18) |
| W1-11 | PX | M60 s1 | L5 | 8190/8191 | AGREE (clamp 18->18) |
| W1-12 | PX | M60 s1 | L9 | 8190/8191 | DIV (18->19) |
| W1-13 | PX | M60 s1 | L5 | 2039/2046 | AGREE (no-step ctrl) |
| W1-14 | PX | M60 s1 | L9 | 2039/2046 | AGREE (no-step ctrl) |
| W1-15 | PX | M60 s1 | L5 | 4087/4094 | AGREE (no-step ctrl) |
| W1-16 | PX | M60 s1 | L9 | 4087/4094 | AGREE (no-step ctrl) |
| W1-17 | PX | M60 s1 | L5 | 8183/8190 | AGREE (no-step ctrl) |
| W1-18 | PX | M60 s1 | L9 | 8183/8190 | AGREE (no-step ctrl) |
| W1-19 | PX | T s1 | L9 | 2046/2047 | AGREE (single-block trivially unobservable) |
| W1-20 | PX | T s1 | L9 | 4094/4095 | AGREE (single-block trivially unobservable) |
| W1-21 | PX | T s1 | L9 | 8190/8191 | AGREE (single-block trivially unobservable) |
| W1-22 | PX | M80 s2 | L5 | 2046/2047 | DIV (forcing robust) |
| W1-23 | PX | M80 s2 | L5 | 4094/4095 | DIV (forcing robust) |
| W1-24 | PX | M80 s2 | L5 | 8190/8191 | AGREE (clamp holds) |

## W2 clamp-21 upside (20 cells). L9 steps >=131071 must NOT fire (clamped 21).
| W2-01 | PX | T s3 | L9 | 131070/131071 | AGREE (clamp 21->21) |
| W2-02 | PX | T s3 | L9 | 262142/262143 | AGREE |
| W2-03 | PX | T s3 | L9 | 524286/524287 | AGREE |
| W2-04 | PX | T s3 | L9 | 1048574/1048575 | AGREE |
| W2-05 | PX | T s3 | L9 | 2097150/2097151 | AGREE |
| W2-06 | PX | T s3 | L9 | 131007/131070 | AGREE (ctrl) |
| W2-07 | PX | T s3 | L9 | 262079/262142 | AGREE (ctrl) |
| W2-08 | PX | T s3 | L9 | 524223/524286 | AGREE (ctrl) |
| W2-09 | PX | T s3 | L9 | 1048511/1048574 | AGREE (ctrl) |
| W2-10 | PX | T s3 | L9 | 2097087/2097150 | AGREE (ctrl) |
| W2-11 | SB | T s3 | L5/L9 | 1024 | AGREE (pre-onset) |
| W2-12 | SB | T s3 | L5/L9 | 16384 | DIV (past 1st block ~9503) |
| W2-13 | SB | T s3 | L5/L9 | 65536 | DIV |
| W2-14 | SB | T s3 | L5/L9 | 1048576 | DIV |
| W2-15 | SB | T s3 | L5/L9 | 4194304 | DIV |
| W2-16 | SB | P64 s0 | L5/L9 | 1024 | AGREE (trivial parse) |
| W2-17 | SB | P64 s0 | L5/L9 | 16384 | AGREE |
| W2-18 | SB | P64 s0 | L5/L9 | 65536 | AGREE |
| W2-19 | SB | P64 s0 | L5/L9 | 1048576 | AGREE |
| W2-20 | SB | P64 s0 | L5/L9 | 4194304 | AGREE |

## W3 +16384-cause + growth mechanism (10 cells).
NULL hypothesis: no exact +16384 step in delta curve; delta<=0 monotone-widening (L9 >= L5 effort).
| W3-01 | SZ | T s3 | L5/L9 | 16384 | delta<=0, small (|d|<2000) |
| W3-02 | SZ | T s3 | L5/L9 | 65536 | delta<=0 |
| W3-03 | SZ | T s3 | L5/L9 | 262144 | delta<=0 |
| W3-04 | SZ | T s3 | L5/L9 | 1048576 | delta<=0 |
| W3-05 | SZ | T s3 | L5/L9 | 4194304 | delta<=0 |
| W3-06 | SB | T s3 | L5/L9 | 8192 | AGREE (single block, same hb18, +1-search rarely flips text) |
| W3-07 | SB | T s3 | L5/L9 | 32768 | DIV |
| W3-08 | LLDB | T s3 first-div size from W3-06/07 bisection | L5/L9 | TBD<=32768 | artifact: dispatch addr+alg regs captured; first-div block idx via parser; scratch-pre/post diff nonempty iff explicit-scratch path used |
| W3-09 | LLDB | same input, explicit-scratch dumps L5 vs L9 | L5/L9 | same | artifact: scratch-post diff extent recorded; verdict: lazy-state differs (diff>0) or identical (diff==0 -> divergence is parse-read-only?) |
| W3-10 | VERDICT | delta curve W3-01..05 + block-count attribution | — | — | PRED: NO clean +16384 step; mechanism = per-block parse diff, not block-count diff (same block counts L5/L9 at each N) |

Total: 54 cells. Decode+MOK every encode. Claim format: pred=meas + bytes + transcript line.
