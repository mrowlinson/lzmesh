# FULL BATTERY — verdict report (STOP at smoke gate)

## Verdict: FAIL (smoke tier red, full tier not run)

- Campaign VALID as evidence: selftest green, zero ORACLE_BAD / CRASH /
  TIMEOUT / skipped cells. Failure is port behavior, not harness.
- Gate 1 red: ENC_DIFF=924, DEC_ZERO_ASYM=924 (threshold 0).
- Per brief: smoke gate must pass to continue → STOP. Full 77-seed
  batterycorpus tier + 45 adversarial tier NOT executed.
- Second-Apple-build gate (VERDICT Gate 2) untested: single oracle only.

## Oracle / harness ids

- oracle_probe: built from scaffold oracle_probe.c
  (`clang -O2 -o oracle_probe oracle_probe.c`), this campaign.
- ORACLE_LIB: /usr/lib/libcompression.dylib via dyld shared cache
  (no on-disk file; dlopen by install name works).
  macOS 27.0, build 26A428.
- port: tmp/portrepo/port_cli (prebuilt, `make` = nothing to do).
- Framework selftest: PASS (cells=1232 loopback PASS; sabotage FAIL
  with ENC_DIFF as expected). tmp-selftest-* dirs removed.
- Runner prepared for full tier (NOT executed): fullrun.py in this dir
  (batterycorpus x e00,e01,e05,e09 + cache audit + per-seed checkpoints).

## Smoke run

```
python3 tests/battery/battery.py \
  --oracle tmp/fullbattery/oracle_probe --port tmp/portrepo/port_cli \
  --out tmp/fullbattery/smoke --tier smoke --selectors e00,e01,e05,e09
cells=4928 (=77 seeds x 16 inputs x 4 selectors, zero skipped)
seconds=377.6
```

## Counts

| bucket | rows | selectors |
|---|---|---|
| ENC_DIFF (check ENC) | 924 | 231 each e00/e01/e05/e09 |
| DEC_ZERO_ASYM (check DEC_A, oracle ok / port refused) | 924 | 231 each |
| all other buckets | 0 | — |

- Failing cells: 924 of 4928 (ENC set == DEC_A set exactly, same cells).
- Clean cells: 4004 (byte-identical + cross + roundtrip + determ all green).
- Failing inputs: every run-pattern (single-byte) input with size >= 22
  present in smoke: n22 + n64 every seed, n256/n4096 alternating by seed
  rotation (3 per seed x 77 seeds x 4 selectors = 924).
- Passing: all random-pattern inputs, all runs with size <= 21, empty.

## Observed behavior rule (black-box, both directions)

Port implements stored/raw blocks only, as observed:

- Encode: port emits raw form (leading tag 00, out len = in+6) for every
  input probed, including highly compressible ones (22-run, period100,
  text1000, run4096). Apple switches to compressed form (tag 01) where
  it pays: 22-run -> 23 bytes, period100 -> 25, text1000 -> 64,
  run4096 -> 27.
- Decode: port decodes stored blocks from either side identically
  (DEC_P clean, self-roundtrip exact) and refuses (exit 10) every Apple
  compressed stream probed (run/period/textlike, sizes 22..4096).
- Threshold probe (single-byte runs, e05; identical all selectors):
  n<=21 IDENT (both raw, len n+6, port decodes Apple ok);
  n>=22 DIFF (Apple compressed, port raw, port dec exit 10).

## Buckets + smallest repros

Bucket 1: ENC_DIFF x924.
Smallest repro: 22 bytes of one value, any value, any selector.
Example (e05, byte 0x41): Apple 23 bytes
`01 16000000 0c00 0c00 4107 0c49 000100 01000100 0000 ff`
vs port 28 bytes `00 16000000` + 22x41 + `ff`.
Corpus vector: smoke/vectors/s00-n22-run-0xe05.bin (22x 0x7b).

Bucket 2: DEC_ZERO_ASYM (DEC_A) x924, same cells.
Same repro: port `dec` of Apple's 23-byte stream -> exit 10;
oracle `dec` -> 22 input bytes, exit 0.

Repro commands (byte value irrelevant):

```
python3 -c "import sys; sys.stdout.buffer.write(b'A'*22)" > in.bin
oracle_probe enc e05 < in.bin > apple.bin   # 23 bytes, tag 01
port_cli     enc e05 < in.bin > port.bin    # 28 bytes, tag 00
cmp apple.bin port.bin                       # DIFF
DECODE_SIZE=1124 port_cli dec e05 < apple.bin  # exit 10 (refused)
DECODE_SIZE=1124 oracle_probe dec e05 < apple.bin  # exit 0, == in.bin
```

## Artifacts (this dir)

- smoke/summary.json, smoke/findings.jsonl (1848 rows),
  smoke/vectors/ (924 input vectors, dedup by name -> 924 files).
- fullrun.py: full-tier runner (cache-audited, checkpointed) — staged,
  never executed; rerun whole tier after any port/framework change.
- logs/smoke.log: run command + summary.

## Unresolved / not run

1. Full tier (14,938 batterycorpus inputs x 4 selectors = 59,752 cells):
   not run (gate STOP). Expected impact from oraclecache MOK census
   (behavioral, pre-computed): Apple emits compressed blocks for
   ~9.6-10.7k inputs/level — same two buckets would fail at scale.
2. Adversarial tier (45 forged vectors x 4 selectors): not run.
3. Two-Apple-build gate: only macOS 27.0/26A428 shared-cache oracle
   tested; no second build named or available.
4. Port compressed-block boundary unmapped: zero compressed acceptance
   observed in either direction; raw acceptance limits (max size,
   multi-block) not probed — out of smoke scope.
5. No port source read, no findings/evidence read (wall intact).
