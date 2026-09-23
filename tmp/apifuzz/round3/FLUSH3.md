# R3 FLUSH 3 — task3a done (B1..B9 rerun on R3 build)

- 1158 keys, 2316 procs, all green. Counts IDENTICAL to R2 cell-for-cell:
  B1 80M/102FC/4PO/3D; B2 310M/170D; B3 16M/54D (incl 2x port1024/apple0
  port-capable); B4 109M/2D (apple-UB lvl-1); B5 26M/8FC/44D; B6 9M/57PO/
  16D; B7 2M; B8 9M/5D; B9 106M/9FC/17D (full-id raw-vs-comp).
- Zero-class holds: PORT-* faults 0 (only 61 PORT-ONLY-OK expected
  walker/hammer-skips); no crash/hang/OOB/errno/srcmut/nondet/timeout.
- Delta vs R2 on legacy batteries = ZERO => lib API behavior unchanged
  by merge; M17 effect (if any on lib) not visible in B1..B9. CLI cap
  probed separately (huge-ds RAW -> exit 10, 0B out, 1.7MB RSS).
- Next: task3b new batteries — worker +STDIN cases, hugefuzz.py corpus
  (crafted huge-ds + ds-flip + trunc + garbage), B10 lib walk/decode,
  B11 CLI cap (new CLI full corpus + R2 CLI guarded subset for delta).
