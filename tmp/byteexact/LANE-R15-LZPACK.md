# LANE-R15-LZPACK (lzpack tool lane; branch lanes/r15-lzpack @ lane-4 tip)

REDIRECT-ACK: build dir is `/Volumes/NVME/lzmesh-cleanroom/tools/` (an early
`/Volumes/NVME/lzmesh/` created this run was removed; NVME root is shared,
everything namespaced). Branch cut as `git checkout -b lanes/r15-lzpack
lanes/lane-4` (== a131f7ce8, verified, NOT from stale HEAD).
PIPELINE.md states wave scratch root
`/Volumes/NVME/lzmesh-cleanroom/waves/r<wave>-<lane>/` + land-wipes rule.

## Built

`tools/lzpack/`: `lzpack.c` (522 lines) + `BUILD.sh` + `PIPELINE.md`.

- Tiny C CLI on SYSTEM libcompression `COMPRESSION_LZBITMAP` (0x702,
  buffer API, macOS 12+; `-lcompression`, no vendored sources).
- Chunked streaming: stdin/tar stream split into 1MiB frames, each an
  independent `compression_encode_buffer` call; incompressible chunks stored
  raw via a flag bit (worst case ≈ tar size).
- `lzpack c <srcdir> <out.tlz>` (tar|encode), `lzpack x <in.tlz> <dstdir>`
  (decode|tar, mkdir -p), `lzpack t` selftest.
- `.tlz`: `TLZ1` header + `(comp_len, raw_len, payload)` frames + end marker;
  total_raw patched at close, verified on decode; corrupt/truncated inputs
  error out (bad magic, short frame/payload, decode fail, size mismatch).
- Fixes during test: empty-input frame (writer skips 0-len chunks),
  unpack `enc` count now includes trailer (matches `stat` byte count).

## Gates (first-hand, this run)

- Build: `BUILD.sh` → `/Volumes/NVME/lzmesh-cleanroom/tools/lzpack`,
  clang `-O2 -std=c11 -Wall -Wextra -Werror`, **0 warnings**.
- Selftest `lzpack t`: **PASS** (text1M 0.826, csv4M 0.368, rand1M 1.000
  raw-stored, empty OK; enc ~200-300 MB/s, dec ~1800-8200 MB/s).
- Generated scratch (nested dirs, `sub dir` spaces, empty file/dir, symlink,
  200KB random + csv + repeat-text; 287KB tar): pack ratio 0.824,
  unpack `diff -r` CLEAN (symlink + modes preserved via tar).
- Mid-size real dir COPY (`port/` 19M → NVME scratch, 20MB tar): pack ratio
  **0.408** (8.19MB bundle), **pack ~102 MB/s, unpack ~274 MB/s**
  end-to-end incl. tar; `diff -r` CLEAN.
- Live `$TMPDIR` ktrace and lane data untouched: all scratch under
  `/Volumes/NVME/lzmesh-cleanroom/waves/r15-lzpack-test/` (wiped after test).

## Pipeline (detail in PIPELINE.md)

record `--output` NVME lane dir → export curated CSV to repo `tmp/` →
pack bundle → delete raw → **land-wipes rule**: `rm -rf` the whole
`waves/r<wave>-<lane>/` at land; only committed `tmp/` evidence survives.

## Report

- selftest: PASS
- real-dir ratio: 0.408 (20.0MB tar → 8.19MB .tlz)
- timings: pack ~102 MB/s, unpack ~274 MB/s (end-to-end)
- commit: 8967c6c33 (lanes/r15-lzpack, 4 files, +634)
