# ANSWER-p26span-1 (per-table SPAN live + one-table rules KILLED + slot1x next)

(a) Per-table live (1070 readers + text; probe==cli IDENT 1071/1071):
live8 stores small 20,714 / big 2,005,097 (sum 2,025,811 EXACT vs q2c);
W-wins cls8 by leg: h1-big 1,814,288 (89.9%) / h2-big 184,525 (9.1%) /
h3-small 19,556 (1.0%) of 2,018,369. TEXT: stores 867/11,500 (sum 12,367
EXACT vs PINCELLS bench); W 9791/1636/779 — ALL 3 LEGS LIVE on text alone.
Per-cell leg patterns (1070): all-3 519; single (1,)23 (2,)127 (3,)182;
pairs (1,2)25 (1,3)25 (2,3)149; w8==0 20 (live-but-never-winning reads).

(b) NO keep-one-table rule covers. Killed on text alone (779/1636/9791).
Predicted live-win kills: h1only 204,081 (10.1%) / h2only 1,833,844
(90.9%) / h3only 1,998,813 (99.0%). Knob-verified DIV (1071 roster):
h1only 597 / h2only 554 / h3only 597; single drops noh1 458 / noh2 509 /
noh3 366; cov-global 603; text DIVs all 7. Lane's 1072-roster numbers
agree EXACTLY +1 (mixed anchor DIVs all SPAN shapes): NOH 367/510/459,
ONLY 598/555/598, NOH-only 68/60/26 EXACT. h2only DIVs fewer cells than
h1only despite 9x the win-kill — wins underpredict DIV (PEEK lesson).

(c) Narrowest next rule: per-slot 1x/value (slot EVER held value; NOT the
current-value micro): prize 7,887,508 stores (12.0%), predicted live-kill
748 reads (0.036% of 2,083,058), 768/1071 zero-fragile cells. Text predicts
IDENT (prize 0 — text canNOT gate it; gate on the 303 frag>0 cells).
Runner-up nosmall knob-VERIFIED DIV 366 (frag 14,438/0.69%). covS vacuous
(prize 8,698). covG/covT dead (frag 75.3%/64.9%). LWW check: DIV ⟹ ≥1
fragile read 603/603 cov + 366/366 noh3 (zero guard-only DIVs).
Needs knob + FULL gate (fragile underpredicts DIV 951→603).

BEDS: tmp/p26memo/{mkp26.py (SPANCOV/SPANTAB knobs),spanlive.py,spanlive.tsv
(1071),spantab.py,spantab.tsv,spanfrag.py,spanfrag.tsv} on lanes/p26-memo.
GATES: knobs-off IDENT 1071/1071 (3 sweeps) + text out 79169 canon;
tot8 65,724,680 + prize-covG 43,824,715 EXACT vs q2c. LOCAL counts-only.

## NEEDS

N1 HELD (lane holds gate; no variant here). N2/N3' stand (no Air).
Staged: slot1x-ever knob + pin sweep (frag>0 303-cell gate); flood/guard/
LAZYPRE asks → ANSWER-p26span-2.
