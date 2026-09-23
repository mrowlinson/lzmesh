#!/bin/sh
# Two-build rig (G5-RIG): build port_cli + unit bins under two toolchains,
# run unit battery on both, compare unit pass/fail + CLI bytes on pin
# vectors. Binary hashes recorded, never gated.
#
# Usage: rig.sh [SRC]   (SRC = port tree; default ../portrepo; M38 re-run
#                        points SRC at the M38 tree. All rig writes stay
#                        under this script's directory.)
#
# Gates: (a) unit fail==0 both AND pass_A==pass_B; (b) pin bytes identical
#        A==B incl. SELF roundtrip both. Exit 0 iff both gates pass.
set -u
RIGDIR=$(cd "$(dirname "$0")" && pwd)
SRC=${1:-$RIGDIR/../portrepo}
CFLAGS_A="-O2 -std=c11 -Wall -Wextra -Iinclude"
CFLAGS_B="-O0 -std=c11 -Wall -Wextra -Iinclude"
export LC_ALL=C

need() { command -v "$1" >/dev/null 2>&1 || { echo "missing: $1"; exit 2; }; }
need cc; need make; need python3
if command -v sha256sum >/dev/null 2>&1; then SHA=sha256sum; else SHA="shasum -a 256"; fi

echo "== twobuild rig =="
echo "src: $SRC"
cc --version | head -1
test -f "$SRC/Makefile" || { echo "no Makefile in $SRC"; exit 2; }

stage_build() { # $1=A|B $2=CFLAGS
  tag=$1; flags=$2
  rm -rf "$RIGDIR/build-$tag"
  mkdir -p "$RIGDIR/build-$tag"
  (cd "$SRC" && tar cf - --exclude='./results' --exclude='*/__pycache__/*' \
    --exclude='./liblzmesh.a' --exclude='./port_cli' \
    --exclude='./oracle_probe' --exclude='./tmp-selftest-*' \
    --exclude='./tmp' --exclude='*.o' src include tests Makefile) \
    | (cd "$RIGDIR/build-$tag" && tar xf -)
  find "$RIGDIR/build-$tag/tests/unit" -type f -name 'test_*' \
    ! -name '*.c' -delete
  (cd "$RIGDIR/build-$tag" && \
    make port_cli CC=cc CFLAGS="$flags" >"$RIGDIR/build-$tag.log" 2>&1 && \
    make unit CC=cc CFLAGS="$flags" >>"$RIGDIR/build-$tag.log" 2>&1)
  rc=$?
  echo "build-$tag exit: $rc"
  return $rc
}

sum_field() { # $1=log $2=pass|fail -> total (space-anchored: excludes xpass/xfail tails)
  grep -oE "(^| )$2=[0-9]+" "$1" | grep -oE '[0-9]+' | awk '{s+=$1} END {print s+0}'
}

stage_build A "$CFLAGS_A"; rcA=$?
stage_build B "$CFLAGS_B"; rcB=$?

# --- gate (a): unit pass/fail ---
passA=$(sum_field "$RIGDIR/build-A.log" pass); failA=$(sum_field "$RIGDIR/build-A.log" fail)
passB=$(sum_field "$RIGDIR/build-B.log" pass); failB=$(sum_field "$RIGDIR/build-B.log" fail)
warnA=$(grep -ci 'warning:' "$RIGDIR/build-A.log"); warnB=$(grep -ci 'warning:' "$RIGDIR/build-B.log")
echo "unit TC-A(-O2): make_exit=$rcA pass=$passA fail=$failA warnings=$warnA"
echo "unit TC-B(-O0): make_exit=$rcB pass=$passB fail=$failB warnings=$warnB"
gateA=FAIL
if [ "$rcA" -eq 0 ] && [ "$rcB" -eq 0 ] && [ "$failA" -eq 0 ] && \
   [ "$failB" -eq 0 ] && [ "$passA" -eq "$passB" ]; then gateA=PASS; fi
echo "gate (a) unit: $gateA"

# --- gate (b): CLI bytes on pin vectors ---
gateB=FAIL
if [ "$rcA" -eq 0 ] && [ "$rcB" -eq 0 ]; then
  PYTHONDONTWRITEBYTECODE=1 python3 "$RIGDIR/pin.py" "$RIGDIR/build-A/port_cli" \
    "$RIGDIR/build-B/port_cli" "$SRC/tests/battery" >"$RIGDIR/pins.log" 2>&1
  rcP=$?
  cat "$RIGDIR/pins.log"
  [ "$rcP" -eq 0 ] && gateB=PASS
else
  echo "pins: SKIPPED (build failed)"; rcP=2
fi
echo "gate (b) cli-bytes: $gateB"

# --- (c): binary hashes, record only ---
{
  echo "# sha256, $(date -u +%FT%TZ), src=$SRC"
  for b in build-A build-B; do
    (cd "$RIGDIR/$b" && $SHA port_cli liblzmesh.a tests/unit/test_* 2>/dev/null \
      | sed "s|^|$b/|")
  done
} >"$RIGDIR/hashes.txt" 2>&1
echo "hashes: recorded ($(wc -l <"$RIGDIR/hashes.txt") lines, not gated)"

echo "VERDICT: a=$gateA b=$gateB"
[ "$gateA" = PASS ] && [ "$gateB" = PASS ]
