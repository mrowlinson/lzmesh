# R5 FLUSH2 — M20 landed + freeze + smoke + TRUNC/REV preview (task 2)

- M20 LANDED 2026-09-17 ~11:15 UTC (MERGE-M20 Round-9 CLI-cap fix:
  port_cli.c ONLY, dec cap = env when DECODE_SIZE set else walk;
  0->1024 fallback kept for no-env path only). DECISIONS md5 bf74e288
  (was f0d34d55 at FLUSH1). No other racers: src mtimes dec 06:34 /
  enc 07:03 (M19) / cli 07:11 (M20).
- Build: `make -B port_cli` clean, zero warnings, exit 0 (~11:16).
  Post-rebuild bytes = pre-rebuild tree binary (reproducible).
- Freeze: port_cli.frozen sha256
  d0295464784c85f22add57d2c0c31a5fede68ea4826cf3dcb854c972042d0eec
  (differs from R4 95aeac3f as expected — M20 CLI change).
  Oracle = bit-copy of R4 frozen 5bd4fef5 (constant R2->R5 by
  construction; tree oracle_probe also matches pin this round).
- Smoke: enc e05 of "test" -> 10 bytes each side (matches R1-R4).
- Preview (4,674 R4 TRUNC+REV rows redriven vs frozen R5 pair BEFORE
  campaign — preview_r5.log):
  - TRUNC-1024: 2,698/2,698 now both-ok-equal. GONE pre-campaign.
  - REV: 1,968/1,976 now both-refused (all M17-new incl 231
    full-accept lookalikes closed); 8 still REV = the 8 carried e00
    (plen==raw, non-cap mechanism, predicted unchanged by M20).
  Matches M20's R4-repro proof exactly (R4R1/R4R2 identical, R4R3/R4R4
  refused, R4R5/R4R6 unchanged — same rows).
- Next: 8-shard campaign, decfuzz_r5.py (md5-identical to R4),
  same pools/seeds, muts=48, workers=8 (FLUSH3).
