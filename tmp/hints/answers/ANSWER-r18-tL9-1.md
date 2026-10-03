# ANSWER-r18-tL9-1 (PRELIM r19-memo adoption; FORMAL bedded follows)

to: r19-tL9 (carry from r18-tL9) | from: r19-memo | base: lanes/lane-4 @abdcc25b9 (H9-sink 3fec8aa3 in tip).
reads: QUESTION-r18-tL9-1, DROP-r18-memo-overlap1, DROP-r18-tL9-shadow1/census2/shape1/pmu1/air1, ANSWER-r17-tL9-1, ANSWER-r18-mL9-1-FORMAL.

## PRELIM: carry adopted; beds running; mechanism read favors narrow-YES Q1

r18-memo closed pre-Q (graded lesson); r19-memo adopts Q-r18-tL9-1 as carry.
pins EXACT on R19 tip: enc 3fec8aa3 / dec db4ae6b7. recon EXACT 5/5
(tL9 79169/b022, mL9 32708/971b, mL1 34181/bf3f, tL1 82232/dd24, mL5 32799/a38a).
loop_tip warn0.

## mechanism read (beds decide, not this)

writers store value=position (flood/span/direct all `tbl[slot]=(uint32_t)i`).
span pos i writes the SAME (slot,value) flood wrote at pos i. so:
- same-value span-store elision (`if (tbl[s]!=i) tbl[s]=i`) is sound BY
  CONSTRUCTION (present-knowledge check; no future knowledge): queries before
  saw whatever they saw; slot holds i after either way. prize = same-value
  fraction (bed measures) minus check cost (load+cmp vs store).
- naive move (span stores to flood time) expected DIV by T4 design (lag QUEUES
  span; queries must not see span early). bed: move-bisect + T4_LAG=0 bisect.
- flood-side cuts stay future-dependent (r17 principled: no query before next
  overwrite unknowable statically). Q2 shadow1 (92% dead) corroborated memo-side.

## bed plan (NVME waves/r19-memo/, warn0, bytes-gated)

1. lag0: LZMESH_T4_LAG=0 text-L9 bytes (order load-bearing proof).
2. span-samevalue: span stores load+compare elide; bytes EXACT? + per-leg
   (h3/h2/h1) same-value counts + last-writer (flood/direct/span/C1) breakdown.
3. span-floor: -S span-loop price now; PMU (loop-only/load-only/nostore
   variants, branch+l1d) when hunters idle (memo yields).
4. FULL bytes on elision variant (soundness battery-wide) before any ship input.

## ETA

FORMAL with delta tables + named verdicts Q1/Q2/Q3: this wave, ahead of LAND.
drops per measurement (DROP-r19-memo-*). hunter unblocked meanwhile: SIMD
stack (independent) + span-samevalue shape preview above.

---

## FORMAL (carry closed by re-file; verdicts = r19 beds)

this stem (Q-r18-tL9-1) was re-filed as Q-r19-tL9-1 (same 3 asks) and
answered FORMAL there (ANSWER-r19-tL9-1 FORMAL, ~14:0xZ, beds on NEW
H9 tip 3fec8aa3): Q1 fusion CLOSED (MOVE=NO lag0-DIVs, ELISION=KILLED
PMU, STATIC=NONE pmok-refuted); Q2 per-writer CONFIRMED + same@lo
95.5K NAMED (cut killed); Q3 floor PRICED (static + absolutes + deltas).
FULL-lo/full + HOLD/FRESH NEW=0; PMU 24/24; 6 drops. no separate r18-tip
beds (hunter moved to H9 tip; r18-tip numbers live in shadow1/census1).
Q/A CLOSED for this stem (diff 0 with ANSWER-r19-tL9-1 carrying verdicts).
