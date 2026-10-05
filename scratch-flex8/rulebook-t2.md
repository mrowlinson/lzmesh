# T2 phase-split verdict rulebook (flex8 v2 BINDING per flex8-1/2-FORMAL; land-tail 15:2xZ)

owner-consumer: r28-r28-tL5d (mechanics + job owner). flex8 = stager only.
v2 changes: recount EXACT (u35 1545/239/175/142/138/11 vs memo PGO, ops 5/5,
recount-u35.log) + split CONVERGED ~4-5K irregular + evictor ~3MB tiered
(SUPERSEDES 128KB + one-shot-DRAM-or-nothing) + norm per-cell 19us/8 blocks +
26% bar + thresholds CONFIRMED (75%/+-1pt/null/PMU-50%).
rig: tL5d phasesplit.diff @1261d3267 (slot-4th), env-gated L0-solve vs
emit_write timers, REVERTED before any ship claim. arms: std vs warmed-k7,
SHIP tip, cells mL0e + tL0e + mL1d.

## required bed telemetry (non-optional; norm alert — BINDING)

- per-BLOCK phase gaps (solve/us, emit/us) + blocks/cell (= 8 for mL0e) + cell count.
- total gap/cell + rep count + sum-check: solve_gap + emit_gap vs total_gap.
- denominator: 19us = per-mL0e-cell (6% of 319us); per-block share 2.375us.
- PMU fallback (iff gap-vanishes): LLC-miss delta warmed-vs-std per L0 block
  on mL0e + miss level attribution if available.

## decision table (BINDING thresholds — CONFIRMED no amendments)

- SOLVE-HOSTED iff solve-phase gap >= 75% of total AND sum-check within
  +-1pt AND tL0e-null holds (<1pt) AND mL1d direction-consistent.
  => solve-lean hunt OPENS (prefetch/solve-layout; price-before-burn;
  PMU first; vehicle must clear >=5 SEP + 0 slower bar itself).
- EMIT-HOSTED iff emit-phase gap >= 75% of total (same sum/null gates).
  => REOPEN put vehicle (contradicts static; trust bed).
- SPLIT iff both phases >= 25% (same gates). => price each side.
- VANISH iff total gap < 2pt. => Heisenberg; PMU fallback decides:
  CONFIRM D-residency iff LLC-miss-delta x 96ns >= 50% of 19us gap;
  else REOPEN (third host hunt; BP stays killed per flex8 upper
  8.2us + memo 2.3us).
- RIG-BROKEN iff |solve+emit-total| > 1pt. => fix rig, no verdict.

## falsifiers carried into the bed (BINDING)

- PM-trigger >= 26% (matrix scale, s3-depth>10) REOPENS BP via PM path
  (19us/74.4us-at-100% math CONCURRED; PM-when-fired 35-40K flex8 audit).
- evictor ~3MB full-pass class (SUPERSEDES 128KB reuse distance; 128KB
  retained as per-cell floor): 3MB evicts L1D fully, churns L2/SLC
  partially → tiered attribution (L2 1.2us / SLC 6.6us / DRAM 22.7us
  one-shot bounds); PMU LLC-delta ARBITRATES the mix. bed VERIFIES cell
  order from rig logs (recompute if blocked/seeded).
- canon-!=len (2560 irregular/block) is the largest BP mass; any BP
  revival must price it first.
- split CONVERGED: irregular ~4.4K (flex8) ≈ ~5K (memo); 10.4K = UPPER
  envelope; BP-kill ROBUST under all three (margin 2.3x carried).

## prize discipline (unchanged)

rig delta itself is NEVER the ship claim. vehicle >= 5 SEP + 0 slower
ALL affected cells + layout-perturb PASS + FULL/HOLD/FRESH/d77 NEW=0.
