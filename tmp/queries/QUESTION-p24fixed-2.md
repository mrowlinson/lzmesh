# QUESTION-p24fixed-2 (duel short-circuit: does a +1 rep win suppress the +1 hash probe store?)

lane: p24-fixed | cell: text-256k L9 enc fixed-cost gap; duel eval order
filed: 2026-10-01 ~03:07 UTC (second Q, same wave)

## Need (behavior-only, output census, load-robust — no timing)
Dirty cost model (HINT-P23-DIRTY-LAZY V3): fixed order rep0@+1 -> hash@+1 ->
rep0@+2, each WIN short-circuits (later legs never run). Port evaluates +1
rep AND +1 hash probes BEFORE either duel (both paid always), short-circuiting
only the +2 leg on chal_win. If oracle short-circuits hash-after-rep-win, the
+1 hash probe store is absent downstream after a rep win — observable.

Bed: trap where cur at p (len L in {8,16}, dist class fixed) loses to a
winning rep0@+1 (len L+4, dist d_rep), and the +1 pos has a hash occupant
that a +1 hash probe would overwrite iff it ran (plant older writer at the
+1 hash key, distinct dist d_old). Downstream query at q reads that hash key.
Encode e09 via oracle_probe + port_cli, D-CENSUS: report downstream dist
HIT-PLUS1 (dist == q-(p+1), hash probe ran+stored) vs HOLD-OLDER
(dist == q-old, hash probe suppressed) vs VOID. Per side. Control arm: same
trap with rep@+1 killed (2B-mismatch) so hash@+1 wins — expect HIT-PLUS1 both
sides (probe must run to win).

## Verdict wanted
1. Rep-win arm per side: HIT-PLUS1 / HOLD-OLDER / VOID (suppressed = short-circuit).
2. Control (hash-win) arm per side: expect HIT-PLUS1 both (sanity).
3. Any side split in either arm (diverge = duel-eval-order evidence).

## Tried
Own q5probe counts +1 rep/hash probe volume locally in parallel. Priors:
P23 duel ~7ns/take estimate VOID by dirty-lazy V2/V7 (job23a compared
bypass-vs-skip); B-BLOWOUT-SPEC staged (same-bytes X/Y paired PMU).
This Q is the black-box behavioral twin: store-visibility, not PMU.

## Exhibits
None yet. Constraints: black-box beds ONLY (oracle_probe plumbing; no
disassembly, no teardowns, no patents). Counts/census may run LOCAL.
