# batterycorpus — independent 77-seed divergence-battery corpora

Fair blind-test inputs. Zero probe replay: all bytes from fresh
domain-separated splitmix64 streams (`LZMESH-BATTERYCORPUS-v1`).
Directives from 03 + scaffold only; no FINDINGS/evidence read.

## (a) Directives extracted

- 77 seeds, battery seed space 0..76 (`battery.py --seeds 77`).
- Cell matrix per (seed, input, selector): ENC / DEC_A / DEC_P /
  ROUND / DETERM (`run_cell`). Taxonomy buckets: ENC_DIFF,
  ENC_ZERO_ASYM, DEC_DIFF, DEC_ZERO_ASYM, CROSS_FAIL,
  ROUNDTRIP_FAIL, ORACLE_BAD, NONDET, CRASH, TIMEOUT.
- CLI contract: `<cli> enc|dec <selector-hex>`, stdin/stdout byte
  pipe, exit 0 ok / 10 refused / else crash; `DECODE_SIZE` env on dec.
- Selectors recorded: e00, e01, e05, e09 (battery mandate).
- Sizing rationale (scaffold): 0–64 dense, 2^k±1, large to 256 KiB.

## (b) Seed / family / size matrix

- Seeds: 77 (0..76). Families (6): text random zeros runs mixed edge.
- Sizes: 129 = dense 0..64 + T-boundary exact/±1 + off-boundary.
- T-centers (allowed docs only): 9 (03 minmatch), 10 (S5.5 count),
  16 (S3.5.b batch), 21/22 (03 stored/compressed edge), 31 (S3.9),
  32 (S4.2.e), 40 (S3.5.a batch), 73 (S5.5.a header cost),
  128..8192 (2^k), 3904 (S5.4.d), 16384/32768/62448 (S5.4 budget),
  9503/22028/48503/53000 (S5.4.e block raws), 65536, 100000, 262144.
- Off-boundary controls: 37 100 333 1000 5000 12345 33333 99999 200000.
- Plan/seed: sizes <65 get 2 families, else 1; rotation
  `FAMS[(i+j+seed)%6]` covers every family at every seed → 194
  inputs/seed → **14,938 enc inputs, 179,711,224 virtual bytes**
  (regen on demand, not stored).
- Adversarial kind=dec (stored, 45 files, 955 bytes): forged
  raw/comp headers (C1–C12 triggers), reserved modes/flag bits,
  token caps 0x4000/0xffff, S3.13 control + 8 truncations +
  6 bitflips + maxlen u32, fresh garbage streams. `expect` per
  vector: refused | bounded | refused-or-corrupt | CONTROL.

## (c) Files

- `gen_corpus.py` — generator + manifest writer (regen recipe).
- `manifest.json` — per-input sha256 + bytes, per-seed aggregate
  sha256 + counts, adv records (3.3 MB, CI-sane).
- `adv/*.bin` — 45 decode-side vectors.
- `corpus_adapter.py` — `load_manifest / regen / iter_seed /
  iter_adv / verify`; battery-ingest bridge.
- `selftest.py` — regen-identity + battery-ingest checks.

## (d) Selftest (observed)

- verify: 14938 enc + 45 adv, all shas identical on regenerate.
- determinism: seeds 0/38/76 re-gen byte-identical.
- ingest: 120 loopback `run_cell`s (all 6 fams), 0 crash/timeout;
  45 adv vectors through dec path, all shaped. SELFTEST PASS.

## Battery integration (no framework edit)

```python
import corpus_adapter as ca
man = ca.load_manifest(".../tmp/batterycorpus/manifest.json")
for iid, data in ca.iter_seed(man, seed):
    found = battery.run_cell(oracle, port, sel, iid, data)
# or: battery.corpus_for_seed = lambda s, t: ca.iter_seed(man, s)
```

Adv tier proposal: feed `iter_adv` blobs to both sides' `dec`
with `DECODE_SIZE` slack, classify refusal asymmetry + control
(`dec-lone-end`, `dec-s313-control`) acceptance. No stored Apple
output needed — controls re-derive from spec bytes + input size.
