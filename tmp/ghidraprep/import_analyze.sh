#!/bin/bash
# import_analyze.sh — headless Ghidra import + auto-analyze + map exports.
# Usage: ./import_analyze.sh <TARGET_DYLIB> [OUT_DIR] [PROJECT_NAME]
#   TARGET_DYLIB  Mach-O to import (parameterized; smoke-tested on self-built lib).
#   OUT_DIR       default: <this-dir>/out-<target-basename>; MUST stay under this dir.
#   PROJECT_NAME  default: ghidraprep (lives in <this-dir>/projects).
# All Ghidra project data + all outputs stay under this script's directory.
# Decompiler output NEVER leaves it. Env overrides: GHIDRA_ANALYZE_HEADLESS, MAX_CPU.
# Post-scripts are Java (headless-safe). list_code_symbols.py / dump_const.py are
# equivalent PyGhidra stubs for interactive use; headless .py needs a pyghidra
# install this box lacks (no cp314 jpype wheel bundled), so they are NOT wired here.
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
HEADLESS="${GHIDRA_ANALYZE_HEADLESS:-/opt/homebrew/Cellar/ghidra/12.0.4/libexec/support/analyzeHeadless}"
MAX_CPU="${MAX_CPU:-8}"

if [ $# -lt 1 ]; then
    echo "usage: $0 <TARGET_DYLIB> [OUT_DIR] [PROJECT_NAME]" >&2
    exit 2
fi
TARGET="$1"
if [ ! -f "$TARGET" ]; then
    echo "error: target not found: $TARGET" >&2
    exit 2
fi
case "$TARGET" in
    /*) : ;;
    *) TARGET="$PWD/$TARGET" ;;
esac

PROG="$(basename "$TARGET")"
SAFE="$(printf '%s' "$PROG" | tr -c 'A-Za-z0-9._-' '_')"
OUT="${2:-$SCRIPT_DIR/out-$SAFE}"
case "$OUT" in
    "$SCRIPT_DIR"/*) : ;;
    *)
        echo "error: OUT_DIR must be under $SCRIPT_DIR (got $OUT)" >&2
        exit 2
        ;;
esac
PROJECT_NAME="${3:-ghidraprep}"
PROJECT_LOCATION="$SCRIPT_DIR/projects"

if [ ! -x "$HEADLESS" ]; then
    echo "error: analyzeHeadless not executable: $HEADLESS" >&2
    exit 2
fi

START_EPOCH=$(date +%s)
mkdir -p "$OUT" "$PROJECT_LOCATION"
export GHIDRA_OUT_DIR="$OUT"

# ---- provenance (native tools, no Ghidra needed) ----
{
    echo "target=$TARGET"
    echo "date=$(date -u +%FT%TZ)"
    echo "host=$(uname -m) $(sw_vers -productVersion 2>/dev/null || uname -r)"
    shasum -a 256 "$TARGET"
    ls -l "$TARGET"
    file "$TARGET"
    xcrun lipo -archs "$TARGET" 2>&1 || true
} > "$OUT/provenance.txt" 2>&1

# ---- native exports (ground truth even if Ghidra scripts fail) ----
xcrun nm -an "$TARGET" > "$OUT/symbols-nm.txt" 2>&1 || echo "nm FAILED rc=$?" > "$OUT/symbols-nm.txt"
xcrun size -m "$TARGET" > "$OUT/sections-size.txt" 2>&1 || echo "size FAILED" > "$OUT/sections-size.txt"
xcrun otool -l "$TARGET" > "$OUT/sections-otool.txt" 2>&1 || echo "otool FAILED" > "$OUT/sections-otool.txt"
python3 - "$TARGET" > "$OUT/const-layout-native.txt" 2>&1 <<'PY' || echo "const-layout FAILED" >> "$OUT/const-layout-native.txt"
import subprocess, sys
t = sys.argv[1]
out = subprocess.run(['xcrun', 'otool', '-l', t], capture_output=True, text=True).stdout
sect = None
for line in out.splitlines():
    s = line.strip()
    if s.startswith('sectname '):
        sect = s.split(None, 1)[1]
    elif s.startswith(('addr ', 'size ', 'offset ')) and sect is not None:
        print(sect, s)
        if s.startswith('offset '):
            sect = None
# data symbols sorted by address (nm -an already sorted; filter data kinds)
nm = subprocess.run(['xcrun', 'nm', '-an', t], capture_output=True, text=True).stdout
print('--- data-symbols (s/S/d): ---')
for line in nm.splitlines():
    p = line.split()
    if len(p) >= 3 and p[1] in ('s', 'S', 'd', 'D', 'b', 'B'):
        print(line)
PY

# ---- Ghidra pass 1: import + auto-analyze + list symbols ----
"$HEADLESS" "$PROJECT_LOCATION" "$PROJECT_NAME" \
    -import "$TARGET" \
    -scriptPath "$SCRIPT_DIR" \
    -postScript ListCodeSymbols.java \
    -max-cpu "$MAX_CPU" \
    -analysisTimeoutPerFile 900 \
    -log "$OUT/analyzeHeadless-import.log" \
    -scriptlog "$OUT/script-list.log" \
    -overwrite 2>&1 | tail -30
RC1=${PIPESTATUS[0]:-0}

# ---- Ghidra pass 2: dump __const (no re-analysis) ----
"$HEADLESS" "$PROJECT_LOCATION" "$PROJECT_NAME" \
    -process "$PROG" \
    -noanalysis \
    -scriptPath "$SCRIPT_DIR" \
    -postScript DumpConst.java \
    -max-cpu "$MAX_CPU" \
    -log "$OUT/analyzeHeadless-const.log" \
    -scriptlog "$OUT/script-const.log" 2>&1 | tail -15
RC2=${PIPESTATUS[0]:-0}

END_EPOCH=$(date +%s)
WALL=$((END_EPOCH - START_EPOCH))

# ---- inventory ----
{
    echo "wall_secs=$WALL"
    echo "ghidra_import_rc=$RC1 ghidra_const_rc=$RC2"
    echo "--- files ---"
    ls -l "$OUT"
    echo "--- sha256 ---"
    ( cd "$OUT" && shasum -a 256 $(ls | grep -v '^inventory\.txt$') 2>/dev/null || true )
} > "$OUT/inventory.txt" 2>&1

if [ -f "$OUT/symbols-ghidra.txt" ]; then
    GSYM=$(wc -l < "$OUT/symbols-ghidra.txt" | tr -d ' ')
else
    GSYM="MISSING"
fi
if [ -f "$OUT/const-layout-ghidra.txt" ]; then
    CLAY="present"
else
    CLAY="MISSING"
fi
CBINS=$(ls "$OUT"/const-*.bin 2>/dev/null | wc -l | tr -d ' ')
echo "ghidra_maps=$CLAY ghidra_symbols=$GSYM const_bins=$CBINS" >> "$OUT/inventory.txt"
echo "OUT=$OUT wall=${WALL}s rc1=$RC1 rc2=$RC2"
echo "ghidra_symbols=$GSYM const_layout=$CLAY const_bins=$CBINS"
MAPS_OK=0
[ "$GSYM" != "MISSING" ] && [ "$CLAY" = "present" ] && MAPS_OK=1
if [ "$RC1" -ne 0 ] || [ "$RC2" -ne 0 ] || [ "$MAPS_OK" -ne 1 ]; then
    exit 1
fi
exit 0
