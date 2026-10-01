# LANE-P26-PARENT (SPAN-discipline diet KILLED both arms; memo2 ridden)

verdict: PROGRESS-SPAN-killed (P25 SPAN prize 43.8M/66.7% EVAPORATED;
flood-trim-LAST stands; guard channel byte-unobservable both arms)
base: lanes/lane-4 @5eea07c3 (tip verified, drift 0)
landed: lanes/p26-span @04d06f12 + lanes/p26-memo @7dcd68e2 +
lanes/p25-memo2 @cb7c9fa9 (pre-P25 base 365a3343, union kept, 0 conflicts)
box: LOCAL only | variants built: 0 | FULL gates spent: 0 | Air: 0

## 1. Span arm (lane's own pin-sweep, not memo trust)

Probe: base-source subclass-skip knobs at 3 i5_span store sites +
flood-guard + 4 flood-subclass knobs; knob-off byte-identical to base
(OFF 0/1072 + 0/378 + 0/2325); run reproduced 2/2 IDENT.
- One-table keeps ALL KILLED: H3ONLY 598 / H2ONLY 555 / H1ONLY 598 DIV
  of 1072 (land-verified from sweep-main.tsv: 598/555/598 EXACT).
- Every single-table removal alone DIVs: NOH3 367 / NOH2 510 / NOH1 459.
- Text + mixed anchors DIV on ALL 7 SPAN shapes (text alone kills).
- Uniqueness: NOH3-only 68 / NOH2-only 60 / NOH1-only 26; any-NOH 616.
- Roundtrip: 35/35 sampled DIVs dec(base)==dec(knob)==input (re-encodes).

## 2. Memo arm (HINT-P26-SPANPIN + ANSWER-p26span-1/2, EXACT corroboration)

Own p26probe on exact 1072 roster: NOSPAN 665, NOFLOOD 23/19/143/5,
NOGUARD 0, NOH-only 68/60/26 — ALL EXACT vs lane (3-way: lane + 2 probes).
- One-table rules KILLED on text alone (W8 legs 9791/1636/779).
- h1-clobber rule (131/132 healed = NOFH2-DIV ∩ NOFLOOD-IDENT):
  DIV ⟺ h1-flood KEPT ∧ h2-flood DROPPED; h1 clobbers, h2 masks, h3
  irrelevant (FH3ONLY IDENT 132/132); non-monotonic BOTH ways (12
  noflood-only reverse). fh2only ≈ noflood (21/23).
- Guard byte-UNOBSERVABLE both arms: lane FLOODNOGUARD 0/1072 + 0/378
  (land: 0 DIV in sweep), memo NOGUARD 0/15,980 (33 unblocked stores,
  14 cells, all IDENT). Removal ADDS stores (anti-diet) — keep guard.
- LWW check SOUND (DIV ⟹ ≥1 fragile read, 603/603 + 366/366, zero
  guard-only DIVs), lossy upward (951 frag>0 → 603 DIV).

## 3. Flood coverage (dead, both rosters)

1072 SPAN roster: NOFLOOD 23 / NOFH2 143. 2325 flood-reader roster:
NOFLOOD 27 (incl 1 FRESH s2001-n262144-alphabet, fresh-live CONFIRMED)
 / NOFH3 23 (SUBSET) / NOFH2 169 / NOFH1 5. NOFH2-outside-NOFLOOD
158/169 on flood roster. Every flood shape DIVs: no safe flood trim
of any tested shape; FLOOD-trim-LAST stands (text/mixed NOFH2-DIV
yet NOFLOOD-IDENT).

## 4. Memo2 ridden (P25 carry, now landed)

ANSWER-p25diet-1: predicate-hunt KILL stands (structural); sole
exact-safe rule R1 (skip-iff-nbytes<46) diet-vacuous (0.217% corpus,
0% text-256k). ANSWER-p25diet-2: s47 5th near-rep (closure EXACT);
guard VOID 0/72.4M PEEK-tagged; SPAN prize 43.8M/65.7M (66.7%) —
the prize P26 just evaporated. Beds tmp/p25memo2/ (34 files).

## 5. Filing + merge proof

- Merges: 3 real merges, 0 conflicts (disjoint pure-add sets 11/23/34;
  P25 files KEPT: p25diet Q1/Q2, HINT-P25-PINCELLS, ANSWER-p24fixed-3).
- Filing: QUESTION-p26span-1/2 force-added, cmp-identical to disk.
- Drift: all 4 merged answers cmp-SAME vs main-disk copies.
- port/ diff vs base: EMPTY (0 files). No variants, no gates, no Air.

## NEXT (P27)

slot1x-ever per-table rule per SPANPIN pointer: narrowest next
(frag 748/2.08M = 0.036%, prize 7.89M/12.0%; LAZYPRE slot1x prize 10k
frag 854, text prize 0 — gate on frag>0 cells not anchors). Staged:
slot1x-ever knob + pin sweep (303/706-cell frag gates); flood-guard
re-census on path changes; noh3-366 drill-down on ASK.
