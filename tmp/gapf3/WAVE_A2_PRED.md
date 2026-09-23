# WAVE A2 predictions (make-up, committed pre-run)

Root cause A1/A2/A4: 1B-kill splits match into 2 takeable halves (Δ~3B =
extra-token cost, NOT miss). A3/A5-D16M/A2-far: isolated match in random
carrier drowns in raw fallback (02-S5.3 steps 3+4). Fix: full-region kills
+ dense plantings + compressible (Q-run) carriers.

P-A1m (2 cells, seed11 take+FULLkill L=200 D2248): Δ ∈ [150,210]. take t=2.
P-A2m-near (2 cells, 24xL32 take+FULLkill): Δ/24 ∈ [18,31]; takes≈16 (Δ≈384)
  per observed d=16 (lottery signal, NOT 24/24 — P-A2 original FALSIFIED).
P-A2m-half (2 cells, kill q0-11 / kill q12-23): localizes takes per half;
  predict Δhalf1/Δfull ≈ 9/16, Δhalf2/Δfull ≈ 7/16 (±3/16).
P-A2m-far (2 cells, 200xL200 dense, D 20K..4M, take+FULLkill):
  takes=Δ/192 ≥ 180 (odds ≥ 0.9).
P-A3m (7 cells, Q-run carrier, L=4/6/8/9/12/16 + baseline): enc(L16) <
  enc(L4)-3 AND enc(L9) <= enc(L8). Below-threshold lits ≈ baseline+L.
P-A4m (2 cells, 80x64B take+FULLkill): Δ > 2000.
P-A5m (2 cells, 100xL500 dense, D 1M..16M, take+FULLkill): takes=Δ/492 ≥ 80.
All cells MOK=1 term=1. Falsifier: any Δ<=0.
