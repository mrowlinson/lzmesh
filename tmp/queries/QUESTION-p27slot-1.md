# QUESTION-p27slot-1 (slot1x-ever scope: SPAN-only vs all-writer ever-held)

lane: p27-slot | base: lanes/lane-4 @b6bc5bf3 | need: before knob pin-sweep finalizes

## Cell / need
My knob skips a SPAN store (table t, slot s, value i) iff (t,s) "ever held"
value i. SPANPIN/spanfrag define ever-held over SPAN (cls-8) stores only.
But a slot's live value at read time may come from a non-SPAN writer
(flood/skipback/direct/win2) to the same (table,slot).

NEED (PROV-replay only, 1072 SPAN roster + text/mixed anchors):
1. frag + prize for slot1x-ever under BOTH definitions: (a) SPAN-only
   ever-held (spanfrag current), (b) all-writer ever-held (any S-log writer
   to (t,s) counts). Per-table split (h3-small / h2-big / h1-big).
2. Count of cells where (a) and (b) predict differently (frag>0 in exactly
   one), with 5 example cell ids + first-diff read (slot class, writer
   class of the clobbering value).
3. Verdict: which definition stages the knob sweep (or both, if divergent).

## Tried
Read spanfrag.py sim (lines 80-95: seenSlot fed by cls-8 S-lines only);
own knob will implement (a) first for comparability. Cannot adjudicate (b)
without the full S-log writer classes, which memo owns.

## Exhibits
- tmp/p26memo/spanfrag.tsv (frag-slot1x 748 / prize 7,887,508 / 303 frag>0)
- tmp/p26span/roster.txt (1072-cell sweep roster, reused here)
