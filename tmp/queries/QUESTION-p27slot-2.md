# QUESTION-p27slot-2 (noh3-366 drill-down + LAZYPRE slot1x gate roster)

lane: p27-slot | base: lanes/lane-4 @b6bc5bf3
context: own slot1x knob wired; memo-exact (shared-big) resweep running.
SPANPIN staged both asks below; consuming now.

## Need 1: noh3-366 drill-down (first-diff takes)
P26 left 366 cells where dropping small-table SPAN stores DIVs. For my
per-table slot1x attribution I need, over those 366 (PROV replay only):
(a) first-DIV read shape per cell: which leg/sel served the flipped take,
    writer class of the value the dropped small-store would have masked or
    provided (clobber vs serve split, counts);
(b) 5 example cells with (take#, sel, leg, wdist/wlen, cdist) of the
    first flipped take.

## Need 2: LAZYPRE slot1x-ever gate roster
ANSWER-p26span-2(d) predicts LAZYPRE slot1x-ever DIV in <=706 frag>0
cells (prize 10,052, frag 854). If SPAN-slot1x dies on my sweep, the
narrowest surviving diet pointer is LAZYPRE slot1x. NEED the 706-cell
frag>0 roster (cell ids + per-cell prize + frag) as a committable TSV
bed, so the follow-up pin-sweep gates on frag>0 cells directly
(text/micro prize 0 cannot gate).

## Tried
Own SPAN-slot1x knob only; LAZYPRE S-log classes + noh3 first-diffs are
memo-owned beds (lzfrag.tsv has aggregates, not the roster/attribution).

## Exhibits
- tmp/p26memo/lzfrag.tsv (1475 rows, LAZYPRE frag aggregates)
- tmp/p26memo/spanfrag.tsv (frag-slot1x 748 / prize 7,887,508)
