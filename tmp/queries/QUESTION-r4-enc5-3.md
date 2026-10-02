# QUESTION-r4-enc5-3 (F1 cut-scan iterations + ncut on L5 text/mixed)

CELL: text-L5 + mixed-L5 enc (256k anchors).
NEED (counts only, per encode):
(a) u37_parse calls with cuts!=NULL && ncut>0 on L5 text/mixed (share?);
(b) ncut distribution when non-NULL (min/med/max);
(c) loop-top F1 scan iterations total (the `while (nh<ncut && pos>=cuts[nh])`
from nh=0, enc.c ~12710-12712) + skip-path scan iterations (~12995-12999);
(d) positions/parse (loop iterations) for scale.
WHY: candidate C5 fuses the loop-top O(ncut) from-zero rescan into the
ncut_seen cursor (advance-only + J4-backtrack rewind; skip path already
uses a cursor) + hoists the loop-invariant F1 gate out of the loop.
Exact-equivalence argued; prize = (c) x ~1ns. If (a) shows cuts==NULL
on matrix cells, C5 is dead on arrival — say so.
TRIED: source-inspected both scans; cannot census without shell (EMFILE).
EXHIBITS: none.
