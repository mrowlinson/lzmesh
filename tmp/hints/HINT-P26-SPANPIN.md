# HINT-P26-SPANPIN (SPAN pin discriminators + LWW checks + guard tells)

CONSUMES: PINCELLS + 624-agree + s47 + guard VOID + SPAN prize (never
re-derived) + lane's 1072 matrices (corroborated EXACT: NOSPAN 665,
NOFLOOD 23/19/143/5, NOGUARD 0, NOH-only 68/60/26). TARGET: P26
SPAN-discipline diet. Box local, ZERO timing. BEDS: tmp/p26memo/
{mkp25.py,mkp26.py (SPANCOV/SPANTAB/FLOODTAB/NOGUARD knobs),spanlive.py,
spantab.py,spanfrag.py,floodtab.py,lzfrag.py,*.tsv,roster*.txt} on
lanes/p26-memo. GATES: knobs-off probe==cli IDENT on every sweep
(1071 x3, 1072, 1475, 15980 x2); tot8/cov-prize/gtot/pins/text-out all
EXACT vs priors; 3-way NOH-only 68/60/26 EXACT (lane span_cli + 2 probes).

## 1. SPAN pin-cell discriminators (cov DIV 602 vs IDENT 468, excl text)

DIV: textlike 275 / alphabet 194 / sparse 133; n 48..262144 med 4097;
st8med 11,586. IDENT: textlike 122 / alphabet 305 / sparse 41; n
18..262144 med 56; st8med 156. Per-pattern DIV rate: sparse 76% /
textlike 69% / alphabet 39%. Scale-only signal (med n 73x, st8 74x) but
NO threshold separates (IDENT max 262144 >> DIV min 48) — same verdict
shape as PEEK predicate-hunt. Pattern tags not input-legible. 402/1071
cells IDENT under all 7 SPAN shapes (resilient set, small-n/skewed);
text DIVs all 7. One-table keeps KILLED on text alone (W8 9791/1636/779).

## 2. LWW-invariant checks (fragile-read sim, PROV replay)

Rule: a live read is fragile if the diet changes its slot value. SOUND:
DIV ⟹ ≥1 fragile read (603/603 covG, 366/366 noh3 — zero guard-only
DIVs). LOSSY upward: 951 frag>0 → 603 DIV (duel/gate absorption).
Rule ranking (2,083,058 cls-8 reads): covS frag 345 prize 8,698 (vacuous);
slot1x-ever frag 748 (0.036%) prize 7,887,508 (12.0%) — NARROWEST next;
nosmall frag 14,438 (0.69%, knob-DIV 366); covT 64.9% / covG 75.3% dead.
LAZYPRE mirrors harder: covG/covT frag 98.8%/92.9%; slot1x-ever prize
10,052 frag 854 (text prize 0 — gate on frag>0 cells, not anchors).

## 3. Guard-adjacent store tells (72,441,755 reads EXACT vs q2b)

Guard-read slot classes: FLOOD 76.8% / SPAN 9.4% / SKIPBACK 6.0% /
LAZYPRE 3.2% / SKIP 3.7% / NONE 0.2%; PEEK 0 (VOID corroborated). Pins
196/196 = cls-1-exclusive (D_POS0 slots only; cls-1 guard reads = 196 =
all pins). NOGUARD byte-harmless 0/15,980 (33 unblocked stores, 14 cells,
all IDENT) — guard is a pure store-saver; V5c s13-n60/s16-n57 stale.
TELL for future diets: no SPAN/flood shape DIVs via guard alone yet, but
SPAN owns 6.78M guard reads — any coverage trim touching flood-adjacent
stores re-runs guard census first (spantab.py guard mode, ~360s all-e09).

## 4. Flood clobber rule (answers lane's non-monotonicity)

Healed 132 (NOFH2-DIV ∩ NOFLOOD-IDENT; non-monotonic both ways: 12
noflood-only the other direction). DIV ⟺ h1-flood KEPT ∧ h2-flood
DROPPED (131/132; exception text256k, needs h1 productively). h1-flood
clobbers productive values, h2-flood masks, full removal reveals; h3
irrelevant (FH3ONLY IDENT 132/132). fh2only ≈ noflood (21/23).

## NEEDS

N1: lane holds (SPAN/flood families killed; slot1x-ever SPAN + LAZYPRE
need knobs + FULL gates if built). N2/N3' stand. Staged: slot1x-ever
knob + pin sweep (303/706-cell frag gates); flood-guard re-census on
path changes; noh3-366 drill-down on ASK (first-diff takes).
