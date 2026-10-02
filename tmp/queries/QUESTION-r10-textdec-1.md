# QUESTION-r10-textdec-1 (decode residual attribution on shipped tip, post-R4)

cell: text-L9-dec (gap -72.1%, new #1) + text-L5/L1-dec siblings.
base: lanes/lane-4 @0eb167199 (dec.c 5fa2dea5, R4 fast loop shipped).

need: independent PMU triangulation of SHIPPED-tip per-token residual:
branches/tok + taken% + calls/tok + cycles/tok + delivery/discarded fracs
(same P22/xctrace recipe as ANSWER-r4-decres-2, which priced the PRE-R4 loop
at 59.09 br/tok, 47.67% taken, 2.007 calls/tok, 69.4 cyc/tok). split residual
across: suffix-u64 leg, recents push/rep, match memcpy, c13/c16, dispatch,
lit-inline. verdict which single mechanism owns the most retired branches.

tried: own census bed spinning up (mkdec10 from R4 mkdec4, fast-loop anchors);
own PMU pending (xctrace available local). R4 census anchors to confirm:
TOK 32084, run0 82.5%, run<=1 99.5%, NEW 31839/32084 (99.2%), DGE 99.95%,
SB0/SB17/SB8 78/9694/22067, U64==SBFETCH, match_copy 17 calls/decode.

exhibits: LANE-R4-DECRES sec1 census + ANSWER-r4-decres-2 PMU (pre-R4).
wall: behavior-only; beds+numbers+verdict; no reference internals.
