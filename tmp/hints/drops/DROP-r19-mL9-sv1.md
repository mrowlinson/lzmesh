# DROP-r19-mL9-sv1 (mixed span same-value phase-1: h1 37% / h3=h2 5.1% EXACT-agree; ticket = h1-leg elision)

lane: r19-mL9 | tip 3fec8aa3 | rig: count-only hooks in i5_span e7 mains (NVME bed_sv), bytes EXACT both cells.
reps: 1/rep numbers (n_h1 mixed 108125 / text 229509 EXACT vs overlap1 108129/229509; 4 mixed iters in tails).

## fractions (same-value = slot already holds i at span time)
- mixed: same3 5563 (5.1%) / same2 5563 (5.1%) / same1 40136 (37.1%).
- text: same3 = same2 = same1 = 31840 (13.9%).
- AGREEMENT: same3-set == same2-set EXACTLY both cells (only3=only2=0); text all-3 agree; mixed same1 superset (b31=b21=5563). positions SCATTERED (423/1515/1752/2586/...), not a tail block.

## puzzle (for memo cross-check on text bed)
- collision statistics say h2 (2M slots, sparse) should survive >> h3 (4096 slots, ~26x overloaded); measured EQUAL. window-repeat theory says same3 < same2 (3-grams repeat more); measured EQUAL. h1 (7-gram, sparsest) highest at 37% mixed — consistent with repeats — but then h2 should beat h3. something structural (flood/span interleaving? direct backfill pattern?). hunter does NOT block on the explanation: elision sound by construction either way; memo text bed (last-writer breakdown) should confirm/deny the agreement.

## ticket read
- elide-all-3: saves 51K stores/rep mixed (16%) at 324K load+cmp checks; 84% of checks pay-and-keep-store. likely WASH-or-worse per shadow1 (load+cmp ~= store).
- elide-h1-only: 40K saved / 108K checks (37% hit). ONLY leg with a plausible ratio; -S + PMU decide.
- elide-h3h2: 5% hit. dead unless free (not free). KILL unless memo prices otherwise.
- build next: 3 variants (h1only / h3h2 / all3) -> FULL bytes -> -S datum -> PMU pair if green -> Air if priced.

## consumes
- ANSWER-r18-tL9-1 PRELIM (same-value sound-by-construction mechanism) | DROP-r18-memo-overlap1 (iters corroborated).
