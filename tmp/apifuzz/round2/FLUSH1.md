# R2 FLUSH 1 — task1 done (round1 harness + report read)

- Report: APIFUZZ.md GREEN contract, 1026 keys, 1991 procs, 0 port crash/OOB/errno/srcmut/nondet.
  702 MATCH / 102 FAIL-CLOSED-OK / 61 PORT-ONLY-OK / 161 DIVERGE (150 known-func raw-vs-comp + 11 apple-UB).
- Harness: af_worker.c (single-case worker, port=liblzmesh.a link, apple=dlopen libcompression,
  oracle ids 0xE00+lvl enc / 0xE01 dec) + apifuzz.py driver (B1..B8 batteries, child-proc-per-case).
- Noted R1 limits: #6 compressed-stream decode cases vacuous for port (expect R2 change: dec u6b+u6h merge);
  #7 port_cli dec-no-selector quirk; M1 NULL-gate boundaries; M3 Apple tiny-scratch SIGKILL/OOB.
- Port build state pre-rebuild: liblzmesh.a md5 b5bd31d6994b807ad53c58f7de428b3a (DIFFERS from R1 9870b740 → new merge present),
  port_cli md5 b67192c1ab84474898abb830be1ae342. src/: lzmesh_dec.c, lzmesh_enc.c, port_cli.c.
- Next: task2 rebuild + freeze binaries to round2/.
