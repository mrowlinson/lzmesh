# DROP-r25-tL5d-sym1 (S4 x4-split KILLED: sym loop is ILP-bound, not load-bound; B2a dead-zero BANKED)

lane: r25-tL5d | flagship tL5d-DECODE | base 7b4e78291 + B1P2 b9f61d10 | rig: NVME ab/ (dec copies + rotated interleave, byte-gated 9/9).

## KILLED: S4 sym x4-split (dec 8023350a, bytes-clean, -S slim, local SLOWER)

- mechanism: x8 rounds had 6 qK folded reloads/round (-S). x4 groups (lanes
  0-3/4-7) + branchless len-check (ok=(len-1)<maxlen, ck+=len&mask(ok)) +
  checked-fallback on fail (exact round-robin FAIL state, cold-only).
- -S gate PASSED 4/4 loops: 0 [sp] refs, single loop-back branch each (was
  6 reloads/round). per-sym ~13 ALU vs ~11 + 0.75 reload + 1 never-taken br.
- bytes: fnv MATCH 9/9 non-empty (e01/e05/e09 x 3 corpus) + roundtrip OK +
  units 1076 PASS / 6 xfail / 0 fail + smoke 1232/0 PASS. warn0.
- local: 10/13 SLOWER. interleave n=10 med -16% (7/10); n=50 x3: -71%/-31%/-40%.
  box load ~50 (noisy) but 10/13 one-sided + mechanism concur: sym loop is
  ILP/latency-bound (8 independent lane chains overlapped; measured ~5cyc/sym
  vs load floor ~1cyc/sym). x4 halves chain overlap AND lengthens per-lane
  chain (cset/csel before ck-advance). narrowing = wrong direction, FULLY.
- bed saved NVME ab/dec-s4-killed.c. x8-branchless also dead (same spills +
  longer chains). regalloc-pin (asm) parked as last resort (fragile).

## BANKED: B2a tab-zero delete (dec f0d1c016, bytes-clean, local inconclusive)

- mechanism: D1 complete-code theorem => scatter writes every cell exactly
  once; single_sym leg fills all tab_n. success paths fully overwrite tab =>
  pre-zero loop (tab_n stores) dead; FAIL tab-state unobserved (caller stack).
  saves ~16K stores/decode (main tables) ~0.5% cell, slim-shape (stacks ok).
- bytes: 9/9 MATCH vs B1P2 + smoke 1232/0 PASS + units 1076/0. warn0.
- local n=50 x3: 1/3 faster (-0.7%), below noise floor. Air decides.

## replay read (no bed yet)

- fast loop ~45 lean insns + ~12 predicted branches/token; chains: suffix
  bitpos->peek->d->match (~15cyc) is the floor; measured ~20cyc/tok = near it.
- KILLED by analysis (no bed): R1c circular-recents (reg-moves -> L1 store,
  ~0); suffix-ubfx (variable width, no such insn); ml/dist tables (+latency).
- live: R1m oracle bed (Q filed separately) + stacking-code hunt.

## consumes

- ANSWER-r24-tL5d-2-FORMAL (open legs) | DROP-r24-tL5d-{prof1,census1,stack1} |
  own -S (asm/dec-{b1p2,s4}.s, substream extracts).
