# PERFMUST-R2 flush 1 (06:05) — setup + waiting merge quiescence

- Lane: perf-MUST measurer round2. WRITE-ONLY tmp/perfmust/round2/.
- R1 baseline (PERFMUST.md): enc-parity FAIL 90/288, xPA FAIL 105/288,
  self-roundtrip PASS 288/288 both, A1 PASS, A2 PASS* noise, A5 WARN 49/576.
- Merge state: DECISIONS.md ends MERGE-M14 (round-4 M1-revert, full-form-only
  port API). Round-5 (u6i/u14/u6j) NOT yet in DECISIONS; src mtimes 06:02:16
  (enc) / 06:02:54 (dec), DECISIONS mtime 06:04:55 = merge ACTIVE now.
- Action: polling DECISIONS for round-5 close entry + mtime stability before
  build. Harness note: R1 bench passed bare 0/1/5/9 to port; M14 made port
  full-form-only (bare rejects) so R2 harness MUST pass 0xE00/…/0xE09.
- Next: flush 2 on quiescence (build+freeze) or heartbeat if merge runs long.

# flush 2 (06:10) — M15 quiescent, rebuilt + frozen, bench running

- DECISIONS MERGE-M15 = round-5 CLOSE (dec-u6i MTF + dec-u6j D-B7 + enc-u14
  E-B4; gates green; next trigger u12 Task-1-only, no code). Src mtimes
  stable 06:02, DECISIONS stable 06:05:04 = QUIESCENT.
- Build: `make all` EXIT 0 (re-archive; sources unchanged since merge build,
  no recompile triggered). Warning-check recompile of both sources to
  round2/bin objects (portrepo mtimes untouched): zero warnings.
- Frozen: bin/liblzmesh.r5.a md5 cbe8dea65af169623606189d31f9a089,
  bin/port_cli.r5 md5 7c5762100c5ecd3d66cc0f55bd50891a.
- Harness: perfmust.c R2 (port full-form g_plv; TSV labels bare for R1
  comparability), built bin/perfmust md5 81415f010c60b3e098f59d15560233db
  (cc -O2 -std=c11 -Wall -Wextra + -lcompression, zero warnings).
- Bench launched 288 cells/side. Next: flush 3 with results + PERFMUST-R2.md.

# flush 3 (FINAL, 06:12) — PERFMUST-R2.md written

- Bench 288 cells/side green, quiescence held through run (M15 close,
  mtimes frozen, lib md5 match). Scratch MATCH all levels.
- MUSTs: enc-parity FAIL 90/288 UNCHANGED (E-B2/u12 not landed, expected);
  xPA **288/288 PASS (+183)** — port dec now reads all Apple bytes
  (Huffman M13 + MTF M15); self-roundtrip PASS both; determinism PASS;
  A1 PASS identical; A2 PASS* 1 skewed (noise); A5 WARN 49/576 same.
- Bottlenecks unchanged: run-dec 3-35x+ slower (worst tail 0.008x),
  run-enc slower, raw-dec ~25-40% slower; raw-enc ratios vacuous.
- Noise: Apple 256K absolutes swung (shared rig); R1's 64K-L9 dips gone
  (confirmed transient). Deliverable: round2/PERFMUST-R2.md + tsv +
  harness + frozen DUTs. No commits.
