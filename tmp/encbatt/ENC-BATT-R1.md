# ENC-BATT-R1 — encode-battery inventory + gap-plan + leg-0 (EXEC)

Date: 2026-09-17. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. M39 frozen in-tree. No commits.

## 1. INVENTORY

### 1a. Decode-battery rig in-tree (reusable for encode)

- `tmp/portrepo/tests/battery/battery.py` — vendored Stage-6 framework,
  ALREADY encode-capable: per-cell ENC (oracle_enc vs port_enc byte-identity),
  DEC_A, DEC_P, ROUND, DETERM. Buckets incl ENC_DIFF / ENC_ZERO_ASYM / NONDET /
  ROUNDTRIP_FAIL / ORACLE_BAD / CRASH / TIMEOUT. Default 77 seeds.
  - smoke tier: 9 sizes x <=2 pat x seeds; `make smoke` = 77 seeds x 16 x e05
    = 1232 cells (M39 post: PASS 1232/0fail).
  - full tier: ~90 sizes x ~1.3 pat x seeds x selectors.
- `make unit` — 34 bins, M39 post: 934/0/20/6, 0 warnings.
- `make selftest` — battery loopback proof, zero codec.
- `tmp/decbattery/decbattery.py` — DECODER-ONLY Stage-6 cross-test (Apple-encodes
  -> port-decodes), ch0..ch7 shards + merge. ENC buckets N/A by design.
- `tmp/fullbattery/fullrun.py` + ENCODE-BATTERY-PLAN.md — 77-seed ENCODE plan
  (PLAN ONLY, zero execs): 77 seeds x batterycorpus x 4 selectors = 59752 cells
  via fullrun.py + oraclecache zips; bar/refuse/sequence staged for post-M39 grind.
- `tmp/batterycorpus/` — manifest.json + corpus_adapter.py + gen_corpus.py.
- `tmp/twobuild/rig.sh` + `pin.py` — two-build (-O2 vs -O0): gate (a) unit
  pass/fail equal, gate (b) pin.py CLI bytes A==B (P1/P2 + smoke seeds 0..2 x
  e05,e09,e00,e01, enc AND dec + SELF roundtrip each build). Enc covered.
- `tmp/fuzzharness/encode_fuzz.py` — encode differential fuzzer, STUB until port
  enc landed ("runs today vs mock DUTs"). Port enc NOW EXISTS -> stub liftable.
- `tmp/sanitizer/` R7 — merged-tree ASan+UBSan on M39: 34 bins + smoke 1232 +
  fuzzenc_r7 (4 legs x 400K + probes = 2.46M execs, 0 crash/anom). Enc fuzz DONE
  at R7; re-run-per-release outstanding.
- `tmp/fuzz/`, `tmp/fuzzdec/` — decode-side fuzz + campaigns (rounds 2..11).
- iOS legs: `tmp/iostarget/IOS-BUILD.md` (floor iOS 7.0 device, sim arm64 14.0;
  pure C11, warning-free) + IOS-RESMOKE*.md; `tmp/simparity/PARITY.md`
  (host-vs-sim ORACLE parity 25/25 @e05, HOLDS-ON-BOTH); `tmp/portrepo/ios/`
  (Makefile.ios + build/). Sim legs prove oracle==oracle, NOT port-enc-on-sim.

### 1b. M39 encode entry points (frozen, pins re-verified §3)

- `tmp/portrepo/src/lzmesh_enc.c` 262577B sha256
  0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59 (R14-FULL pin).
- API (`include/lzmesh.h`): `lzmesh_encode(dst,cap,src,size,scratch,level)`,
  `lzmesh_encode_scratch_size(level)`. Levels full-form ONLY {0xE00,0xE01,0xE05,0xE09};
  bare 0/1/5/9 + all else rejected (0). Deterministic. No streaming path.
- CLI: `port_cli enc <selector-hex>` stdin raw -> stdout encoded; exit 10 =
  codec refused. `port_cli dec` symmetric (DECODE_SIZE-capped).
- Chooser/L0/L1/L5/L9/hash/emit/rep: per SPECFINAL-v12 + tmp/ghidra-*.md
  (l0/l1l5/l9/hash/emit/rep/lazy/window) — behavior reference, not re-derived here.

### 1c. oq.py oracle-encode surface (`tmp/queryprobe/oq.py`, 92 lines)

