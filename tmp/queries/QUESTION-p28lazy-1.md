# QUESTION-p28lazy-1 (LAZYPRE slot1x per-site split + stale census)

lane: p28-lazy | base: lanes/lane-4 @feb1eaf1
context: own LAZYPRE slot1x-ever knob wired (lazypre-direct call-site
only, 3 sub-sites); RECORD resweep vs lz-gate.tsv 706 running.
Consuming lzfrag sim beds (committed lzfrag.tsv verified 706/706 vs
lz-gate: prize 6160 / frag 854 / total 10052 EXACT).

## Need 1: per-site prize/frag split (PROV replay only)
Over the 706 gate cells, for LAZYPRE slot1x-ever: per-cell (or per-site
aggregate + roster) prize + frag split by direct sub-site (h3-small 3B
vs h2-big 5B vs h1-big 7B). Which sub-site carries the 6160 prize and
the 854 frag? frag>0 cell count per sub-site.

## Need 2: first-fragile stale-writer census on the 706
Analogue of A-p27slot-1 §2 first-fragile census (303 cells) but for the
LAZYPRE slot1x fragile reads: writer class of the value each fragile
read sees (void/flood/skip/peek/lazypre/pos0/drainpm/n2lit/takem
counts), + serve/clobber tell if cheap (does the skipped lazypre
value serve a take or mask a stale value?).

## Tried
Own probe only; S-log writer classes + PROV replay are memo-owned beds
(lzfrag.tsv has aggregates, not per-site/stale attribution).

## Exhibits
- tmp/p26memo/lzfrag.tsv (1475 rows; slot1x prize 10052 / frag 854)
- tmp/p27memo/lz-gate.tsv (706 frag>0 rows; prize 6160 / frag 854)
