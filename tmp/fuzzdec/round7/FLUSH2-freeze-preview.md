# R7 FLUSH2 — M23 rebuild + freeze + smoke + preview (task 2 DONE)

- Build: `make -B port_cli` clean, zero warnings, exit 0.
  Post-rebuild bytes = pre-rebuild tree binary (REPRODUCIBLE).
  sha256 34960235f58156647f258732ea9481d8cef312650ccaee09304ce5ac022864c0
  (differs from R6 27f9ed01 as expected — M23 dec change).
- Freeze: round7/bin/port_cli.frozen 34960235 (M23); oracle =
  bit-copy of R6 frozen 5bd4fef5 (constant R2->R7 by
  construction; tree oracle_probe also matches pin).
- Harness: decfuzz_r7.py md5-identical to decfuzz_r6.py
  (628aef4e, logic untouched, same pools/seeds). Triage
  scripts derived by round-label sed (prior R6, current R7).
- Smoke: enc e05 of "test" -> 11B each side with newline,
  14B each side without (oracle==port both; R6-port==R7-port
  byte-identical on enc — M23 no-enc-merge corroborated;
  campaign exercises dec only).
- Preview (ALL 425 R6 rows redriven vs frozen R7 pair BEFORE
  campaign — preview_r7.log):
  - ZA-417: 417/417 still ZA (port still refuses/oracle ok).
  - REV-8: 8/8 still REV, all plen==raw (port still accepts
    oracle-refused corrupt streams, same lens).
  - Zero transitions of any kind pre-campaign.
- Headline: M23's u6r match-FAIL does NOT touch either R6
  remainder class at preview. REV-8 e00 plen==raw accepts
  are NOT match-wrap accepts (else the new FAIL arm would
  flip them to both-refused) — second wrap-family exclusion
  after M21 (lit/decode_len) excluded the other arm.
- Next: 8-shard campaign, same pools/seeds, muts=48, workers=8
  (FLUSH3). Watch for M23-induced NEW rows elsewhere.
