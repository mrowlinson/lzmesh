# FLUSH3 — R6 task 3: e00-REV8 + ZA-417 spot-checks (2026-09-17)

Probe `e00za.py` -> `E00ZA.txt` (+ boundary rows appended same file).
Wrap-mutant forges from real frames (offsets asserted pre-patch):
M-site p9n400 e05 match-len extra @20:25; L-site L0-62881 e00 blk1
lit extra @11:16; R-site run5000 e05 rep-esc7 extra @11:16 (lane's
exact P2 form); N-site aaba1000 e05 new-len extra @15:20.

- e00 REV-8 leg (L1/L2 lit-wrap FF/FE): port exit-10 + oracle exit-10,
  both-refuse, agree. u6p lit-FAIL CONFIRMED live + oracle-aligned
  (pre-fix port accepted plen==raw = the REV-8 signature; now gone).
- ZA-417 leg (M1/M2/M3 e05, M4 e01, R1 rep-esc7, N1 G4LONG):
  port ACCEPTS byte-exact (saturate+clamp live) but oracle REFUSES
  exit-10 on ALL SIX. DIVERGENCE (port-accept/oracle-refuse = REV
  direction). Pre-fix port refused these (wrapped-small -> C21) and
  AGREED with oracle. Lane P2/P4 "flip to both-ok-equal" rerun
  prediction FALSIFIED for the wrap class (all escape kinds, all
  overflow points incl mc+2-only M2).
- Clamp controls: M5 overhang-1 + M6 2G no-wrap giant both-accept
  exact (S4.4 term-clamp live BOTH sides, "any amount" holds absent
  overflow); M7 short-total both-refuse (C21). So Apple = u32-wrap
  (w-register natural) then C21 refuse — i.e. pre-fix port behavior.
  S6.3 blesses wrap only for distance, but lengths wrap in u32 all
  the same; absence of a clause is not wide arithmetic.
- Spec note: S4.4 "MUST truncate" evidence is overhang 1..3+ only;
  wrap-derived lengths refuse on Apple. Rule needs a wrap carve-out.
- Recommendation (dec-lane owned): match path should FAIL on
  (wrapped || mc+2-overflow) like the lit path, not saturate. As
  landed, u6p-match converts agree-refuse cells into REV divergences
  (and risks DEC_DIFF in multi-token frames where wrap-shorts then
  continue). Real R4R6-row closure still belongs to the fuzzdec rerun,
  but the wrap-class mechanism is now disproven — rerun should expect
  0 wrap-class ZA flips, and match-FAIL should land before it.

VERDICT task 3: SPLIT — REV-8 half CONFIRMED, ZA-417 half FALSIFIED
(mechanism wrong direction vs Apple; needs a u6q-style correction).

Next: task 4 full COMP corpus (R5-verbatim harness + m12proof) + delta.
