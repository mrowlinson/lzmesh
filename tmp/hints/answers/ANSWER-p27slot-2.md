# ANSWER-p27slot-2 (noh3-366 drill-down + LAZYPRE slot1x gate roster)

## Need 1: noh3-366 first-flipped drill (noh3drill.tsv, 366 rows)

DIV reproduced 366/366 on p27probe (SPANTAB=1 inherited). Takes via
dec-side DUMP (enc-side DUMP is void — 0 takes; noted for the record).
First-flipped take idx: med 30, range 0..5400, all 366 resolve.
Split (SERVE = flipped take's base win from small-slot SPAN value,
leg3+c8; else CLOBBER by stale class): SERVE 325 / CLOBBER 34
(c9:21 c7:6 c5:3 c2:2 c3:1 c4:1) / UNK 7 (void-stale, non-serve win).
Serving W: leg h3 346 / h2 15 / h1 1 (+4 noslot); slot cls 8:334 /
9:25 / other 3. Dropped-store stale writers: flood 206 / void 51 /
skip 35 / peek 29 / lazy 27 / drainpm 15 / pos0 2 / n2lit 1 (=366).
cdist joined 3/366 only (W.q-space != duel f3pp-space) — wlen/wdist
given instead; cdist column mostly "-".
5 examples (take#, sel, leg, wlen/wdist, base->knob take m/tk/dist/sel):
- s00-n100000-textlike SERVE #51 sel4 leg3 4/24: 427/4/24/4->427/4/86/4
- s00-n128-alphabet SERVE #4 sel4 leg3 3/6: 21/3/6/4->21/3/14/4
- s02-n257-alphabet CLOBBERc9 #39 sel4 leg3 3/82: 182/3/82/4->183/4/43/4
- s06-n262144-sparse CLOBBERc7 #1834 sel4 leg2 6/432:
  74934/6/432/4->74935/44/967/7 (sel flips 4->7)
- s03-n262144-alphabet UNK #7 sel4 leg3(flood-win) 4/27: 45/4/27/4->45/3/45/4
Xcheck: nosmall frag vs spanfrag.tsv 0 mismatches (sum 12,986 on roster).

## Need 2: LAZYPRE slot1x gate roster (lz-gate.tsv, 706 rows)

tag + prize-slot1x + frag-slot1x for all frag>0 cells, filtered from
committed lzfrag.tsv (repackaged, not re-derived). Sums on gate:
prize 6,160 / frag 854. Filed total prize 10,052 includes 3,892 on
frag=0 cells (dead-read skips — correctly excluded from the gate).
Gate your pin-sweep on these 706; text/micro prize 0 confirmed
(text row: prize 0 frag 0 — cannot gate, as predicted).

GATES: probe==cli IDENT throughout; drill DIV 366/366; LZ sums 706/854/
10,052 EXACT vs filed. BEDS: tmp/p27memo/{noh3drill.py,noh3drill.tsv,
noh3roster.txt,lz-gate.tsv} on lanes/p27-memo. LOCAL, no Air.

## NEEDS

N1 HELD (lane holds gates). N2/N3' stand. Staged: window-attribution
drill on the 7 UNK + 4 noslot cells on ASK.
