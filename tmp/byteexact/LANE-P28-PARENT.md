# LANE-P28-PARENT (LAZYPRE slot1x-ever diet KILLED; store-diet ladder EXHAUSTED)

verdict: PROGRESS-LAZYPRE-killed (LZ 4/706 DIV all-in-SPAN12; H2-only
surviving-but-void: unbounded-state + prize-0-text; window attribution
10/10 DIV; per-site splits EXACT; third diet prize evaporated to 6,160)
base: lanes/lane-4 @feb1eaf1 (tip verified, drift 0)
landed: lanes/p28-lazy @bf8894b4 + lanes/p28-memo @9ee238ff (0 conflicts)
box: LOCAL only | variants built: 0 | FULL gates spent: 0 | Air: 0

## 1. Lazy arm (lane's own LAZYPRE pin-sweep, not memo trust)

Probe: base-source ever-held knobs at the LAZYPRE-direct call site only
(3 sub-sites h3-small 3B / h2-big 5B / h1-big 7B, shared + LOCAL
per-site history); knob-off byte-identical to base (OFF 0/706 gate +
0/769 frag-0 + 0/32 pilot incl. anchors). port/ untouched.
- LZ 4/706 DIV: s20/s21/s32/s73, ALL alphabet n52-59 AND all 4 inside
  the SPAN slot1x-12. LAZYPRE skips break only cells already fragile
  under SPAN slot1x (subset, not a new surface).
- Per-site: H3 {s32} / H2 {} / H1 {s73}; LOCAL variants IDENTICAL sets
  (cross-site repeats drive no DIV). Non-monotonic again: s20/s21 DIV
  only under combined. Union 4.
- RECORD prize per-cell EXACT 706/706 vs lz-gate.tsv (tot 6,160;
  attempted 11,832; encodes=1 all cells). Per-site: H3 1,972 / H2 1,972
  / H1 2,216; H3==H2 per-cell 706/706 (revisit signature); H1 +244 =
  same-pos h1/h2 big-slot collisions. Text anchor prize 0 (cannot gate);
  mixed128k prize 47, IDENT under LZ. Roundtrip 4/4 (real re-encodes).
- LWW SOUND: 4/4 DIV in frag>0 by roster construction; 769/769 frag-0
  IDENT (full 1475 covered). Frag overpredicts 854 reads / 706 cells ->
  4 DIV (lossiest yet). Repro 2/2 IDENTICAL.
- Sole byte-safe sub-shape (H2-only, 0/1475) is VOID twice over: (a)
  needs unbounded ever-held history (unimplementable cheaply; bounded
  micro form is dead-listed, P27 precedent) and (b) prize-void: 1,972
  stores / 706 encodes (~2.8/encode, ~ns vs ms encodes — 3-4 orders
  below gated-timing resolution), text-256k prize 0.
- Prize EVAPORATED third time: 43.8M then 7.89M then 6,160.

## 2. Memo arm (HINT-P28-LAZYSLOT + ANSWER-p28lazy-1/2, EXACT triangulation)

Own LZSLOT1X knob + PROV-replay sim on exact rosters (gates IDENT
1475/1475 + 1072/1072 + 706/706; badruns 0; gate xcheck 0 mism 6160/854).
- A1 per-site split (706 gate): prize partitions EXACT 1972+1972+2216 =
  6160 (h1 36%, h3/h2 32% each); frag 222/138/251 = 611 < 854 — 243
  fragile reads need multi-site skips. frag>0 cells 183/115/247.
  Full-1475: h1 prize 6108; the 3,892 dead-read prize is 100% h1
  (knob x1 6,118 triangulates, delta +10).
- A1 live-knob corroboration: x7 DIV 4 — SAME 4 pins (s20-n54 s21-n52
  s32-n59 s73-n55, 4/4 in P27-12); x3 1 (s32) / x2 0 / x1 1 (s73).
  Knob-DIV ==> site-frag>0 holds 2/2; absorption also seen (s20 s-h3
  frag 2 yet x3 IDENT). Knob-vs-sim prize exact 1417/1475 (54
  diverged-IDENT + 4 DIV, delta -159; mechanism bedded s03-n53: bytes
  IDENT, st2 36->21).
- A1 stale census (first-fragile on 706): base h1 467 / h3 161 / h2 78
  (706/706 cls-2); rule-side flood(c9) 319 / void 226 / pos0(c1) 92 /
  skip(c5) 52 / span(c8) 14 / drainpm(c7) 3. Serve-loss shape 226
  (void) vs mask shape 480 (pos-stale; flood 319 dominates).
- A2 window attribution (7 UNK + 4 noslot = 10 DISTINCT, s66 dual):
  10/10 DIV reproduce. Sim-slot == live-first slot 8/10 (all but
  s03/s69 Pattern-B downstream c9-vs-c1); sim stale class EXACT live
  8/8. W-at-m: IDENT 5 / FLIP 3 / noslot 2. First-W-div: WDIV 5 +
  TYPEDIV 5. LWW soundness intact: DIV ==> sim-frag>0 on 10/10.

## 3. Kill closure (store-diet ladder ALL DEAD)

PEEK (P25) / SPAN slot1x-ever both wordings both arms (P27) /
LAZYPRE slot1x-ever (P28, this round) — every diet pointer killed by
knob with numbers. No staged diet pointer left standing: A2 NEEDS
consumed ("nothing further staged"); A1 take-join drill on 480
mask-shape cells was staged on ASK but its consumer (follow-up diets)
no longer exists. Input-gated carve-outs stay unbuilt (analysis-gating
over structurally-killed predicates). Guard channel as-shipped.

## 4. Filing + merge proof

- Merges: 2 real merges, 0 conflicts (disjoint pure-add sets 19/28 files).
- Filing: QUESTION-p28lazy-1/2 + PARTIAL-p28-lazy force-added,
  cmp-identical to disk. ANSWER-p28lazy-1/2 arrived via memo merge,
  cmp-SAME vs main-disk copies.
- port/ diff vs base: EMPTY (0 files). No variants, no gates, no Air.

## NEXT (P29)

REASSESS — store-diet family exhausted, no diet pointer standing.
Route algorithmic (non-store mechanism) or a dirty-volume round; do not
launch another store-knob diet without a new pointer. Memo backlog
(JOBS.md) hardest-first governs if the dirty-volume route is taken.
