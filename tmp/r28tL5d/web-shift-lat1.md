# web-shift-lat1 (Firestorm shifted-ALU latency: F1 depth recount)

lane: r28-r28-tL5d | date 2026-10-05 | sources (public, black-box uarch):
- https://dougallj.github.io/applecpu/firestorm.html (overview: ALU+shift =
  1 uop but 2 int issues; 11-issue contrived sustain)
- https://dougallj.github.io/applecpu/firestorm-int.html (ADD-extend: LAT 2,
  TP 0.333, Uops 1, Int 2)
- https://dougallj.github.io/applecpu/measurements/firestorm/AND_reg_lsl_32.html
  (AND-reg-lsl: Retires 1.000, Issues 2.000, Int-issues 2.000)

## finding

- Firestorm ALU-with-shift/extend: 1 uop, 2 int-issue slots, LAT 2 class
  (ADD-extend LAT 2 measured; AND-lsl 1uop/2issues measured, LAT inferred 2
  same class). Unshifted ALU: LAT 1, 1 issue.
- F1 recount (compiler asm): baseline 9 uops/~10 int-issues (has add+lsl#3
  shifted); F1 8 uops/~9 int-issues (has and+lsl#3 shifted). F1: -1 uop,
  -1 int-issue, load-side depth EQUAL (4c both), sb-side +1c (lsl->sub->and).
- implication: throughput-bound loop => F1 slight win; latency-bound =>
  slight loss. SFX chain likely throughput-bound (8-lane bitpos interleave
  hides lane latency) => lean win, but MARGINAL either way. memo skeletal
  NEUTRAL-sup stands; SILICON (slot-4th gate) decisive. no spec change.
