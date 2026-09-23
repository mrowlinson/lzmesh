# oraclecache — pre-computed Apple oracle outputs for full battery

Oracle: `/usr/lib/libcompression.dylib`
`compression_encode_buffer` / `compression_decode_buffer` with
`compression_algorithm` 0xE00 / 0xE01 / 0xE05 / 0xE09.
Only these 4 of 0xE00..0xE0F encode (0xE02/03/0F return 0).
Streaming API rejects 0xE algorithms; buffer API only.

## Files

- `e00.zip e01.zip e05.zip e09.zip` — ALL oracle outputs, deflated,
  entry `{input_id}.{level}.bin`, 14,938 entries each.
- `manifest.json` — per-cell `[input_id, level, input_sha, output_sha,
  out_size, dec_ok, note]` (59,752 cells) + MOK census + adv decode
  table + counts. Cell `output_sha=None, out_size=-1` = enc-fail (none).
- `oracle_harness.py` — own dlopen harness (encode/decode/walk).
- `oracle_cache_run.py` — caching run (regen -> encode -> decode ->
  census -> zips + manifest). Full pass ~46 s.
- `oracle_probe.py` — timing/determinism/structure pre-probe.

## Store policy

All outputs stored (compressed zips), nothing repro-only: raw total
231 MB (e00 88.2 / e01 48.6 / e05 47.3 / e09 47.3), zipped 224 MB,
manifest 11 MB, dir total ~235 MB. Repro recipe (encoder verified
deterministic): `oracle_harness.apple_encode(corpus_adapter.regen(rec),
alg)`. Anchors: empty -> lone `FF` all levels; 16 MiB A-run at
e01/e05/e09 reproduces S3.13 spec bytes exactly (e00 emits larger
fast-level output, roundtrips fine).

## Usage (compare lane)

```python
import json, zipfile
man = json.load(open("tmp/oraclecache/manifest.json"))
z = zipfile.ZipFile("tmp/oraclecache/e05.zip")
blob = z.read("s00-n000100-zeros.e05.bin")  # oracle bytes, instant
```

## MOK census (observed container structure, all cells walked)

- Every stream ends `END` exactly once; zero bad tags/truncations;
  zero trailing bytes after END (walker advance consistent).
- Kinds: e00 raw 7974/comp 10707, e01 raw 6901/comp 9760,
  e05 raw 6936/comp 9613, e09 raw 6918/comp 9621 (per 14,938 inputs).
- 5,356 multi-block (2x comp) streams, all large inputs; rest single.
- footer0 mode word: distinct values e00:4, e01:35, e05:32, e09:30.
  mode=low2: e00 m1/m2 only (3421/7286, no m0); e01+ m0/m1/m2;
  mode 3 (reserved) never emitted. e05/e09 census ~identical.

## Decode notes

- Roundtrip: 59,752/59,752 byte-exact, 0 enc/dec/mismatch failures.
- Adv (45 forged): decode is level-independent (all 4 agree).
  s313-control -> 16 MiB A-run; all truncations/garbage/forgeries
  refused; flip09 ACCEPTED-CORRUPT (sha12 c936c3195c79);
  flip16 ACCEPTED-IDENTICAL (footer0 9->8 benign).
- Empty ambiguity: buffer API returns 0 for accept-empty and refuse
  alike; lone-FF / FF+trailing / empty-input marked `empty-ambig`,
  empty cells dec-ok on trivial roundtrip. CLI accept/refuse for
  empty must come from battery DEC exit codes.
