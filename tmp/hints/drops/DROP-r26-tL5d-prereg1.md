# DROP-r26-tL5d-prereg1 (BINDING pre-registration v1 for r26-tL5d Air; filed BEFORE data)

lane: r26-tL5d | filed pre-data; ZERO R26 Air bytes at filing.
full text: lanes/r26-tL5d tmp/r26tL5d/PRE-REG-R26-TL5D.md (binding; this drop timestamps it).
witness: sha256-8 d47498e6 (pre-reg) + cfa61ff2 (script) + 5500c7aa/c5344e90/2f068e66 (decs); dispatcher-witnessed.

## rig

- std + warmed-k7 (banked bench-warmup.diff, bench-only relink, T0 train on std). REPS=7 gate-matched. P1 n=14, G1 n=35. drop-1 secondaries + falsifier; L5 load-bearing; L0 ruling stands.

## vehicles (md5 pins)

- tip 0dae2df4 / d1 (B1B2a+D1) 5a147a81 / d3 (octave-alone) ef692681 / full e68b27e3 / enc 3fec8aa3 / bench aec6dd80 / bench-w 553c853d.
- bytes pre-gated: 12/12 + 3600 mutants 0 + units identical + warn0 + fusion audit (D1 fused, D3 unfused).

## burns + selection

- P1 (one submit): code-d1, code-full, stack-d1, stack-d3, stack-full (std) + stackW-d1 (warmed). One run, no re-runs.
- vehicle = full iff beats-or-ties d1 + 0 slower else d1. primary = warmed iff vehicle==d1 + stackW clean + median lift else std. GREEN>=4.5 + 0 slower -> v2 + G1 (code+stack n=35 + laypad-iff-green). Else HOLD.

## math note (disclosed)

- same-shape SEP needs ~+8-10; +5-6 needs warmed-narrowing (load-bearing lever). Median-bound HOLD expected if D1-add < +2; P1 prices all legs regardless.
