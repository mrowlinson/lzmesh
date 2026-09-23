#!/bin/bash
# ghidradec import+decompile driver (adapted from ghidraprep/import_analyze.sh logic; OUT kept here).
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
HEADLESS="${GHIDRA_ANALYZE_HEADLESS:-/opt/homebrew/Cellar/ghidra/12.0.4/libexec/support/analyzeHeadless}"
MAX_CPU="${MAX_CPU:-8}"
TARGET="${1:-/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage0/libcompression-ios270-sim.dylib}"
OUT="$SCRIPT_DIR/out"
PROJECT_NAME="${2:-ghidradec}"
PROJECT_LOCATION="$SCRIPT_DIR/projects"
case "$TARGET" in /*) : ;; *) TARGET="$PWD/$TARGET" ;; esac
if [ ! -f "$TARGET" ]; then echo "error: target not found: $TARGET" >&2; exit 2; fi
if [ ! -x "$HEADLESS" ]; then echo "error: analyzeHeadless missing: $HEADLESS" >&2; exit 2; fi
START_EPOCH=$(date +%s)
mkdir -p "$OUT" "$PROJECT_LOCATION"
export GHIDRA_OUT_DIR="$OUT"
PROG="$(basename "$TARGET")"
{
  echo "target=$TARGET"
  echo "date=$(date -u +%FT%TZ)"
  shasum -a 256 "$TARGET"
  ls -l "$TARGET"
  file "$TARGET"
  xcrun lipo -archs "$TARGET" 2>&1 || true
} > "$OUT/provenance.txt" 2>&1
xcrun nm -an "$TARGET" > "$OUT/symbols-nm.txt" 2>&1 || echo "nm FAILED" > "$OUT/symbols-nm.txt"
xcrun size -m "$TARGET" > "$OUT/sections-size.txt" 2>&1 || echo "size FAILED" > "$OUT/sections-size.txt"
python3 - "$TARGET" > "$OUT/msh-addrs.txt" 2>&1 <<'PY' || true
import subprocess, sys
t=sys.argv[1]
nm=subprocess.run(['xcrun','nm','-an',t],capture_output=True,text=True).stdout
for line in nm.splitlines():
  if 'Msh' in line or 'msh_' in line:
    print(line)
PY
echo "=== PASS1 import+analyze ==="
"$HEADLESS" "$PROJECT_LOCATION" "$PROJECT_NAME" \
  -import "$TARGET" \
  -max-cpu "$MAX_CPU" \
  -analysisTimeoutPerFile 900 \
  -log "$OUT/analyzeHeadless-import.log" \
  -overwrite 2>&1 | tail -40
RC1=${PIPESTATUS[0]:-0}
echo "RC1=$RC1"
echo "=== PASS2 decompile regions ==="
"$HEADLESS" "$PROJECT_LOCATION" "$PROJECT_NAME" \
  -process "$PROG" \
  -noanalysis \
  -scriptPath "$SCRIPT_DIR" \
  -postScript DecompRegions.java \
  -max-cpu "$MAX_CPU" \
  -log "$OUT/analyzeHeadless-decomp.log" \
  -scriptlog "$OUT/script-decomp.log" 2>&1 | tail -40
RC2=${PIPESTATUS[0]:-0}
echo "RC2=$RC2"
END_EPOCH=$(date +%s)
echo "wall=$((END_EPOCH-START_EPOCH))s rc1=$RC1 rc2=$RC2"
ls -lh "$OUT" | head -60
if [ "$RC1" -ne 0 ] || [ "$RC2" -ne 0 ]; then exit 1; fi
exit 0
