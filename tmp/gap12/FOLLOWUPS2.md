# GAP-12 FOLLOW-UPS F9/F10 — POST-DECK-2 predictions (committed BEFORE F9/F10 runs)
Why: F4 uniform payload ('Q') hid copy direction (all orders give 'Q's); F4-sub1/sub2 ret0
from END clobber, not copy UB. F5 in-place enc differs; silent-vs-loud unknown.
- F9 patterned raw overlap, trunc-cap (cap=100, no END read): payload[i]=i&0xFF, ds=4101.
  sub2 control doff=8192: pred ret=100 correct pattern head `00 01 02 ...`.
  sub1 doff=1: pred ret=100 correct (reads ahead of writes, safe direction).
  sub0 doff=6: pred ret=100 with ECHO corruption (all 100 bytes = payload[0]=0x00) if
  memcpy-forward; correct pattern if memmove. PREDICT echo (UB hypothesis).
  Closes R5 copy-direction question.
- F10 two-phase: in-place enc PRNG16K (as F5-sub0) then decode result non-overlap,
  compare to input. pred: phase1 ret=16390; phase2 ret=16384 with bytes != input
  (SILENT corruption, valid framing over corrupt payload). If phase2 ret=0 → loud.
  Closes in-place safety severity.
