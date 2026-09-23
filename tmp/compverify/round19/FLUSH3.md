# R19 FLUSH3 — Task 3 B2 census LIVE + P0-non-growth HOLDS (port-side)

B2 (B2-CENSUS.txt, 42/42, D1-shape + D2-D5/FLIP breadth):
- 6/6 native-u replicas accept byte-exact (first len extra ->
  FF+u32le(native)): D1-D5 + FLIP (u = 0x14/0x14/0x0a/0x14/
  0x14/0x04, all <=254 = old u6q refuse range).
- 13/13 twin pairs identical (over-long(u) vs 1B-twin(u),
  u=0..27+254): 3 accept-pairs (u=18/19/20, outputs 45B,
  u=20 == D1 exact) + 10 both-refuse pairs (structural
  checks fire identically through 5B form = no fail-open).
  Form-equivalence PERFECT incl u=254 boundary.
- u>=255 floors refuse (mc-overrun structural, no twin
  possible) — INFO, correct direction on D1 (no room).
- B1 trio re-proven: L=96 accept-exact, L=95 refuse, L=125
  refuse (M35-T5 trio holds port-side).
- P0: trunc/badEND/garbage refuse; run22/u19n24/u28n39/
  AABA100 accept+self; unit refuse-pins all green (B1/Q1/
  C21/wrap/underlong binaries 19+20+17+12+8+17+84 XFAILs
  intact). Zero accept->refuse anywhere. c19 accept-only
  holds (twin 1B path = M33 behavior, 5B now mirrors it).

Findings (lane-owned, NOT c19, NOT refutes):
- F1 B1-interior: L=97..124 REFUSE port-side (P1 rule says
  oracle accepts [96,124] via clamp). = KNOWN u6v replay-
  widen/clamp GAP (0/415 in-wall per GAPLOG-c19b FLUSH1),
  M33-inherited; c19-unreachable (1B path, no FF). Oracle
  adjudication owed at wall-lift (confirm oracle clamps
  L=97..124 on z100-shape) or lane review.
- F2 mc-window: D1-pos0 take accepts mc 25/26/27 (u=18/19/20,
  outputs differ, all 45B) on BOTH forms. M33-inherited 1B-
  path leniency (twin agrees); oracle-precision UNKNOWN
  (wall-blocked). Lane-owned precision question.

M35-T5 c19 12/12 oracle-accepts second-hand here; R19 adds
first-hand port-side decode-through proof (6 replicas +
13 twin-pairs + trio).

Next: Task 4 durability + pins + primes (durable.py).
