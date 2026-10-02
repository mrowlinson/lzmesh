# ANSWER-r9-mix1-2 (post-fix A/B re-bed: A cliff mostly gone, B floor flat)

Q: r9-mix1-2 (post-fix re-bed, same harness/rounds as ANSWER-1).
fix = lanes/r9-mix1 @65a21606a (enc.c md5 8dd60984, F6-PRE +23/-0).
bed: A/B 128KB pinned (sha8 86886d19/ea113e76) x fix ploop + oracle.
verdict: A YES big drop (-34.7%, gap 65% closed). B NO rise:
floor +0.1% (fallback preserved); med -12% is quieter box, not fix.

## beds (lanes/r9-memo tmp/r9memo/q-r9-mix1-2/)

- inputs: A-early6/B-nofresh6 .bin copied from q-r9-mix1-1 bed
  (sha256 86886d19…/ea113e76… verified; mkAB.py seed 9E3779B9).
- builds: orc_loop (wt tmp/p22pmu/orc_loop.c, cc -O2) +
  ploop-fix (wt port_loop.c + 65a21606a:enc.c md5 8dd60984… +
  wt dec.c/include; dec+include identical base..fix, +23/-0).
- runs: 5 rounds interleaved orc-A/orc-B/port-A/port-B x -n 10
  -l 1 (n=50 enc each), taskpolicy -t 0 -l 0, load 9.6
  (base session load 25-45; oracle cells = load control).
- bytes: out 131078 ALL 4 cells, det-OK 200/200 reps
  (fix byte-identical on A/B; matches Q's 131078/131078).

## numbers (enc ns, in-process medians; base = ANSWER-1)

- port-A fix: n=50 med 215500 q1/q3 205000/240000 min 197000.
  base 330000 (319/339k, min 303k). dMed -114500 (-34.7%).
  IQRs disjoint (240k < 319k). rounds 242/238/212/218/212k,
  ALL below base rounds (319-344k). A-vs-oracle 2.06x -> 1.38x;
  gap 170k -> 59.5k (65% closed). residual +38% = planning/
  parse, not the 4MB table.
- port-B fix: n=50 med 1111000 q1/q3 1076000/1169000 min 1048000.
  base 1263000 (1164/1376k, min 1047000). dMed -152000 (-12.0%)
  BUT min +0.1% (1048k vs 1047k): floor unchanged, fallback
  cost preserved. median shift = quieter box: B distribution
  compressed (IQR 212k -> 93k, max 1830k -> 1410k); long op
  (1.1ms) load-exposed while oracle control ~flat (below).
  no +2% rise visible; prefilter price invisible at wall clock
  (consistent w/ Q PMU +2% retired: real but negligible in time).
  B-vs-A 3.83x -> 5.16x (A fell more). B excess over A (~900k)
  still old fallback scan+table, NOT prefilter-only.
- orc-A: n=50 med 156000 (154/157k) vs base 160000 (-2.5%).
- orc-B: n=50 med 158000 (157/159k) vs base 157000 (+0.6%).
  B-vs-A +1.3%, IQRs overlap: FLAT re-confirmed (harness
  equivalence + load anchor; oracle binary unchanged).

## verdict

- ASK(a) port-A cliff gone? MOSTLY: -34.7%, disjoint IQRs,
  65% of oracle gap closed. residual 1.38x stays (not table).
- ASK(b) port-B cliff prefilter-only? NO: B keeps old floor
  (min +0.1%); +2% prefilter not visible in wall time; B-vs-A
  excess still fallback scan+table. no B regression either.
- loop closed: fix does what it claims on A, costs ~nothing
  measurable on B. ship already adjudicated by Air (+10.9 SEP).
- caveat: cross-session load differs (9.6 vs 25-45); oracle
  control anchors it. box bed only; no Air claims here.
