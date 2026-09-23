# Black-box baseline — live host codec (03 §7.3 + R3.38)

All findings [MEASURED] (own bytes from Apple codec, this session). No Part A citation.

## Host

- macOS 27.0 build 26A428, arm64. Xcode 27.0 27A266a.
- Link stub: `/Applications/Xcode.app/.../MacOSX.sdk/usr/lib/libcompression.tbd` (2499 B).
- Runtime: `/usr/lib/libcompression.dylib` via dyld shared cache (no on-disk file; zero Apple bytes copied).
- Workdir: `/Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/`.

## Rebuild (R3.34)

```
xcrun clang -g -O0 -o /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_probe /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_probe.c -lcompression
xcrun clang -g -O0 -o /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_ext /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_ext.c -lcompression
xcrun clang -g -O0 -o /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_dump /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_dump.c -lcompression
```

- PROBE_SRC=`/Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_probe.c` (sha256 72a8b509…7ea48).
- PROBE_BIN=`/Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_probe`.
- Raw: `mesh_probe.out`, `mesh_ext.out`, `mesh_dump.out` (this dir).

## 1. Baseline 03 §7.3 [MEASURED]

- `enc=27 dec=65536 match=1 dec_scratch=65536 enc_scratch=1388428` (in = 'A'×65536).
- Matches 03 prediction exactly (65536 / 1388428).

## 2a. Degenerate inputs [MEASURED]

- n=0: enc=1, hex `ff`. Single terminator. Confirmed.
- n=1 (0x00): enc=7 `00 01 00 00 00 00 ff`.
- n=1 (0x41): enc=7 `00 01 00 00 00 41 ff`.
- n=1 (0xFF): enc=7 `00 01 00 00 00 ff ff`.
- n=2 (00 00): enc=8 `00 02 00 00 00 00 00 ff`.
- n=2 (41 41): enc=8 `00 02 00 00 00 41 41 ff`.
- n=2 (41 42): enc=8 `00 02 00 00 00 41 42 ff`.
- n=3 (41×3): enc=9 `00 03 00 00 00 41 41 41 ff`.
- All decode match=1. Shape: tag `00` + u32le len + raw payload + `ff`.

## 2b. Stored/compressed threshold, 'A'×n [MEASURED]

- n=0..21: stored, tag `00`, enc=n+6 (n=21 → enc=27).
- n=22..256: compressed, tag `01`, enc=23. n=1000/4096/65536: enc=27.
- THRESHOLD=22 (first compressed n). Flip: 21 stored → 22 compressed. Confirmed.
- n=21 full (27 B): `00 15 00 00 00 41×21 ff`.
- n=22 full (23 B): `01 16 00 00 00 0c 00 0c 00 41 07 0c 49 00 01 00 01 00 01 00 00 00 ff`.
- n=64 (23 B): `01 40 00 00 00 0c 00 0c 00 41 07 36 49 00 01 00 01 00 01 00 00 00 ff`.
- A64k (27 B): `01 00 00 01 00 10 00 10 00 41 07 ff f6 ff 00 00 09 00 01 00 05 00 01 00 00 00 ff`.
- All n=0..40 + wide set decode match=1.

## 2c. Determinism [MEASURED]

- Random-pattern 64 KiB, 10× encode: enc=65542 every run, all_equal=1.
- 'A' 64 KiB, 10× encode: enc=27 every run, all_equal=1.
- NULL vs explicit scratch (n=4096, ssz=1388428): eN=4102 eS=4102 equal=1.
- DETERMINISTIC=yes.

## 3. R3.38 selector sweep 0xE00–0xE0F [MEASURED]

Encode+decode nonzero (two inputs: 'A'×4096, 8-cycle pattern ×4096):

- LIVE: 0xE00, 0xE01, 0xE05, 0xE09. SELECTORS_OK=E00,E01,E05,E09.
- DEAD (enc=0, dec=0, scratch 0/0): E02,E03,E04,E06,E07,E08,E0A,E0B,E0C,E0D,E0E,E0F. 12/12 non-fire with value 0.
- dec_scratch live: 65536 all four. enc_scratch: E00=323468, E01=1372044, E05=1388428, E09=8728460.
- Non-E05 streams decode under E05: yes, 6/6 (E00/E01/E09 × A4k/pat4k, match=1).
- Full cross-matrix pat4k (4 streams × 4 live decoders): 16/16 match=1.
- E05 stream under dead decoders: 12/12 dec=0. Decode entry validates selector; among live selectors value ignored.
- Sizes pat4k: E00=1586, E01=E05=E09=36 byte-identical (`01 00 10 00 00 19 00 19 00 41..48 ff 04 ff d7 0f 00 00 07 08 02 01 00 06 00 08 00 01 00 ff`).
- Sizes A4k: 27 all four, but bytes differ: E00 `...41 c0 ff fc 0f...05 00 00 10 00 00 ff` vs E05 `...41 07 ff f6 0f...05 00 01 00 00 00 ff`.
