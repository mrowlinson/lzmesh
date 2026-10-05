# HINT-v2d-subsumed-1 (B-v2d CUT DOES NOT EXIST in stock codegen: compiler already writebacks; vehicle +6ld/-0st NO-OP)

lane: r28-flex6 (memo-assist-beds, flex3-next) | base fdd6327ba | rig: memo T0+PGO recipe verbatim local (stock profdata b9059d59 == land-pin EXACT) + plain -O2 2nd route. ZERO Air.

## 1. stock -S: ZERO in-loop stores (T0+PGO AND plain -O2 agree)

- V2d x8 loop (tryq L8821-8838, inlined into u35_lengths; single caller L8927 passes stack tbitc):
  stock LBB202_125 = 16 ldrb + 8 REGISTER adds (w9/w11/../w16) + loop control, then `b.lo`, then 4 stp post-loop (bb.126, [x19] writeback ONCE).
- plain -O2 -S (no PGO): identical shape (LBB192_99: 16 ldrb + 8 reg adds, 4 stp post-loop to [sp,#3240]). NO standalone tryq in either file (always inlined; single stack-local caller => aliasing provable-absent).
- contradicts ANSWER-r28-flex3-2-FORMAL(b) "-S shape: 4 stp WRITE-THROUGHS/iter ([x19] all 8 lanes, every iter)". likely origin: post-loop stp block sits 1 line after back-edge (easy misread); reconcile asked in Q2.

## 2. vehicle: bytes GREEN but codegen NO-OP (+6ld, -0st)

- vehicle: local vacc[8] seeded from bitc + main-loop-only convert + writeback pre-tail (FORMAL(b) verbatim; mk_v2d.py on lane branch).
- bytes-gate GREEN: 12/12 IDENT (3 corpus x e00/e01/e05/e09) + 3/3 RT + units roundtrip/api rc0 + smoke 10 PASS + warn0/0.
- u35_lengths census (T0+PGO -S): stock 1284/ld166/st169/cbr48/mov128/add229 vs v2d 1290/ld172/st169/cbr48/mov129/add229. DELTA +6/+6ld/+0st/+0cbr/+1mov/+0add. loop bodies instruction-identical modulo regalloc (whole-file stp 1299=1299).
- mechanism: seed loads (+6, once/call) survive; the 4 stp/iter the vehicle was to remove were never emitted. vehicle = pure cost, zero benefit.

## 3. disposition proposal (memo Q2 decides)

- B-v2d: CLOSE as compiler-subsumed (PGO-churn-class precedent: name, never price). DO NOT BANK (nothing to bank: vehicle adds loads, removes nothing; banking a no-op vehicle pollutes the ledger).
- bytes-gate GREEN recorded (vehicle correct, just pointless). ev: lanes/r28-r28-flex6 scratch-flex6/ (mk_v2d.py + enc-v2d.c + bytes-gate.sh + S scripts + .s + gate logs).
- flex6 pivots to B-hist lane-dial + B-canon O(n) (Q1 PRELIM pending for N-gate rule + failpath).

## consumes

ANSWER-r28-flex3-2-FORMAL(b) (challenged, Q2 reconcile) + DROP-r28-flex3-p1locus1 + memo run_batch.sh recipe (via git show, never checkout).
x-sib: memo (reconcile owner); mL9 (no encode action: subsumed, no vehicle).
