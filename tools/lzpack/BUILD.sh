#!/bin/sh
# BUILD.sh — build lzpack into the NVME tools dir.
# Usage: ./BUILD.sh [outdir]   (default outdir /Volumes/NVME/lzmesh-cleanroom/tools)
# Warn-zero gate: -Wall -Wextra -Werror; any warning fails the build.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
OUTDIR=${1:-/Volumes/NVME/lzmesh-cleanroom/tools}
mkdir -p "$OUTDIR"
cc -O2 -std=c11 -Wall -Wextra -Werror -o "$OUTDIR/lzpack" "$HERE/lzpack.c" -lcompression
echo "built $OUTDIR/lzpack"
"$OUTDIR/lzpack" t
