#!/bin/sh
# argv/env logger wrapper: logs first 30 calls then execs real binary.
# usage: wrap.sh <logfile> <realbin> [args...]
LOG="$1"; REAL="$2"; shift 2
N=$(wc -l < "$LOG" 2>/dev/null || echo 0)
if [ "$N" -lt 120 ]; then
  {
    echo "=== CALL argv: $REAL $*"
  } >> "$LOG" 2>&1
  env | grep -iE "decode|encode|size|level|mode|op|cap|seed|select|lzmesh|oracle|e[0-9]" >> "$LOG" 2>&1
  echo "--- full-env-keys: $(env | cut -d= -f1 | tr '\n' ',' )" >> "$LOG" 2>&1
fi
exec "$REAL" "$@"
