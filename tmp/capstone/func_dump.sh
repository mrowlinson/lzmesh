#!/bin/sh
# func_dump.sh — objdump slice of one function to a file.
# 03 section 3.4 / section 5 follow-up, code-only track.
# Pure objdump; no capstone, no decompiler. Output stays in tmp/.
# Handles Apple Mach-O objdump format ("_sym:" labels, "addr:" insn lines
# with optional leading padding) and LLVM ELF format ("addr <sym>:" labels).
# usage: sh func_dump.sh <macho> <symbol> [out-file]
# stdout on success: OUT=<path> SYM=<matched> INSNS=<n> MODE=<...>
# OUT layout: header comment, function slice, separator, objdump --syms appendix.
set -u

[ $# -ge 2 ] || { echo "usage: $0 <macho> <symbol> [out-file]" >&2; exit 2; }
BIN="$1"; SYM="$2"
[ -n "$SYM" ] || { echo "usage: $0 <macho> <symbol> [out-file]" >&2; exit 2; }
SAFE=$(printf '%s' "$SYM" | tr -c 'A-Za-z0-9_.-' '_')
OUT="${3:-${SAFE}.disasm}"
[ -f "$BIN" ] || { echo "func_dump: not a file: $BIN" >&2; exit 2; }
OBJDUMP="${OBJDUMP:-objdump}"
command -v "$OBJDUMP" >/dev/null 2>&1 || { echo "func_dump: no objdump on PATH (OBJDUMP=$OBJDUMP)" >&2; exit 2; }

case "$SYM" in
  _*) BARE=$(printf '%s' "$SYM" | sed 's/^_//') ;;
  *)  BARE="$SYM" ;;
esac
V1="$SYM"
case "$SYM" in _*) V2="$BARE" ;; *) V2="_$SYM" ;; esac

count_insns() { grep -Ec '^[[:space:]]*[0-9a-fA-F]+:' "$1" 2>/dev/null || true; }
num() { case "${1:-0}" in ''|*[!0-9]*) echo 0 ;; *) echo "$1" ;; esac; }

# slice_func IN OUTBODY — awk-slice V1/V2 (label line included) to OUTBODY.
# Both objdump formats. A slice that never sees the wanted label is empty:
# callers treat empty as not-found, never as a dump.
slice_func() {
  awk -v s1="$V1" -v s2="$V2" '
    function ismacho() {
      return ($0 ~ /^[^ :]/ && $0 ~ /:$/ && index($0, " ") == 0 && index($0, "\t") == 0)
    }
    /^SYMBOL TABLE:/ { if (printing) exit; next }
    /^[0-9a-fA-F]+ <[^>]+>:/ {
      if (index($0, "<" s1 ">:") > 0 || index($0, "<" s2 ">:") > 0) { printing = 1; print; next }
      if (printing) exit
      next
    }
    ismacho() {
      if ($0 == s1 ":" || $0 == s2 ":") { printing = 1; print; next }
      if (printing) exit
      next
    }
    printing { print }
  ' "$1" > "$2"
}

# finish MODE BODY — ship OUT iff BODY holds >=1 insn line. Exits on success.
finish() {
  N=$(num "$(count_insns "$2")")
  if [ "$N" -gt 0 ]; then
    { echo "# func_dump $BIN $SYM $(date -u +%FT%TZ) MODE=$1"
      cat "$2"
      echo "# --- objdump --macho --syms appendix ---"
      if ! "$OBJDUMP" --macho --syms "$BIN" 2>/dev/null; then
        echo "# (syms appendix unavailable)"
      fi
    } > "$OUT"
    rm -f "$2"
    echo "OUT=$OUT SYM=$SYM INSNS=$N MODE=$1"
    exit 0
  fi
  rm -f "$2"
}

# pass 1: llvm exact slice via --disassemble-symbols (both underscore variants),
# then re-sliced by awk so output is exact even if the flag is ignored.
if "$OBJDUMP" --help 2>/dev/null | grep -q 'disassemble-symbols'; then
  for V in "$V1" "$V2"; do
    if "$OBJDUMP" --macho --disassemble --syms "--disassemble-symbols=$V" \
        "$BIN" >"$OUT.tmp" 2>"$OUT.err"; then
      rm -f "$OUT.err"
      slice_func "$OUT.tmp" "$OUT.body"
      rm -f "$OUT.tmp"
      finish "disassemble-symbols:$V" "$OUT.body"
    else
      rm -f "$OUT.tmp" "$OUT.err"
    fi
  done
fi

# pass 2: full disassembly + awk slice between labels.
if ! "$OBJDUMP" --macho --disassemble "$BIN" >"$OUT.full" 2>"$OUT.err"; then
  cat "$OUT.err" >&2; rm -f "$OUT.full" "$OUT.err"
  echo "func_dump: objdump failed on $BIN" >&2; exit 1
fi
rm -f "$OUT.err"
slice_func "$OUT.full" "$OUT.body"
rm -f "$OUT.full"
finish "awk-slice" "$OUT.body"

# still here: wanted label never seen.
rm -f "$OUT"
echo "func_dump: symbol '$SYM' not found in $BIN" >&2
echo "func_dump: positive control: nm -a '$BIN' | grep -E ' T _' | head" >&2
exit 1
