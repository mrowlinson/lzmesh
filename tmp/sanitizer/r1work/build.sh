#!/bin/sh
# R1 instrumented build. Run from r1work/. Logs to build.log.
set -u
CC=${CC:-cc}
SAN="-fsanitize=address,undefined -O1 -g -fno-omit-frame-pointer -std=c11 -Wall -Wextra -Iinclude"
LOG=build.log
: > "$LOG"
echo "== lib objects ==" | tee -a "$LOG"
for s in src/lzmesh_dec.c src/lzmesh_enc.c src/port_cli.c; do
  o="${s%.c}.o"
  echo "--- $s" | tee -a "$LOG"
  $CC $SAN -c -o "$o" "$s" 2>&1 | tee -a "$LOG"
  [ "${PIPESTATUS:-0}" != 0 ] && echo "FAIL: $s" | tee -a "$LOG"
done
echo "== ar liblzmesh_asan.a ==" | tee -a "$LOG"
ar rcs liblzmesh_asan.a src/lzmesh_dec.o src/lzmesh_enc.o 2>&1 | tee -a "$LOG"
echo "== port_cli_asan ==" | tee -a "$LOG"
$CC $SAN -o port_cli_asan src/port_cli.o liblzmesh_asan.a 2>&1 | tee -a "$LOG"
echo "== unit binaries ==" | tee -a "$LOG"
fail=0
for t in tests/unit/test_*.c; do
  b="${t%.c}"
  if ! $CC $SAN -o "$b" "$t" liblzmesh_asan.a >>"$LOG" 2>&1; then
    echo "FAIL: $t" | tee -a "$LOG"; fail=1
  fi
done
echo "unit link failures: $fail" | tee -a "$LOG"
ls tests/unit/test_* | grep -v '\.c$' | wc -l | tee -a "$LOG"
