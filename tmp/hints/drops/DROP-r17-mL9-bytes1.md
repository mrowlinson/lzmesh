# DROP-r17-mL9-bytes1 (union bytes GREEN FH: corpus + FULL/HOLD/FRESH/d77 + units-x2 + smoke-x2)

lane: r17-mL9 | base tip enc c5ed7082 (lane-4 @5ec2d5d4d) | new union enc 0e5d9667 (banked R16: tip + runscan-v2 + drain) | layout-pad 790077a0 control.
bins: 4 NVME CLIs warn 0 (base/union/runscan/layout) + oracle_probe staged + port_cli default/scalar warn 0.

## bytes (first-hand, NVME waves/r17-mL9)
- corpus 12/12 IDENT-4 (m0 pins EXACT R15: mixed 87875/34181/32799/32708; text 138269/82232/79704/79169; zeros 79/27/27/27).
- prescreen base-vs-union: FULL 12784/0 (93.9s) + HOLD 3008/0 (39.6s) + FRESH 3008/0 (34.4s) + d77 57904/0 (455.9s).
- prescreen base-vs-layout: FULL 12784/0 (254.7s, loaded box).
- units: default 1076/6/0 rc0 + TRUE-scalar 1076/6/0 rc0 (clean NVME-flag rebuild, -DLZMESH_SCALAR=1 in log), warn 0 x2.
- smoke oracle: default 1232/0 PASS (111.8s) + scalar 1232/0 PASS (109.2s), e05.

## open
- local35 + Air35 layout-perturbation A/B (union+pad 790077a0 vs union 0e5d9667) pre-ship gate; Air claim-poll next (matrix PGO done).
- 5th-SEP hunt awaits memo FORMAL (ANSWER-r17-mL9-1 ADD1, PMU 84 runs).

## consumes
- DROP-r17-matrix-1-matrix (R17 RANKED top-5 + R16-HOLDs UNCHANGED).
- DROP-r17-matrix-2-pgo (PGO 6/18 8th 0-slower, tL9d sliver OV).
- DROP-r17-tL9-shape1/drill1 (YF dead, flood OV-only on flagship — no action, text lane).
- ANSWER-r17-mL9-1 PRELIM (beds green, PMU running).
