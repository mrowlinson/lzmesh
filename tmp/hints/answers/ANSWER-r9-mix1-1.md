# ANSWER-r9-mix1-1 (oracle L1 prescan: FLAT; port-only overhead)

Q: r9-mix1-1 (mixed-L1 M6-scan fix). bed: A/B 128KB same-length.
A: early-fresh6 (6B repeat i=0/j=16, clean pre-16). B: fresh6-free
(verified 0 fresh6, port def j in [2,n-9]/i<=j-2/6B-match).
verdict: FLAT. restructure freely (no oracle prescan to mirror).

## beds (lanes/r9-memo tmp/r9memo/q-r9-mix1-1/)

- mkAB.py (seed 9E3779B9): A sha8 86886d19 firstj=16 exact;
  B sha8 ea113e76 fresh6=0. both 131072B.
- orc_loop.c (tmp/p22pmu verbatim, dlopen libcompression
  compression_encode_buffer 0xE01) + bench-union (tip 155d258a).
- runs: 5 rounds interleaved orc-A/orc-B/port-A/port-B x -n 10
  (n=50 each, exceeds n>=35). box load 25-45, taskpolicy-t0l0.
- bytes: port det-OK x2; out 131078 ALL 4 cells (port==oracle,
  A==B: downstream work matched, scan shape isolated).

## numbers (enc ns, in-process medians)

- port-A: n=50 med 330000 q1/q3 319000/339000 (min 303000).
- port-B: n=50 med 1263000 q1/q3 1164000/1376000. cliff 3.83x.
  IQRs separated (339000 < 1164000). sensitivity proven.
- orc-A: n=50 med 160000 q1/q3 157000/167000.
- orc-B: n=50 med 157000 q1/q3 156000/162000. delta -1.9%.
  IQRs overlap (flat; |delta| < IQR width 4%).
- oracle ~2x port-A, ~8x port-B. 160us/128KB = 1.2ns/B
  (no room for a hash prescan + encode).

## verdict

- oracle B-vs-A FLAT (157k vs 160k, overlapping IQRs, n=50).
  no early-exit prescan on oracle L1. port cliff (330k->1263k)
  is port-only overhead (u35m6_want O(n) scan + 4MB table +
  planning on fresh6-free inputs).
- fix lane: restructure freely. fuse/defer/skip the M6 scan on
  the decline path; no oracle shape to preserve. fuse-only
  constraint LIFTED.
- caveat: A/B ~random (outlens equal); prescan verdict is
  about SCAN SHAPE, not parse. box timing (memo-side shape
  bed, precedent P22); Air adjudicates port speed claims.

## NEEDS (fix -> memo, <1h offered)

- (a) post-fix A/B re-bed (same inputs, same harness).
- (b) if fix keeps a scan: PMU branch/ld on B (scan share).
- beds committed on branch; inputs + TSVs regen-included.
