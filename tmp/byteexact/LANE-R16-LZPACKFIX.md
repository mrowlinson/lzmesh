# LANE-R16-LZPACKFIX (lzpack file+stdio fix; branch lanes/r16-lzpackfix @ lane-4 tip)

Branch cut as `git checkout -b lanes/r16-lzpackfix lanes/lane-4`
(== 2a4cf0966, verified same tip as lanes/r16-dispatch). Scratch on NVME at
`/Volumes/NVME/lzmesh-cleanroom/waves/r16-lzpackfix/` (kept for evidence;
no land-wipes rule applies to this tool lane until parent says so).

## Fixed (`tools/lzpack/lzpack.c`, system COMPRESSION_LZBITMAP kept)

1. `c` accepts FILES as well as dirs: stat the src; dirs keep the old
   `tar -C <dir> .` layout (contents at archive root, bundles unchanged),
   anything else packs via `tar -C <parent> <base>` (new
   `split_parent_base`, trailing-slash tolerant, both parts sh-quoted).
2. stdin/stdout streaming: `-` in any path slot — `c -` reads a tar stream
   on stdin, `c <src> -` writes the bundle to stdout, `x -` reads the
   bundle on stdin, `x <in> -` writes the tar stream to stdout. Filter
   form `tar -c ... | lzpack c - - | lzpack x - - | tar -x ...` never
   touches disk. c/x progress lines moved to stderr so stdout stays a pure
   bundle/tar stream (verified: stdout starts with `TLZ1` magic).
3. Nonzero exit + stderr on ANY failure, never silent: audited every early
   return (selftest OOM/write paths gained messages, writer close/flush
   paths respect stdio ownership); `signal(SIGPIPE, SIG_IGN)` in main so a
   broken pipe reports `EPIPE` with exit 1 instead of dying on signal 13.
   `.tlz` format untouched (header/frames/trailer byte-identical).

## Selftest (`lzpack t`, via argv[0] re-exec + mkdtemp fixtures)

Kept the 4 frame cases; added 7 CLI checks, all first-hand PASS:
`dir-rt`, `file-rt` (single file, `diff` byte-verify), `stdio-rt`
(stdin-bundle-file + file-to-stdout-tar), `pipe-rt` (full pipe, bundle
never on disk), `neg-miss` / `neg-badmagic` / `neg-trunc` (each must exit
nonzero with nonempty stderr). Temp dir removed after every run (verified
no `/tmp/lzpack-selftest-*` leftovers).

## Gates (first-hand, this run)

- Build: `BUILD.sh` → `/Volumes/NVME/lzmesh-cleanroom/tools/lzpack`,
  clang `-O2 -std=c11 -Wall -Wextra -Werror`, **0 warnings**.
- Selftest `lzpack t`: **PASS** (4 frame + 7 CLI checks).
- Generated fixtures (nested, `sub dir` spaces, empty file, symlink,
  200KB random + csv + repeat-text): dir/file/stdio/pipe roundtrips all
  `diff`-CLEAN.
- Edges: empty dir CLEAN; relative file (`parent=.`) CLEAN; absolute +
  space paths CLEAN; closed-stdout both directions exit 1 + message;
  real EPIPE (`x port.tlz - | head -c 100`) exit 1 +
  `lzpack: write <stdout>: Broken pipe`.
- Mid-size real dir COPY (`port/` → NVME scratch, 13.56MB tar): pack
  ratio **0.339** (4.60MB bundle), **pack ~118 MB/s, unpack ~177 MB/s**
  end-to-end incl. tar; `diff -r` CLEAN.

## Report

- selftest: PASS (11/11 lines OK)
- real-dir ratio: 0.339 (13.56MB tar → 4.60MB .tlz)
- timings: pack ~118 MB/s, unpack ~177 MB/s (end-to-end)
- commit: 1dd031e5f (lanes/r16-lzpackfix, 4 files, +532/-90)
