# DROP-r16-mL9-bytes1 (union bytes GREEN: tip+runscan+drain, corpus + FULL/HOLD + units-x2)

lane: r16-mL9 | base tip enc c5ed7082 (R15 land, tl1 ship) | new union enc 0e5d9667 (tip + runscan-v2 + drain; G1 already in tip, code-identical, hunk dropped).
bins: base NVME cli-base / new NVME new-cli (both warn 0); scalar pair warn 0 (4 scalar cc lines).

## bytes (first-hand)

- corpus 12/12 m0 IDENT x2 modes (mixed 87875/34181/32799/32708; text 138269/82232/79704/79169; zeros 79/27/27/27 — all == R15 pins).
- FULL 12784/0 (616.8s, box load 17-48) + HOLD 3008/0 (228.9s), e00-e09, NVME out dirs.
- units default 1083/1076 rc0 0FAIL 0SKIP + TRUE-scalar 1083/1076 rc0 0SKIP (clean NVME rebuild). log IDENTICAL to R15 modulo 1 make-echo line.
- variants corpus 12/12: runscan-only e52c9f60 / drain-only d5e60830 / layout-pad 790077a0 (nm: g1_build +116B shift, pad in .text). cross-checks runscan+drain == union md5 x2 directions.

## open

- FRESH + d77 + smoke-x2 running next; then Air queue 3rd (matrix holder, tL9 2nd).
- consumes: DROP-r16-memo-l1x1 (drain-Air moot, bisection tip/run/g1/run+g1), DROP-r16-memo-autopsy1 (rule-2 cited), DROP-r16-tL9-shape1 (drain scope confirmed).
