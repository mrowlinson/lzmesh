# R8 FLUSH2 — M24 rebuild + freeze + smoke + preview (task 2 DONE)

- Build: `make -B port_cli` clean, zero warnings, exit 0.
  Post-rebuild bytes = pre-rebuild tree binary (REPRODUCIBLE).
  sha256 beef761fa6995c6033cd753cb7ebf93b17bdb2a63ea99dd5936d22db3027e7a7
  (differs from R7 34960235 as expected — M24 dec+enc change).
- Freeze: round8/bin/port_cli.frozen beef761f (M24); oracle =
  bit-copy of R7 frozen 5bd4fef5 (constant R2->R8 by
  construction; tree oracle_probe also matches pin).
- Harness: decfuzz_r8.py md5-identical to decfuzz_r7.py
  (628aef4e, logic untouched, same pools/seeds). Triage
  scripts derived by round-label sed (prior R7, current R8);
  all 6 compile OK.
- Smoke: enc e05 of "test" -> 11B each side with newline,
  10B each side without (oracle==port==R7-port all three;
  M24 enc-u22 moves nothing on tiny-e05 — E2a only touches
  e00 L0 n>16393; campaign exercises dec only).
- Preview (ALL 425 R7 rows redriven vs frozen R8 pair BEFORE
  campaign — preview_r8.log):
  - ZA-417: 415/417 still ZA; 2 flip to both-ok-equal.
  - REV-8: 8/8 still REV, all plen==raw (same lens).
- Headline: M24's u6q moves exactly 2 ZA rows at preview;
  e00 REV-8 is untouched by the 5B-overlong FAIL arm on
  carried bytes. Full verdict needs the campaign (confirm
  the 2 flips, watch for NEW rows elsewhere, row-identity).
- Next: 8-shard campaign, same pools/seeds, muts=48, workers=8
  (FLUSH3).
