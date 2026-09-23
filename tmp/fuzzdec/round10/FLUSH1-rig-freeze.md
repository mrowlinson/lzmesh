# FLUSH1 — R10 task1 done (rig + M33 DUT + build + freeze)

- Rig: R9 files copied verbatim to round10/ with round-path sed only.
  decfuzz_r10.py md5 628aef4e == R2-R9 (stable sha256 seeds, SAME
  pools/seeds). aggregate/char/mk_repros/redrive_* sedded R8->R9/R9->R10
  (paths verified: R9=round9, R10=round10).
- Build: `make -B port_cli` clean, zero warnings (dec+enc+cli recompiled).
- DUT: round10/bin/port_cli.frozen sha256
  6f40761ebd0b1204c02ad5fd589564cce0ddf2178536cda57d4541c64148b820
  (NEW vs R9 58081187 — M33 dec-u6w+u6v expected).
  DECISIONS.md md5 9e6d549d (M33 landed).
  src mtimes: dec 11:25:24 (M33) / enc 11:05:37 / cli 07:11:17 (M20).
- Oracle: round10/bin/oracle_probe.frozen 5bd4fef5 — BIT-IDENTICAL pin
  (bit-copy from R9; tree oracle_probe also matches). Oracle constant
  R2->R10; any delta is port-only.
- Smoke: enc e05 "test" -> 10B each side, byte-identical hex
  (0004 0000 0074 6573 74ff), oracle==port.
- Next: preview ALL 423 R9 rows vs frozen R10 pair, then 8-shard campaign.
