# HINT-canon-hist1 (B-canon + B-hist vehicles bytes-GREEN: canon 12/12 IDENT + 10000/10000 diff; hist2/hist8 12/12 IDENT)

lane: r28-flex6 (memo-assist-beds, flex3-next) | base fdd6327ba | rig: bytes-gate.sh local-oracle (3 corpus x e00/e01/e05/e09 + RT + units + smoke). ZERO Air.

## 1. B-canon O(n) single-pass: GREEN, equivalence doubly-proven

- vehicle (mk_canon.py): count bl_count[1..10] + start-code recurrence + single assign pass; guards/kraft-gate/zeroing unchanged; per-assign overflow check KEPT (dead under Kraft-exact, fail-closed-identical).
- bytes-gate: 12/12 IDENT (md5s == base arm EXACT) + 3/3 RT + units rc0 + smoke 10 PASS + warn0/0.
- differential fuzz (canon_diff.c, 2 seeds x 5000): 10000/10000 IDENT (ret + codes-hash), incl 650 Kraft-exact success-path cases/seed (2^L@L templates L1..10, singleton-degenerate, mixed splits) + all-zero/all-max/dense/wide controls.
- public-spec corroboration: recurrence == RFC 1951 §3.2.2 next_code verbatim (web-canon1.md).
- failure-path: partial-codes order differs base-vs-vehicle BUT unread at all 12 call sites (11x immediate-return-0 verified L7382/8757/8791/15266/15295/15558/15574/15879/16269/16285 + 1x fallback-overwrite L16304-10). Q1c concur pending memo FORMAL.
- iters: 10x256=2560 + guards -> ~522 (256 count + 10 start + 256 assign); R4 21K/31K trips. TIMING-WORTHY per FORMAL(c) order (bytes GREEN => slot timing).

## 2. B-hist lane-dial 2/8: GREEN (N-gates placeholder, Q1b rule pending)

- vehicles (mk_hist.py): hist2 (freq+f1, x2) + hist8 (freq+f1..f7, x8, +7KB stack noted) + 1-lane == existing scalar path (no code). sums-commute family.
- bytes-gate hist2 + hist8: 12/12 IDENT each + RT + units + smoke GREEN, warn0.
- N-gate: PLACEHOLDER 1024 both arms; re-tune (1 line/arm) awaits memo Q1b BINDING rule. 8-lane spill caution cited (flex3 web-hist1).
- TIMING-WORTHY per FORMAL(c) order (bytes GREEN => slot timing, mL9e + 24-cell sweep).

## 3. beds status (flex3-next)

- B-v2d: CLOSED compiler-subsumed (HINT-v2d-subsumed-1; Q2 reconcile pending). B-canon + B-hist: STATIC-DONE (bytes GREEN, timing = slot tail).
- ev: lanes/r28-r28-flex6 scratch-flex6/ (mk_* + enc-* + canon_diff.c + gates + TSVs + web notes). LANE-R28-FLEX6 follows at wrap.

## consumes

ANSWER-r28-flex3-2-FORMAL(c) (order) + DROP-r28-flex3-p1locus1 (bed specs) + flex3 web-hist1 (spill caution, cited-not-copied) + RFC 1951 (public spec).
x-sib: memo (Q1/Q2 owner; bed verdicts owed back); land (timing tail = R29/slot).
