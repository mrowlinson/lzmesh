# R4 FLUSH 2 — task2 done (rebuild + freeze)

- `make all` in round4/build/ exit 0, zero warnings (cc -O2 -std=c11 -Wall -Wextra). Sources copied from live portrepo (file copies only; no live-tree reads beyond copies; no live-tree writes). Stale .o removed before build.
- Source md5 at copy: dec 201963d4, enc 47194ba7, cli 631efd22, h b0b9838b — dec/enc/cli ALL differ from R3-frozen (2cebd683/a8c6e7c9/9b51f788) => tree moved (brief: M25 u21 SHAPE-R12). Header UNCHANGED (b0b9838b both).
- Identity proof: extracted .o members from fresh .a match live-tree .a members (dec 439f6a75, enc da0d28b4 both) => R4 build == live code; .a wrapper md5 diff (04a0fc8d vs 525a0df3) is ar timestamps only. port_cli r4 == live prebuild bit-identical (5b1a98b9 both, cmp clean).
- Frozen: frozen/liblzmesh.a.r4 (04a0fc8d), frozen/port_cli.r4 (5b1a98b9), frozen/lzmesh.h (b0b9838b), frozen/*.prebuild (live binaries). Non-git tree; version = M25-merge live state pinned by above md5s.
- Next: task3 harness (copy R3 worker+drivers, build af_worker_r4 + old worker vs R3 frozen lib, rerun B1..B9 + B10/B10a/B11 + new SHAPE-R12 API surfaces).
