# ROUND4-FLUSH1 — merge-watch status (06:47 EDT)

State: M17 closed, u16-merge PENDING. NOT quiescent. Waiting M18.
- DECISIONS.md mtime 06:45:49, last entry M17 (round6: dec-u6k EXP/REV + port_cli EXP-CAP + P0 proof; gates green 318/0; smoke PASS).
- M17 REFUSED enc-u16 M12 multi-block (refutation: 53B 2-blk rejected both sides, oracle 79B 3-blk port-dec OK → emit-side defect, rework required).
- src stat only (no reads): enc 65964 B @06:18:21 (M16-u12, pre-u16); dec 53341 B @06:34:47 (u6k); port_cli.c 5294 B @06:35:06; port_cli 58120 B @06:35:15 (EXP-CAP fix build).
- GAPLOG-u16 mtime 06:43:43 (refused version, Tasks 1-5 flushed; rework not yet observed).
- Brief: mergeround7 sibling merging u16 M12-multiblock next — WAIT for ITS DECISIONS entry, then build.

Action: poll DECISIONS.md (read_file only) for M18/u16-merge entry; rebuild + verify only after close/stable. No .c reads. No commits.
Next flush: post-quiescence rebuild + binary freeze.
