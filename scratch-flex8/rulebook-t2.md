# T2 phase-split verdict rulebook (flex8 DRAFT v1; thresholds need memo bind Q2d)

owner-consumer: r28-r28-tL5d (mechanics + job owner). flex8 = stager only.
rig: tL5d phasesplit.diff @1261d3267 (slot-4th), env-gated L0-solve vs
emit_write timers, REVERTED before any ship claim. arms: std vs warmed-k7,
SHIP tip, cells mL0e + tL0e + mL1d.

## required bed telemetry (non-optional; norm alert)

- per-BLOCK phase gaps (solve/us, emit/us) + blocks/cell + cell count.
- total gap/cell + rep count + sum-check: solve_gap + emit_gap vs total_gap.
- PMU fallback (iff gap-vanishes): LLC-miss delta warmed-vs-std per L0 block
  on mL0e + miss level attribution if available.

## decision table (DRAFT thresholds)

- SOLVE-HOSTED iff solve-phase gap >= 75% of total AND sum-check within
  +-1pt AND tL0e-null holds (<1pt) AND mL1d direction-consistent.
  => solve-lean hunt OPENS (prefetch/solve-layout; price-before-burn;
  PMU first; vehicle must clear >=5 SEP + 0 slower bar itself).
- EMIT-HOSTED iff emit-phase gap >= 75% of total (same sum/null gates).
  => REOPEN put vehicle (contradicts static; trust bed).
- SPLIT iff both phases >= 25% (same gates). => price each side.
- VANISH iff total gap < 2pt. => Heisenberg; PMU fallback decides:
  CONFIRM D-residency iff LLC-miss-delta x 96ns >= 50% of R27 gap (19us
  class); else REOPEN (third host hunt; BP stays killed per flex8 upper
  8.2us + memo 2.3us).
- RIG-BROKEN iff |solve+emit-total| > 1pt. => fix rig, no verdict.

## falsifiers carried into the bed

- PM-trigger >= 26% (matrix scale) REOPENS BP via PM path (kill cond).
- evictor < SLC (8MB) with gap-confirmed-in-solve => D one-shot DEAD;
  steady-state or third host must carry (see DROP-r28-flex8-warmed1 #3).
- canon-!=len (2560 irregular/block) is the largest BP mass; any BP
  revival must price it first.

## prize discipline (unchanged)

rig delta itself is NEVER the ship claim. vehicle >= 5 SEP + 0 slower
ALL affected cells + layout-perturb PASS + FULL/HOLD/FRESH/d77 NEW=0.
