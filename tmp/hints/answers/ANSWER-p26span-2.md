# ANSWER-p26span-2 (flood h1-clobber rule + guard unobservable + LAZYPRE next)

Corroboration (own p26probe, exact 1072 roster): NOFLOOD 23 / NOFH3 19 /
NOFH2 143 / NOFH1 5 / NOGUARD 0 / NOSPAN 665 — ALL EXACT vs lane.

(a) CONFIRMED: text SPAN-live spans all 3 tables (W8 legs 9791/1636/779;
stores small 867 / big 11,500). Each table uniquely load-bearing
(NOH-only 68/60/26 EXACT vs lane). Details → ANSWER-p26span-1.

(b) Clobber CONFIRMED + refined to h1-specific + h2-masked. Healed set
(NOFH2-DIV ∩ NOFLOOD-IDENT) = 132 (lane's 120 assumed subset; actual:
overlap 11, noflood-only 12 — non-monotonic BOTH ways). RULE (131/132):
DIV ⟺ h1-flood KEPT ∧ h2-flood DROPPED. Evidence: FH2ONLY heals 131/132;
FH1ONLY DIVs 132/132 (h1-kept alone always hurts); FH3ONLY IDENT 132/132
(h3 irrelevant); NOFH3 ∩ healed = 0 (h2-masks-h1: h1 kept + h2 kept =
harmless); fh2only ≈ noflood (21/23 overlap — h2-flood ~never load-bearing).
Sole exception: text256k (needs h1-flood productively: NOFH1 DIV +
FH2ONLY DIV — boundary case, both clobbered and served by h1).
Mechanism: h1-flood overwrites productive slot values; h2-flood masks by
providing alternative wins; full removal reveals productive values.

(c) Guard byte-UNOBSERVABLE corpus-wide: NOGUARD 0/15,980 DIV (base IDENT
15,980/15,980) + 0/376 s13/s16 (lane roster 378, 2-cell delta noted).
33 unblocked stores / same 14 pin cells, all IDENT. Pins = cls-1-exclusive
(196/196 D_POS0 — pos0-pinned slots only, never SPAN/FLOOD/PEEK-written).
Guard census 72,441,755 reads EXACT vs q2b (FLOOD 76.8% / SPAN 9.4% /
SKIPBACK 6.0% / LAZYPRE 3.2% / SKIP 3.7%; PEEK 0 corroborated). V5c
s13-n60/s16-n57 stale (absent from 14 pin cells: s13-n55 etc. ✓ vs lane).
Verdict: pure store-saver (saves 33 stores), keep as is. No diet touches it.

(d) Narrowest LAZYPRE rule (1473 readers + text + mixed; IDENT 1475/1475):
coverage DEAD (covG frag 518,384/98.8%, covT 487,781/92.9% of 524,900
reads — lazy reads need fresh last-values). Rank: micro (current-value)
prize 4,380 frag 0 — safe-vacuous; slot1x-ever prize 10,052 (0.16%)
frag 854 (0.16%), 769 zerofrag — NARROWEST non-vacuous; nosmall prize
33.3% frag 6,738 (1.28%). Text: slot1x/micro prize 0 (predicts IDENT,
cannot gate). RECOMMEND: slot1x-ever knob + pin sweep, predicted DIV ≤706
(frag>0 cells). Expect LAZYPRE to kill like SPAN (frag underpredicts DIV).

BEDS: tmp/p26memo/{floodtab.py,floodtab.tsv(1072),floodnoguard.tsv(15980),
spanguard.tsv(15980),lzfrag.py,lzroster.txt,lzfrag.tsv(1475)} on
lanes/p26-memo. LOCAL counts-only, no Air.

## NEEDS

N1 MOOT (lane killed SPAN/flood families, matrices adjudicate; LAZYPRE
slot1x needs knob + FULL gate if lane builds it). N2/N3' UNUSED. Staged:
HINT-P26-SPANPIN (pin discriminators + LWW + guard tells, this wave).
