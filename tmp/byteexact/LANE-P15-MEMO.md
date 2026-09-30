# LANE-P15-MEMO (research-only; base 2bcd907d; no port/ code, no Air compute)

## SCOPE
Whale: text-L9 +117%. Cells: text L1/L5 +5/+25%, mixed L9 +27%.
(mixed L1/L5 NO-CLAIM port-higher.) Structural bets only.

## DELIVERABLES (this branch)
- tmp/hints/answers/ANSWER-p14-struct-1.md (copy also in main tmp/).
- tmp/hints/HINT-P15-FIXPT.md (headline: P0 predicate, +60% x fire).
- tmp/hints/HINT-P15-TRIAGE.md (closed/parked/routed ledger).

## PROOF (P0 sufficiency; refs enc.c @2bcd907d)
1. cuts uses in u37_parse: exactly 2 sites (grep): S-reset :12857-69,
   S-trunc :13144-49. Pass-1 cuts=NULL.
2. Invariant litrun==pos-last_end: paired +step (13188/13190), paired
   lazy +1/+2 (13012/13014, 13022/24, 13039/41, 13049/51, 13071/73),
   paired J4 back (12918/20), take reset (13522).
3. P0: every actual cut take-interior or take-end => resets no-op
   (litrun 0), truncs never fire (straddle hops a take-m, contradiction
   with pass-1 takes) => takes2==takes1 by induction.
4. L5/L1: same split pass => conv@it0 identical => skip valid. L9:
   pass differs (:17393-96) => + split-stability re-run O(ntok).
5. L1 cuts passed = l1cuts (rich-only); P0 ranges over actual array.
   l1ncut==0 conv (:17341) = shipped degenerate P0.

## CEILING MATH (LANE-P14-STRUCT B-profiles, single build, % encode)
- e09: 40/38+28/29+9/11 ~= 77/78 over 2 parses => skip ~= -38% => +61%.
- e05: 29/24+20/20+20/27 ~= 69/71 => +53%. e01: ~62+split/2 => ~+60%.
- Fire=100%: L1/L5/mL9 SHUT; whale 2.17x -> 1.34x (~+34%).
- Cross-check: struct-lane ~25% (~+33%); B-M1a nparses settles it.

## ANALYTICAL KILLS (no bed spent)
- E1 est-stash MOOT post-S1 (1 build now; :1795-1825).
- Flood/span fusion demoted to overlap-bed (gap vs take ranges;
  verdict chains unfusable regardless).
- P9 B1-B4 censuses verified never run (repo grep) => B2 still gates
  W9 row (ceiling ~+10% from slot_best 9/11%).

## CONSUMED
HINT-P14-STRUCT, ANSWER-p14-f2sites-1, LANE-P14-STRUCT beds,
HINT-P10/P9-MF-L9, struct-Q 36/36 bed, HINT-P13-SPANFUSE2 (S0 profile
pointer), s3huff residue (rank shipped/H2 dead, boundary).

## MAILBOX
Polled queries/ through the run (22:12+ EDT). Answered p14-struct-1 (only open perf Q). No
p15 Qs filed yet; parse (2nd slot) + pack (1st) + close (3rd) briefed
to file before give-up. Q/A diff 0 at close.
