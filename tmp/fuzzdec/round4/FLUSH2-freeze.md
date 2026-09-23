# R4 FLUSH2 — freeze + smoke + expansion-5/REV-16 preview (task 2)

- Build: `make -B port_cli` clean, zero warnings, ~06:52.
  DECISIONS md5 818de9ce (M17 landed; M18 still "IN PROGRESS flush-1"
  at freeze — enc-side only, decode-neutral by description).
  src mtimes: dec 06:34 / cli 06:35 (M17) / enc 06:50 (tree-newer,
  unmerged per DECISIONS; campaign exercises `dec` only — immaterial).
- Freeze: port_cli.frozen sha256
  95aeac3f90691791197ed7c8860342b71048d20a280ae401842fd2f690798bc7
  (= tree binary pre/post rebuild, reproducible; differs from R3
  e27a08c4 as expected). Oracle = bit-copy of R3 frozen
  5bd4fef5 (constant R2->R3->R4 by construction; tree oracle_probe
  also matches pin this round).
- Smoke: enc e05 "test" -> 10 bytes both sides (matches R1/R2/R3).
- Preview (21 R3 rows redriven vs frozen R4 pair BEFORE campaign):
  - expansion-5: 5/5 now both-ok-equal. CAP FIX CONFIRMED pre-campaign.
  - REV-16: 8/16 now both-refused (CLOSED: all non-e00 rows);
    8/16 still REV (ALL e00-selector: port ok plen=raw_len,
    oracle refused). REV-C21 closed the non-e00 class; e00 reverse
    leniency persists as a separate remainder.
- Next: 8-shard campaign, decfuzz_r4.py (md5-identical), same
  pools/seeds, muts=48, workers=8 (FLUSH3).
