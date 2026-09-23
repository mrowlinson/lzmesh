# R2 FLUSH 2 — task2 done (rebuild + freeze)

- Sibling rebuild race CONFIRMED: portrepo lib md5 changed b5bd31d6 → 5b35394a between two checks.
  Mitigation: copied src+Makefile+header to round2/build/, built there, never touched portrepo.
- Source stability: build/src copies md5-match live tree (dec 739622b9, enc 38e5e7d4, cli 47fdb62a).
- Rebuild: `make all` exit 0, zero warnings. frozen/port_cli.r2 md5 == prebuild 4d477d98 (same code;
  lib .a differs by ar mtime metadata only, same as R1 note).
- Frozen: frozen/liblzmesh.a.{prebuild,r2}, frozen/port_cli.{prebuild,r2}, frozen/lzmesh.h.
- Worker af_worker_r2 built vs r2 lib, exit 0. Smoke: S_DEC→65536, S_ENC 0→0 (bare REJECTS),
  S_ENC 3584→323468. New build is M1 full-only.
- Fixture impact noted: R1 worker builds port fixtures with bare lvls → all-empty under full-only.
  R2 worker patch: LEVELS→full ids + direct-id flag + B9 cases. Next: task3 harness ext + fuzz runs.
