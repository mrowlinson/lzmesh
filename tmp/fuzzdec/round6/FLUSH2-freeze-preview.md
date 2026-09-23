# R6 FLUSH2 — M21 rebuild + freeze + smoke + preview (task 2 DONE)

- Build: `make -B port_cli` clean, zero warnings, exit 0.
  Post-rebuild bytes = pre-rebuild tree binary (REPRODUCIBLE).
  sha256 27f9ed011b61117bcea9fc0f7578e3e0906848dea0f667ff4054481aa54e8346
  (differs from R5 d0295464 as expected — M21 dec change).
- Freeze: round6/bin/port_cli.frozen 27f9ed01 (M21); oracle =
  bit-copy of R5 frozen 5bd4fef5 (constant R2->R6 by
  construction; tree oracle_probe also matches pin).
- Harness: decfuzz_r6.py md5-identical to decfuzz_r5.py
  (628aef4e, logic untouched, same pools/seeds).
- Smoke: enc e05 of "test" -> 10 bytes each side (matches R1-R5).
- Preview (ALL 425 R5 rows redriven vs frozen R6 pair BEFORE
  campaign — preview_r6.log):
  - ZA-417: 417/417 still ZA (port still refuses/oracle ok).
  - REV-8: 8/8 still REV, all plen==raw (port still accepts
    oracle-refused corrupt streams, same lens).
  - Zero transitions of any kind pre-campaign.
- Headline: M21's u6p wrap-split does NOT touch either R5
  remainder class. REV-8 wrap hypothesis FALSIFIED (still REV
  post-wrap-fix — non-wrap mechanism confirmed, REV-C21-gap
  lane work stands). ZA-417 untouched (bigger/wrapped len
  handling cannot flip these refuse->accept either).
- Next: 8-shard campaign, same pools/seeds, muts=48, workers=8
  (FLUSH3). Watch for M21-induced NEW rows elsewhere.
