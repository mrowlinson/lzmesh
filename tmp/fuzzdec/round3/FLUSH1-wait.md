# R3 FLUSH1 — wait-for-merge status + lane setup

- Time: 2026-09-17 ~06:05 UTC. u6i MTF merge NOT in DECISIONS.md yet
  (grep u6i/round5/MTF/MERGE-M1[5-9]: zero hits; file 300 lines, tail =
  MERGE-M14 Round-4 M1-revert). Polling, no build until DECISIONS entry lands.
- Lane setup done: round3/ created; decfuzz_r3.py + aggregate_r3.py +
  redrive_closure_r3.py + mk_repros_r3.py copied byte-identical from round2
  (md5 628aef4e... match on harness; stable sha256 seeds => same mutant bytes as R2).
- Baseline loaded: FUZZDEC-R2 (107,520 execs; 131 valid-ZA + 61 now-DIFF valid;
  681 DIFF / 16 REV / 1475 mut-ZA total), DIFF61 (61/61 MTF, expect 0 post-merge),
  SPECFINAL-v2 (triage ref), portrepo BUILD.md + Makefile (build contract).
- Wall: read_file only on allowed lanes; no .c reads; no commits; writes only round3/.
- Next: poll DECISIONS -> on merge entry, rebuild + freeze + smoke (FLUSH2).
