# R3 FLUSH 1 — task1 done (R2 baseline read)

- R2 verdict GREEN contract, M1 full-only PASS. 1158 keys, 2316 procs.
  667 MATCH / 119 FAIL-CLOSED-OK / 63 PORT-ONLY-OK (61+2 reclass) / 311 raw
  DIVERGE = 289 bare-reject boundary-correct + 17 known-func (full-id
  raw-vs-comp) + 3 apple-UB (bare lvl -1) + 2 port-capable (D_OVL-104 ±64).
  Zero true defects. Zero-class clean: port crash/OOB/errno/srcmut/nondet/
  timeout all 0. Apple crash 119 (caller-bug traps, port ret0).
- Harness: af_worker.c (~1010 lines, G_fullid direct-id, 8 _F/_ID cases) +
  apifuzz.py B1..B9. R2 build in round2/build/ copy; frozen md5s pinned.
  Live lib at R2 end: 5b35394a; port_cli 4d477d98.
- Live tree NOW: lib 37bb6be84c167614ed9ac90f97bc5e76, cli
  b083aea957725ec8c64568e74891118b — BOTH differ from R2 frozen => new
  merge present (brief: M17 CLI cap fix, changes CLI behavior on
  huge-walk inputs). Not git repo; version = md5 + M17 brief note.
- SPECFINAL-v2 read (1145 lines, triage ref). No M17 clause in spec text
  (M-numbers end M9; M17 = stage-6 merge id). Relevant triage anchors:
  S1.8 sizer-by-walk, S6.5 MAX guard + entry gate, App-C M1 NULL-gate.
- Next: task2 rebuild in round3/build/ copy + freeze (never touch
  portrepo tree or round2 files).
