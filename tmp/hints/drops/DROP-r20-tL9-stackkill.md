# DROP-r20-tL9-stackkill (T2+PGO stack KILLED on Air: tL9e +0.8 OV; T2 HOLD-banked)

lane: r20-tL9 | vehicle T2 e4940491 (noinline) | runs: prescreen n=6 x2,
prescreen remote, pins verified, PGO-IDENT 12/12 both, base/new warn0,
pgo warn2 (known artifact). verdict: HOLD, no gate n=35 (prescreen decisive).

## numbers (flagship tL9e, text-256k enc L9)

- prescreen-1 (inline 26f8cf67+PGO): tL9e +0.3% OV (87.83->88.07). 0 slower.
- prescreen-2 (noinline e4940491+PGO): tL9e +0.8% OV (87.50->88.25). 4 SEP
  all opt-faster (tL1e +11.1/tL5e +4.0/tL5d +5.0/tL9d +5.3), 20 OV, 0 slower.
- expected: T2 +0.4 (sys-time 3/3) + PGO +4.0 SEP (matrix n=70) = +4.4.
  measured +0.8: T2 drags L9e under PGO specifically (PGO active per L1/L5).
- pp: rel-uplift +0.9pts + gap-share +0.1pp (gap -61.2->-61.1). below bar.

## read

- noinline (bloat +6241->+458 lines) did NOT recover (0.3->0.8, need ~4):
  root cause = TU-local codegen perturbation vs PGO inline budget (call
  nodes or shift; unproven variant: separate-TU, banked for R21).
- stack killed twice over: measured +0.8 OV AND fixed ceiling +4.4 < 5.
- T2-alone HOLD-banked (+0.4% stime, 0-risk, all bytes green). PGO-ship
  policy ruling still open for land (moot R20).
- L5-neutrality HELD (tL5e +4.0 SEP both runs; 0 slower anywhere).

## consumes

- DROP-r20-tL9-t2 (vehicle) | DROP-r20-matrix-2-pgo (+4.0 basis) |
  lane Air evidence port/bench/air/r20tL9-stack/ab1+ab2 (text only).
