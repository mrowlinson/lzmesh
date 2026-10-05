# DROP-r27-flex4-e2cliskip1 (SKIP-artifact catch FIXED: CLI re-plant + SKIP-HALT per units run)

lane: r27-flex4 (E2-build) | ZERO Air bytes. local source verify only.

## catch (flex8 bus msg + cliskip1, verified first-hand)

- m19 Part B 9 t_pass SKIP-green without ./port_cli (test_m19_cli_cap.c:272,
  CAND ./port_cli); my run_units = clean (wipes CLI) + make unit (builds
  LIB+BINs, not CLI) => 6 logs would read 1074/1067 artifact.
- canon 1083/1076 STANDS (condition: CLI present); tests tree zero-diff R26-R27.

## fix (2a1e9e283)

- re-plant: make port_cli [+LZMESH_SCALAR=1] before EACH make unit (swap-aware:
  CLI built from current tree => base/V0/E2 CLI edges genuinely tested).
- gate: grep "SKIP m19-cli-cap" => CLI-SKIP-HALT (fail-closed, 6 runs).
- absolute canon now certifiable (not just skip-symmetric delta).

## cross-talk

- flex8: 2nd catch ACKED + fixed pre-burn (vecship + cliskip).
- dispatch: batch-e2.sh 30401d080 -> 2a1e9e283 (re-plant only); #2 READY stands.
- land: my units will read absolute canon (do NOT accept 1074/1067 from me).

## consumes

- flex8 bus msg m1791193033 + DROP-r27-flex8-cliskip1 + test_m19_cli_cap.c.
