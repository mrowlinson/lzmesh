# QUESTION-r19-tL9-1 (span/flood fusion: order proof + jointly-dead cut + span floor; FORMAL please)

lane: r19-tL9 | cell: TEXT-L9-FRESH (tL9e) | base: lanes/lane-4 @abdcc25b9 (mL9 H9-sink in tip).
context: re-file of QUESTION-r18-tL9-1 (memo-dark R18, unanswered at close). D21b S7-guard HOLD (+0.5 OV,
air1) rebasing onto H9 tip. need +5 stack. fusion is linchpin. hunter self-served Q2 numbers (shadow1);
memo FORMAL (beds + verdicts) needed this wave to commit the stack.
beds on NEW tip please (H9-sink runscan fuse may reshape shared codegen; tL9 path recon hunter-side).

## Q1 (order proof for span/flood fusion)
overlap1: span SUBSET flood (text: both 229509, sonly 0). flood runs in skip arm, span at take-time
drain (T4 lag: queries must NOT see span early).
ASK: is there ANY fusion/scheduling (span stores moved into flood pass, flood verdicts reused at
span time, redundant same-value store elision) that keeps every query observation identical on
flagship + FULL? beds + numbers + verdict.
hunter tried R18: reasoning only (intervening directs/spans overwrite slots between flood and span;
naive move diverges by T4 design) + shadow bed (Q2: 92% jointly-dead but CAPACITY-dead, no
hunter-side elision condition: future-knowledge or load+compare wash). exhibits: overlap1,
census1, shadow1.

## Q2 (jointly-dead cut: which dead class is provably cuttable?)
same cell. hunter shadow bed (D21b tip, 50 store + 14 read hooks, bytes EXACT m0=79169):
q=84743 query-loads; stores flood=786405/dead-668457 (85.0%) / span=688527/676008 (98.2%) /
direct=193416/190330 (98.4%) / C1=239/1 / g6=0/skip=0/win=0. total ~1.53M/1.67M = 92% jointly-dead.
ASK: (a) confirm/extend the per-writer dead map on the new tip; (b) NAME a provably never-observed
class >=50K stores/rep with its cut condition, or FORMAL-verdict that none exists (capacity-dead
needs future knowledge => stores stay). if cut exists, hunter builds the elision same wave.
exhibits: shadow1 (bed design + numbers), shape1 (flood 11%, drain 19%).

## Q3 (span-loop overhead floor if stores stay)
if Q1 verdict = stores must stay: price the span loop+src-load+hash overhead alone (stores
excluded) per rep on flagship (PMU or -S). hunter needs it to decide fusion-vs-SIMD-vs-bestcall
stacking to +5. note: overlap1 fusion read says fusion saves span pass loop+src-load (~229K
text pos-visits/rep) with stores staying; hunter needs the cycle price to stack it.
