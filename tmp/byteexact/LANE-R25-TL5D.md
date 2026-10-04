# LANE-R25-TL5D (hunter, flagship tL5d-DECODE separation; HOLD, fully gated)

- base: lanes/lane-4 @7b4e78291 (R24 land, tL5d pure-PGO SHIP +8.2 tip).
  lane branch lanes/r25-tL5d. verdict: HOLD (bank B1B2a + beds). caveman.

## 1. mission S41 + outcome

- separate banked B1P2 (b9f61d10): R1m + sym + build-2 + stacking hunt.
- outcome: P2-collider found + dropped (14/14 uniform -5.6 stack); B1B2a
  vehicle (0c86de68) gated n=35: tL5d +3.3% OV stack / +2.0% OV code, 0
  slower. bar (>=5 SEP flagship) MISSED -> HOLD. no laypad (RED path).

## 2. beds (all first-hand, byte-gated)

- S4 sym x4-split KILLED (8023350a, bed ab/dec-s4-killed.c): x8 rounds had
  6 qK reloads/round; x4 + branchless + checked-fallback passed -S 4/4
  (0 [sp], branchless) + bytes (9/9 + units 1076/0 + smoke 1232/0) but local
  10/13 SLOWER (-16% med, -31..-71%). sym is ILP-bound, not load-bound;
  narrowing dead fully. stack-gate skipped with cause (code -16% unstackable).
- B2a tab-zero-delete BANKED (in B1B2a): D1 theorem => scatter overwrites
  every cell; zero loop dead (~16K stores, -S build 223->203, 0 memset).
  SUPERSEDES memo buildmemset1. B2a-add ~+0-0.8 (cross-run inferred).
- R1m oracle bed CLOSED (KEEP check1): hunter-ran memo recipe (matches-prefix
  + one lit-esc run>>bound). 16/16 oracle-refused + ON-refused + OFF-ok;
  4/4 controls agree. Apple refuses incl run=bound+1. sidecar FORMAL 48/48
  EXACT-concur. closes Q1 + Q3-carry. removal UNSOUND, ever.
- B1/P2 splits (98420507/d49f4128, 9/9): P1 collision probes did their job.
- scout tL1d/mL9d (census_cli, EXACT-concurs R24): tL1d same-shape; mL9d
  lit-heavy same-engine; zeros floor. NO PIVOT (shared engine).
- replay read: ~45 lean insns + ~12 predicted br/token; suffix->match ~15cyc
  floor vs ~20cyc measured = near floor. R1c/ubfx/tables killed by analysis.

## 3. Air (prereg v1 601d2929 + v2 761f2e77/f7fd900d + v2.1 5a82671c, witnessed)

- P1 n=14 std, 6 arms, exit 0, all gates green: code NEW +2.7 OV (14/14,
  drop-1 3SEP<5); stack NEW -1.8 OV (14/14 neg, RED); B1 +8.0 OV (14/14);
  P2 -6.0 OV (14/14). falsifier clean. load flat, bb none.
- G1 n=35 std, B1B2a, exit 0, green: code +2.0 OV 0/24; stack +3.3 OV 1/24
  (tL0d +1.6 SEP non-flagship; tL9d +5.2 OV median-no-bands). 0 slower.
  drop-1: 0/24 + 1/24 same-cell (clean). B1 +8 regressed (n=14 magnitude
  noise; direction real). HOLD, no laypad.
- serial: GO->CONFIRM(idle 1.32)->claims->submit; continuous hold; 327s
  P1/G1 gap verified; RELEASE verified (idle 1.72, 0 claims, remote clean).

## 4. bytes (B1B2a 0c86de68 tree; NEW f0d1c016 superseded)

- B1B2a: 9/9 MATCH vs tip + units 1076 PASS/6 xfail/0 fail x2 (default +
  TRUE-scalar) + smoke 1232/0 x2 + FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0
  + D77 57904/0 (all tip-vs-tree, 0 NEW) + warn0 + -S (x8 intact, build 203).
- NEW: 9/9 + units x2 + smoke x1 + FULL/HOLD/FRESH/D77 0 NEW (superseded).
- B1/P2 probes: 9/9 each, warn0.

## 5. pp (both conventions; R25 matrix gaps, gap-share = rel x (1+gap))

- G1 stack tL5d: +3.3 rel-pts OV; gap -45.5% (#11) => +1.8pp.
- G1 code tL5d: +2.0 rel-pts OV => +1.1pp.
- P1: NEW-code +2.7 => +1.5pp; B1 +8.0 => +4.4pp (n=14, regressed).

## 6. bank + R26 seeds

- bank: B1B2a src 0c86de68 (lane tree) + B1P2 b9f61d10 (staged, superseded)
  + splits + all beds/drops. P2 NEVER in PGO stacks (collider, 14/14).
- seeds: replay-chain floor needs algorithmic (not peephole) ideas; sym
  ILP-bound (widen, never narrow); B1B2a +3.3 is the stack to beat;
  tL9d +5.2 OV (median there) hints cell-specific weights; warmed rig moot
  for median-bound ship math (sep1 scoped: bands only).

## 7. comms

- Q1 filed -> hunter bed -> sidecar FORMAL 48/48 -> CLOSED. drops: sym1,
  r1m1, scout1, prereg1, prereg2, verdict1 (1-msg-per-drop kept).
- consumed: memo sep1/r1mrig1/symspill1/buildmemset1 + R24 census1/prof1/
  stack1/shipverdict/Q2/Q3 + matrix-1/2 (gaps) + dispatch CONFIRMs/witnesses.
- dispatch: BUS-UP/GO/CONFIRM/RUN-START/RUN-STOP x2/RELEASE all tripled.
