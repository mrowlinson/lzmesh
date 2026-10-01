# LANE-P27-SLOT (slot1x-per-table diet: KILLED with proof, both wordings)

lane: p27-slot | base: lanes/lane-4 @b6bc5bf3 (tip verified, drift 0)
branch: lanes/p27-slot | box: LOCAL only (counts/bytes, load-robust; no Air)
TARGET: fixed-cost gap via slot1x-per-table (SPANPIN surviving pointer:
per-slot ever-held-value skip, prize 7,887,508 = 12.0% of SPAN stores)
evidence: tmp/p27slot/ (mk1x.py, sweep1x.py, count1x.py, enc_1x.c,
roster1072.txt, sweep-main.tsv, sweep-v2.tsv, sweep-repro.tsv,
prize-main.tsv, prize-v2.tsv, pilot30.*)
status: KILLED (memo-exact rule DIVs 12/1072; every per-table sub-rule DIVs)

## 0. HEADLINE (kill, first-hand)

Own independent probe (own ever-held knobs from base sources, own byte
compares, port/ untouched): the slot1x-ever rule DIVs 12/1072 SPAN-reader
cells under BOTH wordings — narrow split-leg (prize 26,356) AND
memo-exact shared-big (prize 7,887,508 EXACT, per-cell 0 mismatch vs
spanfrag.tsv) — with IDENTICAL DIV sets. All 12 alphabet n52-60. Every
per-table single-site sub-rule DIVs (H3 3 / H2 6 / H1 2, incl 2
non-monotonic heals under combined). Repro 2/2 IDENTICAL, roundtrip
14/14, OFF 0/1072 x2. No variant built, no FULL gate spent, no Air.
Prize EVAPORATED (second SPAN prize this week: 43.8M then 7.89M).

## 1. Own slot1x pin-sweep (not memo trust)

Probe: mk1x.py patches base lzmesh_enc.c copies ONLY (port/ untouched):
per-(array,slot,value) ever-held set (2M-entry open-address hash, reset
at each lzmesh_encode entry for CLI grow-and-retry determinism) at the 3
i5_span store sites + RECORD mode (count would-skip, store everything;
bytes IDENT by construction). 0 warnings (-Wall -Wextra). Knob-off
byte-identical to base (OFF 0/1072 in v1 AND v2 sweeps + 0/30 pilot).

v1 (split h1/h2 histories — narrower than memo): SLOT1X 12/1072 DIV,
prize 26,356/66,050,295. Prize mismatch vs memo 7.89M exposed the
wording gap: memo t = PHYSICAL array (mkp25.py: S 0 small / S 1 big),
h1+h2 share big slots. v2 (memo-exact): RECORD census attempted
65,724,680 EXACT + prize 7,887,508 EXACT vs spanfrag.tsv, per-cell 0
mismatches both columns, encodes=1 on all 1072, text attempted 688,527
EXACT. Probe verified bit-for-bit against the independent sim.

v2 sweep (sweep-v2.tsv), 1072 cells, base slot1x_base_cli vs slot1x_cli:
- SLOT1X 12 / S1X-H3 3 / S1X-H2 6 / S1X-H1 2 DIV; OFF 0. Repro 2/2
  IDENTICAL cell sets (sweep-repro.tsv diff EMPTY).
- v1 vs v2 DIV sets IDENTICAL (diff EMPTY): the extra 7.86M cross-leg
  skips are all byte-harmless; the 12 live cells break on same-leg
  re-stores. Skip path proven live (sparse-262144 skips 232,168 IDENT).
- ALL 14 ever-DIV cells alphabet n52-60 (tiny-input span-overlap
  regime). Text/mixed anchors IDENT (prize 0/34,620 — mixed prize all
  dead).
- Non-monotonic BOTH ways again: s02 (H1-only) + s71 (H2-only) DIV
  single-site yet IDENT combined (healed by sibling skips); 5 cells
  (s20/s21/s33/s35/s61) DIV only under combined. Union 14.
- LWW soundness holds 14/14 (all DIV cells memo frag-slot1x>0: 1..10);
  frag overpredicts 303 -> 12 (lossier than covG's 951 -> 603).
- Roundtrip 14/14: dec(base)==dec(knob)==input (real re-encodes).

## 2. Why no variant (kill, not punt)

1. Byte-identity fails on the sized rule: 12 DIV > 0. FULL gate would
   burn Air to confirm; matrices adjudicate already.
2. No surviving sub-rule: every per-table single-site rule DIVs (min 2).
3. Input-gated carve-outs (e.g. slot1x-iff-n>60, all DIVs are n52-60)
   are analysis-gating — the structurally-killed PEEK predicate family
   (no input-legible separator; corpus-bound). Not built.
4. Unimplementable cheaply: ever-held needs unbounded per-slot history;
   the bounded form (current-value micro) is on the dead list.
5. Q1's all-writer wording (b) unrun: broader than the killed rule,
   even less likely safe, same cost. MOOT for the kill verdict.

## 3. Kills banked (this lane, first-hand bytes)

1. SPAN slot1x-ever (memo-exact, 7.89M prize) KILLED: 12/1072 DIV.
2. SPAN slot1x split-leg (26k prize) KILLED: same 12 DIV.
3. Per-table slot1x (all 3 single-site) KILLED: 3/6/2 DIV.
4. SPAN diet family CLOSED (4th member: one-table, coverage, offset,
   slot1x — all dead by knob with numbers).

## 4. Mailbox + hazards + protocol

- Q1 (QUESTION-p27slot-1): slot1x scope (a)/(b) ASK — verdict reached
  empirically first (both (a) wordings die identically); (b) MOOT.
- Q2 (QUESTION-p27slot-2): noh3-366 drill-down + LAZYPRE-706 gate
  roster ASK for follow-up (staged, unrun here). answers/ re-checked
  at finalize: no same-wave answers (memo async).
- PARTIAL-p27-slot filed. Claim removed at end.
- NEEDS honored: N1 MOOT (no variant; DIV matrices adjudicate),
  N2/N3' UNUSED (kill needs no timing; 0 Air slots).
- 3 hazards: MOOT — no Air used (no quiet-wait/serial/pipe-floor
  exposure); all counts LOCAL (load-robust byte compares).
- Sizes/pins unchanged: port/ == base EXACT (worktree status: only
  tmp/p27slot/ + this doc added, -f); base `make test` untouched
  (P26 GREEN stands; no port/ change to re-gate).

## 5. NEXT (for parent)

SPAN-slot1x adds nothing further — do not re-propose ever-held,
1x/value, or repeat-skip SPAN trims in any scope (physical-slot and
split-leg both dead with identical pins). Only staged diet pointer
left standing: LAZYPRE slot1x-ever (prize 10,052, frag 854, <=706
cells; needs Q2 roster + own knob + FULL gate). Guard channel stays
as-shipped (anti-diet both arms, P26).