- `encode(data, alg)` -> bytes | None. dlopen /usr/lib/libcompression.dylib,
  scratch via compression_encode_scratch_buffer_size, dst grows 64/n+2048 x4
  up to 3 tries. Direct oracle-encode for ANY differential.
- `decode(blob, alg, cap)`, `verdict(blob, alg, raw_len)` (cap=raw+1024),
  `parse_comp(blob)` (COMP framing walk). Smoke __main__: e00/e01/e05/e09
  roundtrip on 512B range pattern.

## 2. GAP-PLAN (encode-parity harness, file-by-file)

Maintained-layout rule (addendum): new suites live in `tmp/portrepo/tests/`,
mirror existing conventions. No tmp-scratch harnesses.

| # | File (maintained path) | What | Basis |
|---|------------------------|------|-------|
| G1 | `tests/battery/battery.py` (NO CHANGE) + `results/encN/` runs | 77-seed FULL-tier encode-vs-oracle @4 selectors (~36k cells); ENC_DIFF=0 bar | exists; just run |
| G2 | `tests/battery/battery.py --tier full --seeds 77 --selectors e00,e01,e05,e09` (doc only) | canonical enc-parity command; record in UNITLOG/README | exists |
| G3 | `tests/fuzzenc/fuzzenc.c` (VENDOR from `tmp/sanitizer/r4work/fuzzenc_r4.c` + 7 seed hex) | in-tree ASan/UBSan encode fuzz target; Makefile `fuzz-enc` leg | R7 proven, lift into tree |
| G4 | `tests/fuzzenc/encode_fuzz.py` (LIFT from `tmp/fuzzharness/encode_fuzz.py`, de-stub: real port_cli default) | structured-input differential enc fuzzer vs live oracle | stub text already written for this |
| G5 | `tests/unit/test_enc_*` (new, small set) | pinned enc vectors per level (stored/COMP boundary shapes from battery corpus, not oracle bytes) | convention: test_*.c + vectors/ |
| G6 | twobuild: NO CHANGE (`tmp/twobuild/rig.sh`+`pin.py` already enc-cover) | re-run per release on M39+ tree | exists |
| G7 | iOS: `ios/` + sim leg running PORT enc on sim vs host port enc (byte-identity) | NEW leg; simparity proved oracle==oracle only; port-on-sim unproven | IOS-BUILD floor + Makefile.ios |
| G8 | `ENCODE-BATTERY-PLAN.md` 59752-cell fullrun.py grind | execute staged plan (needs oraclecache zips MUST-KEEP audit) | plan exists, zero execs |

NOT needed: new ENC taxonomy (exists), new oracle harness (oq.py + oracle_probe
suffice), new corpus (batterycorpus + battery PATTERNS suffice).

## 3. LEG-0 RESULTS (ran this round)

- DUT re-pin: enc sha256 0a4122e0... EXACT (R14-FULL), dec 549d27ab... EXACT
  (M38 freeze). Forced rebuild: exit 0, ZERO warnings.
- Battery 1-seed smoke, 4 selectors:
  `battery.py --oracle ./oracle_probe --port ./port_cli --out results/encbatt-leg0
  --tier smoke --seeds 1 --selectors e00,e01,e05,e09`
  -> 64 cells, 0 fail_cells, buckets {}, verdict PASS (3.2s). Every cell =
  port_enc byte-IDENTICAL to oracle_enc + determinism + both roundtrips hold.
- Manual probe: 300B /dev/urandom -> port_cli enc vs oq.encode, all 4 levels:
  306B each, IDENTICAL x4.
- Artifacts: `tmp/portrepo/results/encbatt-leg0/` (summary.json, findings.jsonl,
  vectors/); `tmp/encbatt/probe.bin` + `port-{e00,e01,e05,e09}.lzm`.
- NO new harness authored this round: existing battery.py sufficed (G1/G2 run,
  nothing to vendor yet). G3/G4/G5/G7/G8 outstanding.

## 4. NEXT LEGS (order)

- L1: G1 full 77-seed x 4-selector grind (background; ~36k cells, oracle wall-time).
- L2: G8 fullrun 59752-cell campaign per ENCODE-BATTERY-PLAN (after L1 green).
- L3: G3+G4 vendor + Makefile `fuzz-enc` + ASan/UBSan re-run (R7 method).
- L4: G6 twobuild re-run on current tree (enc gate free with it).
- L5: G7 port-enc-on-sim leg (new work; needs simctl spawn of port-built CLI).
- L6: G5 pinned enc unit vectors (after L1 pins shapes worth freezing).
