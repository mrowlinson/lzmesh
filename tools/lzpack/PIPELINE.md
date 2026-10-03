# lzpack trace pipeline (ktrace evidence flow)

`lzpack` packs bulky per-lane trace scratch into small `.tlz` bundles so raw
traces never bloat the repo and never collide with live lane data.

## Tool

- Source: `tools/lzpack/lzpack.c` (system `<compression.h>` buffer API,
  `COMPRESSION_LZBITMAP` 0x702, macOS 12+; no vendored code).
- Build: `./tools/lzpack/BUILD.sh` → `/Volumes/NVME/lzmesh-cleanroom/tools/lzpack`
  (clang `-O2 -Wall -Wextra -Werror`, warn-zero gate, ends with `lzpack t`).
- Usage:
  - `lzpack c <src> <out.tlz>` — pack file or dir (`tar | LZBITMAP`, 1MiB
    frames); dirs keep the old contents-at-root layout, files pack as
    `tar -C <parent> <base>`
  - `lzpack x <in.tlz> <dstdir>` — unpack bundle into dir (mkdir -p)
  - `-` streams either side: `c -` reads a tar stream on stdin,
    `c <src> -` writes the bundle to stdout, `x -` reads the bundle on
    stdin, `x <in> -` writes the tar stream to stdout; the filter form
    `tar -c ... | lzpack c - - | lzpack x - - | tar -x ...` never touches
    disk (c/x progress lines go to stderr so stdout stays pure)
  - `lzpack t` — selftest: frame-layer cases (ratio + MB/s) plus real
    CLI roundtrips (dir, single-file, stdin/stdout, full-pipe, all
    `diff`-verified) plus negative checks (missing src, bad magic,
    truncated bundle must exit nonzero with stderr text)
- Every failure exits nonzero with a stderr message (SIGPIPE ignored, so a
  broken pipe reports EPIPE instead of dying silently).
- Format `.tlz`: `TLZ1` header (chunk_max, flags, total_raw) + frames
  `(u32 comp_len, u32 raw_len|RAWBIT, payload)` + 8-byte end marker.
  Incompressible chunks are stored raw (flag bit), so worst case ≈ tar size.

## Pipeline (per wave lane)

Wave scratch root (NVME is shared — everything namespaced):

    /Volumes/NVME/lzmesh-cleanroom/waves/r<wave>-<lane>/

Steps:

1. **record** — `ktrace record ... --output <scratch>/...`
   Raw traces go to the NVME lane dir. NEVER record into repo `tmp/` and
   NEVER into live `$TMPDIR` lane data.
2. **export** — `ktrace export ...` the curated CSVs/slices into repo
   `tmp/<wave>/` (or `tmp/byteexact/` evidence). Only the small curated
   evidence is committed; bulk stays on NVME.
3. **pack** — `lzpack c <scratch>/<run> <scratch>/<run>.tlz` for handoff or
   archival. Verify once (`lzpack x` to temp + `diff -r`) before trusting it.
4. **delete raw** — `rm -rf <scratch>/<run>/` after the pack verifies.
   The `.tlz` is the artifact of record for bulky data.
5. **land-wipes rule** — at land, wipe the whole lane scratch dir
   (`rm -rf waves/r<wave>-<lane>/`, packs included). What survives the wave
   is exactly what was committed under repo `tmp/` in step 2. No packs,
   no raw traces, no scratch left on NVME after land.

## Observed cost (2026-10-02, arm64 macOS 27)

- Selftest: csv-like 0.368 ratio @ ~300 enc / ~2500 dec MB/s;
  text-like 0.826; random 1.000 (raw-stored); empty OK.
- Real dir (repo `port/`, 20MB tar): ratio 0.408, pack ~102 MB/s,
  unpack ~274 MB/s end-to-end incl. tar fork. Roundtrip `diff -r` clean.
