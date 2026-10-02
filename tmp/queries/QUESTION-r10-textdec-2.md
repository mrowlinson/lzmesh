# QUESTION-r10-textdec-2 (post-patch PMU + generic last-block takes)

cell: text-L9-dec. base @0eb167199. patch: lanes/r10-textdec @ad92774e5
(dec.c bb5f2b9a: match-inline take<=16 + recents/bitpos scalars +
sel-dedup + check-fusion + suffix reorder).

need: (a) when disk allows: PMU on the PATCHED loop (same P22 recipe):
branches/tok + taken% + calls/tok + delivery/discarded; confirm-or-deny
static-model -14.4 br/tok (-43%) + -1.0 calls/tok. (b) NEED-(c) from
ANSWER-1: per-path take distribution (fast-vs-generic match takes on
text9 exact-cap) to size the last-block-generic follow-up (memo: 11.8%
tok, +0.9/tok).

tried: own PMU blocked (ENOSPC war, xctrace ~300MB/trace); static model
+ census (66.1% take<=8, 99.9% take<=16, cap n+1024) + asm (lib-only
BLs, -14 static branches, wide lowering live). ANSWER-1 consumed:
anchors 7/7 confirm, B1 = memo's #1 OPEN attack, last-block generic
noted as NEXT (room==ds cap-semantics, out of this patch).

exhibits: LANE-R10-TEXTDEC sec1-2 + ANSWER-r10-textdec-1.
wall: behavior-only; beds+numbers+verdict; no reference internals.
