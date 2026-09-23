# FLUSH1 — R11 task1 done (rig + M36 DUT + build + freeze + preview)

- Rig: R10 files copied to round11/ with round-path sed only (prev=round10,
  cur=round11). decfuzz_r11.py md5 628aef4e == R2-R10 pin (byte-identical,
  SAME pools/seeds). aggregate/char/added/mk_repros/redrive_closure sedded
  + var-renamed (R10=prev, R11=cur); all 7 py_compile OK.
- redrive_preview_r11.py written fresh (valid-aware: R10 rows include 47
  DEC_VALID without mut_idx/vector; old preview assumed mut-only).
- Build: `make -B port_cli` in tmp/portrepo, exit 0, zero warnings.
  src mtimes: dec 12:58:56 (M36 u6x) / enc 12:10:36 / cli 07:11:17 (M20).
  DECISIONS.md md5 499f8faa (M36 T1-T6 flushed).
- DUT: round11/bin/port_cli.frozen sha256
  8fcc95b88803169cf2af0c53ffccbba7c8541672eb0f0fc6eb6e1f3ca0ce7589
  (NEW vs R10 6f40761e — M36 dec-u6x landing, expected).
- Oracle: round11/bin/oracle_probe.frozen 5bd4fef5 — BIT-IDENTICAL pin
  (bit-copy from R10; R2->R11 constant by construction, delta is port-only).
  No tree oracle_probe contact (fuzz-owned harness only).
- Smoke: enc e05 "test" -> 10B each side, byte-identical
  (0004 0000 0074 6573 74ff), oracle==port.
- Preview ALL 884 R10 rows vs frozen R11 pair (preview_r11.log):
  415 ZA-MUT still ZA + 422 NEW-MUT -> both-ok-equal + 47 VALID ->
  both-ok-equal. 0 DIFF / 0 REV / 0 crash. Matches u6x-LIVE exactly.
- Next: 8-shard campaign (pairs, foreground, storm-safe), then aggregate.
