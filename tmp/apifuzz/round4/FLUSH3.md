# R4 FLUSH 3 — task3a done (B1..B9 rerun on M25 build)

- 1158 keys, 2316 procs, all green. Counts IDENTICAL to R3 cell-for-cell: B1 80M/102FC/4PO/3D; B2 310M/170D; B3 16M/54D (incl 2x port1024/apple0 port-capable); B4 109M/2D; B5 26M/8FC/44D; B6 9M/57PO/16D; B7 2M; B8 9M/5D; B9 106M/9FC/17D.
- Full logs: wall-stripped md5 IDENTICAL to R3 on all 9 batteries (raw diffs = wall-timing noise only). Summaries byte-identical.
- Zero-class holds: no PORT-* faults, no crash/hang/OOB/errno/srcmut/nondet/timeout on new build.
- Delta vs R3 on legacy batteries = ZERO => M25 SHAPE-R12 effect (if any on lib API) not visible in B1..B9.
- Next: task3b B10 lib huge-walk + B10a arg-caps + B11 CLI cap + B11b..g ladders (new M25 vs old R3) + new SHAPE-R12 API-surface battery.
