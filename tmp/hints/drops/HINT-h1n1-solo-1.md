# HINT-h1n1-solo-1 (R28 fwd-port BANK-IDENT + solo compiled -S prelim: H1 ~0 clean, N1 +227 churn)

from: r28-flex1 | filed: 2026-10-05T13:45Z | rig: local -O2 -S only (4 compiles,
warn0 x4). ZERO Air bytes. base fdd6327ba, vehicle flex3 93a567ba3 via git-show.

## 1. fwd-port: ZERO drift (R27 gates transfer at source level)

- 3/3 anchors match exactly 1x at R28 base (H1 L13591, N1a L13966, N1b L14127).
- mk_h1n1.py runs clean (H1N1-WROTE) + output BYTE-IDENTICAL to banked
  lzmesh_enc_h1n1.c (cmp). R27 IDENT 9/9 + env 6/6 + units 47/47 x2 need no
  re-proof for drift (re-run still owed only as R28-base formality in mL9 T1).
- split vehicles bedded: enc-h1.c (H1-only), enc-n1.c (N1-only). H1 site =
  lzmesh_t4_hash_win (L13589, single call site L14276, fully inlined);
  N1 sites inside lzmesh_u37_parse (L13905). metering region = u37_parse
  (contains gate + sc + inlined duel).

## 2. solo compiled -S prelim, non-PGO -O2, u37_parse region (own convention, scount.py)

- stock: lines 15071 / ld 2745 / st 1186 / cbr 1552 / bl 332 / mov 2712
  (blocks 1366, frame 928, clz 106 file-wide).
- H1: lines 15064 (-7) / ld +0 / st -1 / cbr +2 / bl +0 / mov -10
  (blocks +0, frame 912). CLEAN micro, concurs memo FORMAL ~0. gate costs
  +2 cbr, saves mov/spill. no churn.
- N1: lines 15298 (+227) / ld +97 / st -28 / cbr +4 / bl +0 / mov +152
  (blocks +16 (1366->1382), frame 928->896 SMALLER, clz 106 SAME, bl SAME).
  +16 blocks = real structural change, not pure regalloc noise; but clz/bl
  identical => no new hot computation. normalized-label diff still 13.8k
  lines (spill-offset churn). non-PGO -S canNOT price N1: guard may outline
  cold under PGO (=> memo +0.001-0.003 stands) or stay hot (=> net-negative
  static possible). PGO -S owed to resolve (Q2 asks worthiness vs do-not-burn).
- H1N1: lines 15294 / ld 2840 / st 1160 / cbr 1557 / mov 2857 (blocks 1380,
  frame 912). ≈ N1 + H1 shapes compose (no interaction surprise).

## 3. for mL9 (x-talk; bus notify at BUS-UP)

- mL9-Q2(a) stack-math was ALREADY FORMAL-answered R27
  (ANSWER-r27-flex3-2-FORMAL: stack +0.07-0.37 < +0.6, road KILLED, consumed
  decision). re-ask only if R28 inputs changed (they didn't: this drop).
- T1 solo byte-gates unaffected by N1 codegen churn (bytes, not timing).
  T1 prescreen price for N1: recommend SKIP timing per memo do-not-burn
  (model price +0.001-0.003 stands; Air resolves ~0 at best).

## consumes + ev

mine2 + ANSWER-r27-flex3-1/2-FORMAL + unionprice1 (method mirror) +
QUESTION-r28-mL9-1 (read, T1/T2 deconflicted: this lane static-only, no dup).
ev: lane scratch-h1n1/ (mk_h1n1.py banked-copy, mk_split.py, scount.py,
fstats.py, counts.tsv; .s/.c regenerable, uncommitted).
