# DROP-r19-mL9-bytes1 (V1 bytes: units 1076/6/0 x2 + smoke 1232/0 x2 + vacuous-catch)

lane: r19-mL9 | V1 enc 8784f62e (u37_best prefetch hoist, L9-only).

## green
- units default: rc0, 1083 anywhere / 1076 linestart / 6 XFAIL / 0 FAIL. (NVME units_default.log)
- units TRUE-scalar (LZMESH_SCALAR=1 rebuild): rc0, IDENTICAL 1083/1076/6/0. (units_scalar.log; R13-void honored, real rebuild)
- smoke e05 x2 (tip-vs-V1 differential, seeds [0,76,77]): 1232/0 PASS both, 48.8s. (batt_v1b_smoke/smoke2)

## VACUOUS-CATCH (own goal, fixed)
- first d77 (57904/0 PASS) + full/hold/fresh were V1-vs-V1: tree ./port_cli had been rebuilt from V1 src post-commit. VOID, not evidence.
- fix: cli_tip built from staged enc-base.c (md5 3fec8aa3, recon OK); REAL d77+full+hold+fresh (cli_tip-vs-cli_v1) running as batt_v1b_*.
- related: nf-sweep oracle mixed TIP/V1 mid-run (tree rebuilt under it); verdict stands (prefetch NOOP by construction; DIV scope all e09-alphabet either way). noted in LANE.

## pending
- batt_v1b_d77/full/hold/fresh verdicts -> DROP-bytes2 -> Air slot request.
