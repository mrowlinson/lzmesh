# PERFMUST-R3 flush 1 (07:35) — setup + waiting merge quiescence (M21/u18)

- Lane: perf-MUST measurer round3. WRITE-ONLY tmp/perfmust/round3/. No commits.
- R2 baseline (PERFMUST-R2.md): enc-parity FAIL 90/288, xPA PASS 288/288,
  self-roundtrip PASS 288/288 both, A1 PASS 1/55/16 +1B, A2 PASS* 1 skewed,
  A5 WARN 49/576, port level-blind enc 66/72 groups.
- R3 scope per brief: throughput + parity on M20/M21 (u15/u17/u18 shapes new
  since R2) + encode==decode MUST check + R2→R3 delta + report.
- Merge state: DECISIONS.md ends MERGE-M20 (round-9 CLI-cap fix, port_cli
  only). NO M21 entry yet (grep count 0).
- Quiescence: NOT quiescent. src/lzmesh_enc.c mtime 07:30:09 NEWER than
  DECISIONS.md 07:14:10 → u18 lane code landed, mergeround9 merge ACTIVE.
  src/lzmesh_dec.c 06:34:47 (stable), src/port_cli.c 07:11:17 (M20).
  lib md5 (pre-merge build): liblzmesh.a 2e270526484234c04a5150221d921d9d,
  port_cli 039dba88e349df45a397d077b5edb0c0.
- Spec perf reference (SPECFINAL-v2.md App. B, read-only): PM-D1..PM-D13
  port PERF MUSTs; headline text-1M dec E00 2054/E01 4228/E05 5017/E09 5078
  MB/s; harness MUST NOT assert E09<=E05 (A1 MUST-NOT); F-f identical
  streams decode identically (A2).
- Harness plan: reuse R2 perfmust.c verbatim (port full-form g_plv; same
  288-cell matrix, clocks, inners) unless merge changes the API boundary —
  re-check at build time. New shapes (u15 SHAPE-P-LONG, u17 M12
  later-block, u18 TBD) probed via parity cells if in matrix else targeted
  add-on cells (documented in PERFMUST-R3.md).
- Action: polling DECISIONS for M21 close entry + src-mtime stability before
  build. Next: flush 2 on quiescence (build+freeze) or heartbeat.
- Heartbeat 07:46: still no M21 (grep 0); DECISIONS stable 07:14, enc stable
  07:30 (16 min), dec/port_cli stable. Harness staged (perfmust.c +
  analyze.py copied from R2). Continuing to wait for mergeround9 close.

# flush 2 (07:55) — M21 quiescent, rebuilt + frozen, bench running

- DECISIONS MERGE-M21 = round-9 CLOSE (enc-u18 SHAPE-P-SUF p9..32 +
  dec-u6p D-B2 u32-wrap; gates green 474 PASS, smoke PASS; no commits).
  Stable 7+ min (DECISIONS 07:47:50, dec 07:46:20, enc 07:30:09) = QUIESCENT.
- Build: `make all` EXIT 0 (re-archive only; sources unchanged since merge
  build, no recompile). Warning-check recompile of both sources to
  round3/bin objects (portrepo mtimes untouched): zero warnings.
- Frozen: bin/liblzmesh.r9.a md5 7cb4a1f3ee5e0e37ca475a83d828e0bb,
  bin/port_cli.r9 md5 90d3199173e72e4967b0d22d0608a2a0 (M-version = M21).
- Harness: perfmust.c R2-verbatim (port full-form g_plv; same 288-cell
  matrix/clocks/inners), built bin/perfmust md5 cdbb687c81b9ca051742e98eb4141b46
  (cc -O2 -std=c11 -Wall -Wextra + -lcompression, zero warnings).
- New-since-R2 shapes in this build: u15 SHAPE-P-LONG (M18), u17 M12
  later-block fix (M19, 62881 roundtrip closed), u18 SHAPE-P-SUF p9..32
  (M21), dec-u6p wrap split (M21). CLI-cap M20 (port_cli only, no lib
  bytes — bench links lib, unaffected).
- Bench launched 288 cells/side. Next: flush 3 with results + PERFMUST-R3.md.

# flush 3 (FINAL, 08:00) — PERFMUST-R3.md written

- Matrix 288 cells/side green, quiescence held through ALL runs (M21 close,
  mtimes frozen, lib md5 match). Scratch MATCH all levels.
- MUSTs: enc-parity FAIL 90/288 UNCHANGED (0/288 port byte changes —
  u12/u15/u17/u18 fire on no matrix input); xPA/xAP 288/288 PASS;
  self-roundtrip PASS both; determinism PASS; A1 identical; A2 PASS 0
  skewed (noise draw); A5 WARN 62/576 (+13 enc-side); level-blind 66/72.
- Headline NEW: port run-ENC ~2x slower systematically (join med 0.49,
  Apple flat 0.98 — real, not noise; shape-analysis overhead suspected).
- Extra probe 37 cells: u18 14/15 parity (p31e01 delta only), u15/u12 pins
  reproduced, M12 2-block window holds 62881..65535, ≥65536 RAW fallback,
  Apple-reject overhang (62800,62880] on single-block (M12-tension noted).
- Deliverable: round3/PERFMUST-R3.md + tsvs + harnesses + delta.py + frozen
  DUTs. No commits.
